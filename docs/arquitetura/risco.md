# Regras de risco e conflitos entre regras

[Plano](README.md) · [Motor de estratégias](motor.md) · [Decisões](decisoes.md) · 21/12/2026

## DP-41 · O que o usuário pode configurar

Lucas aprovou a criação e a combinação de regras no nível 2 para estratégias com ou sem IA. A pessoa pode montar suas próprias condições a partir das métricas e ações disponíveis, além de ajustar regras prontas. O nível 4 continua reservado à programação de novos componentes.

| Campo por regra | Exemplo |
|---|---|
| Indicador ou métrica e seus parâmetros | Volatilidade anualizada do ativo nos últimos 20 pregões |
| Operador e valor de referência | Acima de 50% |
| Escopo e lado da operação | Cada ativo da carteira, somente compras |
| Ação quando a condição se verifica | Bloquear a compra do ativo |
| Prioridade | Alta |
| Resolução de conflitos, quando aplicável | Distribuir proporcionalmente a capacidade disponível |
| Reenquadramento, quando aplicável | Reduzir gradualmente o excesso |
| Estado | Ativa ou desativada |

A configuração integra a versão da estratégia. Desativar uma regra criada pelo usuário mantém os controles obrigatórios da plataforma previstos na DP-40. O exemplo ilustra os campos, sem estabelecer valores padrão.

## DP-42 · Resolução de conflitos e reenquadramento

**Aprovado por Lucas em 21/12/2026.** No nível 2, cada regra pode ter políticas próprias para resolver disputas entre propostas e para tratar uma carteira que já ultrapassou um limite. Mostrar apenas as opções aplicáveis ao efeito da regra. Registrar as políticas na versão da estratégia e a política efetivamente aplicada em cada decisão.

A hierarquia é obrigatória. A prioridade ordena preferências dentro do conjunto de ações permitidas. Uma preferência de prioridade alta não suspende um limite ativo. O efeito da regra deve aparecer no editor antes de publicar a versão.

| Tipo de efeito | Como combinar |
|---|---|
| Controle da plataforma | Conferir autorização, integridade da carteira e validade dos dados necessários. Impedir a execução afetada se uma checagem obrigatória falhar |
| Restrição da estratégia | Aplicar todas as restrições pertinentes. Um bloqueio elimina a ação abrangida. Dois tetos sobre a mesma grandeza usam o menor valor e dois pisos usam o maior |
| Preferência | Ordenar alternativas permitidas pela prioridade configurada. Priorizar uma venda só ordena propostas existentes. Gerar uma venda exige uma decisão explícita |
| Aviso | Registrar a ocorrência, inclusive se outra regra impedir a operação |

### Duas escolhas independentes

**Resolução de conflitos.** Quando propostas válidas disputam um recurso limitado, o usuário pode escolher distribuição proporcional, atendimento por prioridade ou rejeição integral da cesta. A regra que impõe o limite pode exigir execução integral ou admitir reduções. A política escolhida não autoriza violar outro limite.

**Reenquadramento.** Quando uma mudança de preço eleva a exposição de 85% para 89%, o usuário escolhe como tratar os quatro pontos percentuais de excesso. O exemplo assume um teto de 85% e ignora custos e oscilações durante o ajuste.

| Política por regra | Comportamento no exemplo |
|---|---|
| Passiva | Impedir novos aumentos de exposição e aguardar o retorno ao limite, sem gerar vendas |
| Ativa | Propor a redução do excesso até 85% e executar na simulação autorizada após validar a cesta |
| Gradual | Reduzir por etapas configuráveis. Com um ponto percentual por ciclo, o primeiro alvo seria 88%. Recalcular o excesso a cada ciclo |
| Consultiva | Alertar sobre o excesso, apresentar o ajuste e aguardar uma decisão do usuário |

Por exemplo, o teto de exposição total pode ter reenquadramento gradual e o limite por ativo pode ser consultivo na mesma versão. Uma regra consultiva não concede autorização para executar. Em uma carteira somente consultiva, até uma política ativa produz apenas uma proposta. Nenhuma dessas escolhas autoriza ordens reais.

