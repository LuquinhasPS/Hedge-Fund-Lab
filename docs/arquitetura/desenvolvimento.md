# Plano de desenvolvimento e critérios de conclusão

[Arquitetura consolidada](consolidacao.md) · [Decisões](decisoes.md) · Proposta para a revisão final · 21/12/2026

## Três marcos

**Primeira versão interna, fases 0 a 2.** Rodar uma estratégia sem IA pela API local, comparar o resultado com um cálculo de referência, interromper, retomar e abrir um pregão. Trabalhar com dados controlados sem acessar a produção.

**Lançamento, fases 3 a 7.** Entregar os níveis 1, 2 e 3, estratégias com e sem IA, colaboração, pipelines, monitoramento, carteiras multiestratégia e a Central de Resultados. O editor livre e a criação por prompt são requisitos de lançamento. Preparar publicação somente após homologação e decisão explícita de troca.

**Evolução posterior.** Nível 4 com código isolado, outros mercados, fontes intradiárias, modelos locais e demais provedores. A importação de históricos antigos (Q6) é opcional. Negociação real, comercialização e cobrança exigem decisões próprias.

## Sequência proposta

| Fase | Entrega | Evidência de conclusão |
|---|---|---|
| 0 · Ambiente | Novo repositório, Compose, quatro serviços, volumes, migrações, testes automatizados e dados sintéticos | Em uma instalação limpa, subir com um comando, verificar saúde, recriar contêineres e confirmar persistência. Nenhuma chave real exigida |
| 1 · Base | Conta local, workspace pessoal, permissões mínimas, calendário e séries diárias versionadas, regra SMA 20/50 e publicação de fluxo | Dois usuários isolados. A média só surge com a janela completa. Um dado futuro e uma correção posterior não alteram o passado. Uma versão nova preserva a anterior |
| 2 · Primeiro backtest | API, fila PostgreSQL, worker, livro, carteira isolada, resumo e replay por pregão | Passar na prova de referência abaixo. Demonstrar uma execução integral e outra interrompida com o mesmo resultado |
| 3 · Laboratório | Níveis 1 e 2, indicadores e componentes versionados, templates, variantes, experimentos, perfis de simulação, múltiplas estratégias, pipelines e agenda | Comparar versões e repetições, testar dados divergentes, conciliar atribuição por estratégia, pausar e retomar sem duplicações e verificar um ciclo diário em ambiente controlado |
| 4 · Equipes e IA | Google e Microsoft vinculados, equipes, perfis personalizados, credenciais, orçamentos, Gemini, memória, agentes, consensos e gestores | Dois workers disputam um orçamento sem ultrapassá-lo. Revogação bloqueia retomada. Uma resposta incerta não provoca nova cobrança automática. Verificar isolamento e uso em caixa-preta. Usar IA real apenas com credencial e autorização próprias |
| 5 · Interface e nível 3 | Carteira como entrada, editor visual, subfluxos, condições, debates, inspeção de etapas e criação por prompt para fluxos, indicadores e métricas | Reproduzir um fluxo multiagente com respostas simuladas. Comparar JSON do editor e do motor, testar caminhos ignorados e limites de loop. Um rascunho por prompt exige revisão |
| 6 · Resultados | Painéis, métricas, comparações, ablação, quatro replays, ramificação, auditoria, retenção e relatórios | Cumprir os [testes de resultados](resultados.md). Rastrear uma variação patrimonial até o dado de origem. Confirmar que relatórios e exportações preservam permissões e que um replay não consome IA |
| 7 · Homologação | Testes de carga, restauração, falhas, custos, documentação, plano de retorno e decisão de publicação | Restaurar banco e arquivos em ambiente isolado. Medir latência, memória, tamanho das evidências e tempo de retomada. Documentar resultados e limitações antes de autorizar a troca |

## Prova de referência da fase 2

- Usar uma série diária fictícia com pelo menos 60 pregões, mudança de tendência e preços de abertura e fechamento. Fixar caixa inicial, calendário, quantidades inteiras, custos e critério de execução. A decisão usa o fechamento conhecido e a ordem só pode executar na próxima abertura elegível.
- Guardar saídas esperadas calculadas independentemente. Verificar caixa, posição, custos, preço médio, patrimônio e lançamentos por pregão. Incluir a [prova de R$ 10.456](carteiras.md) como teste contábil separado.
- Repetir o comando, interromper um worker antes e depois de gravar uma etapa e comparar com a execução contínua. Exigir zero efeitos duplicados, balanço reconciliado e impossibilidade de leitura por outro workspace.
- Consultar um pregão sem executar o motor ou ler todo o histórico. Registrar uma linha de base de desempenho, distinguindo cache frio e quente. A meta de dois segundos para a tela segue proposta até definir volume, máquina e percentil.

## Primeiro ciclo de trabalho após aprovação

1. Criar o repositório independente e copiar apenas o plano validado. Fixar versões de dependências e definir comandos de instalação e teste.
2. Montar API, worker, web mínima e PostgreSQL. Criar migração inicial, testes de isolamento e verificação de saúde.
3. Preparar a série sintética e os resultados esperados antes de implementar o cálculo. Criar o primeiro contrato OpenAPI e validar sua resposta.
4. Entregar um primeiro caminho executável pela API antes das telas completas. Registrar evidências e limites no estado do novo projeto.

## Pendências com momento de decisão

| Questão | Recomendação |
|---|---|
| Q7 · Stack | Confirmar a [stack proposta](stack.md) e a estrutura do [novo repositório](consolidacao.md) antes da fase 0. Escolher o serviço de segredos antes da integração externa |
| Q8 · Variantes | Validar na fase 3 a versão de origem, a composição congelada e a publicação explícita |
| Q20 · Fontes | Usar fonte fixa na prova inicial. Na fase 3 testar precedência, restrições por workspace e divergências |
| Q6 · Legado | Reavaliar após o primeiro backtest, sem condicionar o novo banco a uma migração |
| Q28 · Plano | Confirmar a divisão em marcos e usar estes critérios para decidir quando avançar |

Nenhuma fase está concluída por ter sido documentada. Registrar a cada entrega os testes executados, os limites conhecidos e os riscos ainda abertos.
