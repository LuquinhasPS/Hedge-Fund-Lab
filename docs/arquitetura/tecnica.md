# Arquitetura técnica · primeira proposta

[Plano](README.md) · [Domínio](arquitetura.md) · [Q7 e Q6](decisoes.md) · **Em discussão**

## Decisão proposta

Manter um repositório com um backend modular em Python. Separar o atendimento HTTP da execução de tarefas em dois processos que compartilham os mesmos módulos e o mesmo esquema de dados. O editor visual consome a API. A definição publicada de um fluxo é versionada e validada também no servidor.

Hoje o [servidor](../../dashboard/server.py) inicia o ciclo diário e o processamento de ordens junto com o serviço HTTP. O [ciclo diário](../../dashboard/daily_cycle.py) usa uma thread do processo. O [catálogo de carteiras](../../dashboard/manual_portfolio_api.py) reconstrói as carteiras com eventos do SQLite. Essa organização acopla reinícios da interface às rotinas em andamento e repete trabalho nas consultas.

```mermaid
flowchart LR
    U[Interface e editor] --> A[API Python]
    A --> D[(PostgreSQL)]
    W[Processo de execução e agendamento] --> D
    W --> M[Motor de estratégias]
    W --> C[Adaptadores de conexões]
    C --> S[Serviço de segredos]
    C --> P[Gemini, dados e notificações]
    W --> F[Arquivos de resultados]
```

## Divisão de trabalho

| Parte | Responsabilidade proposta |
|---|---|
| Interface em React e TypeScript | Montar e inspecionar fluxos, acompanhar o progresso e consultar resultados |
| API em FastAPI | Validar acesso, configuração e comandos. Registrar a execução e devolver seu identificador |
| Processo de execução | Reivindicar tarefas, coordenar etapas, reservar orçamento, acionar provedores e salvar progresso |
| Motor em Python | Calcular decisões com dados e relógio explícitos. Usar os mesmos contratos no backtest e no ciclo diário |
| PostgreSQL | Registrar workspaces, versões, tarefas, autorizações, reservas, lançamentos e resumos de leitura |
| Armazenamento de arquivos | Guardar séries e artefatos volumosos com referências verificáveis e acesso por workspace |

A primeira opção a testar é uma tabela de tarefas no PostgreSQL com reserva temporária, recuperação de tarefas abandonadas e restrição de unicidade por agendamento e janela. Medir fila, tempo de espera e concorrência antes de decidir sobre Redis ou outro serviço de mensageria. Prever prioridade para o ciclo diário e limite de paralelismo por workspace. Medir se a prioridade basta ou se o ciclo exige capacidade dedicada.

## O que precisa sobreviver a um reinício

1. A API grava a execução e a tarefa na mesma transação. Repetir o mesmo comando não cria outro experimento por acidente.
2. O processo de execução assume uma tarefa e verifica acesso, versão, credencial, dados e orçamento. O agendamento usa o mesmo caminho de execução.
3. Cada etapa registra o resultado e o progresso. Repetir a gravação de um evento já confirmado não duplica uma operação. Se uma chamada externa ficar sem confirmação, reconciliar antes de considerar nova tentativa.
4. A interface consulta resultados persistidos e a data da última atualização. Uma consulta de saldo não deve disparar análise de agentes ou reconstrução integral da carteira.

## Primeiro teste de migração proposto

Usar SMA com dados congelados e uma carteira simulada isolada. Criar o experimento por API, executar em segundo plano e comparar por pregão os sinais, custos, operações, caixa, posições e patrimônio com o sistema atual. Interromper o processo durante o teste e conferir a retomada sem duplicação. Testar também duas equipes com acessos separados.

Depois, reproduzir um fluxo multiagente com respostas gravadas. O serviço atual continua responsável pelo ciclo de produção até existir equivalência comprovada, plano de retorno e decisão de migração. Nenhuma tecnologia desta proposta foi aprovada ou instalada por este documento.
