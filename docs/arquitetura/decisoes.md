# Decisões e perguntas em aberto

[Voltar ao plano](README.md) · Atualizado em 21/12/2026

## Decisões aceitas para a próxima versão

| ID e data | Autor | Decisão e motivo | Substitui |
|---|---|---|---|
| DP-38 · 21/12/2026 | Lucas | Evoluir o fork para criação, teste, comparação e acompanhamento de estratégias versionadas. Começar pelo domínio e pelo planejamento técnico para evitar que cada nova estratégia exija outra tela e outro motor. A reformulação visual vem depois. | Nenhuma. Amplia a direção do fork e mantém as regras operacionais atuais |
| DP-39 · 21/12/2026 | Lucas | Planejar quatro níveis de personalização. Entregar primeiro parâmetros e composição. Manter o editor visual e a programação no plano para evitar assumir agora a complexidade desses dois níveis. | Nenhuma |

O aceite de uma direção de produto não autoriza novas despesas de IA, migrações de produção ou ordens reais. O histórico de [decisões anteriores](../DIRECAO_DO_PROJETO.md) continua disponível.

## Fila de decisões

| ID | Pergunta | Recomendação inicial, ainda aberta |
|---|---|---|
| Q1 | O que o usuário pode modificar livremente no nível 2? | Começar com etapas em ordem fixa, quantidade variável de agentes e componentes selecionáveis. Definir quais etapas são opcionais e o que o controle de risco sempre deve garantir |
| Q2 | O que acontece com uma ordem que excede o limite de exposição? | Comparar rejeição integral com redução da quantidade. Definir também o comportamento quando a carteira já ultrapassou o limite, distinguindo compras e vendas |
| Q3 | A chave de IA fica disponível para agendamentos? | Começar por Gemini e chave pessoal. Escolher entre credencial por sessão e conexão persistente protegida antes de implementar |
| Q4 | Quais execuções usam inferência nova, respostas gravadas ou regras? | Iniciar a validação por regras e respostas gravadas. Prever estimativa, teto de gasto e autorização para novas inferências |
| Q5 | Que dados uma estratégia compartilhada leva consigo? | Compartilhar uma cópia da configuração sem carteira, segredo, histórico de uso ou autorização de execução |
| Q6 | Como mover as estratégias atuais para o motor novo? | Começar por uma regra determinística e comparar por pregão. Mapear as versões multiagentes depois |
| Q7 | Quais tecnologias e serviços serão adotados? | Avaliar Python modular, PostgreSQL e trabalho assíncrono após definir os contratos. Justificar dependências com uma necessidade medida |

## Como registrar a próxima decisão

Quando uma pergunta for resolvida, criar o próximo ID livre na série DP, registrar data, autor, escolha, motivo, consequências e eventual ID substituído. Vincular a pergunta ao registro e atualizar o documento afetado. Manter o registro original se houver revisão futura.

**Exemplo para abrir Q1.** Uma estratégia com cinco analistas recebeu dois votos de compra, dois de venda e uma falha. A regra exige 50% para comprar. Dois de quatro votos válidos atingem o limite. Dois de cinco agentes configurados ficam em 40%. Definir o denominador, o quórum mínimo e o tratamento de falha antes de desenhar as tabelas de consenso.
