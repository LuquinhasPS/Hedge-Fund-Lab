# Avaliação de desempenho e objetivos de otimização

[Plano do laboratório](README.md) · [Decisões DP-55 e DP-56](decisoes.md) · 21/12/2026

[Modelo de resultados, métricas, replays e auditoria em discussão](resultados.md) · Q27

## DP-55 · O que o usuário poderá avaliar

O usuário poderá salvar e reutilizar métricas, referências, critérios de classificação e painéis para carteiras, estratégias, experimentos, agentes e gestores. Cada análise deverá identificar o objeto e a versão avaliados, o período, a moeda, a frequência, a cobertura dos dados e as hipóteses de custos.

### Biblioteca de métricas

| Família | Exemplos previstos |
|---|---|
| Rentabilidade | Retorno acumulado, por período, anualizado (CAGR), excedente, bruto e líquido. TWR para neutralizar aportes e retiradas e MWR para considerar o momento e o valor desses fluxos |
| Risco | Volatilidade, drawdown máximo e médio, tempo de recuperação, VaR, CVaR, beta e tracking error |
| Retorno ajustado ao risco | Sharpe, Sortino, Calmar, Treynor, Information Ratio e Omega |
| Eficiência operacional | Número de operações, acerto, Profit Factor, payoff, expectativa por operação, giro, tempo em posição, exposição, caixa médio, custos e deslizamento |
| Eficiência da IA | Tokens, custo total e por decisão, custo sobre o patrimônio, latência, falhas, calibração da confiança, contribuição dos agentes e economia estimada com reutilização |

Configurar os parâmetros aplicáveis, como janela, anualização, taxa de referência e horizonte de avaliação. Permitir métricas personalizadas no nível 2 com as [expressões controladas da Central de Dados](dados.md). Por exemplo, calcular a diferença entre o retorno líquido da estratégia e o da referência no mesmo período. Versionar a expressão, suas dependências e unidades.

Mostrar separadamente o resultado antes de custos, após custos de negociação e após o custo de IA atribuído à execução. Informar o critério de rateio quando várias execuções compartilharem uma resposta. Evitar descontar o mesmo custo duas vezes.

### Referências de comparação

Permitir várias referências simultâneas, incluindo índices de mercado, CDI, inflação, estratégias passivas, carteiras próprias e versões anteriores. Para um benchmark composto, salvar pesos, moeda de referência, conversão cambial, calendário, tratamento de proventos e frequência de rebalanceamento.

**Exemplo ilustrativo.** Um benchmark com 50% de Ibovespa, 30% de CDI e 20% de S&P 500 exige uma regra cambial e uma política para dias em que apenas um mercado está aberto. Mostrar o intervalo efetivamente coberto por todas as séries e sinalizar comparações incompletas.

### Repetições e robustez

- Exibir média, mediana, dispersão, extremos, percentis, proporção de execuções positivas e frequência de superação da referência. Mostrar o total solicitado, concluído, incompleto e excluído, com justificativas.
- Oferecer curvas patrimoniais sobrepostas, distribuições, diagramas de caixa, faixas de percentis, mapas de calor e matrizes de correlação. Informar método e hipóteses quando houver intervalos de confiança.
- Prever Monte Carlo, bootstrap em blocos, análise de sensibilidade, walk-forward, estresse e análise por regime de mercado. Registrar a série, os parâmetros e a origem das amostras.
- Separar a variação de respostas de IA na mesma série da variação entre períodos de mercado. Identificar respostas reutilizadas e reproduções históricas conforme os [modos de execução](experimento.md).

### Atribuição e painéis

Distinguir contribuições contábeis por ativo, setor, dividendos, caixa e custos de efeitos estimados por comparação. Avaliar o impacto de um gestor, agente ou regra com execuções controladas, documentando o que mudou. Se os efeitos interagirem, não somá-los como parcelas independentes do retorno.

O usuário escolhe métricas, gráficos, referências, intervalo, carteiras, filtros e disposição dos componentes. Oferecer painéis iniciais para visão executiva, risco, análise quantitativa, agentes, eficiência operacional e comparação de experimentos.

## DP-56 · Rankings e objetivos de otimização

O usuário poderá definir critérios eliminatórios, direção desejada de cada métrica, pesos e objetivos de maximização ou minimização. O primeiro uso é selecionar entre configurações já testadas. Uma busca automática que gere novas configurações e execute novos testes fica para evolução futura, sujeita aos [limites de custo](custos.md).

**Ranking ponderado.** Um perfil pode atribuir 20% ao retorno anualizado, 25% ao Sharpe, 30% à magnitude do drawdown máximo, 15% à volatilidade e 10% aos custos. Normalizar as escalas e inverter a direção das métricas em que valores menores são preferíveis. Exibir valores originais, contribuição de cada critério e motivo de exclusão. Salvar a versão da regra de pontuação e o conjunto de candidatos.

**Objetivo com restrições.** No exemplo abaixo, exigir magnitude de drawdown inferior a 15% e volatilidade anualizada de até 25%. Entre as configurações elegíveis, maximizar Sharpe e, em caso de empate, minimizar o custo de IA. Valores fictícios para o mesmo período e protocolo.

| Configuração | Drawdown | Volatilidade | Sharpe | Custo de IA | Resultado |
|---|---:|---:|---:|---:|---|
| A | 16% | 20% | 1,80 | US$ 4 | Excluída pelo drawdown |
| B | 12% | 22% | 1,50 | US$ 8 | Elegível |
| C | 14% | 25% | 1,50 | US$ 5 | Selecionada pelo desempate |

O desempate é uma escolha deste exemplo. O método geral para conciliar objetivos concorrentes ainda precisa de desenho técnico. Se nenhuma configuração satisfizer os limites, mostrar que não há candidata elegível. Selecionar uma configuração não muda a estratégia vinculada a uma carteira.

### Verificações propostas

1. Um aporte sem variação dos preços não aumenta o TWR. Mostrar a diferença entre evolução do saldo e retorno.
2. Uma métrica obrigatória indisponível não vira zero silenciosamente. Exibir dados ausentes e o tratamento adotado.
3. No exemplo, C passa exatamente no teto de volatilidade. Uma candidata com drawdown de 15% falha no limite estrito. Reordenar as linhas não muda o resultado.
4. Separar ajuste e avaliação fora da amostra. Preservar os critérios, o número de combinações testadas e o resultado do período reservado, inclusive se a vencedora do ajuste apresentar desempenho inferior.
5. Abrir o ranking ou alterar um filtro não dispara novas inferências. Executar uma busca futura exige orçamento e autorização próprios.
