# Gestão de custos e retomada de experimentos

[Plano](README.md) · [Experimentos](experimento.md) · [Provedores](provedores.md) · [DP-48](decisoes.md) · 21/12/2026

[Modelo relacional de conexões e consumo de IA em discussão](consumo-ia.md) · Q19

## Orçamento da execução

A DP-48 define cinco limites simultâneos. Em [espaços colaborativos](workspaces.md), considerar também o saldo autorizado para a equipe conforme a origem do custeio. Os valores abaixo são ilustrativos. Os gastos com IA ficam separados dos custos simulados de negociação.

| Escopo | Exemplo | Consumo abrangido |
|---|---:|---|
| Usuário | US$ 100 por mês | Todas as estratégias do usuário |
| Estratégia | US$ 30 por mês | Execuções da estratégia no período |
| Experimento | US$ 10 | Todas as versões e repetições incluídas |
| Execução | US$ 2 | Uma tentativa completa, inclusive após retomada |
| Agente | US$ 0,50 por execução | Chamadas e tentativas adicionais do agente na execução |

Vale o menor **saldo disponível** entre os limites aplicáveis. Se o agente ainda tem US$ 0,40, mas o experimento só tem US$ 0,12, uma chamada com reserva de US$ 0,15 não pode começar. Aumentar o limite do agente não resolve o bloqueio do experimento.

Antes de iniciar, exibir as configurações e repetições previstas, chamadas novas, respostas reutilizáveis, custo estimado, limite autorizado e fatores que podem alterar a estimativa. Registrar a autorização e a política escolhida. A seleção de um agente para reprocessamento não libera gastos adicionais dos demais.

## Políticas configuráveis

| Política | Comportamento |
|---|---|
| Interromper | Encerrar a execução, preservar resultados parciais e registrar o motivo |
| Pausar | Salvar o progresso e aguardar autorização para retomar dentro dos limites |
| Substituir modelo | Usar apenas uma alternativa mais barata, compatível e previamente autorizada, se a chamada couber em todos os saldos. Registrar o modelo e a etapa da troca |
| Alertar | Notificar ao atingir o percentual configurado. O alerta não amplia o orçamento nem permite ultrapassar o teto |

A substituição pode ser combinada com alertas. Sem saldo para qualquer alternativa, impedir novas chamadas. A troca de modelo precisa ficar visível na comparação e no replay. Uma execução com troca não equivale a uma repetição com modelo fixo. A reprodução histórica nunca aciona um modelo alternativo.

## Pausa e retomada

Em uma simulação de 250 pregões, se o pregão 180 estiver concluído, continuar no 181. Se a pausa ocorrer no meio do 180, retomar a primeira etapa ainda pendente desse pregão. Preservar os resultados confirmados, o consumo acumulado, a identidade da execução e as versões usadas.

**Proposta técnica.** Registrar o progresso por etapa. Antes de retomar, conferir autorizações, credencial, versões e saldo. Reservar o custo em todos os limites antes de despachar chamadas concorrentes e conciliar com o consumo informado pelo provedor. Se uma tentativa ficou sem confirmação, verificar sua situação antes de repeti-la. A estimativa local não garante o valor final faturado pelo provedor.

## Painel de consumo e verificações

- Mostrar histórico de tokens, chamadas, tentativas, gastos estimados e confirmados por usuário, estratégia, experimento, execução, agente e modelo. Identificar valores pendentes de confirmação.
- Mostrar respostas reutilizadas e economia estimada em relação à geração de novas respostas, com a referência de preço utilizada.
- Validar que duas chamadas simultâneas não reservam o mesmo saldo, que retomar não duplica eventos ou zera gastos e que uma reprodução incompleta não dispara chamadas pagas.

Ainda falta definir os valores padrão, o tratamento de preços desconhecidos e qual política prevalece se limites diferentes exigirem ações incompatíveis. Nenhum orçamento ou chamada real foi autorizado por esta decisão de produto.
