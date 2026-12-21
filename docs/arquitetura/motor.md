# Motor de estratégias · composição no nível 2

[Plano](README.md) · [Decisão DP-40](decisoes.md) · 21/12/2026

**Decidido por Lucas.** O nível 2 inclui estratégias sem IA, um agente que decide sozinho e grupos de analistas com ou sem consenso intermediário. Os controles obrigatórios de risco e execução valem para todas. O desenho técnico abaixo é uma proposta para implementar essa liberdade.

## Um motor para quatro caminhos

Cada versão declara quem decide e qual resultado entrega. O laboratório monta o caminho ao validar a versão. No nível 2, a pessoa escolhe componentes e preenche parâmetros em um formulário. Desenhar conexões livremente fica para o nível 3.

| Composição | Quem decide | Como chegar à proposta |
|---|---|---|
| Regra matemática, como SMA | A regra produz sinais de compra, venda ou manutenção | Uma política de alocação calcula quantidades usando a carteira e os preços permitidos |
| Agente único | Um agente recebe os dados autorizados e a carteira | Se já fornece quantidades, seguir para validação. Se fornece só sinais, selecionar uma política de alocação |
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
    U -->|Quantidades| I[Proposta padronizada]
    G --> I
    P --> I
    I --> K[Compilação e controles obrigatórios]
    K -->|Consultivo| O[Exibir parecer e proposta]
    K -->|Simulação autorizada| E[Revalidar e registrar execução]
    K -->|Bloqueio| B[Registrar motivo]
```

As setas apresentam alternativas. Uma execução percorre apenas o caminho selecionado na versão. Para um experimento de comparação, cada versão recebe um contexto isolado.

## Contratos mínimos propostos

| Entrada ou saída | O que precisa informar | Responsabilidade |
|---|---|---|
| Contexto | Instante de decisão, dados disponíveis até esse instante, ativos, posições, caixa, revisão da carteira e versão da estratégia | O motor prepara uma visão consistente e dá a cada componente somente os dados permitidos |
| Parecer | Autor, ativo, posição sugerida, justificativa e estado da análise | Distinguir divergência, abstenção, falha e ausência de resposta |
| Sinal | Ativo, direção e referência temporal | Informar a direção. A política de alocação decide o tamanho quando necessário |
| Proposta | Ações por ativo, lado, quantidade, justificativa e referências às evidências | Expressar a intenção antes de custos, arredondamentos e controles finais |
| Plano validado | Quantidades finais, preço de referência, custo estimado, limites aplicados, motivos e validade | Compilar a cesta e verificar o efeito conjunto sobre a carteira |
| Resultado | Estado, horário, preços efetivos, custos, identificadores de eventos ou motivo da ausência de execução | Permitir conciliação, comparação e replay |

**Exemplo de compatibilidade.** Um analista que devolve apenas “comprar” precisa de uma etapa que determine quanto comprar. Se ela faltar, o editor impede a publicação e indica como completar a composição. Um agente que já entrega quantidades pode ir direto ao compilador. Duas fontes que decidem sobre o mesmo ativo precisam de uma regra explícita para resolver conflitos.

## Como executar uma versão

1. **Publicar.** Conferir tipos de entrada e saída, parâmetros, etapas obrigatórias e compatibilidade entre componentes. Salvar versões dos componentes e valores efetivos. Um fluxo sem IA dispensa provedor, chave e orçamento de inferência.
2. **Preparar.** Identificar a execução, o modo, o instante de corte e a revisão da carteira. Resolver dependências de dados e autorizações. Uma simulação histórica recebe o relógio do experimento.
3. **Decidir.** Executar componentes independentes sobre o mesmo contexto. Só chamar um gestor ou agregador depois de aplicar a política de falhas da versão. Preservar cada parecer recebido.
4. **Compilar e validar.** Checar ativos, quantidades, preços, custos, posições, caixa e exposição combinada. Aplicar os limites da plataforma, da carteira e da estratégia. A estratégia só pode restringir os limites externos. Registrar proposta original, plano final e diferenças.
5. **Encaminhar.** Em modo consultivo, mostrar o resultado sem alterar a carteira. Em simulação autorizada, aguardar o preço elegível e revalidar saldo, custos, limites e revisão da carteira. Se o contexto ficou inválido, interromper e registrar o motivo. Não há conexão a corretoras nesta entrega.
6. **Registrar.** Usar uma identificação estável por execução e etapa para evitar lançamentos duplicados em retomadas. Uma nova repetição recebe outro identificador. Separar “manter posição”, “falhou”, “bloqueado” e “aguardando preço”. Consultar o replay não chama o provedor.

**Exemplo de risco.** Com patrimônio de R$ 10.000 e exposição de R$ 7.000, duas compras de R$ 700 parecem válidas isoladamente sob um teto de 80%. Juntas, levariam a exposição a 84%, antes de custos. O motor precisa avaliar a cesta inteira. A DP-41 permite combinar regras no nível 2. A [proposta de resolução de conflitos](risco.md) calcula a distribuição dessa cesta. Rejeitar, reduzir ou priorizar ordens continua em [Q2](decisoes.md).

## O que reaproveitar do sistema atual

| Código em 702bcd9 | Como usar no desenho |
|---|---|
| [rule_portfolios.py](../../dashboard/rule_portfolios.py) · signal_data e trades_for | Preservar a separação entre sinal e quantidade. Usar a SMA como primeiro teste de equivalência, incluindo o caixa reservado por ativo |
| [wallet_manager_api.py](../../dashboard/wallet_manager_api.py) · compile_proposal | Separar as checagens comuns da exigência atual de concordância com parecer e veredito de risco. Manter essa exigência nas versões que a usam |
| [daily_cycle.py](../../dashboard/daily_cycle.py) · cycle | Conservar o controle de ordens pendentes. Trocar a sequência fixa de analistas e gestor pela composição publicada quando o novo motor estiver validado |

## Primeira prova do motor

Usar uma mesma carteira fictícia, dados fixos e quatro composições da tabela. Configurar as quatro para chegar à mesma proposta. Conferir se o plano validado, os custos e o saldo simulado coincidem, mantendo a origem de cada decisão. Usar respostas simuladas para a IA.

Repetir com a cesta acima do limite, uma falha de analista, mudança da carteira antes da execução e retomada duplicada. Verificar que nenhuma composição burla os controles. Rodar a regra sem chaves e conferir que o caminho sem consenso entrega os pareceres originais ao gestor. Só então discutir a migração do ciclo diário.
