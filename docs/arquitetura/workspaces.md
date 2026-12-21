# Workspaces colaborativos, permissões e compartilhamento

[Plano do laboratório](README.md) · [DP-58](decisoes.md) · 21/12/2026

## Escopo de lançamento

Os [acessos vinculados](identidade.md) da DP-69 usam a mesma identidade interna para verificar permissões. Cada usuário terá um espaço pessoal e poderá participar de vários espaços de trabalho compartilhados. Lucas e Matheus poderão desenvolver estratégias no mesmo workspace, testar versões e consultar resultados em conjunto. Os recursos pessoais continuam privados até o proprietário decidir compartilhá-los. A biblioteca pública e o marketplace ficam para uma etapa posterior.

Um recurso pode ser privado, compartilhado com pessoas específicas ou acessível aos membros autorizados do workspace. Identificar o proprietário, o espaço de origem e a versão em uso. A visibilidade pública fica reservada para a expansão futura.

## Propriedade por contexto · DP-70

Registrar separadamente o workspace titular, o autor original e quem realizou cada alteração. Recursos criados para a equipe permanecem nela depois da saída do autor. Preservar a autoria e os registros históricos. Revogar o acesso decorrente da participação encerrada e revalidar dependências pessoais antes de novas execuções. Suspender agendamentos que perderem autorização. O último proprietário deve transferir a responsabilidade pelo espaço antes de sair.

| Ação | Efeito |
|---|---|
| Compartilhar | Concede acesso delimitado ao original. O workspace de origem mantém a propriedade |
| Clonar | Cria uma cópia independente no destino com referência à origem e apenas o conteúdo autorizado |
| Transferir | Altera definitivamente o workspace titular do recurso original. Preserva autoria e histórico da mudança |

Aplicar as três ações a estratégias, agentes, gestores, indicadores, pipelines e outros componentes reutilizáveis. Carteiras e históricos financeiros exigem autorização específica e auditoria. As credenciais pessoais e as autorizações de gasto não acompanham o recurso.

## Perfis e permissões por recurso

A DP-71 mantém os cinco perfis abaixo e permite [perfis personalizados e exceções por recurso](permissoes.md). Cada participante tem um único perfil principal por workspace.

A matriz descreve o acesso inicial dentro de um workspace. O proprietário do espaço pode conceder permissões específicas por recurso. A operação efetiva também depende do acesso às dependências, aos dados e, quando houver custo, de autorização para o gasto.

| Ação | Proprietário | Administrador | Editor | Analista | Leitor |
|---|---|---|---|---|---|
| Consultar resultados autorizados | Sim | Sim | Sim | Sim | Sim |
| Inspecionar configurações autorizadas | Sim | Sim | Sim | Sim | — |
| Executar experimentos autorizados | Sim | Sim | Sim | Sim | — |
| Criar estratégias e editar componentes | Sim | Sim | Sim | — | — |
| Gerenciar participantes e orçamento do espaço | Sim | Sim | — | — | — |
| Excluir o workspace | Sim | — | — | — | — |

Separar as permissões de visualizar, usar, clonar, editar, publicar versões, compartilhar novamente, transferir, executar, agendar e autorizar gastos. Aplicá-las a estratégias, agentes, gestores, indicadores, subfluxos, regras, compiladores, universos, painéis e experimentos. Conceder acesso a um relatório não abre automaticamente a carteira de origem.

## Modalidades de compartilhamento

| Modalidade | O que o destinatário recebe |
|---|---|
| Visualização | Leitura dos resultados ou das configurações liberadas |
| Utilização | Direito de incorporar uma versão a uma estratégia dentro do escopo autorizado |
| Clonagem | Cópia independente das configurações permitidas, com referência à origem |
| Colaboração | Edição conjunta, comparação de versões e publicação conforme as permissões |
| Caixa-preta | Uso pelas entradas e saídas autorizadas, com implementação e prompt protegidos |

**Exemplo.** Lucas compartilha o agente de volatilidade em modo caixa-preta. Matheus pode conectá-lo a uma estratégia e consultar o parecer. O editor, a depuração, o replay, a comparação de versões e as exportações devem respeitar a mesma restrição. A cópia de um fluxo não incorpora o conteúdo privado desse agente. Se a cópia depender de uma autorização indisponível, indicar qual componente precisa ser autorizado ou substituído antes da execução.

Nenhuma clonagem transfere credenciais, carteiras, memória privada, registros de consumo, agendamentos ativos ou autorizações de gasto. O [editor de fluxos](fluxos.md) deve verificar também as dependências internas dos subfluxos.

## Colaboração, versões e auditoria

Guardar autor, data, descrição, versão de origem, diferenças entre componentes e experimentos associados. Permitir comparar versões, criar ramificações experimentais, restaurar configurações anteriores e exigir aprovação para publicar. Manter as versões já vinculadas às execuções históricas.

Registrar alterações de permissões, convites e remoções, mudanças de orçamento e credenciais, publicação, restauração, exclusão e execução com seu responsável e custo. Excluir segredos dos registros e respeitar as restrições sobre prompts e dados privados.

**Proposta técnica para edição simultânea.** Se duas pessoas partirem da mesma versão e uma publicar primeiro, mostrar ao segundo editor o que mudou. Oferecer revisão ou ramificação antes de substituir o trabalho alheio. A escolha entre edição em tempo real e colaboração por versões permanece aberta.

## Quem autoriza e quem paga

O desenho deve distinguir quem iniciou o trabalho, quem autorizou a despesa e qual conexão será usada. Prever limites de consumo por pessoa e por workspace, controle de execuções simultâneas e autorização separada para agendamentos. Aplicar os [limites de custo](custos.md) a cada chamada.

A [DP-59](provedores.md) define a conexão pessoal como padrão, o uso autorizado de conexão do workspace e o patrocínio limitado. Agendamentos sem sessão ativa exigem uma conexão persistente autorizada. O acesso à estratégia nunca basta para gastar com a conexão de outra pessoa.

## Critérios de aceite propostos

1. Lucas e Matheus participam de um espaço comum e cada um mantém o próprio espaço privado. Alternar o workspace não mistura buscas, dados, memórias ou resultados.
2. Um leitor consulta um relatório compartilhado e não consegue iniciar um experimento pago. Um analista com autorização de execução ainda precisa de orçamento e conexão válidos.
3. Clonar uma estratégia com um subfluxo protegido preserva a restrição no editor, nos resultados de depuração e nas exportações.
4. Remover a permissão de um participante impede novos usos do acesso revogado. Antes de uma tarefa agendada ou retomada, revalidar os direitos necessários e interromper a tarefa se faltarem.
5. Duas edições concorrentes não apagam silenciosamente uma versão. A auditoria permite identificar quem publicou e qual versão gerou cada resultado.
