# Hedge Fund Lab · produto e arquitetura

**21/12/2026 · Fase de definição.** Este é o ponto de partida da próxima versão no fork. Para saber o que funciona hoje, consulte o [estado da aplicação](../ESTADO_ATUAL.md). As decisões anteriores continuam na [direção do projeto](../DIRECAO_DO_PROJETO.md).

## Onde queremos chegar

Uma pessoa cria uma estratégia, testa versões em condições comparáveis, inspeciona as decisões e escolhe qual versão acompanhar em uma carteira. A mesma estratégia pode gerar uma opinião ou movimentar uma carteira simulada. O usuário mantém o histórico das versões anteriores e consegue explicar como cada resultado foi obtido.

A pergunta central do laboratório é **o que mudou no resultado quando alterei uma regra, um agente ou um parâmetro?**

| Para consultar | Documento |
|---|---|
| O que entra primeiro e como validar | [Primeiro experimento](experimento.md) |
| Como vincular acessos e modelar usuários | [Identidade e propriedade](identidade.md) |
| Como combinar perfis e exceções | [Permissões granulares](permissoes.md) |
| Como autorizar consumo de IA | [Conexões, credenciais e reservas](consumo-ia.md) |
| Como representar séries e revisões | [Modelo da Central de Dados](modelo-dados.md) |
| Como criar indicadores e fórmulas | [Biblioteca e construtor](indicadores.md) |
| Como coordenar tarefas | [Central de Execuções](central.md) |
| Quais tecnologias avaliar | [Stack proposta](stack.md) |
| Como automatizar fontes de dados | [Pipelines e motor compartilhado](pipelines.md) |
| Como reutilizar históricos entre estratégias | [Histórico de variáveis](historico.md) |
| Como usar saídas como variáveis | [Contratos dos componentes](contratos.md) |
| Como compor estratégias com ou sem IA | [Motor de estratégias](motor.md) |
| Como configurar vários consensos na mesma estratégia | [Consenso por componente](consenso.md) |
| Como combinar regras no nível 2 | [Regras de risco e conflitos](risco.md) |
| Como controlar o consumo de IA e retomar uma simulação | [Orçamentos e políticas](custos.md) |
| Como personalizar e reutilizar agentes, inclusive sua memória | [Biblioteca de agentes](agentes.md) |
| Como configurar um ou vários gestores | [Biblioteca de gestores](gestores.md) |
| Como consolidar, compilar e simular ordens em diferentes mercados | [Execução e arquitetura multiativos](execucao.md) |
| Como selecionar ativos, importar séries e criar indicadores | [Central de Dados](dados.md) |
| Como comparar resultados e selecionar configurações | [Desempenho e otimização](desempenho.md) |
| Como montar, testar e criar fluxos por prompt | [Orquestração visual de nível 3](fluxos.md) |
| Quem pode acessar, compartilhar e executar recursos | [Workspaces e permissões](workspaces.md) |
| Como as partes da plataforma se relacionam | [Modelo de domínio e arquitetura](arquitetura.md) |
| Como usar credenciais, contingências e notificações | [Central de Conexões](provedores.md) |
| Como separar a API e o motor e testar a migração | [Proposta técnica em discussão](tecnica.md) |
| O que já foi decidido e o que falta resolver | [Registro de decisões](decisoes.md) |

## Quatro níveis de personalização

| Nível | O que a pessoa consegue fazer | Lugar no plano |
|---|---|---|
| 1 · Parâmetros | Ajustar pesos, janelas, critérios de consenso, limites de exposição e regras de compra e venda | Etapa interna |
| 2 · Composição | Configurar componentes, agentes e regras em uma estrutura definida. Criar indicadores por expressões | Etapa interna |
| 3 · Fluxo de decisão | Organizar etapas, conexões e circulação de pareceres no editor visual, inclusive para representar o fluxo do TCC | Obrigatório antes do lançamento |
| 4 · Programação | Escrever indicadores e estratégias próprios em ambiente isolado | Planejado para depois. Linguagem e modelo de execução em aberto |

Criar uma estratégia por texto é uma forma de preencher o mesmo modelo. Por exemplo, “adicione dois analistas e exija quatro votos favoráveis” deve produzir um rascunho que a pessoa possa conferir. A [DP-57](fluxos.md) inclui criação e edição por prompt no lançamento, com revisão do rascunho e as mesmas validações da montagem manual.

## Ordem de trabalho

1. **Agora** — discutir a [biblioteca de indicadores e o construtor de expressões](indicadores.md) em Q21. A DP-73 aprova as [políticas de fontes](modelo-dados.md). A DP-72 aprova a [autorização híbrida de IA](consumo-ia.md). A DP-71 aprova [perfis e permissões granulares](permissoes.md). A DP-70 define a propriedade por workspace. A DP-69 define os acessos vinculados. A [stack proposta](stack.md) permanece em Q7. A DP-68 define a [Central de Execuções](central.md) e a fila inicial em PostgreSQL. A DP-67 define os [pipelines e o motor compartilhado](pipelines.md). A DP-66 aprova o [histórico híbrido](historico.md). A DP-65 aprova os [contratos extensíveis](contratos.md). A DP-64 permite [variantes experimentais](estrategias.md) sobre a estrutura aprovada em DP-62 e DP-63. DP-60 e DP-61 definem a reconstrução em repositório novo com [Docker Compose e armazenamento local](tecnica.md).
2. **Desenho técnico** — detalhar domínio, permissões, limites de custo, sequência de execução e histórico. Depois desenhar o banco, os contratos de API e eventuais importações (Q6).
3. **Validação interna** — provar os níveis 1 e 2 em uma estrutura fixa de teste, inicialmente com dados controlados e respostas simuladas. Validar as autorizações de conexão com credenciais fictícias antes dos testes de integração com Gemini.
4. **Acompanhamento** — vincular versões a carteiras, agendar ciclos e disponibilizar resultados persistidos. Preservar a consulta de replays. Planejar a interface depois de validar o motor.
5. **Requisitos de lançamento** — validar os [workspaces colaborativos](workspaces.md) e o isolamento entre usuários. Implementar e validar o [editor de fluxo livre](fluxos.md), com subfluxos versionados, depuração visual, criação por prompt e controles obrigatórios. Usar o fluxo do TCC como referência.
6. **Expansão** — ampliar ativos, provedores e ferramentas de criação. A programação isolada do nível 4 permanece no plano, sem data definida.

Execução de ordens reais, oferta comercial e cobrança dos usuários exigem decisões próprias. O ciclo atual, os custos já autorizados e os arquivos históricos permanecem sob as regras existentes.

## Como manter esta documentação

A cada conversa que mudar escopo, registrar a decisão com data e motivo em [decisões](decisoes.md). Atualizar o documento afetado e o [roadmap](../ROADMAP.md) se a prioridade mudar. Uma hipótese permanece em aberto até ser confirmada. Quando houver implementação, registrar a versão, os testes e os limites em [estado atual](../ESTADO_ATUAL.md). Manter o histórico de decisões substituídas.
