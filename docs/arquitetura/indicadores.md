# Biblioteca de indicadores e construtor de expressões

[Plano](README.md) · [Dados](dados.md) · [Contratos](contratos.md) · [DP-74](decisoes.md) · Escopo aprovado

## Escopo aprovado para o lançamento · DP-74

A biblioteca reúne indicadores nativos, personalizados e compartilhados. Permitir múltiplas entradas e saídas, variáveis intermediárias, dependências entre indicadores, séries de agentes e parâmetros ajustáveis e otimizáveis com limites declarados. Incluir funções matemáticas, estatísticas, temporais e de comparação entre ativos. O catálogo exato, a representação interna e os critérios de desempenho seguem como propostas técnicas.

## Criação por prompt

O usuário pode descrever um indicador em linguagem natural. Gerar um rascunho editável nos modos guiado e textual, com fórmula, entradas, parâmetros, saídas, explicação, exemplo e prévia gráfica. Destacar hipóteses e solicitar informações indispensáveis que faltarem. Aplicar os mesmos controles de acesso, tipos, unidades, dependências e disponibilidade temporal da criação manual.

Respeitar a [autorização de consumo](consumo-ia.md) para gerar o rascunho. A publicação depende de revisão explícita. Gerar uma fórmula não inicia um pipeline, não ativa um agendamento e não autoriza novas inferências.

## Políticas de cálculo e armazenamento

| Modo | Comportamento |
|---|---|
| Sob demanda | Calcular quando solicitado e preservar o que for necessário à auditoria |
| Cache | Reutilizar resultados compatíveis por um período limitado |
| Persistente | Manter uma série versionada com atualização incremental |
| Automático | Escolher e revisar a política conforme o uso, dentro das permissões e limites configurados |

No modo automático, avaliar frequência de uso, tempo de cálculo, espaço ocupado, consumidores dependentes, custo de reconstrução e disponibilidade das fontes. Mostrar métricas, política efetiva e motivo da escolha. Permitir ao usuário autorizado fixar outra política. Definir os limiares após medições.

Preservar evidências, dados vinculados a snapshots, janelas necessárias e resultados que não possam ser reconstruídos fielmente. A otimização não concede acesso a dados privados nem autoriza chamadas pagas. Validar que a troca de política mantém os resultados e que um replay continua acessível após a limpeza do cache.

## O que o usuário salva

Uma função é uma operação registrada, como `SMA`. Um indicador é um componente versionado com entradas, parâmetros e saídas nomeadas. Uma série calculada contém os resultados para entradas concretas. Guardar a definição uma vez e permitir seu uso em diferentes ativos, estratégias, agentes, regras, universos e pipelines.

A biblioteca reúne indicadores nativos, pessoais e compartilhados. Oferecer busca por nome, categoria, tipo de saída e entradas necessárias. Exibir metodologia, unidade, histórico mínimo, versão, proprietário, permissões, exemplos e consumidores afetados. Um indicador em caixa-preta expõe seu contrato e resultados autorizados, preservando a fórmula também na prévia, clonagem e depuração.

## Dois editores para a mesma expressão

No nível 1, ajustar parâmetros expostos. No nível 2, permitir construção guiada por campos, operadores e funções ou edição textual com sugestões. Alternar entre os dois sem alterar o cálculo. A montagem de fluxos com ramificações e etapas fica no nível 3. Código próprio fica no nível 4.

1. Escolher entradas por contrato e mapear cada uma para uma série ou saída disponível. Definir parâmetros, limites, padrões e unidades.
2. Construir expressões com variáveis intermediárias e saídas nomeadas. Sugerir somente funções compatíveis. Mostrar um exemplo de cada função e o intervalo de dados necessário.
3. Conferir o resultado em gráfico e tabela por pregão. Inspecionar valores intermediários, fonte efetiva, atrasos e motivos de indisponibilidade conforme as permissões. Usar dados já disponíveis ou fictícios, sem disparar inferências pagas automaticamente.
4. Salvar rascunho, comparar alterações e publicar versão imutável. A estratégia fixa a versão e os parâmetros efetivos. Mudar um padrão da biblioteca preserva os experimentos antigos.

## Exemplo de nível 2 · Tendência com sentimento

O indicador recebe diariamente por ativo o fechamento em BRL e sentimento entre −1 e +1 de uma [série autorizada de agente](historico.md). Parâmetros inteiros positivos `janela_preco = 5` e `janela_sentimento = 3`. As janelas incluem o pregão corrente encerrado. O exemplo usa uma sintaxe ilustrativa.

