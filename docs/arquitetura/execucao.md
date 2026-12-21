# Da proposta do gestor à carteira simulada

[Plano](README.md) · [Decisões DP-51 e DP-52](decisoes.md) · 21/12/2026

## DP-51 · Cinco responsabilidades

O usuário pode configurar a consolidação, escolher um compilador e definir o realismo da simulação. Os controles de integridade e a conciliação permanecem obrigatórios. A decisão vale para o desenho da próxima versão e não autoriza envio de ordens a corretoras.

| Componente | Entrada | Resultado |
|---|---|---|
| Consolidador | Propostas, mandatos e capital de cada [gestor](gestores.md) | Uma intenção conjunta por instrumento, preservando a contribuição de cada gestor |
| Compilador | Intenção, posições, preços de referência e regras do instrumento | Ordens propostas, caixa previsto e justificativas dos ajustes |
| Validação de risco | Cesta completa, caixa, posições e [restrições](risco.md) | Plano permitido, ajustado ou bloqueado, com os motivos |
| Simulador de execução | Plano autorizado, modelo de execução e dados de mercado elegíveis | Execuções integrais ou parciais, pendências, vencimentos e cancelamentos |
| Motor contábil | Eventos confirmados de execução, liquidação e movimentação | Lançamentos rastreáveis, caixa, posições e patrimônio atualizados |

### Consolidação

Para propostas sobre o mesmo capital, permitir média simples, média ponderada, prioridade, gestor superior ou consenso compatível com alocações. Na divisão patrimonial, cada gestor atua sobre sua parcela. Preservar a base de cada percentual para evitar aplicar duas vezes a mesma ponderação.

**Exemplo de teste.** Dois gestores propõem pesos de 30% e 10% para A sobre a mesma carteira de R$ 100 mil. Com influências de 60% e 40%, o alvo consolidado é 22%. Se a carteira já tem R$ 18 mil em A, o ajuste teórico é comprar R$ 4 mil antes de custos e arredondamentos. Uma omissão por falta de análise deve ser distinguível de um alvo explícito de zero.

### Biblioteca de compiladores

Oferecer políticas reutilizáveis e versionadas. Aceitar pesos-alvo, movimentos por valor financeiro ou quantidade. Registrar a versão do compilador e os parâmetros efetivos para comparar experimentos.

| Grupo | Opções configuráveis |
|---|---|
| Quantidades | Mercado fracionário quando disponível, lote mínimo, incrementos permitidos e arredondamento |
| Materialidade | Valor mínimo por operação, tolerância de desvio do peso-alvo e máximo de operações por ciclo |
| Priorização | Ordem de vendas e compras, redistribuição de caixa residual e compensação de ordens opostas |
| Encerramento | Permissão para liquidar totalmente uma posição |

**Exemplo de compensação.** Com parcelas independentes, um gestor quer comprar 100 unidades de A e outro vender 60. Se a compensação estiver ativa e as instruções forem compatíveis, a ordem líquida será de compra de 40 unidades. Guardar ambas as intenções. Definir no desenho contábil como atribuir posições e custos entre parcelas. Evitar descontar a mesma venda duas vezes ou contar como disponível uma receita ainda indisponível.

### Simulador de execução

- **Quando executar.** Abertura ou fechamento do pregão seguinte, próxima cotação elegível ou atraso configurável. Separar o instante de decisão do instante de execução. Uma ordem limitada também precisa de preço limite, validade e condição de preenchimento.
- **Quanto custa.** Corretagem fixa ou percentual, emolumentos, spread, deslizamento de preço e, quando houver modelos compatíveis, tributos e aluguel. Registrar como cada custo foi calculado para evitar dupla contagem.
- **Quanto pode executar.** Liquidez mínima, participação máxima no volume, impacto de mercado, latência, preenchimento parcial, saldo pendente, cancelamento e vencimento. Revalidar os limites diante do preço e do saldo disponíveis.

| Perfil inicial de referência | Custos e deslizamento | Liquidação financeira por prazo | Liquidez, impacto, latência e execução parcial |
|---|---|---|---|
| Simplificado | Desativados | Imediata | Desativados |
| Intermediário | Ativados | Modelada | Desativados |
| Avançado | Ativados | Modelada | Configuráveis conforme os dados |

Os perfis são pontos de partida para comparar a mesma estratégia. Mostrar as hipóteses e a cobertura dos dados antes de rodar. Se o experimento exigir uma sequência de cotações que a série diária não contém, sinalizar a incompatibilidade. Uma aproximação precisa ser explícita e identificada nos resultados.

### Motor contábil

[Carteiras multiestratégia e livro de lançamentos](carteiras.md) · DP-79

Registrar compras, vendas, reservas e liberações de caixa, liquidações pendentes, aportes, retiradas, custos, dividendos, JCP, desdobramentos e grupamentos. Apurar posição, preço médio e resultados realizados e não realizados. Distinguir caixa disponível, bloqueado e valores a liquidar.

Vincular cada movimentação à origem. Uma proposta sem execução não altera a posição. Uma ordem de 100 unidades com execução parcial de 40 gera posição pelas 40 executadas. Ao cancelar as outras 60, liberar apenas a reserva remanescente. Retomar a simulação não pode duplicar o lançamento. Calcular saldos e posições incrementalmente e conferir sua reconstrução pelo histórico.

## DP-52 · Arquitetura multiativos desde o início

**Primeira implementação prevista para ações da B3.** A direção aprovada é separar o funcionamento comum do motor das convenções de cada mercado. A proposta técnica abaixo ainda precisa de contratos e testes.

| Núcleo comum | Definição por instrumento, mercado e vigência |
|---|---|
| Identificar ativo e dados disponíveis na data | Classe, identificador estável, símbolo negociado, moeda, bolsa e fonte |
| Encontrar o próximo instante elegível | Calendário, fuso, sessões e horários de negociação |
| Converter uma intenção em quantidade e preço | Unidade, lote, precisão, incremento de preço, multiplicador e formas de cotação |
| Simular, liquidar e contabilizar | Tipos de ordem, custos, prazos, eventos, marcação e conversão cambial quando aplicável |

No código atual, [rule_portfolios.py](../../dashboard/rule_portfolios.py) usa B3Calendar, uma lista de ativos e a abertura do próximo pregão. Preservar esse comportamento como caso de equivalência para as regras atuais. Tratar calendário, universo e execução como escolhas explícitas no desenho novo.

FIIs, ETFs, ações internacionais, criptoativos, renda fixa, futuros e opções são candidatos à expansão, sem ordem de entrega definida. Vendas a descoberto e alavancagem são capacidades adicionais sujeitas a regras próprias. Não presumir suporte ao incluir um ativo no catálogo.

## Dados necessários para a simulação

A [Central de Dados](dados.md) descreve universos por data, fontes, granularidade, preços brutos e ajustados, eventos corporativos e tratamento de lacunas. Essas escolhas determinam quais simulações poderão ser oferecidas com dados suficientes.
