# Consenso configurável por componente

[Plano](README.md) · [Motor de estratégias](motor.md) · [DP-44](decisoes.md) · 21/12/2026

## O que foi aprovado

Uma estratégia pode ter zero, um ou vários componentes de consenso. Cada um tem configuração própria. Alterar o critério de compra do consenso técnico, por exemplo, preserva os critérios dos demais componentes. As regras de risco e os controles obrigatórios continuam valendo depois da votação.

| Nível | Exemplo de alteração |
|---|---|
| 1 · Parâmetros | Elevar a aprovação mínima de compra de 60% para 70% em um consenso existente |
| 2 · Composição | Configurar consensos técnico, fundamentalista e de consolidação na mesma estratégia, cada qual com seu método |
| 3 · Fluxo | Definir quais pareceres chegam a cada consenso, ligar os dois primeiros ao terceiro e encaminhar a conclusão ao gestor |

A DP-43 reserva o desenho das conexões para o nível 3. O nível 2 permite configurar cada componente em uma estrutura já definida.

## O que o usuário configura em cada consenso

| Parâmetro | Escolha a representar |
|---|---|
| Método | Maioria simples, absoluta ou qualificada, unanimidade, ponderação por peso ou por confiança |
| Participação mínima | Quórum necessário e participantes obrigatórios |
| Aprovação por operação | Limiares independentes para comprar e vender |
| Contribuição individual | Peso e confiança mínima por participante, com tratamento explícito de respostas abaixo do mínimo |
| Base de cálculo | Participantes configurados ou votos válidos. Na ponderação, explicitar quais pesos entram no total |
| Abstenção | Como afeta a participação e a base de cálculo |
| Empate | Ação quando há empate, inclusive quando duas alternativas atingem o limiar |
| Falha | Tratamento de respostas ausentes, tentativas adicionais e consequência da ausência de participante obrigatório |
| Veto | Quem pode vetar, em qual componente e para qual lado da operação |

**Manter posição** é um voto válido. **Abstenção** é uma decisão explícita de não votar. **Falha** indica que o parecer esperado não foi obtido. Uma tentativa adicional substitui uma tentativa malsucedida do mesmo participante e nunca gera um segundo voto dele.

## Exemplo de teste

Considere cinco analistas com pesos iguais. Três votam pela compra, um pela venda e um falha. O quórum exige quatro respostas válidas e a compra exige ao menos 70%. Neste cenário, o participante ausente é opcional e nenhum veto se aplica.

| Componente | Base | Participação | Aprovação da compra | Resultado |
|---|---|---|---|---|
| A | Todos os configurados | 4 de 5 | 3 de 5 = 60% | Compra não aprovada |
| B | Somente votos válidos | 4 de 5 | 3 de 4 = 75% | Compra aprovada |

Os dois componentes recebem os mesmos pareceres. A mudança na base explica a diferença. O resultado de B ainda passa pelos controles da estratégia. Repetir o teste com o quinto agente obrigatório e uma política de suspensão por ausência deve interromper a decisão no componente que exigir esse agente.

## Proposta para auditoria e validação

Guardar por execução a versão do componente, os participantes esperados, os votos recebidos, os descartes e motivos, o quórum, o cálculo por direção, os vetos e a decisão final. Mostrar quando não houve quórum em vez de registrar um voto fictício de manutenção.

Antes de publicar uma versão, detectar combinações impossíveis, como exigir seis respostas de cinco participantes. Ao consolidar grupos no nível 3, explicitar se cada grupo vale um voto ou se os votos individuais são recalculados. Sinalizar uma mesma origem que possa ser contada duas vezes.

Os valores dos exemplos não definem padrões. A DP-44 aprova a personalização. A política para um gestor que recebe pareceres diretamente, sem componente de consenso, continua em [Q8](decisoes.md).
