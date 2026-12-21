# Motor de estratégias · composição e fluxo de decisão

[Plano](README.md) · [Decisões DP-40 e DP-43](decisoes.md) · 21/12/2026

O [motor de fluxos compartilhado](pipelines.md) atende pipelines, estratégias e experimentos (DP-67). Este documento detalha o processamento das estratégias.

**DP-43 · Fronteira entre níveis.** No nível 2, o usuário escolhe e configura os componentes disponíveis dentro de uma estrutura definida. No nível 3, decide como eles se conectam, em que ordem trabalham e quem recebe cada resultado. Essa distinção vale mesmo que a configuração seja feita por formulário. O nível 3 deve estar pronto antes do lançamento.

| Exemplo | Nível |
|---|---|
| Alterar o percentual de consenso em uma etapa existente | 1 · Parâmetros |
| Adicionar dois analistas ao mesmo grupo e configurar suas regras | 2 · Composição |
| Configurar vários [consensos independentes](consenso.md) na mesma estratégia | 2 · Composição |
| Encaminhar pareceres diretamente ao gestor ou intercalar uma votação | 3 · Fluxo |
| Recriar a sequência de analistas, consenso, risco, gestor e compilador do TCC | 3 · Fluxo |

A [DP-57](fluxos.md) inclui fluxos livres com ramos paralelos, condições, sequências e debates limitados no nível 3 desde o lançamento. Os controles obrigatórios de risco e execução valem em qualquer fluxo.

## Um motor para quatro caminhos

A tabela e o diagrama descrevem caminhos que o motor deve comportar. Durante os testes internos, a equipe pode fornecer estruturas fixas. A criação e a alteração desses caminhos pelo usuário pertencem ao nível 3.

| Composição | Quem decide | Como chegar à proposta |
|---|---|---|
| Regra matemática, como SMA | A regra produz sinais de compra, venda ou manutenção | Uma política de alocação calcula quantidades usando a carteira e os preços permitidos |
| Agente único | Um agente recebe os dados autorizados e a carteira | Se já fornece uma alocação, seguir para validação. Se fornece só sinais, selecionar uma política de alocação |
| Três analistas e um gestor | O gestor recebe os três pareceres identificados, inclusive divergências | O gestor propõe a cesta diretamente, sem votação intermediária |
| Comitê com consenso | O agregador combina votos segundo a política configurada | Um gestor ou uma regra determinística transforma o resultado em proposta |

Um gestor pode ser determinístico. Um agente de risco pode emitir um parecer opcional. A validação financeira obrigatória continua independente desses componentes.

```mermaid
flowchart TD
    V[Versão publicada e contexto do pregão] --> R[Regra matemática]
    V --> U[Agente único]
    V --> A[Analistas independentes]
    A --> G[Gestor]
    A --> C[Consenso opcional]
    C --> G
    C --> P[Política de alocação]
    R --> P
    U -->|Sinais| P
    U -->|Alocação| I[Proposta padronizada]
    G --> I
    P --> I
    I --> K[Compilação e controles obrigatórios]
    K -->|Consultivo| O[Exibir parecer e proposta]
    K -->|Simulação autorizada| E[Revalidar e registrar execução]
    K -->|Bloqueio| B[Registrar motivo]
```

As setas apresentam alternativas. Uma execução percorre apenas o caminho selecionado na versão. Para um experimento de comparação, cada versão recebe um contexto isolado.

## Contratos extensíveis · DP-65

Os [contratos dos componentes](contratos.md) permitem usar saídas compatíveis como variáveis. A tabela propõe os campos básicos de cada etapa.

| Entrada ou saída | O que precisa informar | Responsabilidade |
|---|---|---|
| Contexto | Instante de decisão, dados disponíveis até esse instante, ativos, posições, caixa, revisão da carteira e versão da estratégia | O motor prepara uma visão consistente e dá a cada componente somente os dados permitidos |
| Parecer | Autor, ativo, posição sugerida, justificativa e estado da análise | Distinguir divergência, abstenção, falha e ausência de resposta |
| Sinal | Ativo, direção e referência temporal | Informar a direção. A política de alocação decide o tamanho quando necessário |
| Proposta | Ativo, gestor de origem, base de capital, peso-alvo ou movimento por quantidade ou valor, lado quando aplicável, justificativa e evidências | Expressar a intenção antes de custos, arredondamentos e controles finais |
| Plano validado | Quantidades finais, preço de referência, custo estimado, limites aplicados, motivos e validade | Compilar a cesta e verificar o efeito conjunto sobre a carteira |
| Resultado | Estado, horário, preços efetivos, custos, identificadores de eventos ou motivo da ausência de execução | Permitir conciliação, comparação e replay |

