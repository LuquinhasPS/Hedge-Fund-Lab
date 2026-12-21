# Modelo de estratégias e pipelines no motor compartilhado

[Plano](README.md) · [Editor](fluxos.md) · [Componentes](componentes.md) · [DP-77](decisoes.md) · Escopo aprovado e esquema relacional proposto

## Compilação híbrida e recursos aprovados · DP-77

Estratégias e pipelines compartilham a definição JSON versionada. O layout visual é independente. Ao publicar, validar a definição e preparar um plano reutilizável. Preservar o JSON original como fonte de verdade. A compilação do fluxo organiza etapas e dependências. O componente que transforma alocações em planos de ordens continua sendo uma etapa de negócio distinta.

- **Preparação.** Resolver contratos, tipos, dependências, histórico mínimo, ordem possível, ramos independentes, cálculos compartilháveis, limites de repetição e estimativas de custo. Identificar o plano pela definição, versões de componentes e subfluxos, opções que mudam o plano e versões do motor e compilador. Recompilar se houver incompatibilidade. Registrar o plano efetivo usado em cada execução.
- **Execução.** Resolver condições simples ou múltiplas, entradas, disponibilidade temporal, permissões, orçamento e concorrência no instante adequado. O plano reutilizado nunca carrega credenciais, autorizações antigas ou memória de outra execução.
- **Reunião de ramos.** Permitir aguardar todos os ramos ativos, quórum absoluto ou percentual, participantes obrigatórios, primeiro resultado válido e prazo máximo. Combinar políticas compatíveis. Registrar ordem de chegada, participantes aceitos, descartes e respostas tardias para permitir reprodução.
- **Repetições.** Aceitar quantidade fixa, enquanto uma condição valer, até atingir uma condição e para cada elemento. Declarar limites de rodadas, duração e custo, além da saída ao atingir o limite.
- **Variáveis.** Declarar tipo, valor inicial, regra de atualização e escopo de componente, rodada, pregão, execução, carteira ou pipeline. Exigir regra de combinação explícita para escritas paralelas concorrentes. Isolar memória de experimentos e persistir apenas o estado autorizado entre ciclos.
- **Subfluxos e depuração.** Permitir aninhamento limitado por profundidade, complexidade e orçamento. Inspecionar cada ocorrência, parâmetros, entradas, saídas, condições, duração, tentativas, custo e versões de acordo com as permissões.

O esquema físico de tabelas e as otimizações concretas seguem em validação. Ver a [proposta para execuções e experimentos](modelo-execucoes.md).

## Um formato de fluxo com finalidades distintas

| Aspecto | Estratégia | Pipeline |
|---|---|---|
| Entrada | Dados disponíveis no instante da decisão e contexto da carteira autorizado | Fontes, intervalo de coleta e revisões de entrada |
| Saída | Parecer ou proposta de alocação | Série ou conjunto de dados com contrato, cobertura e origem |
| Ação permitida | Encaminhar proposta para validação de risco, simulação e contabilização se o modo permitir | Validar e publicar uma revisão na Central de Dados |
| Estado de continuidade | Último pregão confirmado, memória e referência ao estado da carteira | Última janela confirmada por fonte, revisões e lacunas |

O experimento coordena versões, condições e repetições isoladas pelo mesmo motor. Um subfluxo expõe entradas e saídas reutilizáveis e respeita as restrições de quem o chamou. Nenhum nó de pipeline pode movimentar uma carteira, inclusive dentro de um subfluxo.

## Modelo relacional proposto

A proposta consolida os nomes de tabelas preliminares de [estratégias](estrategias.md) e [pipelines](pipelines.md). Preservar a composição imutável da DP-63 e a independência dos pipelines da DP-67.

| Registro | Responsabilidade |
|---|---|
| `flows` | Identidade e tipo do fluxo. Estratégias e pipelines têm um recurso proprietário. Um subfluxo usa a identidade de seu componente |
| `flow_drafts` | Rascunho editável, revisão para detectar alterações concorrentes e versão de origem |
| `flow_versions` | Versão imutável, autor, data, versão do formato e JSON com nós, portas, conexões, parâmetros resolvidos e saídas |
| `strategy_versions` | Extensão um para um da versão de fluxo com contrato de decisão e modos permitidos |
| `pipeline_versions` | Extensão um para um com contrato de publicação, destino e política incremental |
| `flow_dependencies` | Índice reconstruível das versões de componentes e subfluxos referenciadas pelo JSON. Gerado na publicação |
| `flow_layouts` | Posições, zoom, grupos visuais e comentários. Mover um bloco preserva o comportamento publicado |
| `runs`, `node_runs` e `node_attempts` | Execução, ocorrências lógicas de cada nó e tentativas físicas, com estado, tempo, custos e referências às evidências |

