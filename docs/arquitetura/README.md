# Hedge Fund Lab · produto e arquitetura

**21/12/2026 · Fase de definição.** Este é o ponto de partida da próxima versão no fork. Para saber o que funciona hoje, consulte o [estado da aplicação](../ESTADO_ATUAL.md). As decisões anteriores continuam na [direção do projeto](../DIRECAO_DO_PROJETO.md).

## Onde queremos chegar

Uma pessoa cria uma estratégia, testa versões em condições comparáveis, inspeciona as decisões e escolhe qual versão acompanhar em uma carteira. A mesma estratégia pode gerar uma opinião ou movimentar uma carteira simulada. O usuário mantém o histórico das versões anteriores e consegue explicar como cada resultado foi obtido.

A pergunta central do laboratório é **o que mudou no resultado quando alterei uma regra, um agente ou um parâmetro?**

| Para consultar | Documento |
|---|---|
| O que entra primeiro e como validar | [Primeiro experimento](experimento.md) |
| Como compor estratégias com ou sem IA | [Motor de estratégias](motor.md) |
| Como configurar vários consensos na mesma estratégia | [Consenso por componente](consenso.md) |
| Como combinar regras no nível 2 | [Regras de risco e conflitos](risco.md) |
| Como controlar o consumo de IA e retomar uma simulação | [Orçamentos e políticas](custos.md) |
| Como personalizar e reutilizar agentes, inclusive sua memória | [Biblioteca de agentes](agentes.md) |
| Como configurar um ou vários gestores | [Biblioteca de gestores](gestores.md) |
| Como consolidar, compilar e simular ordens em diferentes mercados | [Execução e arquitetura multiativos](execucao.md) |
| Como selecionar ativos, importar séries e criar indicadores | [Central de Dados](dados.md) |
| Como as partes da plataforma se relacionam | [Modelo de domínio e arquitetura](arquitetura.md) |
| Como usar uma chave própria e adicionar provedores | [Integrações de IA](provedores.md) |
| O que já foi decidido e o que falta resolver | [Registro de decisões](decisoes.md) |

## Quatro níveis de personalização

| Nível | O que a pessoa consegue fazer | Lugar no plano |
|---|---|---|
| 1 · Parâmetros | Ajustar pesos, janelas, critérios de consenso, limites de exposição e regras de compra e venda | Etapa interna |
| 2 · Composição | Configurar componentes, agentes e regras em uma estrutura definida. Criar indicadores por expressões | Etapa interna |
| 3 · Fluxo de decisão | Organizar etapas, conexões e circulação de pareceres no editor visual, inclusive para representar o fluxo do TCC | Obrigatório antes do lançamento |
| 4 · Programação | Escrever indicadores e estratégias próprios em ambiente isolado | Planejado para depois. Linguagem e modelo de execução em aberto |

Criar uma estratégia por texto é uma forma de preencher o mesmo modelo. Por exemplo, “adicione dois analistas e exija quatro votos favoráveis” deve produzir um rascunho que a pessoa possa conferir. A criação por prompt ainda precisa ser priorizada.

## Ordem de trabalho

1. **Agora** — fechar o primeiro experimento, seus requisitos e as regras de composição. A [DP-43](decisoes.md) delimita a composição. Reservar a organização dos fluxos para o nível 3. A [DP-44](consenso.md) define a personalização do consenso. A [DP-45](experimento.md) prevê reprocessamento seletivo por agente. As DP-46 a DP-48 definem experimentos, modos e custos. A [DP-49](agentes.md) define a biblioteca de agentes. A [DP-50](gestores.md) define a biblioteca de gestores. As [DP-51 e DP-52](execucao.md) estabelecem o processo de execução e a arquitetura multiativos, começando por ações da B3. As [DP-53 e DP-54](dados.md) definem a Central de Dados e os indicadores por expressões. Próxima discussão sugerida sobre [métricas e comparação em Q11](decisoes.md).
2. **Desenho técnico** — detalhar domínio, permissões, limites de custo, sequência de execução e histórico. Depois desenhar o banco, os contratos de API e a migração.
3. **Validação interna** — provar os níveis 1 e 2 em uma estrutura fixa de teste, inicialmente com dados controlados e respostas simuladas. Integrar o Gemini com credenciais individuais se a proposta for aprovada.
4. **Acompanhamento** — vincular versões a carteiras, agendar ciclos e disponibilizar resultados persistidos. Preservar a consulta de replays. Planejar a interface depois de validar o motor.
5. **Nível 3 antes do lançamento** — desenhar o editor visual e a execução dos fluxos. Usar o fluxo do TCC como caso de referência. Definir os critérios de aceite, implementar e validar esse nível antes de lançar a plataforma.
6. **Expansão** — ampliar ativos, provedores e ferramentas de criação. A programação isolada do nível 4 permanece no plano, sem data definida.

Execução de ordens reais, oferta comercial e cobrança dos usuários exigem decisões próprias. O ciclo atual, os custos já autorizados e os arquivos históricos permanecem sob as regras existentes.

## Como manter esta documentação

A cada conversa que mudar escopo, registrar a decisão com data e motivo em [decisões](decisoes.md). Atualizar o documento afetado e o [roadmap](../ROADMAP.md) se a prioridade mudar. Uma hipótese permanece em aberto até ser confirmada. Quando houver implementação, registrar a versão, os testes e os limites em [estado atual](../ESTADO_ATUAL.md). Manter o histórico de decisões substituídas.
