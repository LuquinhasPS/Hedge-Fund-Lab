# Como dividir o backend do laboratório

[Plano](README.md) · [Ambiente local](tecnica.md) · [DP-62](decisoes.md) · Divisão aprovada · [Estratégias híbridas](estrategias.md)

Começar com um monólito modular. A API recebe comandos e consultas. O worker executa tarefas e agendamentos. Ambos carregam os mesmos módulos de negócio. Cada módulo é responsável pela escrita de seus dados e oferece operações públicas aos demais. Um módulo pode começar como um pacote pequeno dentro do backend.

## Quem responde por cada decisão

| Módulo | Responsabilidade | Operação de exemplo |
|---|---|---|
| Workspaces | Membros, permissões e compartilhamento | Autorizar o uso de uma estratégia |
| Conexões e custos | Credenciais, provedores, reservas e consumo | Executar uma chamada autorizada dentro do orçamento |
| Dados de mercado | Ativos, séries, eventos, indicadores e publicação dos resultados de pipelines | Obter apenas o que estava disponível até o instante simulado |
| Estratégias | Bibliotecas de componentes, composição, validação e publicação | Fixar as versões de agentes, gestores, regras e subfluxos |
| Experimentos e execuções | [Central de Execuções](central.md), repetições, agenda, relógio, progresso e retomada | Criar três execuções isoladas para um experimento |
| Motor de fluxos | Avaliar dependências e componentes de pipelines, estratégias e experimentos. Nas estratégias, resolver conflitos e aplicar regras de risco | Devolver proposta de alocação e justificativas |
| Carteiras | Simular ordens, aplicar custos e registrar caixa e posições | Registrar uma operação uma única vez |
| Resultados | Métricas, comparações, replay e exportação | Consultar a decisão de um pregão e suas evidências |

## Responsabilidades compartilhadas · DP-67

O motor interpreta os [três tipos de fluxo](pipelines.md). Experimentos e execuções coordena a agenda, a espera por dependências e a retomada. Conexões e custos controla as chamadas externas. Dados de mercado gerencia as definições de pipelines e as revisões das séries. O estado de cada execução permanece isolado.

## Como um backtest atravessa os módulos

1. A API verifica permissões. Experimentos fixa a versão publicada, as séries, o intervalo, o capital e as condições de execução. Cada repetição recebe uma carteira isolada.
2. A cada pregão, o worker obtém os dados disponíveis até aquele instante e o estado da carteira. O motor recebe esses valores e a definição da estratégia.
3. Se um nó exigir IA, o motor descreve a solicitação e aguarda uma resposta. O coordenador da execução aciona Conexões e custos, registra a resposta e retoma o fluxo. Uma estratégia puramente matemática percorre o mesmo caminho sem chamadas externas.
4. O motor entrega a proposta. No modo consultivo, a execução registra o parecer e termina o passo. Na simulação, Carteiras aplica as condições de execução e custos. Uma ordem para a próxima abertura aguarda o preço daquele instante.
5. O worker confirma o progresso junto com os registros do passo. Resultados disponibiliza resumos e detalhes por data. Abrir um replay lê as evidências já registradas. Reprocessar cria outra execução vinculada à anterior.

No ciclo diário, o relógio acompanha o mercado e a carteira persiste entre ciclos. O motor permanece o mesmo. Um teste de independência deve executar o motor com entradas fixas e respostas simuladas, sem servidor web, banco ou rede.

## Como manter a divisão no código

- Organizar o código por módulo. Dentro de cada um, separar regras de negócio, coordenação dos casos de uso e adaptadores externos conforme a necessidade.
- Manter HTTP, banco, arquivos e clientes de provedores fora das regras do motor. Instanciar os adaptadores na inicialização da API e do worker.
- Compartilhar tipos pequenos como dinheiro e instante de mercado. Evitar uma biblioteca genérica que concentre regras de vários módulos.
- Começar com uma prova de ponta a ponta usando SMA. Verificar que consultar o replay não cria operações nem chamadas de IA e que reiniciar o worker não duplica lançamentos.
