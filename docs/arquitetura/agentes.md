# Biblioteca de agentes

[Plano do laboratório](README.md) · [DP-49](decisoes.md) · 21/12/2026

## Decisão de produto

O usuário poderá criar um agente uma vez, publicar versões e reutilizar a mesma versão em várias estratégias. Cada estratégia define o papel desse agente e escolhe explicitamente quando migrar para uma versão nova. O painel individual permite comparar desempenho, custo e contribuição de cada versão.

**Exemplo.** A estratégia A usa o Analista Técnico v1 com peso de 30%. A estratégia B usa a mesma versão com peso de 10% e veto apenas para compras. Lucas altera o prompt e publica a v2. Ele pode testar a v2 em uma cópia de A sem alterar B, a versão anterior de A ou os replays existentes.

## Onde cada configuração fica

| Escopo | Configurações |
|---|---|
| Identidade na biblioteca | Nome, descrição, categoria, especialidade, proprietário e visibilidade |
| Versão do agente | Provedor, modelo, temperatura, limite de tokens de saída, tempo máximo de resposta, tentativas adicionais e modelo alternativo compatível |
| Instruções da versão | Prompt editável, versão do modelo de prompt da biblioteca e variáveis disponíveis |
| Dados e resposta da versão | Entradas permitidas, política de memória, formato de saída e campos personalizados |
| Participação na estratégia | Versão escolhida, peso, prioridade, obrigatoriedade, confiança mínima, veto por operação e estado ativo ou inativo |
| Fluxo de nível 3 | Origem dos pareceres, conexão com um ou mais consensos e destino da resposta |

Os parâmetros exibidos dependem do modelo. A execução usa a [conexão autorizada](provedores.md) e respeita o [orçamento](custos.md). A biblioteca não transporta chaves. No nível 2, os parâmetros de participação valem dentro da estrutura disponível. A DP-43 reserva a alteração das conexões ao nível 3.

## Entradas, prompts e respostas

O usuário escolhe o que o agente pode consultar entre preços, indicadores, fundamentos, saldo, posições, operações, pareceres de outros agentes e notícias, conforme a disponibilidade dessas fontes. A seleção de uma categoria não garante que a plataforma já tenha a fonte integrada.

Exemplo de instrução reutilizável para um agente sem acesso à carteira.

> Analise {{ticker}} na data {{date}} usando {{close}}, {{rsi_14}} e {{sma_50}}. Informe sua decisão, confiança e as evidências usadas.

Oferecer formatos de saída predefinidos com campos adicionais. Um analista pode entregar ativo, decisão, confiança, justificativa e evidências. Um avaliador de risco pode entregar aprovação, limite de alocação e motivo. Validar a presença e o tipo dos campos exigidos pelo componente seguinte. Uma resposta inválida deve ficar identificada como falha.

## Memória

| Modalidade | Contexto disponível |
|---|---|
| Sem memória | Apenas as entradas da análise atual |
| Curta | As últimas N análises elegíveis |
| Por período | Análises de uma janela configurada, por exemplo 30 dias |
| Da execução | Histórico elegível desde o início da execução |
| Resumida | Síntese identificada das análises elegíveis, com referência às originais |

**Isolamento.** Compartilhar a definição do agente preserva a separação das memórias. Cada participação usa apenas o histórico autorizado do respectivo usuário, estratégia, carteira e execução. Em uma simulação, o corte temporal vale também para resumos. Uma análise de quarta-feira não pode entrar em uma decisão de segunda-feira.

**Histórico compartilhável.** A [DP-66](historico.md) permite publicar uma série de saídas com acesso controlado. A memória do agente continua isolada.

**Reprocessamento.** Se o parecer de segunda mudar, verificar as próximas chamadas que o usaram diretamente ou por meio de um resumo. Mesmo com o mesmo ativo, prompt e preço, a memória pode ter mudado. Aplicar a [DP-45](experimento.md) e informar o impacto estimado antes de autorizar gastos adicionais. Uma pausa preserva o contexto da execução. Uma repetição independente começa sem o histórico de outra tentativa.

## Painel individual

- **Resultados** — acerto por horizonte temporal, retorno posterior às recomendações e frequência de compra, venda e manutenção.
- **Confiança** — distribuição dos níveis de confiança e comparação com os resultados observados por faixa.
- **Operação** — tokens, custo por análise, tempo de resposta e taxa de falhas. Distinguir chamadas novas de respostas reutilizadas.
- **Contribuição** — concordância com outros agentes e comparação de execuções equivalentes com e sem o agente. Exibir diferenças de composição e de pesos que possam influenciar o resultado.

Permitir separar os resultados por versão, estratégia e período. Os horizontes de avaliação e a regra de acerto de cada tipo de parecer ainda precisam ser definidos.

## Cenários de validação propostos

1. Alterar o peso do agente em A e conferir que B mantém seu peso e seu veto.
2. Publicar uma nova versão de um prompt da biblioteca e reproduzir a execução antiga com as instruções originais.
3. Bloquear na validação um prompt que pede saldo quando a entrada foi desativada. Conferir que o resumo da memória também respeita essa restrição.
4. Comparar duas repetições isoladas e retomar uma delas. Só a retomada recupera a memória daquela execução.
5. Alterar um parecer usado em um resumo. Identificar as chamadas afetadas e preservar as respostas independentes.

## Decisões pendentes

A [DP-50](gestores.md) permite configurar o tratamento de pareceres parciais. Falta detalhar os prazos e a resposta tardia, a continuidade da memória entre pregões de uma carteira agendada e o tratamento de uma troca de versão.
