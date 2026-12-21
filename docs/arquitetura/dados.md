# Central de Dados e indicadores

[Plano](README.md) · [Decisões DP-53 e DP-54](decisoes.md) · 21/12/2026

[Modelo relacional e consultas históricas em discussão](modelo-dados.md) · Q20

## DP-53 · Uma base comum para o laboratório

A Central de Dados atende agentes, estratégias, carteiras, gestores, regras de risco e experimentos. O primeiro universo implementado será o de ações da B3, conforme a [arquitetura multiativos](execucao.md). O escopo aprovado contempla as capacidades abaixo. A escolha dos fornecedores, a cobertura contratada e os detalhes técnicos ainda precisam de validação.

Os [pipelines independentes](pipelines.md) da DP-67 produzem e atualizam séries na Central de Dados, com controle de versões, custos e disponibilidade.

### Cadastro e universos de investimento

Identificar cada instrumento por uma chave estável. Registrar nome, classe, mercado, país, moeda, setor, calendário, lotes, negociação fracionária e situação. Manter a vigência de códigos de negociação, mudanças de nome, incorporações e deslistagens.

| Universo reutilizável | Definição | Exemplo |
|---|---|---|
| Estático | Lista escolhida pelo usuário e salva em uma versão | As cinco ações do TCC |
| Dinâmico | Filtros combináveis com frequência de revisão configurável | A cada mês, selecionar ações com cinco anos de histórico e volume financeiro médio acima de R$ 10 milhões nos últimos 60 pregões |
| Indexado | Composição histórica de um índice em cada data | Ações que integravam o Ibovespa no pregão simulado |

Preservar a lista efetiva usada em cada revisão e os motivos de inclusão ou exclusão. Para filtros por setor ou dividend yield, usar o dado disponível naquela data. Um ativo deslistado hoje continua elegível nos períodos em que atendia aos critérios. A saída do universo deve ficar registrada para que a estratégia trate eventuais posições abertas.

### Fontes, frequências e importação

A [DP-73](modelo-dados.md) permite personalizar seleção, validação e substituição de fontes em sete escopos, com rastreabilidade e painel de qualidade.

- **Fontes.** Integrar fornecedores por adaptadores. B3, Yahoo Finance e Banco Central são candidatos conforme a série. Prever credenciais individuais de dados quando o fornecedor permitir. Avaliar cobertura, direitos de uso e redistribuição antes de disponibilizar cada fonte.
- **Primeira etapa.** Armazenar séries diárias e derivar períodos semanais e mensais pelo calendário do instrumento. Uma barra ainda em formação deve ser identificada.
- **Expansão.** Prever barras de 60, 30, 15, 5 e 1 minuto e, posteriormente, negócios individuais. Exigir fonte compatível com a granularidade escolhida. Uma série diária não determina a ordem dos movimentos dentro do pregão.
- **Séries do usuário.** Aceitar CSV, Excel, JSON e Parquet. Permitir mapear colunas, instrumento, unidade, fuso, data de referência e instante de disponibilidade. Mostrar prévia, duplicidades, lacunas e erros antes de publicar uma versão privada. O usuário poderá usar a série em indicadores, filtros e entradas de agentes.

- **Séries de agentes.** A [DP-66](historico.md) permite publicar campos de saída como fontes versionadas para outras estratégias autorizadas. Verificar compatibilidade das entradas e disponibilidade de cada observação.

### Qualidade e reprodução

Guardar origem, versão, instante de coleta, período de referência e momento em que o dado se tornou disponível. Um balanço referente a março divulgado em maio só pode alimentar análises a partir da divulgação. Uma revisão posterior gera outra versão. Manter o histórico que sustentou cada experimento.

Distinguir preços brutos de ajustados e documentar os eventos incorporados em cada série. Evitar contar o mesmo provento no retorno ajustado e em um segundo crédito de caixa. Separar ausência de pregão, falta de dado e histórico insuficiente. Sinalizar o impacto na cobertura antes de iniciar uma simulação.

