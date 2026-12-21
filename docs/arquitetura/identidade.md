# Conta, acessos vinculados e primeiro desenho do banco

[Plano](README.md) · [DP-69](decisoes.md) · [Workspaces](workspaces.md)

## Acessos aprovados

O Hedge Fund Lab oferece conta própria e entrada por Google e Microsoft. A mesma pessoa pode vincular os dois provedores à sua conta e continuar acessando o mesmo espaço pessoal, equipes, carteiras e histórico. Entrar pelo Google não autoriza uso de uma chave Gemini nem acesso a arquivos do provedor.

## Vínculo proposto

1. Oferecer e-mail e senha para a conta própria. Permitir começar pelo Google ou pela Microsoft sem obrigar o cadastro de senha. Criar o espaço pessoal uma única vez.
2. Em Configurações da conta, solicitar nova confirmação do acesso atual e autenticação no provedor a vincular. Permitir endereços diferentes. Nunca juntar perfis automaticamente pela coincidência de e-mail.
3. Se a identidade externa já pertencer a outro usuário, interromper o vínculo. Uma eventual fusão de perfis com dados existentes requer um fluxo próprio.
4. Exigir outro método funcional antes de remover um vínculo. Registrar alterações na auditoria e notificar o titular. Para desenvolvimento local, usar conta própria e simular os provedores nos testes.

O desenho considera [Google OpenID Connect](https://developers.google.com/identity/openid-connect/openid-connect), [identificadores da Microsoft](https://learn.microsoft.com/en-us/entra/identity-platform/id-token-claims-reference) e [vinculação de contas](https://auth0.com/docs/manage-users/user-accounts/user-account-linking).

## Modelo relacional proposto

| Tabela | Responsabilidade e restrições |
|---|---|
| `users` | Identificador interno estável, nome e estado da conta |
| `local_credentials` | Um acesso local opcional por usuário, com e-mail de login único, verificação e hash de senha |
| `external_identities` | Provedor, emissor validado e identificador do sujeito. Cada par normalizado de emissor e sujeito pertence a apenas um usuário |
| `sessions` | Sessões por usuário com expiração e revogação |
| `workspaces` | Espaços pessoais e de equipe. Restringir a um espaço pessoal por titular |
| `workspace_members` | Uma participação por par usuário e espaço, com perfil conforme DP-58 |
| `workspace_invitations` | Convite, destinatário, perfil, validade e aceite pelo usuário verificado |

Vincular identidades em transação, garantindo unicidade mesmo quando duas solicitações chegam juntas. Permissões usam o identificador interno do usuário. Acesso a recursos específicos continua sujeito às regras da DP-58.

## Propriedade por contexto · DP-70

Cada recurso pertence inicialmente ao workspace em que foi criado. A [transferência](workspaces.md) muda o titular e preserva a autoria. O [modelo de permissões](permissoes.md) segue em discussão. Registrar o autor separadamente. Um recurso pessoal compartilhado continua no espaço de origem. Um recurso criado para a equipe permanece com ela quando o autor sai. Revalidar as dependências privadas e as autorizações de custo antes da próxima execução. Exigir transferência de responsabilidade antes de permitir a saída do último proprietário de uma equipe.

**Teste de referência.** Lucas entra por três métodos e vê um único espaço pessoal. Matheus publica uma estratégia no espaço da equipe que usa uma conexão pessoal dele. Ao sair da equipe, a estratégia preserva autoria e histórico. O agendamento fica bloqueado se perder a autorização e só volta a executar com uma conexão autorizada.
