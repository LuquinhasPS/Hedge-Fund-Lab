# Experimentos e modos de execução

[Voltar ao plano](README.md) · [Decisões DP-45 a DP-48](decisoes.md) · 21/12/2026

[Execuções híbridas e retenção por classificação](modelo-execucoes.md) · DP-78

## DP-46 · Cinco tipos de experimento

O tipo define a pergunta a investigar. O modo de execução define de onde vêm as respostas dos agentes. O mesmo experimento pode combinar, por exemplo, comparação de versões e repetições.

| Tipo | O que o usuário configura | O que observar |
|---|---|---|
| Backtest simples | Uma versão, um intervalo histórico, ativos, capital e custos | Evolução patrimonial, operações e decisões por pregão |
| Comparativo | Estratégias ou versões sob condições comuns | Diferenças por período, cobertura e custos frente às referências |
| Repetições | Número de tentativas com a mesma configuração | Dispersão dos resultados e frequência de decisões diferentes |
| Variação de parâmetros | Valores a testar para cada parâmetro | Sensibilidade dos resultados. Sinalizar combinações inválidas ou equivalentes antes de estimar chamadas |
| Walk-forward | Janelas sucessivas de ajuste e avaliação, avanço e critério de escolha | Em cada janela, escolher com dados anteriores e avaliar no intervalo seguinte. Relatar separadamente os resultados fora da amostra |

**Exemplo.** Três limites de exposição, três percentuais de consenso, três limites de volatilidade e duas reservas de caixa geram até 54 combinações. Com três repetições, são até 162 execuções antes de excluir combinações redundantes ou incompatíveis. Mostrar o total efetivo e a [estimativa de custo](custos.md) antes de iniciar.

## DP-47 · Três modos de execução

| Modo | Como tratar as respostas | Quando usar |
|---|---|---|
| Nova execução | Gerar novas respostas para todas as chamadas de IA previstas. Preservar o histórico anterior | Investigar a variação entre inferências |
| Reutilização inteligente | Reaproveitar respostas compatíveis e recalcular chamadas afetadas ou selecionadas pelo usuário, conforme DP-45 | Comparar duas políticas de risco ou isolar uma alteração de prompt |
| Reprodução histórica | Reproduzir a execução com as respostas gravadas, sem chamar provedores. Se faltar uma resposta necessária, apontar a lacuna e marcar a reprodução como incompleta | Auditar ou conferir um resultado anterior |

A reprodução histórica exige uma referência compatível. Solicitar uma nova resposta de um agente requer mudar de modo. Consultar um replay apenas exibe os registros existentes. Estratégias determinísticas dispensam chamadas de IA em qualquer execução.

Para medir a variabilidade de um analista, exigir novas respostas dele em cada repetição. Mostrar quais respostas os ensaios compartilham. Repetir uma reprodução histórica não aumenta o número de amostras independentes. Em walk-forward, manter o corte temporal de cada etapa inclusive ao reutilizar respostas.

## Comparar a referência com duas variantes · DP-64

A é uma versão publicada. B e C são [variantes experimentais](estrategias.md) da mesma origem. A variante define o que testar e pode participar dos tipos de experimento da DP-46. O modo de execução continua regido pela DP-47.

Lucas cria “Agentes Financeiros do Lucas” e quer descobrir se dois analistas adicionais mudam o comportamento da estratégia. Antes de combinar alterações, ele testa cada mudança separadamente.

| Configuração | Agentes | Exposição máxima | Comparação pretendida |
|---|---:|---:|---|
| A | 5 | 85% | Referência |
| B | 7 | 85% | A × B mede o efeito de mudar a composição |
| C | 7 | 70% | B × C mede o efeito de mudar um parâmetro |

Os números são exemplos. Manter os mesmos ativos, pregões, dados, capital inicial, custos, configurações de cada [componente de consenso](consenso.md) e referência de comparação. Registrar qualquer mudança automática, como a normalização dos pesos ao adicionar agentes. Se o consenso exigir uma quantidade fixa de votos, a inclusão de agentes também muda a proporção necessária. Mostrar isso antes de rodar.

## Caminho da criação à carteira