Uma versão tem somente a extensão compatível com seu tipo. Para subfluxos, vincular a versão do componente ao grafo imutável por referência única. Manter uma única cópia do grafo. As variantes experimentais usam a mesma estrutura de definição, congelada e ligada à versão original sem publicação automática.

Agendamentos, credenciais, autorizações financeiras e progresso pertencem à execução ou ao vínculo de operação. Ao iniciar, registrar a versão efetiva, os dados e o motor utilizados. Uma atualização de template não muda tarefas em andamento.

## Como representar o fluxo

Cada nó tem ID estável dentro do fluxo, versão exata do componente e parâmetros locais. Conexões ligam portas nomeadas. Distinguir dependência de dados de condição de ativação. Identificar as saídas públicas do fluxo e validar o contrato esperado para o tipo. O exemplo reduzido usa os IDs ilustrativos de duas versões da biblioteca.

```json
{
  "schema_version": 1,
  "kind": "strategy",
  "nodes": [
    {"id": "signal", "component_version_id": "trend_v2", "params": {"window": 20}},
    {"id": "manager", "component_version_id": "allocation_v1", "params": {"cap": 0.15}}
  ],
  "edges": [
    {"from": "$input.close_history", "to": "signal.prices"},
    {"from": "signal.direction", "to": "manager.signal"}
  ],
  "outputs": {"proposal": "manager.target"}
}
```

O editor guiado, o editor livre e a criação por prompt produzem o mesmo formato. A bancada usa o mesmo avaliador de contratos. Antes de publicar, o servidor verifica dependências, compatibilidade, caminhos de saída, controles obrigatórios e custo máximo de repetições. Um plano de execução derivado pode ser recalculado por versão do motor.

## Controle de execução

- **Paralelismo.** Liberar nós independentes quando suas entradas estiverem disponíveis. Respeitar limites do worker, cota, memória, orçamento e ordem dos pregões de uma carteira.
- **Condição.** Registrar ramo ativo e ramos ignorados. Uma entrada ausente por erro segue a política de falhas. Um ramo desativado não é uma resposta perdida.
- **Reunião.** Definir se aguarda todos os ramos ativos ou um quórum, prazo e destino de respostas tardias. Congelar os participantes aceitos para reproduzir a decisão.
- **Repetição.** Aceitar um bloco explícito com corpo, estado inicial, condição de saída e limites de rodadas, duração e custo. Rejeitar ciclos livres. Ao atingir o limite, seguir a saída configurada de ausência de acordo ou suspender. A iteração dos pregões pertence ao relógio do experimento.
- **Subfluxo.** Fixar a versão, validar portas, impedir recursão indireta e aplicar as restrições do fluxo pai. Registrar o caminho completo da chamada.
- **Retomada.** Identificar a ocorrência pelo conjunto execução, janela ou pregão, caminho de nós, item e rodada. Uma nova tentativa preserva a ocorrência. Consultar os efeitos confirmados antes de repetir uma chamada, publicar um bloco ou registrar uma operação.

## Prova local sugerida

1. Um pipeline calcula sentimento diário com respostas simuladas e publica a revisão R1. Duas estratégias leem R1 com o mesmo corte temporal. Uma revisão posterior R2 preserva o replay anterior.
2. A estratégia combina análise técnica e sentimento em paralelo. Um ramo condicional é ignorado. O consenso termina sem esperar esse ramo. Testar também uma resposta obrigatória que falha.
3. Com divergência, executar no máximo duas rodadas de debate. Ao esgotar o limite sem acordo, emitir parecer inconclusivo. Conferir o custo e a causa da parada.
4. Interromper o worker após uma publicação e antes de confirmar a etapa. Retomar sem duplicar a revisão ou um lançamento da carteira. Confirmar que a depuração respeita as permissões.
