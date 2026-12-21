# Contratos dos componentes e uso de saídas como variáveis

[Plano](README.md) · [DP-65](decisoes.md) · [Motor](motor.md) · [Fluxos](fluxos.md)

## Decisão aprovada

Cada componente declara o que recebe e o que produz. O contrato combina campos padronizados com extensões do usuário. Cada extensão declara nome, tipo, unidade quando aplicável, limites e obrigatoriedade. Campos personalizados preservam o significado dos campos padrão e os controles obrigatórios de risco, execução e contabilização.

Uma saída compatível pode alimentar vários consumidores, inclusive como variável em uma [expressão matemática ou lógica](dados.md). A variável representa o valor produzido naquela etapa. Dois consumidores do mesmo parecer recebem o mesmo valor sem solicitar outra inferência.

| Nível | Personalização |
|---|---|
| 1 | Usar contratos predefinidos e parâmetros expostos |
| 2 | Adicionar campos e combinar saídas disponíveis em expressões nas etapas previstas |
| 3 | Definir entradas, saídas, transformações e conexões no fluxo livre |
| 4, futuro | Implementar componentes próprios em ambiente isolado com contratos declarados |

## Exemplo de uma saída com dois usos

Um analista publica o campo adicional `political_risk` como número obrigatório entre 0 e 1, em fração, por ativo. Uma regra consulta o campo e um gestor usa o mesmo valor para justificar sua proposta. A sintaxe é ilustrativa.

```text
analista.parecer.custom.political_risk > 0.70
```

Se o valor for 0,72, a regra reduz o limite de exposição de 20% para 10%. Com 0,70 exato, a condição é falsa. Um campo ausente ou inválido impede avaliar esse bloqueio. Aplicar a [política de risco](risco.md) à ação afetada e explicar o motivo. Distinguir ausência, zero e etapa ignorada por condição.

## Proposta técnica para validar

- Versionar o contrato com o componente. Salvar referências pelo identificador estável do nó, saída e campo. Renomear o bloco na tela deve preservar as referências.
- Mostrar no editor apenas saídas permitidas e disponíveis a montante. Conferir no servidor tipo, unidade, quantidade de valores, ativo, instante de disponibilidade e dependências, inclusive as criadas por expressões.
- Impedir o uso direto de uma série onde se exige um único número ou de um percentual de 0 a 100 onde se espera uma fração. Indicar a transformação necessária. Validar também os valores produzidos em execução.
- Ao trocar um componente em uma variante, destacar todos os consumidores afetados por campos removidos ou incompatíveis. Aplicar as mesmas verificações aos rascunhos gerados por prompt.
- No replay, mostrar a origem, o valor consumido e a decisão resultante conforme as permissões. Usar referências à evidência original para evitar cópias por consumidor.

## Próxima pergunta · Q14

Quais saídas podem formar séries ao longo dos pregões? Discutir janelas, lacunas, isolamento entre execuções e retenção. Por exemplo, comparar a confiança atual com a média dos cinco pregões anteriores, excluindo o atual. Esta proposta de histórico permanece em aberto.
