# Decisões e perguntas em aberto

[Voltar ao plano](README.md) · Atualizado em 21/12/2026

## Decisões aceitas para a próxima versão

| ID e data | Autor | Decisão e motivo | Substitui |
|---|---|---|---|
| DP-38 · 21/12/2026 | Lucas | Evoluir o fork para criação, teste, comparação e acompanhamento de estratégias versionadas. Começar pelo domínio e pelo planejamento técnico para evitar que cada nova estratégia exija outra tela e outro motor. A reformulação visual vem depois. | Nenhuma. Amplia a direção do fork e mantém as regras operacionais atuais |
| DP-39 · 21/12/2026 | Lucas | Planejar quatro níveis de personalização. Entregar primeiro parâmetros e composição. Manter o editor visual e a programação no plano para evitar assumir agora a complexidade desses dois níveis. | Nenhuma |
| DP-40 · 21/12/2026 | Lucas | Q1 resolvida. Permitir no nível 2 regras sem IA, agente único e múltiplos agentes com ou sem consenso intermediário, inclusive pareceres diretos ao gestor. Manter controles obrigatórios de risco e execução em todos os caminhos. Assim, uma estratégia não precisa simular etapas que não usa. Ver [motor](motor.md). | Nenhuma. Detalha DP-39 |
| DP-41 · 21/12/2026 | Lucas | No nível 2, permitir criar e combinar regras de risco por métrica, operador, valor, lado da operação, ação, prioridade e ativação. A mesma liberdade vale para estratégias com e sem IA. A resolução de conflitos foi definida depois, na DP-42. | Nenhuma. Detalha DP-39 e mantém os controles da DP-40 |
| DP-42 · 21/12/2026 | Lucas | Q2 resolvida. Adotar a hierarquia de controles obrigatórios, restrições, preferências e avisos. Permitir configurar por regra as políticas de resolução de conflitos e de reenquadramento para comparar comportamentos sem alterar o motor. Ver [políticas e exemplos](risco.md). | Nenhuma. Complementa DP-41 e preserva DP-40 |
| DP-43 · 21/12/2026 | Lucas | Organizar o fluxo de decisão pertence ao nível 3, inclusive a estrutura usada no TCC. Concluir o nível 3 antes de lançar a nova plataforma. Os níveis 1 e 2 são etapas internas. Isso permite projetar a comunicação entre agentes com calma, sem antecipar fluxos no nível 2. | Atualiza o marco de lançamento da DP-39 e delimita a composição da DP-40. Preserva os controles das DP-41 e DP-42 |
| DP-44 · 21/12/2026 | Lucas | Permitir vários [componentes de consenso](consenso.md) independentes na mesma estratégia. Personalizar método, pesos, confiança, quórum, limiares de compra e venda, base de cálculo, empates, abstenções, falhas e vetos por participante e operação. Isso permite comparar critérios distintos na mesma estratégia. | Detalha DP-40 e preserva a DP-43. A ligação entre componentes permanece no nível 3 |
| DP-45 · 21/12/2026 | Lucas | Incluir no planejamento dos [experimentos](experimento.md) a seleção de um ou mais agentes para reprocessamento. Reaproveitar pareceres compatíveis dos demais para investigar o efeito da mudança e evitar chamadas desnecessárias. | Detalha DP-38. Modos e custos detalhados em DP-47 e DP-48 |
| DP-46 · 21/12/2026 | Lucas | Permitir cinco [tipos de experimento](experimento.md) para medir desempenho, consistência e sensibilidade. Backtest simples, comparativo, repetições, variação de parâmetros e walk-forward. | Detalha DP-38 para a próxima versão |
| DP-47 · 21/12/2026 | Lucas | Oferecer nova execução, reutilização inteligente e reprodução histórica. Separar geração de novas amostras de auditoria de respostas anteriores. | Complementa DP-45 e resolve com DP-48 a Q4 |
| DP-48 · 21/12/2026 | Lucas | Adotar [orçamentos em cinco níveis](custos.md), alertas, interrupção, pausa, troca autorizada de modelo, painel de consumo e retomada para controlar gastos e preservar progresso. | Complementa DP-47. Mantém autorizações atuais |
| DP-49 · 21/12/2026 | Lucas | Criar uma [biblioteca de agentes](agentes.md) reutilizáveis e versionados, com personalização do modelo, prompts, entradas, saídas, memória e avaliação individual. Separar as configurações do agente das de cada participação para reutilizá-lo sem alterar outras estratégias. | Complementa DP-40, DP-44 e DP-45. Preserva a DP-43 |
| DP-50 · 21/12/2026 | Lucas | Criar uma [biblioteca de gestores](gestores.md) versionados e reutilizáveis. Permitir múltiplos gestores, oito métodos de alocação, três formatos de proposta, limites, rebalanceamento e políticas para pareceres parciais. Isso permite dividir o patrimônio ou consolidar propostas. | Resolve Q8 quanto às políticas configuráveis. Complementa DP-40 e mantém a orquestração no nível 3 conforme DP-43 |
| DP-51 · 21/12/2026 | Lucas | Separar [consolidação, compilação, risco, simulação e contabilidade](execucao.md). Permitir políticas de consolidação, biblioteca de compiladores e perfis de execução configuráveis para comparar o efeito das condições simuladas. | Resolve Q9 no nível de produto. Complementa DP-42 e DP-50 |
| DP-52 · 21/12/2026 | Lucas | Projetar a [arquitetura multiativos](execucao.md) desde o início e implementar primeiro ações da B3. Separar convenções de mercado para viabilizar novas classes sem duplicar o motor. | Amplia o plano da DP-38. Sem alteração na operação atual |
| DP-53 · 21/12/2026 | Lucas | Criar a [Central de Dados](dados.md) com cadastro multiativos, universos estáticos, dinâmicos e indexados, múltiplas fontes, importação de séries próprias, indicadores parametrizáveis e processamento incremental. Começar com dados diários de ações da B3 e agregações semanais e mensais. | Resolve o escopo de produto de Q10. Complementa DP-52 |
| DP-54 · 21/12/2026 | Lucas | Permitir criar e reutilizar [indicadores por expressões matemáticas e lógicas](dados.md) no nível 2. Usar funções e operadores controlados para ampliar a personalização sem exigir programação. | Detalha DP-39. Mantém funções programadas pelo usuário no nível 4 |
| DP-55 · 21/12/2026 | Lucas | Permitir [avaliação de desempenho personalizável](desempenho.md) com métricas por expressões, benchmarks compostos, análise de repetições, testes de robustez, atribuição e painéis configuráveis. Comparar resultados com as condições de cada experimento visíveis. | Complementa DP-46, DP-48 e DP-54 |
| DP-56 · 21/12/2026 | Lucas | Permitir [rankings e objetivos de otimização](desempenho.md) com filtros, pesos, maximização e minimização. Selecionar entre configurações testadas e prever busca automática futura. | Resolve Q11 com DP-55 e preserva DP-48 |
| DP-57 · 21/12/2026 | Lucas | Entregar [fluxo livre no nível 3](fluxos.md) já no lançamento, com entradas e saídas tipadas, validações obrigatórias, subfluxos reutilizáveis, depuração visual e criação e edição por prompt. Permitir que o usuário organize as decisões mantendo os controles de risco, segurança e integridade financeira. | Resolve Q12 e detalha DP-43. A programação de componentes próprios permanece no nível 4 |
| DP-58 · 21/12/2026 | Lucas | Incluir [workspaces colaborativos](workspaces.md) desde o lançamento, com espaços pessoais e de equipe, cinco perfis, permissões por recurso, compartilhamento granular, versões, clonagem, isolamento e auditoria. Biblioteca pública e marketplace ficam para depois. | Resolve Q5 no escopo de acesso e compartilhamento. Complementa DP-48 e DP-57. Política de credenciais e custeio detalhada na DP-59 |
| DP-59 · 21/12/2026 | Lucas | Incluir a [Central de Conexões](provedores.md) no lançamento com Gemini, credenciais pessoais, de equipe e patrocinadas, duração temporária ou persistente, catálogo de modelos, controles de gasto, contingência e notificações. Prever outros provedores, modelos locais, servidores próprios e corretoras para o futuro. | Resolve Q3. Complementa DP-48 e DP-58 |

