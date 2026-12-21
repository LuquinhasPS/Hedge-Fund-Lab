# Orquestração visual de estratégias

[Plano do laboratório](README.md) · [DP-57](decisoes.md) · 21/12/2026

[Proposta de persistência e execução compartilhada de fluxos](modelo-fluxos.md) · Q24

## Escopo de lançamento

O nível 3 inclui o editor de fluxo livre, validações obrigatórias, subfluxos reutilizáveis, depuração visual e criação e edição por prompt. O usuário escolhe a ordem das etapas, as conexões e os caminhos de decisão. A plataforma verifica os contratos e protege os limites de execução. O nível 4 permanece reservado à programação de componentes próprios.

## Editor e componentes

Em uma área de trabalho expansível, o usuário arrasta componentes da biblioteca, configura cada nó e conecta as saídas às entradas compatíveis. Pode montar sequências, ramos paralelos, condições, pontos de reunião, esperas e repetições limitadas.

| Grupo | Exemplos de nós |
|---|---|
| Início | Execução manual, agendamento, evento de mercado |
| Dados e transformação | Universo, série, indicador, filtro, expressão, agregação, ordenação |
| Análise e memória | Agentes, especialistas, consulta e atualização de contexto |
| Decisão e controle | Consenso, condição, espera, reunião de ramos, repetição e mediação de debate |
| Alocação e proteção | Gestores, consolidadores, regras de risco, limites e vetos |
| Execução e saída | Compilador, validação final, simulador, registros, resultados e alertas |

### Caso de referência do TCC

```mermaid
flowchart TD
    D[Dados e indicadores] --> A[Cinco analistas em paralelo]
    A --> C[Consenso]
    C --> R[Parecer do analista de risco]
    R --> G[Gestor]
    G --> K[Compilador]
    K --> V[Validação obrigatória da cesta]
    V -->|Plano aprovado e simulação autorizada| S[Execução simulada]
    V -->|Bloqueio| B[Registrar motivo]
    S --> L[Motor contábil]
```

O diagrama ilustra um caminho possível. Uma estratégia matemática pode chegar ao compilador sem IA. Uma estratégia consultiva pode terminar em relatório. Em um debate, o mediador encerra ao atingir consenso ou aplica a política de impasse ao esgotar rodadas, tempo ou orçamento.

## Validações obrigatórias

- **Compatibilidade.** Aplicar os [contratos extensíveis da DP-65](contratos.md) também às referências em expressões. Declarar tipos de entrada e saída, quantidade de entradas e campos obrigatórios. Uma série numérica pode alimentar um analista. Para ligar essa série a um consenso que espera pareceres, o editor deve indicar qual informação falta.
- **Integridade do fluxo.** Identificar nós desconectados, dependências ausentes, ramos sem saída e ciclos sem condição de parada. Uma reunião de ramos deve distinguir uma resposta ausente de um caminho ignorado por condição.
- **Limites de execução.** Exigir limites de rodadas, tempo e orçamento para debates e repetições. Aplicar as [políticas de custos](custos.md) também aos subfluxos, às tentativas adicionais e aos testes que usem inferência.
- **Segurança e dados.** Verificar permissões, isolamento da memória e disponibilidade dos dados no instante simulado. Proteger credenciais e dados privados ao exibir entradas, saídas e diagnósticos.
- **Risco e contabilidade.** Todo caminho que possa alterar posições deve passar pelos controles obrigatórios da [execução simulada](execucao.md). Um parecer de risco opcional não substitui a validação final. Verificar novamente as condições dependentes de saldo, preço e autorização no momento de executar.

## Subfluxos reutilizáveis

Selecionar nós, agrupar, dar nome, definir entradas, saídas e parâmetros expostos e salvar uma versão na biblioteca. Por exemplo, um comitê técnico pode receber indicadores, consultar cinco agentes e devolver um parecer consolidado. Duas estratégias podem usar a mesma versão com parâmetros distintos.

O desenho proposto fixa a versão usada por cada estratégia, permite inspecionar as etapas internas e verifica dependências circulares entre subfluxos antes da publicação. Atualizar um comitê deve preservar a reprodução dos experimentos anteriores.

## Depuração visual

Exibir por nó os estados aguardando, executando, concluído, com alerta, falhou, ignorado por condição, resultado reutilizado e pausado. Usar texto e ícones além da cor. Ao selecionar um nó, mostrar entradas autorizadas, prompt efetivo quando aplicável, resposta, saídas, tempo, tokens, custos, falhas e tentativas.

Permitir testar um nó, um trecho ou o fluxo inteiro com entradas compatíveis, inclusive [respostas gravadas](experimento.md). Identificar a origem de cada resultado. Como critério de isolamento, um teste parcial deve usar estado separado da carteira acompanhada e indicar chamadas pagas antes de executá-las.

## Criação e edição por prompt

> Crie três analistas técnicos e dois fundamentalistas. Dê 60% de peso ao grupo técnico. Quando a volatilidade passar de 35%, limite a exposição a 50%. Use pesos iguais e rebalanceamento semanal.

O editor gera um rascunho visual editável. Evidenciar os parâmetros assumidos e pedir definição dos que faltam, como a janela da volatilidade. Ao receber “troque o gestor por um de mínima variância”, apresentar a alteração para revisão e preservar a versão publicada. Aplicar as mesmas validações do editor manual. Gerar o rascunho não autoriza executar a estratégia, agendar ciclos ou movimentar uma carteira.

## Critérios de aceite propostos

1. Montar o fluxo de referência com respostas simuladas e acompanhar a origem de cada decisão até o lançamento contábil.
2. Rejeitar uma tentativa de contornar a validação final, inclusive dentro de um subfluxo ou de uma alteração gerada por prompt.
3. Executar uma condição com um ramo ignorado sem bloquear a reunião dos resultados. Encerrar um debate sem acordo dentro dos limites configurados.
4. Reutilizar o comitê técnico em duas estratégias e atualizar somente uma delas. Reproduzir a outra com as versões originais.
5. Inspecionar e testar apenas um agente com resposta gravada, sem nova cobrança ou alteração da carteira.
6. Gerar uma estratégia por texto, editar um parâmetro visualmente e validar o rascunho antes de publicá-lo.

## Compartilhamento e permissões

A [DP-58](workspaces.md) define o compartilhamento de fluxos e subfluxos. Restringir a inspeção de entradas, prompts e respostas conforme as permissões de cada componente, inclusive em testes parciais, cópias e exportações. Validar a autorização para gastar antes de chamadas pagas.
