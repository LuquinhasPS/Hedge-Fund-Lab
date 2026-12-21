# Resultados, métricas, replays e auditoria

[Plano](README.md) · [Desempenho](desempenho.md) · [Carteiras](carteiras.md) · [DP-80](decisoes.md) · Escopo aprovado e modelo físico proposto

## Escopo aprovado · DP-80

A Central de Resultados atende carteiras, estratégias, versões, agentes, gestores, pipelines, experimentos, cenários e execuções. Cada visualização informa revisão, período, cobertura, filtros, custos e restrições de acesso.

- **Painéis e métricas.** Permitir widgets, filtros, layouts salvos e compartilhados. Versionar métricas nativas e personalizadas, inclusive por expressão e por prompt com revisão. Reutilizar os contratos de indicadores e autorizações de IA. Exibir fórmula, unidade, referência e tratamento de dados ausentes.
- **Comparação e atribuição.** Comparar variantes, repetições e referências sob condições explícitas. Permitir distribuição proporcional, por prioridade, por pesos ou por parcelas independentes. Registrar a regra aplicada, custos, arredondamento e reconciliação com o livro. A distribuição proporcional é o padrão proposto.
- **Agentes e ablação.** Medir pareceres, confiança, estabilidade, divergências, desempenho por ativo, falhas, latência e consumo. Criar comparações com e sem um agente, gestor, indicador, regra ou fonte. Registrar as adaptações necessárias à validade do fluxo e separar impacto estimado de contribuição contábil.
- **Replay.** Oferecer reprodução cronológica com navegação e velocidade, inspeção visual do fluxo por pregão, comparação sincronizada com salto entre divergências e investigação por filtros de eventos. Respeitar o nível de retenção da DP-78 e a visibilidade dos componentes.
- **Execução alternativa.** Permitir ramificar a partir de um ponto do replay, alterando parâmetros, componentes, regras, decisões ou custos. Preservar o original, registrar o ponto de origem e as mudanças, determinar o último checkpoint compatível e mostrar alcance do recálculo e custo antes de iniciar outra execução. Se faltarem evidências, declarar a limitação. A consulta isolada nunca dispara inferência.
- **Auditoria.** Vincular a dimensão financeira aos lançamentos, a decisória aos dados e pareceres, a operacional a tarefas e tentativas e a administrativa às alterações de acesso e configuração.
- **Relatórios.** Salvar templates, programar geração periódica e exportar em PDF, Excel, CSV, JSON e Parquet conforme o conteúdo. Revalidar acesso na geração e na leitura. Geração agendada não implica envio automático a terceiros.

## Da visão geral à evidência

1. **Resumo.** Abrir a carteira no último fechamento confirmado. Exibir data, revisão, patrimônio, retorno e referência, drawdown, caixa, exposição, proventos, custos e cobertura. Separar custos financeiros simulados do consumo de IA. Indicar resultados parciais ou defasados.
2. **Comparação.** Selecionar estratégias, versões, variantes ou lotes. Começar com período comum, moeda, preços, proventos e custos compatíveis. Mostrar hipóteses divergentes, repetições concluídas, dispersão e respostas reaproveitadas. Fixar os critérios de pontuação da DP-56 e separar ajuste de avaliação fora da amostra.
3. **Replay.** Selecionar um pregão no gráfico e consultar saldos de abertura, dados disponíveis, pareceres, consenso, propostas, limites aplicados, ordens, execuções parciais, lançamentos e fechamento. Explicar também a ausência de operação. Abrir detalhes por etapa sob demanda. Comparar duas execuções a partir da primeira divergência observada, sem afirmar causalidade.
4. **Auditoria.** Partir de uma métrica, operação ou alteração administrativa e localizar origem, autor ou rotina, horário, versão e evidências. Registrar mudanças de permissão, orçamento, agendamento, versão, correções e exportações. Respeitar permissões atuais, isolamento e modo caixa-preta em todas as telas e arquivos.

## Atribuição em carteiras com várias estratégias

Proponho manter um livro consolidado e parcelas analíticas vinculadas a cada estratégia. Preservar a participação de origem desde a proposta até a execução e o lançamento. Distribuir execuções parciais na proporção das quantidades aprovadas após o risco global, com arredondamento compatível com o lote e desempate determinístico. Ratear custos compartilhados pelo valor executado e distribuir os centavos residuais por regra registrada. Atribuir proventos pelas quantidades elegíveis na data de direito. Mostrar caixa e despesas gerais da carteira em uma linha própria.

