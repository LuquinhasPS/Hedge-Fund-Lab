# Modelo da Central de Execuções e dos experimentos

[Plano](README.md) · [Central](central.md) · [Experimentos](experimento.md) · [Fluxos](modelo-fluxos.md) · [DP-78](decisoes.md) · Escopo aprovado e desenho físico proposto

## Escopo aprovado · DP-78

Versionar experimentos e agrupar as execuções em lotes, cenários e repetições independentes. Processar cenários em paralelo com tarefas híbridas, checkpoints configuráveis, pausa e retomada. Permitir reprocessamento seletivo com vínculo à execução de origem, resultados parciais e comparações durante o processamento. Indicar cobertura e repetições concluídas nos rankings provisórios.

### Detalhamento e retenção por classificação

| Nível cumulativo | Conteúdo disponível |
|---|---|
| Resumido | Configuração, métricas, patrimônio final e custos |
| Operacional | Evolução diária, saldos, posições, operações e decisões finais |
| Analítico | Pareceres, indicadores, consensos, regras, justificativas e resultados intermediários |
| Depuração completa | Entradas e saídas detalhadas, respostas, variáveis, tentativas, caminhos e tempos conforme as permissões |

O usuário pode definir a política antes do lote. Por exemplo, preservar o resumo de todos, os dados operacionais dos 100 melhores, os analíticos dos 20 melhores e a depuração completa dos cinco primeiros. O maior detalhamento aplicável prevalece. Manter o mínimo obrigatório de auditoria, integridade e contabilização em todos os níveis. Proteger dados privados e excluir segredos.

Combinar o critério de classificação com a [avaliação de desempenho](desempenho.md). Estimar o pico de armazenamento temporário antes de iniciar. Manter os detalhes necessários até consolidar a classificação, incluindo respostas que não possam ser reproduzidas. Só aplicar descarte após verificar os vínculos com outros resultados e snapshots. Informar o nível efetivamente retido e quais consultas continuam disponíveis.

**Proposta de validação.** Para cenários com repetições, classificar o cenário pela métrica agregada e aplicar a retenção às repetições correspondentes. Fixar desempate e tratamento de falhas antes do disparo. Simular pausa durante a classificação e conferir que nenhum detalhe é descartado pelo ranking parcial.

## Da hipótese à execução

O experimento define a comparação. Uma revisão congela a metodologia. Cada disparo cria um lote com cenários, dados, políticas, custo estimado e repetições efetivas. A Central aceita também execuções avulsas de testes, pipelines e carteiras sem criar experimentos artificiais.

Considere comparar a referência e duas variantes em duas janelas independentes com três repetições por configuração. O lote contém seis cenários e 18 execuções. Uma segunda tentativa técnica de uma tarefa mantém as 18 execuções. Uma repetição adicional deliberada cria outra execução com identidade e resultados próprios.

## Modelo relacional proposto

| Registro | Responsabilidade e invariantes |
|---|---|
| `experiments`, `experiment_versions` | Recurso do workspace e revisões imutáveis com hipótese, versões, variantes, parâmetros, universos, períodos, capital, custos, objetivos e modo de execução |
| `experiment_batches`, `experiment_cases` | Disparo e combinações efetivas de versão, parâmetros e janela. Eliminar duplicatas acidentais e preservar repetições intencionais. Fixar referências aos dados e à política de fontes |
| `execution_plans` | Plano derivado da DP-77. Identificar versões do motor, compilador e dependências. Reutilizar a estrutura sem compartilhar estado |
| `runs` | Execução com cenário opcional, repetição, versão ou variante, plano, dados, estado, relógio, responsável, origem e motivo. Um backtest tem carteira e memória isoladas |
| `schedules` | Gatilho, fuso, versão e vínculo autorizados. Evitar disparos duplicados para a mesma janela de agendamento |
| `tasks`, `task_dependencies`, `task_attempts` | Trabalho na fila PostgreSQL, pré-requisitos, prioridade, prazo, disponibilidade, worker, reserva temporária e tentativas. Vincular consumidores quando uma atualização for compartilhada |
| `node_runs`, `node_attempts` | Ocorrência lógica de um nó e tentativas de avaliação. Identificar pregão ou janela, caminho do subfluxo, nó, item e rodada. Vincular as [tentativas de IA](consumo-ia.md) às avaliações correspondentes |
| `run_checkpoints` | Ponto confirmado, próxima etapa, relógio, variáveis, referências à carteira, memória, dados, efeitos e estado do gerador aleatório quando aplicável |
| `run_events`, `run_summaries` | Eventos ordenados por execução e resumo atualizado para a tela. Manter histórico consultável, com custo, cobertura e resultados parciais identificados |
| `run_artifacts` | Referências a evidências e blocos de resultados protegidos. Reutilizar arquivos autorizados sem replicar o conteúdo no banco |

