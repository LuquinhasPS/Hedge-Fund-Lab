# Pipelines de dados e motor compartilhado

[Plano](README.md) · [DP-67](decisoes.md) · [Central de Dados](dados.md) · [Backend](backend.md)

[Proposta de persistência e execução compartilhada de fluxos](modelo-fluxos.md) · Q24

## O que cada fluxo entrega

O usuário pode criar, versionar e executar um pipeline na Central de Dados sem criar uma estratégia, carteira ou experimento. As três capacidades compartilham o editor visual, o motor de processamento de fluxos, os [contratos de componentes](contratos.md), o agendamento e o controle de custos.

| Capacidade | Exemplo | Saída |
|---|---|---|
| Pipeline | Coletar notícias e calcular sentimento por ativo | Série versionada com origem e instante de disponibilidade |
| Estratégia | Combinar sentimento, preços e regras de risco | Parecer ou proposta de alocação |
| Experimento | Comparar variantes com e sem sentimento nos mesmos pregões | Execuções isoladas e métricas comparáveis |

Um pipeline pode coletar, transformar ou agregar dados, usar IA ou combinar essas etapas. Cada fluxo aceita apenas componentes e efeitos autorizados para sua finalidade. Publicar uma série não movimenta uma carteira. O experimento mantém as regras de isolamento e [reprocessamento](experimento.md). A estratégia preserva as validações de risco e contabilização.

## Atualizações e dependências

- **Manual.** O usuário solicita uma atualização.
- **Agendada.** A rotina segue frequência, calendário e horário configurados.
- **Por evento.** A chegada de uma observação ou publicação pode iniciar outra rotina.
- **Sob demanda.** Um consumidor pode solicitar dados ausentes dentro das permissões e do orçamento previamente autorizados.

Permitir dependências entre pipelines e estratégias. Antes de liberar uma etapa, verificar a cobertura, o instante de disponibilidade e a validade dos dados exigidos. Detectar dependências circulares entre rotinas. A consulta de um replay utiliza os registros existentes.

Processar incrementalmente as observações novas e as dependências afetadas por correções. Uma alteração no passado pode invalidar janelas futuras e resumos de memória. Alterações de comportamento, como um novo prompt, geram outra versão. Mostrar o alcance do recálculo e o custo antes de executá-lo. Preservar as revisões usadas em resultados anteriores.

## Como vincular uma fonte

| Vínculo | Comportamento |
|---|---|
| Congelado | Fixar o conjunto exato de observações e revisões. Recomendado para comparar experimentos |
| Contínuo | Acompanhar novas observações da versão escolhida. Recomendado para acompanhamento diário |
| Última versão disponível | Mediante escolha explícita, adotar versões compatíveis conforme permissões e política de aprovação |

Registrar a versão e a revisão efetivamente lidas em cada decisão. Aplicar os limites temporais e de contexto do [histórico de agentes](historico.md) em todos os modos.

## Falhas, custos e acompanhamento

Permitir por dependência espera com prazo, novas tentativas limitadas, último valor válido com idade máxima, valor alternativo, omissão de etapa opcional ou suspensão. Combinar notificações com essas políticas. Registrar no replay qual alternativa foi aplicada e por quê. Suspender a ação afetada se faltar informação obrigatória para validar risco ou integridade.

Cada pipeline tem autorização de uso, limites de custo, histórico de execuções e monitoramento da fonte. Exibir última atualização bem-sucedida, cobertura, atrasos, falhas, tentativas e consumo. Consultar uma série compartilhada não transfere a credencial do produtor nem concede autorização para novas despesas.

## Cenário de validação da [Central de Execuções](central.md) · DP-68

Validar localmente a concorrência e o compartilhamento de resultados.

1. Duas carteiras aguardam a mesma série de sentimento enquanto um backtest longo está em andamento. Se fonte, versão, janela, entradas, memória e autorizações forem compatíveis, coordenar uma única atualização com uma reserva de custo.
2. A atualização herda o prazo mais próximo das carteiras. O backtest cede capacidade entre etapas seguras e retoma do último progresso confirmado. Evitar espera indefinida dos experimentos.
3. Se uma carteira desistir, a outra ainda pode receber o resultado desde que a autorização de custo continue válida. Se a fonte atrasar, cada carteira aplica sua própria política.
4. Testar também pedidos incompatíveis e repetições que exigem inferências independentes. Esses casos devem permanecer separados.
