# Modelo da Central de Dados

[Plano](README.md) · [Escopo aprovado](dados.md) · [Q20](decisoes.md) · Proposta em discussão

## Contrato de leitura

Uma estratégia pede um campo, um instrumento ou universo, uma frequência, uma janela, a base de preço e o instante da decisão. A Central resolve a fonte autorizada e devolve valores, unidade, cobertura, origem, revisão e disponibilidade. Agentes, indicadores e backtests usam o mesmo contrato. O relógio da execução limita a consulta, inclusive para fórmulas e filtros personalizados.

## Modelo lógico proposto

| Domínio | Registros | Decisão de modelagem |
|---|---|---|
| Mercado | `currencies`, `venues`, `trading_sessions` | Moeda, fuso, calendário e sessões com abertura e fechamento efetivos |
| Ativo | `issuers`, `instruments`, `listings`, `symbol_history` | Separar emissor, instrumento, negociação em bolsa e códigos com vigência. Lote e moeda de negociação pertencem à listagem. Manter ativos deslistados |
| Eventos | `corporate_actions` | Tipo, anúncio, data de efeito, pagamento, fator ou valor e revisões. Identificar ajustes já incorporados ao preço |
| Origem | `data_sources`, `ingestion_runs` | Identificar fornecedor, importação privada ou pipeline, permissões de uso, coleta, validação e falhas |
| Catálogo | `datasets`, `series`, `series_versions` | Um conjunto agrupa séries. Cada série descreve o significado, unidade, frequência e escopo. Sua versão fixa o contrato, a fonte e a metodologia |
| Valores | `dataset_revisions`, `data_partitions`, `quality_issues` | Cada publicação lista os blocos imutáveis de dados e as lacunas conhecidas. Reutilizar blocos intactos. Correções preservam o que foi publicado antes |
| Indicadores | `indicator_versions`, `series_dependencies` | Fixar expressão ou cálculo, parâmetros, entradas e período de aquecimento. Registrar dependências e recalcular somente resultados afetados |
| Universos | `universe_versions`, `universe_reviews`, `universe_members` | Guardar regras, instantes de revisão, composição, vigência e motivos de inclusão e saída |
| Reprodução | `data_snapshots`, `snapshot_inputs`, `run_data_bindings` | Vincular cada execução às revisões, filtros, calendário, universo e política temporal usados. Compartilhar referências entre repetições autorizadas |

As tabelas são candidatas. A primeira implementação pode agrupar registros afins. Os dados privados usam as regras de [propriedade e compartilhamento](workspaces.md). Reutilizar um bloco exige acesso válido à fonte. Um ativo público no catálogo não torna pública uma série de um fornecedor.

## Dados por tipo e por volume

Usar PostgreSQL para o catálogo, permissões, versões, eventos, ingestões e consultas de estado atual. Começar com um formato próprio para barras diárias de abertura, máxima, mínima, fechamento e volume. Para fundamentos, indicadores, séries macroeconômicas e saídas de agentes, admitir observações tipadas por escopo, inclusive sem ativo associado. Evitar exigir um ticker para uma série nacional de inflação.

Avaliar Parquet com Zstandard para históricos volumosos em armazenamento local. Comparar leitura por ativo e período, por universo e pregão, tempo de atualização e espaço ocupado. Publicar a referência de um arquivo somente após gravá-lo e validá-lo. Manter os arquivos usados por snapshots ativos. O formato físico pode mudar sem alterar o contrato de leitura.

## Exemplo de consulta temporal

Cada observação registra o período de referência, o primeiro instante comprovado de disponibilidade da revisão e a ingestão no laboratório. Guardar instantes em UTC e o calendário local da sessão. Para séries derivadas, respeitar a disponibilidade de todas as entradas e o instante de produção aplicável. Identificar reconstruções retrospectivas conforme a [DP-66](historico.md).

Exemplo fictício de um indicador referente a março, em horário local.

| Revisão | Valor | Divulgada | Ingerida |
|---|---:|---|---|
| Original | 100 | 10 de maio às 18h | 11 de maio às 8h |
| Correção | 105 | 20 de maio às 12h | 20 de maio às 12h10 |

- No dia 10 às 17h, o indicador de março está indisponível. Não preencher com zero.
- No dia 10 às 19h, um estudo baseado na divulgação pública poderia usar 100. A reprodução do laboratório ainda não teria recebido o dado.
- No dia 15, ambos usam 100. No dia 21, uma revisão do conjunto que inclua a correção permite usar 105. Um replay feito com a revisão anterior continua intacto.

Na consulta, restringir às revisões do snapshot e filtrar pela disponibilidade antes de escolher a revisão mais recente de cada observação. No modo operacional, exigir também ingestão até o corte. Sem data confiável de divulgação, usar a primeira ingestão comprovada como limite conservador. Marcar lacunas explicitamente.

## Políticas de fontes · DP-73

Configurar por workspace, classe de ativo, mercado, instrumento, série, estratégia e experimento. Permitir fonte exclusiva, ordem de prioridade com substituição automática, validação cruzada, tolerância de divergência, aprovação manual, suspensão e último valor válido com validade máxima. Combinar política de seleção, validação e resposta a falhas. Uma política não pode contornar restrições de acesso, disponibilidade temporal ou controles obrigatórios de risco.

Antes de substituir uma observação, verificar instrumento, unidade, frequência, calendário, metodologia e ajustes. Registrar a política efetiva, origem, revisão, horário, motivo da troca, antiguidade do dado e divergências. Exibir cobertura, lacunas, duplicidades, divergências, atrasos e estado das atualizações no painel de qualidade. Preservar os dados usados em cada replay.

**Precedência proposta para Q20.** Aplicar padrões do workspace e especializações por classe, mercado, instrumento e série, nessa ordem. Permitir ajustes explícitos da estratégia e depois do experimento dentro dos limites autorizados. Mostrar a política resultante antes da execução. Se uma fonte obrigatória estiver indisponível, sinalizar o conflito em vez de trocar silenciosamente. Distinguir tolerâncias absolutas e relativas e indicar a referência da comparação.

## Prova inicial

Começar com barras diárias de ações da B3, uma média móvel, um evento corporativo e uma série fictícia revisada. Verificar mudança de ticker, inclusão de ativo posteriormente deslistado, ausência de informação futura, ausência de crédito duplo de dividendos e reprodução do resultado após correção do fornecedor. Testar leitura de uma janela sem reconstruir o histórico completo.