O aceite de uma direção de produto não autoriza novas despesas de IA, migrações de produção ou ordens reais. O histórico de [decisões anteriores](../DIRECAO_DO_PROJETO.md) continua disponível.

## Fila de decisões

| ID | Pergunta | Recomendação inicial, ainda aberta |
|---|---|---|
| Q6 | Como mover as estratégias atuais para o motor novo? | Começar por uma regra determinística e comparar por pregão. Mapear as versões multiagentes depois |
| Q7 | Quais tecnologias e serviços serão adotados? | Discutir a [proposta técnica](tecnica.md) de backend modular com API e execução em processos separados. Validar persistência, concorrência e migração |

## Como registrar a próxima decisão

Quando uma pergunta for resolvida, criar o próximo ID livre na série DP, registrar data, autor, escolha, motivo, consequências e eventual ID substituído. Vincular a pergunta ao registro e atualizar o documento afetado. Manter o registro original se houver revisão futura.

**Exemplo para a DP-44.** Uma estratégia com cinco analistas recebeu dois votos de compra, dois de venda e uma falha. A regra exige 50% para comprar. Dois de quatro votos válidos atingem o limite. Dois de cinco agentes configurados ficam em 40%. Definir o denominador, o quórum mínimo e o tratamento de falha antes de desenhar as tabelas de consenso.
