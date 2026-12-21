# Permissões por recurso e perfis personalizados

[Plano](README.md) · [Workspaces](workspaces.md) · [Decisões](decisoes.md) · DP-71 · Modelo de permissões aprovado, desenho relacional proposto

## Um perfil por participação e exceções por recurso

Manter os cinco perfis da DP-58. Cada membro recebe um perfil ativo por workspace, padrão ou personalizado. A mesma pessoa pode ser proprietária no espaço pessoal, editora em uma equipe e leitora em outra. Convidados externos com acesso a um recurso específico não ganham acesso ao restante do workspace.

Criar perfis a partir de uma lista vazia ou de uma cópia independente de um modelo. O usuário escolhe ações de um catálogo mantido pela plataforma. Novas ações começam desmarcadas. Exibir o impacto sobre os membros antes de salvar. Exigir a troca dos membros para outro perfil antes de excluir o atual.

Permitir perfis personalizados sem limite fixo, exceções temporárias por recurso e prévia do acesso de um perfil sem executar ações em nome de outra pessoa. Na edição de uma exceção, oferecer permitir, bloquear ou herdar. Mostrar de onde vem cada permissão efetiva e auditar o estado anterior e posterior das alterações.

## Catálogo de ações

| Grupo | Exemplos de permissões independentes |
|---|---|
| Estratégias, agentes, gestores e pipelines | Ver resultados, inspecionar configuração, usar, criar, editar rascunho, publicar, clonar, compartilhar e transferir |
| Experimentos | Executar, consultar resultados, exportar, cancelar os próprios ou cancelar os de terceiros |
| Carteiras | Ver saldo, consultar operações, vincular versão e alterar agendamento |
| Dados | Consultar série, importar, publicar revisão e exportar |
| Custos | Consultar consumo, gerir orçamento e autorizar gasto |
| Equipe | Convidar, remover, atribuir perfil e administrar perfis |

O catálogo admite apenas combinações aplicáveis ao tipo de recurso. Um perfil personalizado não concede titularidade, exclusão do workspace ou acesso aos segredos. Começar com criação de perfis e transferência de recursos restritas ao proprietário. Permitir ao administrador atribuir apenas perfis delegáveis dentro dos próprios limites. Proibir elevação das próprias permissões.

## Como decidir um pedido

1. Identificar usuário, workspace proprietário, recurso, versão e ação. Exigir participação ativa ou compartilhamento válido. Verificar a visibilidade do recurso antes de aplicar o perfil. Acesso a um recurso privado exige concessão específica para terceiros.
2. Negar ações reservadas sem autoridade, proibições explícitas e violações de isolamento. Preservar o modo caixa-preta inclusive em exportações, clonagens, depuração e replay.
3. Aceitar uma concessão específica válida ou a permissão do perfil no escopo autorizado. Uma restrição explícita prevalece sobre uma concessão. Ausência de permissão resulta em recusa. Revogar uma exceção restaura o acesso do perfil, enquanto bloquear uma ação também restringe o perfil.
4. Para executar, validar dependências, autorização de conexão e orçamento separadamente. Reavaliar no backend em cada pedido e no worker antes de iniciar ou retomar tarefas e de autorizar novas despesas. Seguir as [orientações de autorização da OWASP](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html).
5. Registrar alterações e explicar a origem da permissão efetiva a quem administra o recurso. Revalidar acessos após uma transferência. Não herdar automaticamente permissões da equipe anterior.

## Primeiro desenho relacional proposto

| Registro | Função |
|---|---|
| `permissions` | Catálogo de ações estáveis, como `strategy.publish` e `agent.use` |
| `roles` e `role_permissions` | Perfis padrão protegidos e personalizados por workspace, com ações permitidas |
| `workspace_members.role_id` | Vínculo do participante com um perfil válido naquele espaço |
| `resources` | Identificador comum, tipo, workspace proprietário, autor e visibilidade. Permite referenciar recursos de vários tipos com chave estrangeira |
| `resource_grants` | Recurso, destinatário, ação, permitir ou bloquear, validade, autor da concessão e revogação |
| `audit_events` | Histórico de alterações de perfis, acessos e transferências com responsável e data |

Uma concessão a membro deve depender de sua participação ativa. Ao sair, o vínculo perde validade e não reaparece ao reingressar. Compartilhamentos externos têm escopo e revogação próprios. Credenciais e autorizações de gasto permanecem sob as regras da [Central de Conexões](provedores.md).

## Casos para validar antes de implementar

- Matheus pode executar uma estratégia e usar um agente em caixa-preta. Não pode ler seu prompt, nem mesmo pela exportação da estratégia.
- Um editor bloqueado para publicação apenas em uma estratégia continua editando seu rascunho. As demais estratégias mantêm as permissões originais.
- Um pesquisador que pode executar experimentos ainda precisa de uma autorização válida para uma chamada paga. Se perder a autorização durante uma pausa, a retomada bloqueia o gasto.
- Lucas transfere um pipeline à equipe. A autoria permanece, a chave pessoal fica fora da transferência e o agendamento depende de autorização válida no destino.
