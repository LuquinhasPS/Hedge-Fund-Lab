# Arquitetura consolidada do Hedge Fund Lab

[Plano](README.md) · [Decisões DP-38 a DP-80](decisoes.md) · [Entregas e critérios de aceite](desenvolvimento.md) · 21/12/2026

## Limites e arquitetura aprovados

Reconstruir em um repositório novo e desenvolver como aplicação web local com Docker Compose. A versão em produção segue independente. Usar um monólito modular, API e worker separados, fila inicial em PostgreSQL, armazenamento local e um motor de fluxos compartilhado. Começar com ações da B3. A estratégia publicada mantém sua definição JSON imutável e o motor prepara um plano reutilizável. Permissões, dados disponíveis, custos e estado da carteira são verificados durante a execução.

## Implantação local proposta para Q7

```mermaid
flowchart LR
    UI[Web] -->|Comandos e consultas| API[API]
    API -->|Eventos de progresso| UI
    API --> DB[(PostgreSQL)]
    W[Worker e agendador] --> DB
    W --> M[Motor de fluxos em memória]
    W --> F[(Arquivos locais)]
    API --> F
    W --> C[Adaptadores de dados e IA]
    C --> P[Provedores autorizados]
```

Quatro serviços, dois volumes persistentes e uma imagem de backend com comandos de inicialização distintos. O motor é uma biblioteca do backend. O worker pode ganhar réplicas. As tarefas agendadas usam uma chave única por janela. Cada instalação local mantém seus próprios dados. Para colaborar ao vivo, os participantes precisam acessar a mesma instância.

A [stack proposta](stack.md) usa Python, FastAPI, Pydantic, SQLAlchemy, Psycopg e Alembic. Usar PostgreSQL também como banco principal, JSONB para definições, Polars e NumPy para análises, Parquet com Zstandard para séries e arquivos comprimidos para evidências extensas. Manter lançamentos monetários em precisão decimal. Avaliar React, TypeScript, Vite, Tailwind, shadcn/ui, TanStack Query, React Flow e ECharts. REST e OpenAPI para comandos e consultas, SSE para progresso. Fixar versões após testar compatibilidade. A decisão de usar PostgreSQL para a fila já foi tomada.

## Novo repositório proposto

```text
apps/
  api/                 # Inicialização HTTP e rotas
  worker/              # Inicialização de tarefas e agendamentos
  web/                 # Interface e cliente da API
backend/
  workspaces/          # Identidade e acesso
  connections/         # Credenciais e custos
  market_data/         # Fontes, séries e pipelines
  strategies/          # Biblioteca, contratos e versões
  engine/              # Compilação e avaliação de fluxos
  executions/          # Experimentos e Central de Execuções
  portfolios/          # Ordens, simulação e contabilidade
  results/             # Métricas, comparações e replay
migrations/
tests/
  fixtures/
  integration/
  e2e/
docs/
compose.yaml
```

Preservar as fronteiras dos [oito módulos](backend.md). Cada módulo controla a escrita dos próprios dados. A API e o worker chamam os mesmos casos de uso. O motor recebe dados, relógio e respostas explícitas e pode ser testado sem rede, servidor ou banco. A interface usa os contratos da API. Apenas o adaptador autorizado resolve credenciais.

## Modelo lógico consolidado

Este diagrama destaca os vínculos entre domínios. Os documentos por módulo detalham as tabelas candidatas. Consolidar campos, índices e restrições nas migrações de cada entrega.

```mermaid
erDiagram
    USERS ||--o{ WORKSPACE_MEMBERS : participa
    WORKSPACES ||--o{ WORKSPACE_MEMBERS : inclui
    WORKSPACES ||--o{ RESOURCES : possui
    RESOURCES ||--o| COMPONENTS : identifica
    COMPONENTS ||--o{ COMPONENT_VERSIONS : publica
    RESOURCES ||--o| FLOWS : identifica
    FLOWS ||--o{ FLOW_VERSIONS : publica
    FLOW_VERSIONS }o--o{ COMPONENT_VERSIONS : referencia
    FLOW_VERSIONS ||--o{ EXECUTION_PLANS : compila
    EXPERIMENT_VERSIONS ||--o{ EXPERIMENT_BATCHES : inicia
    EXPERIMENT_BATCHES ||--o{ EXPERIMENT_CASES : agrupa
    EXPERIMENT_CASES o|--o{ RUNS : origina
    EXECUTION_PLANS ||--o{ RUNS : orienta
    RUNS }o--o{ DATA_SNAPSHOTS : consulta
    RUNS ||--o{ TASKS : coordena
    RUNS ||--o{ NODE_RUNS : registra
    RUNS ||--o{ RUN_BINDINGS : autoriza
    USAGE_GRANTS ||--o{ RUN_BINDINGS : permite
    PORTFOLIOS ||--o{ PORTFOLIO_BINDINGS : distribui
    FLOW_VERSIONS ||--o{ PORTFOLIO_BINDINGS : vincula
    PORTFOLIOS ||--o{ ORDERS : recebe
    ORDERS ||--o{ FILLS : executa
    FILLS ||--o{ FILL_ALLOCATIONS : distribui
    PORTFOLIO_BINDINGS ||--o{ FILL_ALLOCATIONS : recebe
    PORTFOLIOS ||--o{ JOURNAL_ENTRIES : contabiliza
    JOURNAL_ENTRIES ||--|{ JOURNAL_LINES : detalha
    PORTFOLIOS ||--o{ PORTFOLIO_SNAPSHOTS : fecha
    RUNS ||--o{ RUN_EVENTS : registra
    RUNS ||--o{ METRIC_RESULTS : produz
```

- [Identidade](identidade.md), [permissões](permissoes.md) e [consumo](consumo-ia.md) distinguem executor, titular, autorização e pagador. Acesso a um fluxo não concede orçamento.
- [Dados](modelo-dados.md), [componentes](componentes.md) e [fluxos](modelo-fluxos.md) preservam revisões de entrada e versões. Usar a versão de fluxo como raiz das especializações de estratégia e pipeline. Uma variante congelada precisa de identificação própria no plano.
- [Execuções](modelo-execucoes.md) registra para cada execução a carteira isolada ou acompanhada quando aplicável. Um pipeline pode executar sem carteira. Incluir nos eventos os identificadores que relacionam execução, decisão, ordem, lançamentos e fechamento.
- [Carteiras](carteiras.md) mantém o livro como referência dos saldos. [Resultados](resultados.md) consulta projeções e evidências ordenadas. Vincular métricas a objeto, versão, revisão dos dados e intervalo. Correções preservam a revisão anterior.

## Primeiro contrato de ponta a ponta proposto

1. `POST /api/v1/experiments/{id}/runs` recebe a versão e uma chave de idempotência. Validar acesso e criar execução e tarefa na mesma transação. Devolver identificador e estado.
2. O worker fixa o snapshot e o plano, processa cronologicamente e confirma efeitos locais e progresso juntos. Em falha de comunicação externa, reconciliar o resultado incerto antes de repetir.
3. `GET /api/v1/runs/{id}` devolve o resumo. `GET /api/v1/runs/{id}/events` permite acompanhar o progresso. A reconexão recupera a última sequência persistida.
4. `GET /api/v1/runs/{id}/replay?session=...` consulta apenas o pregão autorizado. Ramificar uma execução exige comando próprio e validação do custo.
