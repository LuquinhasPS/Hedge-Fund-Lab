# Carteiras simuladas e contabilidade por eventos

[Plano](README.md) · [Execução e mercados](execucao.md) · [Central](modelo-execucoes.md) · [DP-79](decisoes.md) · Escopo aprovado e modelo relacional proposto

## Livro contábil e saldos incrementais

Usar um livro de lançamentos imutáveis em partidas dobradas e manter saldos e posições atualizados para consulta rápida. Uma operação confirmada gera lançamentos cujo total de débitos e créditos se equilibra por moeda. Quantidades são controladas por instrumento. O livro explica as mudanças e permite conferir os saldos. A interface lê o resumo atualizado. O exemplo usa uma convenção de simulação, sem pretensão de apuração fiscal.

## Carteiras e vínculos aprovados

- Oferecer carteiras manuais, simuladas com acompanhamento, experimentais isoladas e de referência. Registrar aportes e retiradas separadamente do desempenho. Manter conciliação automática entre livro, posições e fechamentos.
- Vincular várias estratégias simultaneamente, com versão, vigência, parcela de capital, universo, frequência, limites de exposição, risco e orçamento de IA por estratégia. Preservar a reserva global de caixa. Consolidar propostas e aplicar o risco da carteira antes de gerar ordens. Manter histórico dos vínculos e atribuir o resultado por estratégia.
- Distinguir caixa disponível e reservado, créditos, obrigações e proventos a receber. Configurar quais saldos rendem, com opção de não remunerar, taxa fixa, percentual de referência ou série personalizada. O saldo remunerado pode ser parte do disponível. Evitar somá-lo duas vezes.
- Permitir perfis de execução personalizados, reutilizáveis e versionados a partir dos [perfis de referência](execucao.md). Fixar preços, custos, liquidação, deslizamento, liquidez, validade e preenchimento parcial conforme a cobertura dos dados.

A [DP-80](resultados.md) permite distribuição proporcional, por prioridade, por pesos ou por parcelas independentes, com reconciliação no livro. A otimização automática da distribuição entre estratégias fica para avaliação futura.

## Modelo mínimo proposto

| Registro | Responsabilidade |
|---|---|
| `portfolios` e `portfolio_bindings` | Carteira, workspace, moeda base e múltiplas versões de estratégias com vigência e parcela de capital. Uma carteira acompanhada continua entre ciclos. Cada repetição de backtest recebe estado isolado |
| `execution_profiles` e `execution_profile_versions` | Perfis reutilizáveis e hipóteses de simulação fixadas por execução |
| `orders` e `fills` | Ordem simulada e suas execuções parciais, com quantidade, preço, instante, custos e origem na decisão |
| `cash_reservations` e `settlements` | Reservas por ordem, liberações e valores a pagar ou receber por vencimento |
| `journal_entries` e `journal_lines` | Evento, chave única de origem, data de efeito, data de registro, referência de estorno, conta, moeda, valor e instrumento quando aplicável |
| `cash_balances` e `positions` | Projeções atualizadas por moeda e instrumento, com quantidade, custo remanescente e preço médio |
| `portfolio_snapshots` | Fechamento por pregão e revisão com caixa, posições, direitos, obrigações, preços e fontes, patrimônio e último evento confirmado |

Propostas de alocação não mudam a posição. Uma reserva move caixa disponível para reservado. Execuções parciais consomem apenas a parcela correspondente. Cancelar libera o restante. O modelo de liquidação define se surgem direitos e obrigações antes de o dinheiro entrar ou sair. Evitar descontar uma mesma compra tanto na reserva como em contas a pagar.

## Exemplo determinístico para a primeira prova

Ativo fictício, BRL, sem alavancagem, liquidação imediata e custos explícitos. Incorporar o custo de compra ao custo médio e deduzir o custo de venda do valor recebido. A venda ocorre antes da data de direito ao provento. Usar preços brutos e reconhecer o direito uma única vez.

| Evento | Caixa | Ações | Custo da posição | Proventos a receber |
|---|---:|---:|---:|---:|
| Aporte inicial | 10.000 | 0 | 0 | 0 |
| Compra de 100 a 20 com custo de 10 | 7.990 | 100 | 2.010 | 0 |
| Venda de 40 a 25 com custo de 4 | 8.986 | 60 | 1.206 | 0 |
| Direito de 0,50 por ação | 8.986 | 60 | 1.206 | 30 |
| Pagamento do provento | 9.016 | 60 | 1.206 | 0 |

O preço médio é R$ 20,10. Na venda, debitar caixa em R$ 996 e creditar custo da posição em R$ 804 e ganho realizado em R$ 192. No pagamento do dividendo, debitar caixa e creditar proventos a receber em R$ 30. O pagamento troca um direito por dinheiro sem reconhecer novamente a receita.

Com fechamento a R$ 24, as ações valem R$ 1.440 e o patrimônio final é R$ 10.456. A variação de R$ 456 corresponde a R$ 192 realizados, R$ 234 não realizados e R$ 30 de proventos. Aportes e retiradas ficam separados do desempenho.

## Integridade e recuperação

- Usar valores decimais exatos, precisão por ativo e moeda e regras explícitas de arredondamento. Reservas de IA ficam fora da carteira simulada.
- Confirmar lançamentos, saldos derivados e progresso na mesma transação. Bloquear efeitos repetidos pelo identificador da origem. Corrigir por estorno vinculado e novo evento. Preservar os fechamentos antigos e produzir uma revisão a partir da data afetada.
- Calcular patrimônio com caixa disponível e reservado, posições a mercado e direitos menos obrigações, sem dupla contagem. Se faltar preço, indicar cobertura incompleta e aplicar a política de fontes autorizada.
- Reconciliar o fechamento contra o livro e os preços da revisão. Testar execução parcial seguida de cancelamento, liquidação futura, provento já incorporado ao preço ajustado, desdobramento e retomada após falha. Exigir igualdade do patrimônio reconstruído e do resumo persistido.
