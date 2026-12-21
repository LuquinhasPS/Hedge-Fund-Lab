# Central de Execuções e fila em PostgreSQL

[Plano](README.md) · [DP-68](decisoes.md) · [Pipelines](pipelines.md) · [Custos](custos.md)

[Execuções híbridas e retenção por classificação](modelo-execucoes.md) · DP-78

## Decisão aprovada

A Central coordena pipelines, estratégias e experimentos, incluindo tarefas manuais e agendadas. Ela integra o módulo de Experimentos e execuções. A primeira fila persistente usa PostgreSQL. O worker executa tarefas em segundo plano e o motor determina quais etapas têm dependências satisfeitas.

- **Prioridades.** Permitir níveis crítico, alto, normal e baixo. Considerar prazos de carteiras e das fontes que as alimentam, limites do workspace e tempo de espera. Evitar que um experimento fique indefinidamente na fila.
- **Paralelismo.** Executar etapas independentes em paralelo quando houver capacidade. Respeitar dependências temporais, orçamento, cotas por provedor e exclusão de alterações concorrentes sobre a mesma carteira.
- **Recursos.** Oferecer perfis econômico, equilibrado, alto desempenho e personalizado. Configurar concorrência, tentativas e limites de CPU e memória conforme a instalação. Calibrar os valores com medições locais.
- **Controle.** Permitir pausar, continuar, cancelar, reiniciar, duplicar, reprocessar etapas e consultar resultados parciais. Pausar em ponto seguro. Reiniciar ou duplicar preserva o histórico da tentativa anterior.
- **Recuperação.** Retomar do último ponto confirmado após interrupção, preservando carteira, memória, etapas concluídas e consumo. Uma máquina desligada só retoma quando o serviço voltar. Reconciliar chamadas externas de resultado incerto antes de qualquer nova cobrança.
- **Compartilhamento.** Reunir pedidos equivalentes apenas quando versões, janela, entradas, memória, permissões e autorização de custo forem compatíveis. Preservar inferências independentes quando o experimento exigir. Cancelar um consumidor não deve interromper o trabalho ainda autorizado para os demais.
- **Monitoramento em tempo real.** Exibir estado, progresso, dependências, etapa, agente, pregão, duração, previsão quando disponível, tokens, custo, tentativas, falhas e recursos. Restringir a visualização ao acesso de cada usuário.

## Proposta para a primeira implementação

Distinguir a execução solicitada, as tarefas que podem ser retomadas e as tentativas de cada tarefa. Manter o histórico de eventos separado do resumo exibido na tela. Evitar uma tarefa por cálculo elementar ou por linha de cotação.

1. Gravar execução e tarefa inicial na mesma transação. Usar uma chave única por agendamento e janela para evitar duplicação.
2. Reivindicar uma tarefa elegível em transação curta com [FOR UPDATE SKIP LOCKED](https://www.postgresql.org/docs/current/sql-select.html). Registrar responsável, identificador da tentativa e validade da reserva. Liberar a transação antes de processar ou chamar provedores.
3. Renovar a reserva enquanto a tarefa estiver ativa. Exigir a tentativa vigente para confirmar progresso. Após expiração, impedir gravações tardias do worker anterior e conferir efeitos externos pendentes.
4. Confirmar resultados e progresso com identificadores que impeçam lançamentos duplicados. Após reconexão, a tela recupera o estado persistido mesmo que tenha perdido notificações.

## Primeira prova local

Executar o [cenário de duas carteiras e um backtest](pipelines.md) com provedor simulado e dois workers. Interromper um worker durante o processamento e verificar a retomada. Conferir uma única atualização compatível, ausência de lançamentos duplicados, continuidade do experimento e isolamento de pedidos incompatíveis. Medir espera por prioridade, tempo de recuperação e consumo de memória antes de ampliar a infraestrutura.