### Biblioteca de indicadores

A DP-74 aprova a [biblioteca e o construtor de indicadores](indicadores.md) com editores sincronizados, criação por prompt e gestão automática de armazenamento.

| Família | Exemplos previstos |
|---|---|
| Tendência e momentum | SMA, EMA, MACD, ADX, RSI, estocástico e ROC |
| Volatilidade e volume | Bandas de Bollinger, ATR, volatilidade histórica, OBV, VWAP e volume médio |
| Estatística e risco | Z-score, correlação, covariância, beta, drawdown, VaR e CVaR |
| Fundamentos | P/L, P/VP, ROE, ROIC, dividend yield, margem EBITDA, dívida líquida/EBITDA e crescimento da receita |
| Macroeconomia e referências | Selic, CDI, IPCA, câmbio, PIB, curva de juros e índices internacionais |

Cada configuração salva identifica entradas, frequência, janela, parâmetros, unidade e versão do cálculo. Por exemplo, volatilidade anualizada com retornos logarítmicos de fechamento ajustado, janela de 30 pregões e fator de 252 períodos por ano. A disponibilidade de cada indicador depende das entradas exigidas.

### Processamento incremental

Persistir resultados compartilháveis. Dez agentes autorizados que pedem a mesma média móvel podem usar um só cálculo quando coincidem instrumento, período, frequência, versão dos dados, parâmetros e versão da fórmula. Respeitar as permissões das fontes privadas. Atualizar com novos dados e, diante de uma correção, recalcular os períodos e indicadores dependentes afetados. Manter as versões anteriores vinculadas aos replays.

## DP-54 · Expressões matemáticas no nível 2

O usuário pode combinar séries, operadores aritméticos, comparações, lógica e funções de um catálogo controlado. Pode salvar, nomear, versionar e reutilizar a expressão em filtros de universo, regras de risco, gestores, agentes e estratégias. O nível 3 organiza os fluxos. A implementação de funções próprias em código pertence ao nível 4.

A [DP-65](contratos.md) permite usar campos de saída de componentes anteriores como variáveis nas expressões, respeitando o tipo, a unidade e as etapas disponíveis.

**Exemplo numérico.** Distância percentual entre o fechamento e a média móvel de 50 pregões.

```text
(CLOSE - SMA(50)) / SMA(50) * 100
```

Se o fechamento for 105 e a média for 100, o resultado é 5%. A série e a média devem usar a mesma base de preço.

**Exemplo lógico.** Condição para selecionar ativos.

```text
(RSI(14) < 30) AND (CLOSE < SMA(200)) AND (VOLATILITY(30) < 0.40)
```

Neste exemplo, a volatilidade está em fração anualizada e 0,40 representa 40%. O resultado indica se a condição foi atendida. A decisão de negociar cabe à estratégia. A sintaxe é ilustrativa.

### Critérios de aceite propostos

1. Conferir funções, unidades, frequência, tipo de saída e histórico mínimo antes de publicar. Mostrar uma prévia com dados de exemplo e apontar o trecho inválido.
2. Interpretar apenas operações autorizadas. Rejeitar referências futuras, dependências circulares, chamadas externas e código arbitrário.
3. Mostrar resultado indisponível com o motivo quando faltar histórico ou houver divisão por zero. Uma janela incompleta não deve virar um sinal falso.
4. Atualizar uma fórmula em uma nova versão e reproduzir o experimento anterior com os valores originais.
5. Verificar que um usuário sem acesso a uma série privada também não consegue recuperá-la por uma fórmula compartilhada ou por um resultado em cache.

## Avaliação de resultados

O [módulo de desempenho](desempenho.md) reutiliza as expressões controladas, as séries versionadas e os dados de cobertura para avaliar e comparar os resultados dos experimentos.
