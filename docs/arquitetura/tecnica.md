# Arquitetura técnica · primeira proposta

[Plano](README.md) · [Domínio](arquitetura.md) · [Q7 e Q6](decisoes.md) · **Em discussão**

## Direção aprovada em DP-60 e DP-61

Construir a aplicação web do zero. Usar o laboratório atual como referência de comportamento e manter sua operação independente. Desenvolver localmente e adiar a publicação da nova versão na Railway até que esteja pronta e a troca seja autorizada.

Usar um repositório novo, Docker Compose e armazenamento local nesta primeira etapa. A DP-68 define a [Central de Execuções](central.md) e o PostgreSQL para a primeira fila. A quantidade de volumes e as demais escolhas da [stack](stack.md) continuam em discussão.

## Organização proposta

A DP-62 define a [divisão do backend](backend.md) e a DP-63 define a [representação híbrida das estratégias](estrategias.md). Python continua como proposta. Separar o atendimento HTTP da execução de tarefas em dois processos que compartilham os mesmos módulos e o mesmo esquema de dados. O editor visual consome a API. A definição publicada de um fluxo é versionada e validada também no servidor.

Hoje o [servidor](../../dashboard/server.py) inicia o ciclo diário e o processamento de ordens junto com o serviço HTTP. O [ciclo diário](../../dashboard/daily_cycle.py) usa uma thread do processo. O [catálogo de carteiras](../../dashboard/manual_portfolio_api.py) reconstrói as carteiras com eventos do SQLite. Essa organização acopla reinícios da interface às rotinas em andamento e repete trabalho nas consultas.

```mermaid
flowchart LR
    U[Interface e editor] --> A[API Python]
    A --> D[(PostgreSQL)]
    W[Processo de execução e agendamento] --> D
    W --> M[Motor de fluxos compartilhado]
    W --> C[Adaptadores de conexões]
    C --> S[Serviço de segredos]
    C --> P[Gemini, dados e notificações]
    A --> F
    W --> F[Arquivos de resultados]
```

## Divisão de trabalho

| Parte | Responsabilidade proposta |
|---|---|
| Interface em React e TypeScript | Montar e inspecionar fluxos, acompanhar o progresso e consultar resultados |
| API em FastAPI | Validar acesso, configuração e comandos. Registrar a execução e devolver seu identificador |
| Processo de execução | Reivindicar tarefas, coordenar etapas, reservar orçamento, acionar provedores e salvar progresso |
| Motor em Python | Processar pipelines, estratégias e experimentos com dados e relógio explícitos. Usar os mesmos contratos no backtest e no ciclo diário |
| PostgreSQL | Registrar workspaces, versões, tarefas, autorizações, reservas, lançamentos e resumos de leitura |
| Armazenamento de arquivos | Guardar séries e artefatos volumosos com referências verificáveis e acesso por workspace |

A fila inicial usa PostgreSQL. Testar uma tabela de tarefas com reserva temporária, recuperação de tarefas abandonadas e restrição de unicidade por agendamento e janela. Medir fila, tempo de espera e concorrência antes de decidir sobre Redis ou outro serviço de mensageria. Prever prioridade para o ciclo diário e limite de paralelismo por workspace. Medir se a prioridade basta ou se o ciclo exige capacidade dedicada.

## O que precisa sobreviver a um reinício

1. A API grava a execução e a tarefa na mesma transação. Repetir o mesmo comando não cria outro experimento por acidente.
2. O processo de execução assume uma tarefa e verifica acesso, versão, credencial, dados e orçamento. O agendamento usa o mesmo caminho de execução.
3. Cada etapa registra o resultado e o progresso. Repetir a gravação de um evento já confirmado não duplica uma operação. Se uma chamada externa ficar sem confirmação, reconciliar antes de considerar nova tentativa.
4. A interface consulta resultados persistidos e a data da última atualização. Uma consulta de saldo não deve disparar análise de agentes ou reconstrução integral da carteira.

## Proposta de serviços para o ambiente local

Com Docker Compose, cada desenvolvedor sobe quatro serviços com `docker compose up --build` e acessa a aplicação no navegador em localhost. A interface, a API, o worker com agendador e o PostgreSQL rodam em contêineres. API e worker usam a mesma imagem com comandos distintos. O motor é um módulo do backend. Para desenvolver sem rede após a instalação, usar séries de teste e provedores simulados. Chamadas reais ao Gemini continuam externas.

| Volume persistente proposto | Quem acessa | Conteúdo |
|---|---|---|
| `postgres_data` | PostgreSQL | Estado da aplicação, incluindo permissões, versões, operações, tarefas e resumos |
| `artifacts_data` | API e worker | Importações, séries versionadas, resultados detalhados e exportações |

Cada instalação tem dados próprios. Lucas e Matheus podem compartilhar o código e os dados de teste pelo Git. Para colaborar ao vivo no mesmo workspace, precisam acessar a mesma instância. Tarefas locais dependem de a máquina e o worker estarem ativos. Testar restauração de backups dos dois volumes antes de confiar a eles dados únicos.

## Quando considerar S3

O motor solicita arquivos por identificador a uma interface de armazenamento. A implementação inicial usa o volume local. A API verifica o acesso pelo workspace e o banco registra a chave do arquivo, versão, tamanho e hash. Uma mesma série pode alimentar vários experimentos autorizados sem cópias por execução. Gerar relatórios sob demanda e preservar os dados necessários para auditar as decisões, inclusive respostas de IA que não possam ser reproduzidas.

Avaliar um serviço de armazenamento de objetos como S3 quando API e workers precisarem compartilhar arquivos entre máquinas ou quando a capacidade local se tornar um limite. O número de experimentos aumenta os bytes armazenados, sem exigir um volume por experimento.

Em 21/12/2026, a cópia local do projeto anterior tinha 504,2 MB em 40 arquivos de `data/replays` (V1 a V3, abril a novembro) e 3,88 GB em 8.596 arquivos de `data/cache/continuous-replay`. São tamanhos lógicos em unidades decimais. As pastas incluem diferentes representações dos resultados e dados intermediários. Esses números não estimam o consumo da nova versão. Medir separadamente dados compartilhados, resultados por execução e temporários. Só expirar automaticamente o que for comprovadamente regenerável.

## Otimização futura dos replays

Em 21/12/2026, a compressão individual em memória com gzip nível 1 reduziu os 40 arquivos de 504.174.024 para 105.092.123 bytes (79,2%). A descompressão recuperou cada original byte por byte. O teste excluiu o cache. Só na V3, calls.json, calls-data.js e calls.csv somam 118,0 MB de um total de 160,8 MB.

Comparar a compressão com uma representação única das chamadas e exportações geradas sob demanda. Medir espaço por execução, tempo para abrir um pregão e custo de exportação. Verificar se todas as evidências permanecem acessíveis antes de eliminar qualquer representação.

## Primeira prova local proposta

Executar uma estratégia SMA com série de teste congelada e carteira simulada em um banco vazio. Enviar o experimento pela API e conferir sinais, custos, caixa, posições e patrimônio por pregão contra valores esperados. Interromper o worker, validar a retomada sem duplicação e recriar os contêineres preservando os volumes. Conferir o isolamento de arquivos entre dois workspaces.

Depois, testar um fluxo multiagente com respostas simuladas. A decisão de importar dados antigos fica em Q6. Nenhum serviço novo foi instalado ou publicado.