**Exemplo de compatibilidade.** Um analista que devolve apenas “comprar” precisa de uma etapa que determine quanto comprar. Se ela faltar, o editor impede a publicação e indica como completar a composição. Um agente que já entrega quantidades pode ir direto ao compilador. Com [vários gestores](gestores.md), consolidar as propostas antes de compilar ordens. A [DP-51](execucao.md) detalha as alternativas para ativos em comum e o tratamento das ordens.

## Como executar uma versão

1. **Publicar.** Conferir tipos de entrada e saída, parâmetros, etapas obrigatórias e compatibilidade entre componentes. Salvar versões dos componentes e valores efetivos. Um fluxo sem IA dispensa provedor, chave e orçamento de inferência.
2. **Preparar.** Identificar a execução, o modo, o instante de corte e a revisão da carteira. Resolver dependências de dados e autorizações. Uma simulação histórica recebe o relógio do experimento.
3. **Decidir.** Executar componentes independentes sobre o mesmo contexto. Só chamar um gestor ou agregador depois de aplicar a política de falhas da versão. Preservar cada parecer recebido.
4. **Compilar e validar.** Checar ativos, quantidades, preços, custos, posições, caixa e exposição combinada. Aplicar os limites da plataforma, da carteira e da estratégia. A estratégia só pode restringir os limites externos. Registrar proposta original, plano final e diferenças.
5. **Encaminhar.** Em modo consultivo, mostrar o resultado sem alterar a carteira. Em simulação autorizada, aguardar o preço elegível e revalidar saldo, custos, limites e revisão da carteira. Se o contexto ficou inválido, interromper e registrar o motivo. Não há conexão a corretoras nesta entrega.
6. **Registrar.** Usar uma identificação estável por execução e etapa para evitar lançamentos duplicados em retomadas. Uma nova repetição recebe outro identificador. Separar “manter posição”, “falhou”, “bloqueado” e “aguardando preço”. Consultar o replay não chama o provedor.

**Exemplo de risco.** Com patrimônio de R$ 10.000 e exposição de R$ 7.000, duas compras de R$ 700 parecem válidas isoladamente sob um teto de 80%. Juntas, levariam a exposição a 84%, antes de custos. O motor precisa avaliar a cesta inteira. A DP-41 permite combinar regras no nível 2. A [DP-42](risco.md) permite configurar por regra a resolução dessa disputa e o reenquadramento de uma carteira que já excedeu o limite.

## O que reaproveitar do sistema atual

| Código em 702bcd9 | Como usar no desenho |
|---|---|
| [rule_portfolios.py](../../dashboard/rule_portfolios.py) · signal_data e trades_for | Preservar a separação entre sinal e quantidade. Usar a SMA como primeiro teste de equivalência, incluindo o caixa reservado por ativo |
| [wallet_manager_api.py](../../dashboard/wallet_manager_api.py) · compile_proposal | Separar as checagens comuns da exigência atual de concordância com parecer e veredito de risco. Manter essa exigência nas versões que a usam |
| [daily_cycle.py](../../dashboard/daily_cycle.py) · cycle | Conservar o controle de ordens pendentes. Trocar a sequência fixa de analistas e gestor pela composição publicada quando o novo motor estiver validado |

## Primeira prova do motor

Usar uma mesma carteira fictícia, dados fixos e quatro composições da tabela. Configurar as quatro para chegar à mesma proposta. Conferir se o plano validado, os custos e o saldo simulado coincidem, mantendo a origem de cada decisão. Usar respostas simuladas para a IA.

Repetir com a cesta acima do limite, uma falha de analista, mudança da carteira antes da execução e retomada duplicada. Verificar que nenhuma composição burla os controles. Rodar a regra sem chaves e conferir que o caminho sem consenso entrega os pareceres originais ao gestor. Só então discutir a migração do ciclo diário.