```text
media = SMA(fechamento, janela_preco)
distancia = fechamento / media - 1
humor = SMA(sentimento, janela_sentimento)
confirmacao = (distancia > 0) AND (humor > 0)
```

Publicar `distancia` como fração numérica e `confirmacao` como condição lógica. O usuário pode ligar a primeira ao contexto de um agente e a segunda a um filtro. Ambas compartilham os cálculos intermediários.

Com fechamentos 98, 99, 100, 101 e 102, a média é 100 e a distância é 2%. Com sentimentos 0,2, −0,1 e 0,5 nos três últimos pregões, a média é 0,2 e a confirmação é verdadeira. Se o último parecer ainda não chegou, a distância continua disponível e a confirmação fica indisponível. Não substituir ausência por zero ou falso. O agente que produz o sentimento não pode depender da própria confirmação no mesmo passo.

## Catálogo inicial sugerido

| Família | Exemplos |
|---|---|
| Aritmética e lógica | `+`, `-`, `*`, `/`, `ABS`, `MIN`, `MAX`, `IF`, `AND`, `OR`, `NOT` |
| Histórico | `LAG`, `CHANGE`, `RETURN`, `CROSS_ABOVE`, `CROSS_BELOW` |
| Estatística | `SMA`, `STDDEV`, `ZSCORE`, `CORR`, `PERCENTILE` |
| Técnicos | `EMA`, `RSI`, `MACD`, `ATR`, `BOLLINGER` |
| Comparação entre ativos | `RANK` e percentil no universo válido naquele pregão |

Cada função declara assinatura, tipos, unidades, frequência, tratamento de lacunas, regra de aquecimento e versão do algoritmo. Fixar convenções como desvio amostral ou populacional, inicialização de médias exponenciais e base de ajuste. Distinguir janelas no tempo de comparações entre ativos.

## Processamento e persistência propostos

O indicador segue a [estrutura comum da biblioteca de componentes](componentes.md) aprovada na DP-75.

Reutilizar as estruturas de [componentes](estrategias.md) e [séries](modelo-dados.md). Evitar duas fontes de verdade para a versão.

| Registro | Responsabilidade |
|---|---|
| `components` e `component_versions` | Identidade do indicador, workspace, versão, contrato e parâmetros |
| `indicator_versions` | Extensão um para um da versão de componente. Expressão estruturada em JSON, versão da linguagem e metadados de exibição |
| `function_versions` | Catálogo controlado com identificador da implementação e assinatura. Pode começar como registro versionado no código |
| `series_dependencies` | Dependências resolvidas de séries calculadas. Extrair referências de componentes do mesmo documento para o índice de dependências |
| `series_versions` e revisões | Vínculos concretos de entradas e saídas persistidas, fonte efetiva, parâmetros, método e blocos de valores |

O servidor converte o texto ou os blocos em uma árvore de expressão validada. Persistir essa árvore como definição executável, derivar as representações visuais dela e rejeitar operações fora do catálogo. Nenhum acesso a código arbitrário, rede ou arquivos pela fórmula. Limitar tamanho, profundidade e custo. Um pedido por prompt gera um rascunho sujeito às mesmas validações.

Resolver dependências antes de calcular. Rejeitar ciclos, referências futuras e unidades incompatíveis. Exigir regra explícita de alinhamento quando frequências diferirem. Respeitar o corte de disponibilidade por observação e a [política de fontes](modelo-dados.md). Uma divisão por zero torna a saída afetada indisponível e deve indicar o motivo.

Calcular a janela mínima pelo caminho de dependências. Uma média de três médias móveis de cinco pregões precisa de sete pregões completos. Com uma correção, invalidar os resultados alcançados pela dependência, inclusive os períodos subsequentes das funções recursivas. Preservar os resultados associados a snapshots anteriores.

Reaproveitar cálculos idênticos somente após verificar acesso e compatibilidade de versões, parâmetros, entradas, ativo ou universo, calendário, corte temporal, política de fontes e contexto privado.

## Primeira prova proposta

Validar equivalência dos editores, cálculo manual do exemplo, aquecimento encadeado, parecer atrasado, fonte substituída, divisão por zero, acesso revogado, ciclo indireto e reprodução após nova versão. Comparar custo e resultado de dez consumidores com e sem reaproveitamento.
