# Biblioteca de componentes e templates do usuário

[Plano](README.md) · [DP-75 e DP-76](decisoes.md) · [Estratégias](estrategias.md) · [Contratos](contratos.md)

## Decisão aprovada

Usar tabelas compartilhadas para identidade e versões, JSON para configurações variáveis e extensões relacionais específicas por tipo. Permitir ao usuário criar seus próprios templates de componentes. O desenho físico das tabelas permanece como proposta.

## Funcionalidades aprovadas · DP-76

- **Herança controlada.** Comparar a versão de origem, a nova versão do template e os ajustes locais. Escolher campos e componentes individualmente ou em lote. Sinalizar conflitos e preservar as personalizações. Uma atualização gera rascunhos para revisão. Publicação e migração dos consumidores exigem ações explícitas separadas.
- **Templates compostos.** Combinar componentes e subfluxos versionados. Um template de comitê pode reunir analistas, consenso, gestor, risco e compilador. Expor quantidade de participantes, modelos, pesos e limites conforme o criador. Validar dependências e permissões antes de criar as instâncias.
- **Campos e reutilização.** Aceitar campos obrigatórios, opcionais, com valor padrão, fixos, condicionais e otimizáveis. Permitir várias utilizações da mesma versão no fluxo, com identificadores, conexões e parâmetros próprios.
- **Organização.** Oferecer pastas, etiquetas, favoritos, filtros de origem e estado, incluindo itens pessoais, da equipe, compartilhados, nativos, rascunhos e arquivados.
- **Bancada de testes.** Salvar cenários e repetir testes isolados com dados simulados ou históricos, respostas fictícias ou IA real autorizada. Comparar versões sob as mesmas condições. Mostrar entradas e saídas permitidas, compatibilidade dos contratos, falhas, duração, tokens e custos. Respeitar o modo caixa-preta e as [autorizações de consumo](consumo-ia.md).

## O que muda em cada etapa

| Etapa | Exemplo | O que fica registrado |
|---|---|---|
| Template | Analista setorial v1 | Instruções iniciais, campo obrigatório de setor, parâmetros padrão e campos configuráveis |
| Componente | Analista de energia | Identidade independente no workspace e origem do rascunho |
| Versão publicada | Analista de energia v3 | Instruções resolvidas, modelo, parâmetros, memória permitida e contrato de parecer |
| Uso no fluxo | Nó energia na estratégia A | Versão exata, conexões e configurações da participação. O consenso A atribui peso de 40% a esse nó |
| Execução | Análise do pregão selecionado | Entradas efetivas, memória isolada, autorização, resposta, custos e evidências |

O consenso B pode dar peso de 10% ao mesmo agente v3. Se apenas o peso mudar, editar a composição da estratégia ou variante. Se o prompt mudar, publicar outra versão do agente. Para criar um analista bancário com as mesmas instruções iniciais, instanciar o template novamente.

## Tabelas compartilhadas propostas

| Registro | Campos e restrições principais |
|---|---|
| `resources` | Identidade comum, workspace titular, autoria e visibilidade conforme a [DP-71](permissoes.md) |
| `components` | Chave vinculada a um recurso, tipo estável, nome e estado de arquivamento |
| `component_drafts` | Componente, versão de partida, revisão de edição, conteúdo em construção e versão de template de origem opcional |
| `component_versions` | Componente, número único por componente, autor, data de publicação, versão do formato, contrato de entradas e saídas, esquema de parâmetros, configuração JSON validada e origem opcional |
| `component_dependencies` | Versões exatas de origem e destino e caminho da referência. Índice derivado da definição publicada para detectar ciclos e localizar consumidores |
| `component_templates` | Recurso próprio com nome, tipo de destino, descrição e permissões independentes |
| `component_template_versions` | Template, número de versão, definição inicial, campos obrigatórios e editáveis, valores padrão, limites e origem autorizada opcional |

Cada versão publicada é imutável. Validar no servidor os campos do tipo, limites e contratos antes de publicar. Gravar versão, extensão e índice de dependências na mesma transação. Usar uma chave estrangeira para cada vínculo de origem. Impedir duas versões com o mesmo número dentro do mesmo componente ou template.

## Como decidir entre JSON e extensão

Manter em colunas relacionais o que exige vínculo, unicidade ou consulta frequente. Usar JSON validado para opções que mudam de formato entre tipos. Adicionar uma extensão com a mesma chave da versão quando houver estrutura própria. Guardar cada informação em um único lugar.

| Tipo | Extensão ou configuração sugerida |
|---|---|
| Agente | `agent_versions` para instruções protegidas, modelo e política de memória. Limites de geração em configuração validada |
| Indicador | `indicator_versions` para árvore da expressão e versão da linguagem conforme a [DP-74](indicadores.md) |
| Subfluxo | `subflow_versions` para grafo interno e mapeamento das portas externas. Validar dependências transitivas |
| Consenso, gestor, regra, compilador e transformação | Começar com identificador e versão do algoritmo e parâmetros tipados. Criar extensão se surgirem vínculos ou invariantes próprios |

O JSON publicado da estratégia guarda o identificador do nó, a versão do componente, os parâmetros locais autorizados e as conexões. Os campos de criação do template são distintos dos parâmetros ajustáveis por uso. Um mesmo componente pode aparecer duas vezes no fluxo com identificadores de nó distintos. Os registros de execução separam esses usos. O peso pode variar entre consensos e pertence à relação entre o voto e o consenso.

## Criar, compartilhar e atualizar templates

1. Criar um template do zero ou a partir de uma versão que o usuário possa inspecionar e clonar. Excluir segredos, memória, respostas, agendamentos e autorizações de gasto. Manter referências privadas somente quando o destino puder utilizá-las.
2. Definir os campos fixos, opcionais e obrigatórios durante a criação. Conferir tipos, unidades, valores padrão e limites. Aplicar permissões próprias ao template. Bloquear a extração de conteúdo protegido de componentes em caixa-preta.
3. Ao usar o template, criar um rascunho independente e registrar a versão de origem. Validar todas as entradas e dependências. O usuário revisa e publica o componente antes de vinculá-lo a um fluxo.
4. Ao publicar um novo template, oferecer comparação entre versão de origem, alterações locais e nova versão. Conservar ajustes locais por padrão e pedir revisão dos conflitos. Aplicar mudanças escolhidas a outro rascunho. Estratégias e agendamentos continuam nas versões fixadas até migração explícita.
5. Arquivar um template interrompe novas criações a partir dele. Os componentes já publicados preservam sua definição. Revalidar acesso a recursos externos a cada execução.

## Primeira prova proposta

- Atualizar em lote dois componentes de um template composto. Manter um conflito local pendente de revisão e verificar que nenhum consumidor migrou automaticamente. Comparar versões na bancada com o mesmo cenário salvo.

- Criar dois agentes a partir do mesmo template e alterar o prompt de apenas um. Conferir a independência do outro e do template.
- Usar um indicador em duas janelas no mesmo fluxo. Conferir parâmetros por nó e ausência de duplicação da definição.
- Publicar um subfluxo que usa ambos e rejeitar uma dependência circular indireta.
- Atualizar o template e verificar que versões antigas e replays permanecem intactos. Recusar a publicação se uma dependência necessária perdeu autorização.
