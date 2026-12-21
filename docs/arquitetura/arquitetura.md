# Modelo de domínio e arquitetura proposta

[Voltar ao plano](README.md) · **Desenho inicial** · DP-28, DP-34, DP-37 e DP-38

## O que pertence a cada objeto

| Objeto | Responsabilidade | Exemplo |
|---|---|---|
| Estratégia | Identidade, nome, proprietário e linhagem | Agentes Financeiros do Lucas |
| Versão da estratégia | Composição publicada, regras, parâmetros, prompts e versões dos componentes | Sete analistas, consenso de 60% e exposição de até 70% |
| Gestor e participação | A [biblioteca de gestores](gestores.md) oferece métodos de alocação versionados. A estratégia define o capital de cada gestor | Dois gestores propõem pesos sobre parcelas distintas |
| Agente e participação | A [biblioteca](agentes.md) mantém versões reutilizáveis. Cada estratégia fixa a versão do agente e configura a participação | Mesmo analista com pesos diferentes em duas estratégias |
| Componente | Uma capacidade implementada com entradas, saídas e parâmetros definidos | Indicador, agente, regra de risco, gestor ou compilador |
| Experimento | Condições comuns e versões a comparar | Testar A, B e C nos mesmos ativos, com três repetições |
| Execução | Uma tentativa concreta com versão, dados, ambiente, custos e resultado próprios | Segunda repetição de B |
| Carteira | Conta com caixa, posições e histórico de eventos | Carteira simulada vinculada a B a partir de um pregão |
| Agendamento | Frequência, modalidade e autorização para iniciar execuções | Dar uma opinião a cada fechamento |
| Replay | Consulta aos resultados e às evidências de uma execução | Abrir a decisão de um determinado dia |
| Credencial | Autorização privada do usuário perante um provedor | Conexão Gemini pessoal, fora da estratégia |

Uma estratégia pode exigir um período mínimo de dados. O experimento escolhe o intervalo e o capital, enquanto a carteira mantém o saldo real da simulação entre ciclos. Um teste usa uma conta isolada e nunca altera a carteira acompanhada.

## Como se relacionam

```mermaid
flowchart TD
    S[Estratégia] --> V[Versão publicada]
    V --> C[Componentes configurados]
    X[Experimento] --> E[Execução]
    V --> E
    D[Dados identificados por versão] --> E
    A[Agendamento da carteira] --> E
    E --> R[Decisões e resultados]
    R --> P[Replay e métricas]
    R --> L[Eventos da carteira simulada quando autorizados]
```

Um experimento ou um agendamento pode iniciar uma execução. O diagrama resume relações de domínio. As tabelas, chaves e cardinalidades serão definidas no DER.

## Limites do sistema

Proposta inicial de um monólito modular em Python. O frontend acessa uma API. Um processo de trabalho executa tarefas longas fora da requisição web. A seleção de FastAPI, PostgreSQL, ferramentas de fila, cache e frontend permanece aberta até o desenho dos contratos e a avaliação de operação e custo.

| Módulo | De que cuida |
|---|---|
| Identidade e acesso | [Workspaces pessoais e colaborativos](workspaces.md), perfis, propriedade, permissões por recurso, auditoria e vínculos de credenciais |
| Dados de mercado | Universos, pregões, preços, eventos corporativos, indicadores e versões dos dados. Separar as [convenções de mercado](execucao.md) e iniciar com ações da B3 |
| Estratégias | Rascunhos, validação, componentes e publicação de versões |
| Agentes e provedores | Prompts, capacidades de modelos, inferência, limites e medição de uso |
| Motor | Executar uma versão, validar risco, transformar decisões em propostas e registrar os motivos |
| Experimentos | Organizar simulações, repetições, cancelamento, evolução e retomada |
| Carteiras | Lançamentos, posições, caixa, conciliação e ciclos diários |
| Desempenho e auditoria | Resultados pré-calculados, [métricas, rankings e objetivos de otimização](desempenho.md), comparações e reprodução das decisões |

## Até onde vai a configuração

A [composição do motor](motor.md) detalha a DP-40. No nível 2, o usuário escolhe componentes disponíveis e parâmetros válidos em etapas conhecidas. O catálogo descreve o que cada componente recebe e devolve. Ajustar uma janela é uma mudança de parâmetro de nível 1. Combinar funções do catálogo em [expressões matemáticas e lógicas](dados.md) cria indicadores no nível 2. Implementar uma função própria com código fica para o nível 4.

Um fluxo possível é **dados → indicadores → analistas → consenso → gestores → consolidação → compilação → validação de risco → simulação autorizada → contabilização**. Uma regra determinística pode produzir a proposta sem consultar agentes. A validação final de risco permanece central. O [editor de fluxo livre](fluxos.md) integra o lançamento com subfluxos, depuração e criação por prompt (DP-43 e DP-57). O fluxo do TCC é um exemplo de nível 3. A execução de código do usuário precisa de isolamento próprio, com limites de tempo, memória, rede e acesso a dados.

## Persistência e desempenho

Guardar eventos e decisões como fonte para auditoria. Depois de cada ciclo confirmado, atualizar os saldos de fechamento e as métricas afetadas. A tela consulta o último resultado concluído e mostra até quando está atualizado. Se uma correção afetar um pregão antigo, recalcular a partir do primeiro ponto atingido e preservar a versão anterior dos resultados.

Usar identificadores de execução e de etapa para evitar duplicidade em tentativas repetidas. Incluir no registro de cada execução a versão do motor, os dados e componentes usados, os parâmetros efetivos e o modelo informado pelo provedor. Definir retenção e acesso às respostas antes de armazená-las.

A primeira meta proposta é abrir carteira, comparação e replay em até dois segundos. Definir rede, volume, percentil e critério de tela pronta antes de tornar isso um requisito. Em 21/12/2026, duas rodadas de produção em 702bcd9 mostraram médias de 7,40 s na carteira e 3,16 s na comparação. Não usar duas amostras como garantia de desempenho.

## Transição a validar após DP-60

A aplicação nova deve funcionar com banco vazio. As comparações abaixo servem para avaliar compatibilidade caso se decida reproduzir estratégias antigas. Os replays históricos continuam acessíveis na aplicação anterior.

- Inventariar as diferenças de V1, V2 e V3. Mapear parâmetros para configurações e algoritmos diferentes para componentes versionados.
- Escolher uma regra determinística atual como referência. Comparar lançamentos, custos, caixa e patrimônio por pregão nos dois motores.
- Para agentes, reproduzir primeiro as respostas registradas e comparar o processamento. Uma nova chamada ao modelo pode devolver outro resultado.
- Validar em paralelo com dados isolados. Planejar a troca do ciclo diário e o retorno à versão anterior antes de autorizar a mudança em produção.