**Exemplo fictício.** A e B solicitam 60 e 40 unidades do mesmo ativo. O simulador preenche 50 a R$ 20, cobra R$ 5 e o fechamento ocorre a R$ 22. O exemplo admite unidades inteiras e não há posições anteriores.

| Parcela | Unidades | Custo da operação | Valor no fechamento | Resultado após custos |
|---|---:|---:|---:|---:|
| A | 30 | R$ 3 | R$ 660 | R$ 57 |
| B | 20 | R$ 2 | R$ 440 | R$ 38 |
| Carteira | 50 | R$ 5 | R$ 1.100 | R$ 95 |

Com R$ 10.000 iniciais e sem outros movimentos, sobram R$ 8.995 em caixa e o patrimônio é R$ 10.095. A e B contribuem com 0,57 e 0,38 ponto percentual sobre o patrimônio inicial. Não somar rentabilidades das parcelas. Para ordens opostas, distinguir compensação interna de execução externa. Registrar preço de transferência, quantidades e contrapartes internas quando aplicável. Movimentos internos se anulam na carteira e não geram custos de mercado fictícios.

A análise de impacto de um agente usa experimentos controlados, separada da atribuição contábil. Uma simulação isolada de cada estratégia pode ter exposição, custos e preenchimentos diferentes dos realizados na carteira compartilhada.

## Persistência e leitura propostas

| Registros | Finalidade |
|---|---|
| `portfolio_snapshots`, `run_summaries` | Reaproveitar fechamentos e resumos confirmados. Mostrar até qual pregão estão atualizados |
| `fill_allocations` | Vincular execução parcial, parcela estratégica vigente, quantidade, custo e regra de distribuição |
| `metric_definitions`, `metric_versions`, `metric_results` | Identificar fórmula, parâmetros, unidade, janela, periodicidade, referência, objeto, revisão de entrada, valor e cobertura. Registrar motivo se indisponível |
| `comparison_snapshots` | Registrar participantes, versões, filtros, datas, critérios, exclusões e classificação de uma comparação salva |
| `run_events`, `node_runs`, `run_artifacts` | Reutilizar o histórico da Central com índice por execução, pregão e sequência. Abrir somente os detalhes autorizados do trecho selecionado |
| `audit_events` | Compartilhar o registro de auditoria dos workspaces, incluindo ação, responsável, data, objeto e vínculo à execução. Excluir segredos e conteúdo protegido |

Atualizar resumos incrementalmente. Publicar correções como revisões sem sobrescrever o fechamento que sustentou um relatório anterior. Uma métrica personalizada usa o construtor de expressões sobre as séries de resultados. A criação de uma métrica nova pode exigir cálculo separado. Consultar replay não dispara inferência, ordens ou reprocessamento.

O nível retido na [DP-78](modelo-execucoes.md) determina os detalhes disponíveis. Exibir se um item não foi retido, está indisponível ou tem acesso restrito, sem revelar conteúdo protegido. Separar a consulta do replay da reprodução com evidências gravadas e da criação de uma execução derivada. Permitir exportação de relatório em PDF e tabelas em CSV ou Parquet com filtros, revisão, parâmetros e cobertura.

Registrar layouts em `dashboard_layouts`, modelos em `report_templates` e revisões exportadas em `generated_reports`. Referenciar as evidências e os filtros da emissão.

## Prova de aceite

- Conferir que quantidades, centavos e contribuições fecham com o livro consolidado, inclusive em cancelamento parcial, provento, caixa residual e compensação de ordens opostas.
- Reabrir um pregão após correção de preços e verificar a revisão original. Confirmar que a leitura não dispara nova inferência e respeita o perfil de retenção.
- Comparar cenários com períodos distintos e repetições incompletas. Verificar que o ranking expõe o recorte, a cobertura e o motivo de exclusão.
- Criar uma execução alternativa num pregão com memória dependente do passado. Validar o checkpoint de origem, o custo e a integridade da execução anterior.
- Exportar com perfil restrito e conferir que o relatório preserva as restrições do painel. Medir a abertura do resumo e de um pregão com dados representativos.
