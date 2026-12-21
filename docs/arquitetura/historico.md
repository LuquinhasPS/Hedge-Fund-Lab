# Histórico de variáveis e séries produzidas por agentes

[Plano](README.md) · [DP-66](decisoes.md) · [Central de Dados](dados.md) · [Contratos](contratos.md)

## Política híbrida aprovada

| Dados | Política |
|---|---|
| Patrimônio, posições, operações, decisões, votos, confiança e resultados dos consensos | Manter histórico automaticamente |
| Indicadores personalizados, campos adicionais e variáveis intermediárias | Permitir retenção por 30, 90 ou 252 pregões, por toda a execução ou por período personalizado |
| Valores necessários ao cálculo de uma estratégia | Detectar dependências e garantir a janela mínima durante a execução |
| Evidências de auditoria e dados que sustentam versões publicadas | Preservar enquanto forem necessários para explicar ou reproduzir os resultados |
| Temporários regeneráveis sem perda de evidência | Permitir expiração automática |

Guardar observações estruturadas separadamente das respostas extensas. Uma política opcional de 30 pregões não pode interromper um cálculo que usa 50. Informar a janela efetiva e a cobertura antes de executar. Distinguir falta de histórico, falha de coleta e pregão sem negociação.

Para comparar a confiança atual com a média dos cinco pregões anteriores, excluir o atual da média. Com quatro observações válidas, sinalizar histórico insuficiente. Uma lacuna não vale zero. Se a variável for necessária a um bloqueio de risco, aplicar a [política de risco](risco.md).

## Reutilização entre estratégias

O usuário pode publicar uma saída histórica de um agente como série versionada na Central de Dados. Outras estratégias autorizadas podem consultar a mesma série em indicadores, regras, gestores ou agentes. A leitura usa os valores registrados sem repetir a inferência. Cada execução mantém sua própria memória e registra a versão consumida.

- **Origem.** Registrar agente e versão, modelo, configuração, execução de origem, campo, tipo, unidade, ativo ou universo, frequência e dependências relevantes, inclusive memória. Respeitar as permissões da fonte e da série. Compartilhar um campo não libera acesso aos prompts, à memória ou às credenciais.
- **Tempo.** Guardar o instante de referência, a disponibilidade das entradas e o instante de geração. Uma opinião publicada às 18h não pode orientar uma decisão real das 17h. Identificar separadamente reconstruções retrospectivas, com corte das entradas no instante simulado e indicação das limitações do modelo. Preservar a distinção entre uma simulação e uma opinião registrada na época.
- **Compatibilidade.** Um índice de sentimento baseado apenas em notícias públicas pode servir a várias estratégias sobre o mesmo ativo. Um parecer que depende do caixa, de posições ou de memória privada exige compatibilidade e autorização para esse contexto. Bloquear a reutilização quando essas condições não puderem ser verificadas.
- **Isolamento.** Exigir seleção explícita da série e verificar acesso na execução. A consulta não transfere estado entre simulações. Identificar nas comparações quais execuções compartilham a mesma inferência. Para medir a variabilidade do agente, gerar respostas independentes conforme os [modos de execução](experimento.md).
- **Custos.** Sinalizar cobertura incompleta. Consultar uma série não autoriza preencher lacunas com novas chamadas pagas. Aplicar os [limites de custo](custos.md) ao gerar ou reprocessar observações.

## Verificações propostas

1. Duas estratégias consultam a mesma versão de sentimento, com o mesmo corte temporal. Conferir os valores, a origem no replay e zero chamadas adicionais ao agente produtor.
2. Repetir com uma carteira incompatível, permissão revogada e observação futura. Bloquear cada uso indevido e explicar o motivo.
3. Publicar uma correção e conferir que o replay anterior continua ligado à versão original. Testar uma janela maior que a retenção opcional e verificar o aviso de cobertura.

## Próxima decisão · Q15

Como atualizar séries compartilhadas no ciclo diário? Avaliar versões fixas para experimentos e atualização incremental opcional para acompanhamento. Definir quem autoriza o custo, como coordenar consumidores da mesma série e como tratar atrasos e correções.
