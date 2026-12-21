# Como representar uma estratégia publicada

[Plano](README.md) · [Backend](backend.md) · [DP-63 e Q8](decisoes.md)

A DP-63 aprova a combinação de dados relacionais com uma composição imutável em JSON. Os nomes, campos e regras de publicação abaixo são uma proposta para Q8.

## Quem guarda cada informação

| Registro sugerido | Responsabilidade |
|---|---|
| `strategies` | Identidade estável, nome, workspace e proprietário |
| `strategy_drafts` | Composição editável, versão de origem e revisão para detectar edições concorrentes. Guardar o layout visual separado da lógica |
| `components` e `component_versions` | Biblioteca de agentes, indicadores, regras, consensos, gestores e subfluxos. Cada versão fixa comportamento, parâmetros permitidos, entradas e saídas |
| `strategy_versions` | Número da versão por estratégia, autor, data, versão de origem e JSON publicado com parâmetros efetivos e referências exatas |
| `strategy_dependencies` | Índice derivado do JSON para descobrir quem usa cada versão de componente, inclusive dentro de subfluxos |
| `runs` | Execução concreta com versão da estratégia, dados, ativos, período, custos, versão do motor e referências às evidências |

A composição publicada é a fonte de verdade para o motor. Gerar o índice de dependências na mesma transação e impedir sua edição manual. Preservar versões referenciadas mesmo quando o item da biblioteca for arquivado. Revalidar acesso e orçamento a cada execução. Uma versão fixada não concede autorização permanente.

## Um formato para os três níveis de lançamento

O nível 1 expõe parâmetros selecionados. O nível 2 permite escolher componentes dentro de etapas conhecidas. O nível 3 permite montar as conexões e subfluxos. Os três editores e a criação por prompt produzem um rascunho no mesmo formato. No nível 2, o sistema gera as conexões. O servidor valida as operações permitidas pelo nível e pelo perfil.

Exemplo ilustrativo de nível 2 para um único ativo. A regra calcula duas médias e propõe exposição de 10% quando a média curta supera a longa, ou zero caso contrário. O último nó limita a exposição. A validação obrigatória da plataforma e da carteira continua externa ao grafo.

```json
{
  "schema_version": 1,
  "nodes": [
    {
      "id": "trend",
      "component_version_id": "sma_target_v2",
      "params": {"fast": 20, "slow": 50, "above": 0.10, "otherwise": 0}
    },
    {
      "id": "limit",
      "component_version_id": "exposure_cap_v1",
      "params": {"max_weight": 0.10}
    }
  ],
  "edges": [
    {"from": "$input.close_history", "to": "trend.prices"},
    {"from": "trend.target", "to": "limit.proposal"}
  ],
  "output": "limit.adjusted_target"
}
```

O identificador de um nó distingue cada uso dentro do fluxo. O identificador da versão aponta para a definição compartilhada. No exemplo, 1 identifica o formato do documento, v2 identifica a regra e a versão da estratégia fica no registro relacional. As três numerações evoluem separadamente.

## Exemplo com agentes

Na versão 4 de Agentes Financeiros do Lucas, dois agentes alimentam um consenso que entrega o parecer ao gestor. O mesmo agente pode participar de outra estratégia com pesos diferentes. O prompt pertence à versão do agente. O peso pertence à participação no consenso. As entradas da memória e as respostas pertencem à execução. O fluxo guarda requisitos de conexão, sem chaves de API.

Se o analista técnico evoluir da versão 2 para a 3, listar as estratégias afetadas e oferecer uma atualização em rascunho. Comparar as duas versões sobre a mesma série. Publicar a versão 5 da estratégia preserva a versão 4 e os vínculos existentes. Propor a troca de versão da carteira separadamente, com data de vigência.

## Publicação e testes de aceitação

1. Verificar a revisão do rascunho, permissões e dependências transitivas. Resolver padrões e versões exatas. Rejeitar referências flutuantes e ciclos entre subfluxos.
2. Validar parâmetros, tipos das portas, caminhos de saída e [regras do fluxo](fluxos.md). Uma saída de voto precisa passar por uma etapa de alocação antes de virar uma proposta de carteira.
3. Gravar versão e dependências atomicamente. Mudanças futuras de formato devem preservar o documento original. O motor recebe a composição resolvida em memória, sem consultar tabelas diretamente.
4. Rodar o exemplo com séries crescentes e decrescentes após o aquecimento e conferir os alvos de 10% e zero. Rejeitar janela curta maior que a longa e saída inexistente. Verificar que mover um bloco visual não altera a decisão.
5. Confirmar que editar o agente não altera o replay anterior. Reabrir o replay consulta evidências gravadas. Repetir uma chamada de IA pode produzir outra resposta, mesmo com a mesma configuração.

## Decisão pendente

Quais parâmetros podem variar em experimentos sem publicar uma nova versão? Sugiro permitir apenas parâmetros declarados como ajustáveis, com tipo, unidade e limites. Guardar cada combinação efetiva na execução. Para adotar a combinação em carteira, publicá-la como versão e criar o vínculo explicitamente.