1. Criar um rascunho a partir de uma estratégia vazia ou clonar uma versão. Escolher uma regra determinística ou uma composição de agentes.
2. Neste exemplo de nível 2, manter as conexões entre etapas iguais nas três configurações. No nível 3, também é possível alterar o fluxo. Configurar os parâmetros e, para cada agente, a especialidade, o prompt, o modelo, os dados disponíveis e o peso. Definir quando a regra se aplica a compras, vendas ou ambas.
3. Validar a composição. Explicar um erro junto ao parâmetro que o causou. Exibir os valores padrão que serão usados e identificar cada variante antes de executar.
4. Montar o experimento com universo, intervalo, frequência, capital, custos, referências e número de repetições. Informar a política de reutilização de respostas. Apresentar estimativa e limite de gasto antes de chamadas pagas.
5. Rodar em segundo plano. Acompanhar progresso e falhas por execução. Repetir três vezes cada uma das três configurações gera nove execuções vinculadas ao mesmo experimento.
6. Comparar retorno, queda máxima, volatilidade, exposição, giro e custos de IA. Mostrar a dispersão entre repetições, falhas e cobertura do período. Consultar um pregão para ver os dados usados, votos, regras, ordens simuladas e saldo.
7. Para acompanhar uma variante, publicá-la como nova versão e escolher explicitamente o vínculo com a carteira. Alterações futuras geram outra versão. A troca da versão vinculada à carteira deve ser registrada com data de início.

O [teste dos quatro caminhos do motor](motor.md) complementa este experimento e cobre também regras sem IA, agente único e pareceres diretos ao gestor.

## DP-45 · Reprocessamento seletivo por agente

**Decisão de produto.** Ao repetir um experimento, o usuário poderá escolher quais agentes devem emitir novos pareceres. Os pareceres dos demais poderão ser reutilizados quando as entradas continuarem compatíveis. Essa escolha pertence à execução do experimento e preserva as conexões da estratégia.

**Exemplo.** Lucas altera apenas o prompt do analista de volatilidade em uma estratégia com nove agentes. No primeiro pregão, os outros oito recebem as mesmas entradas da execução de referência. O motor reaproveita seus pareceres e recalcula o consenso. Se o novo resultado mudar uma operação, o saldo do dia seguinte pode mudar também. Nesse caso, o analista que consulta o caixa pode precisar de nova chamada, enquanto um analista que só consulta preços ainda pode usar o parecer anterior.

### Comportamento proposto para validação

1. Escolher uma execução de referência acessível ao usuário e criar uma nova execução vinculada a ela. Preservar a original. Se o prompt mudar, registrar a nova versão.
2. Conferir a compatibilidade por agente e por chamada. Comparar modelo, parâmetros, prompt efetivo, [memória fornecida ao agente](agentes.md), dados disponíveis no instante da decisão e entradas recebidas de outras etapas. Se faltar evidência para a comparação, marcar a resposta como incompatível.
3. Separar na prévia os agentes selecionados, as respostas reutilizáveis e as chamadas adicionais previstas. Indicar o que dependerá do resultado dos próximos pregões.
4. Reavaliar as etapas afetadas e respeitar a autorização de gastos. Se uma chamada adicional ficar fora da autorização, impedir o envio e aplicar a [política de custos](custos.md) configurada.
5. No replay, distinguir parecer novo de parecer reutilizado, identificar a origem e mostrar o motivo de cada recálculo. Uma repetição parcial não equivale a uma amostra inteiramente nova.

## Como saber se funciona

| Dado um cenário | Resultado esperado |
|---|---|
| Um usuário exige seis votos de cinco agentes | O laboratório explica a incompatibilidade antes de chamar um provedor |
| Uma compra aumenta a exposição além do limite | O motor registra a restrição aplicada e o efeito sobre a ordem. A regra de reduzir ou rejeitar ainda precisa ser decidida |
| Uma regra determinística roda com os mesmos dados e versões | Operações e saldos coincidem. A execução dispensa chave de IA |
| Um agente é selecionado e os outros oito recebem entradas idênticas | Só o selecionado gera nova inferência entre os nove analistas. O consenso usa o novo parecer e a execução original permanece intacta |
| O caixa muda no pregão seguinte | Uma resposta que dependia do saldo anterior perde a validade. A mudança de caixa por si só não invalida pareceres baseados apenas em preços |
| Uma repetição exige novas inferências | Uma resposta antiga não conta como nova amostra. O consumo real fica ligado à execução |
| O usuário abre um replay ou atualiza a tela | A consulta usa resultados existentes, sem gerar inferências ou operações |
| A versão B é editada depois do experimento | O resultado antigo permanece ligado à configuração original |
| Uma execução falha no meio | A interface distingue resultado incompleto de ausência de operações. Retomar não duplica lançamentos |
| A carteira está em modo consultivo | A proposta é registrada sem movimentar o saldo |

## O que os resultados permitem concluir

Cada decisão só pode receber os dados disponíveis no instante simulado. Registrar quando o sinal foi gerado e qual preço posterior ficou disponível para execução. Uma série corrigida deve ganhar uma identificação própria.

O modelo de IA pode ter aprendido fatos posteriores ao período estudado. Identificar simulações retrospectivas com IA como exploratórias e separá-las do acompanhamento prospectivo. Distinguir a reprodução de respostas gravadas de novas inferências. Reservar um intervalo fora do período usado no ajuste antes de avaliar uma estratégia escolhida. O escopo atual de DP-31 e DP-37 continua valendo até uma nova decisão sobre simulações históricas com IA.
