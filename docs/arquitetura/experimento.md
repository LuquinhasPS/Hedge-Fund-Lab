# Primeiro experimento com estratégias configuráveis

[Voltar ao plano](README.md) · **Proposta para discussão** · DP-38, DP-39 e DP-40

## Um exemplo que testa os dois níveis

Lucas cria “Agentes Financeiros do Lucas” e quer descobrir se dois analistas adicionais mudam o comportamento da estratégia. Antes de combinar alterações, ele testa cada mudança separadamente.

| Versão | Agentes | Exposição máxima | Comparação pretendida |
|---|---:|---:|---|
| A | 5 | 85% | Referência |
| B | 7 | 85% | A × B mede o efeito de mudar a composição |
| C | 7 | 70% | B × C mede o efeito de mudar um parâmetro |

Os números são exemplos. Manter os mesmos ativos, pregões, dados, capital inicial, custos, configurações de cada [componente de consenso](consenso.md) e referência de comparação. Registrar qualquer mudança automática, como a normalização dos pesos ao adicionar agentes. Se o consenso exigir uma quantidade fixa de votos, a inclusão de agentes também muda a proporção necessária. Mostrar isso antes de rodar.

## Caminho da criação à carteira

1. Criar um rascunho a partir de uma estratégia vazia ou clonar uma versão. Escolher uma regra determinística ou uma composição de agentes.
2. Selecionar componentes compatíveis dentro da estrutura fixa do experimento. Manter as conexões entre etapas iguais nas três versões (DP-43). Configurar os parâmetros e, para cada agente, a especialidade, o prompt, o modelo, os dados disponíveis e o peso. Definir quando a regra se aplica a compras, vendas ou ambas.
3. Validar a composição. Explicar um erro junto ao parâmetro que o causou. Exibir os valores padrão que serão usados e salvar uma versão identificável.
4. Montar o experimento com universo, intervalo, frequência, capital, custos, referências e número de repetições. Informar a política de reutilização de respostas. Apresentar estimativa e limite de gasto antes de chamadas pagas.
5. Rodar em segundo plano. Acompanhar progresso e falhas por execução. Repetir três vezes cada uma das três versões gera nove execuções vinculadas ao mesmo experimento.
6. Comparar retorno, queda máxima, volatilidade, exposição, giro e custos de IA. Mostrar a dispersão entre repetições, falhas e cobertura do período. Consultar um pregão para ver os dados usados, votos, regras, ordens simuladas e saldo.
7. Escolher explicitamente uma versão para acompanhamento. Alterações futuras geram outra versão. A troca da versão vinculada à carteira deve ser registrada com data de início.

O [teste dos quatro caminhos do motor](motor.md) complementa este experimento e cobre também regras sem IA, agente único e pareceres diretos ao gestor.

## DP-45 · Reprocessamento seletivo por agente

**Decisão de produto.** Ao repetir um experimento, o usuário poderá escolher quais agentes devem emitir novos pareceres. Os pareceres dos demais poderão ser reutilizados quando as entradas continuarem compatíveis. Essa escolha pertence à execução do experimento e preserva as conexões da estratégia.

**Exemplo.** Lucas altera apenas o prompt do analista de volatilidade em uma estratégia com nove agentes. No primeiro pregão, os outros oito recebem as mesmas entradas da execução de referência. O motor reaproveita seus pareceres e recalcula o consenso. Se o novo resultado mudar uma operação, o saldo do dia seguinte pode mudar também. Nesse caso, o analista que consulta o caixa pode precisar de nova chamada, enquanto um analista que só consulta preços ainda pode usar o parecer anterior.

### Comportamento proposto para validação

1. Escolher uma execução de referência acessível ao usuário e criar uma nova execução vinculada a ela. Preservar a original. Se o prompt mudar, registrar a nova versão.
2. Conferir a compatibilidade por agente e por chamada. Comparar modelo, parâmetros, prompt efetivo, dados disponíveis no instante da decisão e entradas recebidas de outras etapas. Se faltar evidência para a comparação, marcar a resposta como incompatível.
3. Separar na prévia os agentes selecionados, as respostas reutilizáveis e as chamadas adicionais previstas. Indicar o que dependerá do resultado dos próximos pregões.
4. Reavaliar as etapas afetadas e respeitar a autorização de gastos. Se uma chamada adicional ficar fora da autorização, a proposta é pausar antes de consumir a API e explicar o motivo. A política final permanece em [Q4](decisoes.md).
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