A identidade de uma tarefa é independente de uma ocorrência de nó. Um worker pode calcular várias médias locais em uma única tarefa. Uma chamada lenta pode exigir retomada da tarefa sem nova inferência. Uma nova rodada de debate produz outra ocorrência lógica. Uma repetição estatística produz outra execução.

## Cinco tipos de experimento em um modelo

- **Simples e comparativo.** Usar um ou vários cenários com as mesmas condições de comparação.
- **Repetições.** Distinguir o índice de repetição das tentativas técnicas. Informar respostas compartilhadas ao medir dispersão.
- **Variações.** Resolver as combinações permitidas e estimar quantidade, custo e cobertura antes de iniciar.
- **Walk-forward.** Registrar janelas de ajuste e avaliação, dependência entre elas, critério e versão escolhida. Liberar a avaliação somente após a seleção com dados anteriores. Separar métricas fora da amostra.

Os modos nova execução, reutilização inteligente e reprodução histórica são independentes do tipo. Reprocessamento seletivo cria uma execução derivada. Registrar nós selecionados, evidências de origem e dependências invalidadas, inclusive memória futura. Recalcular apenas o necessário e autorizado. Na reprodução histórica, uma evidência ausente gera resultado incompleto. Consultar o replay lê os registros existentes.

## Fila, pausa e recuperação

Granularidade híbrida aprovada. Permitir checkpoints por pregão, bloco, etapa de pipeline, chamada de IA confirmada, pausa ou intervalo configurado, preservando os registros indispensáveis à retomada. Usar blocos ajustáveis de pregões para cálculos rápidos e tarefas separadas para operações demoradas ou independentes. Manter ordenação dentro da carteira e paralelizar cenários isolados. Um checkpoint por pregão confirmado e registros duráveis em torno de efeitos externos permitem retomar dentro de um bloco. Medir a sobrecarga antes de fixar tamanhos.

Os estados propostos são na fila, em execução, aguardando dependência ou autorização, pausando, pausada, concluída, falhou e cancelada. Registrar motivo e estado de cobertura separadamente. Uma pausa preserva a execução. Cancelar impede novas etapas e preserva o que foi confirmado. Tratar conclusões tardias e custos pendentes mesmo após o cancelamento. A falha de um cenário independente não deve invalidar os demais.

1. Criar execução e trabalho inicial juntos. Reivindicar a tarefa conforme a [DP-68](central.md). Revalidar autorização e limites antes de cada efeito externo.
2. Gravar lançamentos locais, avanço e checkpoint na mesma transação. Impor unicidade por ocorrência e efeito. Resultados volumosos devem ser gravados e verificados antes de publicar a referência.
3. Se o worker cair após confirmar o pregão 180, retomar no 181. Se houver um parecer já confirmado no 181, recuperar a evidência e continuar na próxima etapa. Se o envio estiver incerto, reconciliar antes de repetir ou liberar a reserva.
4. Exibir progresso e resultados parciais por cenário. Na comparação final, separar resultados incompletos e informar número de repetições concluídas. Reabrir a página consulta o resumo persistido sem repetir o backtest.

## Prova proposta

Executar 18 simulações de teste com dois workers e provedor fictício. Interromper um worker antes e depois de confirmar o pregão. Conferir o resultado contra a execução contínua, testar retomada com permissão revogada e verificar ausência de duplicação em lançamentos, inferências confirmadas e reservas. Comparar tempo total, tamanho da fila, armazenamento e demora de pausa para diferentes tamanhos de bloco.
