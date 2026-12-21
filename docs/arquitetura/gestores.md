# Biblioteca de gestores de carteira

[Plano](README.md) · [Motor](motor.md) · [DP-50](decisoes.md) · 21/12/2026

## Decisão de produto

Uma estratégia pode ter nenhum, um ou vários gestores. Se a etapa anterior já entrega uma alocação válida, o gestor separado é opcional. Os controles obrigatórios de risco e execução continuam valendo em todos os caminhos.

Cada gestor é um componente independente, reutilizável e versionado. Publicar uma versão nova preserva os vínculos das estratégias existentes. Os valores abaixo ilustram configurações possíveis.

| Onde configurar | O que definir |
|---|---|
| Versão do gestor | Método de alocação, dados exigidos, parâmetros, formato da proposta e tratamento de pareceres ausentes. Para IA, incluir modelo, prompt e entradas autorizadas |
| Participação na estratégia | Versão selecionada, universo elegível, capital sob gestão, restrições, prioridade e gatilhos de rebalanceamento |
| Fluxo de nível 3 | Quais pareceres cada gestor recebe, como propostas são consolidadas e quem encaminha o resultado ao compilador |

O nível 2 permite configurar gestores em uma estrutura definida. Organizar as conexões entre gestores e demais componentes pertence ao nível 3, conforme DP-43.

## Métodos disponíveis no plano

| Método | Como propõe a alocação |
|---|---|
| Inteligência artificial | Interpreta os dados e pareceres autorizados para propor uma carteira |
| Pesos iguais | Divide o capital alocável entre ativos elegíveis |
| Pesos personalizados | Usa proporções definidas pelo usuário |
| Proporcional à confiança | Distribui o capital conforme a confiança dos pareceres elegíveis |
| Inverso da volatilidade | Dá maior peso relativo a ativos de menor volatilidade estimada |
| Mínima variância | Busca minimizar a variância estimada da carteira sob as restrições aplicáveis |
| Paridade de risco | Busca equilibrar as contribuições de risco dos ativos |
| Híbrido | Combina critérios matemáticos e propostas de IA |

O usuário pode definir parcela de capital disponível, quantidades mínima e máxima de ativos, concentração por ativo e setor, reserva de caixa, giro máximo por período e permissão para liquidar toda a posição ou carteira. A cesta consolidada passa pelas [regras de risco](risco.md), mesmo quando cada gestor respeita os próprios limites.

## Três formas de expressar uma decisão

| Formato | Exemplo | Interpretação |
|---|---|---|
| Peso-alvo, formato principal | Manter 15% em A | Posição final desejada na base de capital indicada |
| Quantidade | Comprar 100 unidades de A | Movimento sobre a posição atual |
| Valor financeiro | Vender R$ 5.000 de A | Valor do movimento solicitado |

O compilador deve saber a qual capital se refere cada percentual. Com R$ 100 mil de patrimônio e um gestor responsável por 60%, um alvo de 20% da parcela equivale a R$ 12 mil, ou 12% da carteira total. Se já existem R$ 8 mil nesse ativo atribuídos à parcela, a diferença é R$ 4 mil antes de custos e arredondamentos.

## Rebalanceamento

Configurar análise e negociação separadamente. Uma estratégia pode analisar todos os pregões e rebalancear apenas às sextas-feiras. O gestor admite frequência diária, semanal, mensal ou a cada N pregões, além de acionamento sob demanda, por nova recomendação, desvio de peso ou regra de risco. O usuário define o desvio mínimo. Registrar o motivo do acionamento e a data de referência.

## Pareceres parciais sem consenso intermediário · Q8

| Política configurável | Comportamento |
|---|---|
| Exigir todos | Suspender a decisão se faltar um parecer esperado |
| Quórum mínimo | Prosseguir quando houver a quantidade ou proporção exigida de respostas válidas |
| Agentes obrigatórios | Exigir participantes específicos mesmo se o quórum numérico tiver sido atingido |
| Decisão parcial | Considerar apenas ativos com cobertura suficiente, preservando as demais posições |
| Manter carteira | Registrar a ausência de alteração por insuficiência de pareceres |
| Aguardar recuperação | Pausar até recuperar as respostas necessárias, respeitando as autorizações de custo |

Exemplo com nove agentes e quórum de sete. Se dois opcionais falharem, o gestor pode prosseguir com sete respostas válidas. Se um dos ausentes for obrigatório, o requisito de presença impede a decisão mesmo com sete respostas. Registrar ausências e motivo da ação. Prazos, resposta tardia e encerramento da espera ainda exigem detalhamento.

## Múltiplos gestores

- **Divisão do patrimônio.** Um gestor administra 60%, outro 30% e um terceiro 10%. Registrar a base de cada parcela e impedir que dois gestores comprometam o mesmo caixa.
- **Consolidação de propostas.** Vários gestores propõem carteiras sobre uma base comum. Uma etapa superior produz a intenção conjunta. O método de consolidação e o tratamento de divergências permanecem em [Q9](decisoes.md).
- **Comparação experimental.** Para medir a contribuição de cada gestor, fornecer os mesmos pareceres compatíveis a carteiras simuladas independentes. Esse teste preserva resultados separados de cada gestor.

## Validações propostas para o desenho técnico

1. Trocar a versão do gestor em uma estratégia sem alterar a segunda estratégia que usa a mesma biblioteca.
2. Verificar o cálculo de 12% do patrimônio total no exemplo de capital dividido. Registrar a proposta original e a quantidade final após custos e lotes.
3. Distinguir um ativo sem parecer suficiente de uma instrução explícita de zerar posição.
4. Confirmar que duas propostas individualmente válidas não ultrapassam juntas o teto da carteira. Tornar visível no replay a contribuição de cada gestor.
5. Testar duas propostas contrárias para o mesmo ativo. Aplicar a política de consolidação definida na estratégia antes de gerar ordens simuladas.