**Detalhe técnico a validar.** Se duas políticas exigirem ajustes incompatíveis, a proposta é tentar um plano que satisfaça ambas. Se isso for impossível, suspender a parte afetada e exibir as duas regras e o motivo. Evitar duplicar vendas quando um único ajuste já resolve dois excessos.

### Exemplos de aplicação

| Regras ou propostas simultâneas | Resultado recomendado |
|---|---|
| Um sinal prioriza comprar A. A volatilidade bloqueia compras de A | Bloquear a compra de A mesmo se o sinal tiver prioridade maior. O bloqueio não se estende a vendas ou a outros ativos |
| A estratégia admite até 85% de exposição e outra regra ativa limita a mesma exposição a 70% | Usar 70% enquanto ambas se aplicarem |
| Uma regra exige vender A e outra proíbe vender A | Suspender a operação e registrar conflito. Se outras compras dependem desse dinheiro, recalcular sem a venda. Se o conjunto for indivisível, suspender a cesta |
| Duas preferências de mesma prioridade apontam para comprar e vender o mesmo ativo | Não operar o ativo e registrar empate. A ordem de cadastro não decide |
| A exposição já está em 87% com teto de 85% e política passiva | Bloquear aumentos. Permitir redução parcial para 86% se os demais controles forem atendidos. Uma regra de teto, sozinha, não gera venda automática |
| O indicador necessário para avaliar um bloqueio está indisponível | Suspender a ação abrangida e informar o dado ausente. Uma falha de cálculo não equivale a uma condição falsa |

### O que acontece quando duas compras disputam o mesmo caixa?

No exemplo do [motor](motor.md), o patrimônio é R$ 10.000, a exposição é R$ 7.000 e o teto é 80%. Restam R$ 1.000 de capacidade para duas compras de R$ 700. Considere custos zero e quantidades divisíveis apenas para ilustrar.

- Na política proporcional, se ambas aceitam redução, distribuir proporcionalmente ao pedido. Cada uma recebe R$ 500.
- Na política por prioridade, se A tem preferência maior e ambas aceitam redução, A recebe R$ 700 e B recebe R$ 300.
- Se a cesta exige execução integral, bloquear os R$ 1.400 e explicar a insuficiência. Não converter uma ordem integral em parcial por conveniência.

Na simulação, considerar lotes, custos e preço elegível. Arredondar para baixo, deixar eventual sobra em caixa e revalidar o conjunto. Nenhuma compra pode depender de uma venda bloqueada ou de receita indisponível.

### Do editor ao replay

1. **Ao publicar**, detectar contradições demonstráveis. Um piso de 90% e um teto de 80% obrigatórios para a mesma métrica nas mesmas condições impedem a publicação. Uma sobreposição apenas possível gera um aviso com um exemplo.
2. **Ao decidir**, avaliar as regras ativas com os mesmos dados de referência. Separar ativo, lado e carteira. Aplicar bloqueios e limites, depois ordenar o que continua viável. Se não existir solução compatível, registrar o conflito e suspender a parte afetada.
3. **Antes de executar**, recalcular o efeito da cesta com os preços e saldos válidos. Impedir que uma mudança de estado invalide uma proteção.
4. **Ao consultar**, exibir a proposta original, os valores observados, as regras acionadas com suas versões, os ajustes e o motivo do resultado final. Diferenciar conflito de uma decisão voluntária de manter posição.

**Teste de aceitação sugerido.** Repetir o cenário de 89% com cada uma das quatro políticas. Verificar que uma carteira consultiva nunca registra vendas e que uma mudança de versão preserva os replays anteriores. Rodar cada exemplo duas vezes, invertendo a ordem de cadastro das regras. A decisão, as quantidades e o conjunto de motivos devem coincidir. Repetir com uma regra desativada e com o valor exato do limite para conferir a diferença entre “maior que” e “maior ou igual a”.
