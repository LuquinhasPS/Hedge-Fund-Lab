# Central de Conexões e credenciais

[Plano](README.md) · [DP-59](decisoes.md) · 21/12/2026

[Modelo relacional de conexões e consumo de IA em discussão](consumo-ia.md) · Q19

## Escopo de lançamento

Centralizar as conexões de IA, dados de mercado e notificações. Começar com Gemini e as fontes de dados já usadas pela aplicação. Permitir várias conexões do mesmo fornecedor, identificadas por nome e proprietário. Uma estratégia declara o modelo necessário. A execução indica qual conexão está autorizada a usá-lo.

| Modalidade | Quem autoriza e assume o consumo | Exemplo |
|---|---|---|
| Pessoal | Proprietário da conexão. Opção padrão do executor | Lucas testa um agente com a própria conta |
| Workspace | Responsável autorizado pelo espaço, conforme membros, modelos e orçamento liberados | Matheus roda um experimento da equipe |
| Patrocinada | Proprietário concede uso limitado a terceiros | Lucas libera até US$ 5 por mês para Matheus em um projeto |

Separar quem inicia a execução, quem autoriza a despesa e qual conexão assume o consumo. Mostrar essas informações antes de executar ou agendar. A permissão de uso não permite consultar o segredo. Clonar um recurso não transfere credenciais, saldo ou autorizações. Se a conexão escolhida falhar, não cobrar outra conta por padrão.

### Duração e controle de acesso

- **Temporária.** Disponível durante a sessão para testes interativos. Ao expirar, bloquear novas chamadas dependentes. Não oferecer essa opção para tarefas que precisam continuar sem a sessão.
- **Persistente.** Armazenamento protegido e criptografado, com exibição mascarada, teste, rotação, desativação e revogação. Permite agendamentos autorizados mesmo com o usuário desconectado.
- **Por conexão.** Definir proprietário, provedor, modelos, usuários e projetos autorizados, estado, limites diário, mensal e por execução, concorrência máxima e permissões de teste e agendamento. Combinar com os [limites do laboratório](custos.md). Aplicar o menor saldo disponível entre os escopos pertinentes.

### Catálogo e contingência

Manter por provedor e modelo o identificador, versão, contexto e saída máximos, parâmetros aceitos, suporte a ferramentas e respostas estruturadas, disponibilidade e preços de entrada e saída por vigência. Associar cada chamada ao modelo efetivo e à referência de preço usada.

Uma política de contingência pode aguardar, tentar novamente dentro dos limites, trocar de modelo ou provedor autorizado, ignorar um agente opcional quando o fluxo permitir, pausar ou encerrar. Antes de trocar, verificar compatibilidade, autorização para enviar os dados ao destino e saldo. Registrar a tentativa e a substituição. Uma chamada sem confirmação pode ter custo. Uma reprodução histórica continua sem novas inferências.

### Notificações configuráveis

Selecionar eventos, destinatários e canais autorizados. Prever e-mail, Telegram, Discord e webhooks. Incluir conclusão de experimento ou ciclo diário, falha de agente, alerta de orçamento, credencial inválida, violação de risco, versão publicada e agendamento interrompido. Limitar o conteúdo às informações autorizadas. A falha na entrega de um aviso não deve repetir uma operação financeira ou uma inferência.

## Expansão futura

Outros provedores comerciais, modelos locais, servidores próprios e integrações com corretoras ficam fora do lançamento. Para modelos locais, prever um adaptador de inferência compatível com o contrato dos agentes. Antes de habilitar, definir conexão autenticada entre a plataforma e o ambiente do usuário, permissões de envio de dados, disponibilidade, limites de capacidade e medição de custo computacional. O plano não autoriza expor servidores locais ou enviar ordens reais.

## O que o usuário faria

Em Conexões, Lucas escolhe Gemini, dá um nome à conexão, informa a chave e confirma o teste após ver se haverá consumo. A plataforma exibe a situação da conexão e permite substituí-la ou desconectá-la. Ao executar uma estratégia, Lucas escolhe uma das conexões autorizadas compatíveis com o modelo.

Se Matheus clonar a estratégia, ele recebe a configuração e os prompts compartilháveis. Para fazer chamadas, precisa vincular uma conexão autorizada conforme a política do [workspace](workspaces.md). A cópia não transfere permissões, saldo, registros privados ou acesso à chave de Lucas.

Uma chave de API dá acesso aos recursos do projeto associado no provedor. Explicar ao usuário qual projeto ou conta pode consumir cota e gerar despesas, sem prometer cobertura por assinatura pessoal de chat. Consultar a [documentação de chaves do Gemini](https://ai.google.dev/gemini-api/docs/api-key).

## O que já temos no código

Na revisão 702bcd9, [LLMClient e GeminiLLMClient](../../src/agents/llm_client.py) já oferecem uma interface comum e aceitam uma chave explícita no cliente Gemini. O mesmo arquivo inclui AgentRouterLLMClient e um cliente simulado.

O [servidor](../../dashboard/server.py) carrega GEMINI_API_KEY no ambiente do processo. Há verificações dessa variável na [plataforma](../../dashboard/platform_api.py), no [gestor de carteira](../../dashboard/wallet_manager_api.py), no [Radar](../../scripts/multiasset_radar.py) e no [gestor global](../../scripts/run_global_pm.py). O uso atual é compartilhado pelo processo. A existência do cliente não significa que já haja cadastro individual ou isolamento entre usuários.

## Proposta de implementação

Separar o modelo escolhido na estratégia da autorização para pagar por uma chamada. Para o primeiro fluxo, testar com credenciais fictícias e duas contas isoladas.

1. Autenticar a pessoa e verificar acesso à estratégia e à conexão no servidor. Receber a chave por conexão protegida, para conexões persistentes guardar o segredo em um serviço dedicado e manter no cadastro apenas proprietário, provedor, apelido, estado, referência privada e datas. Escolher o serviço durante o desenho técnico.
2. Passar às tarefas apenas identificadores e a autorização da execução. No início de cada chamada, conferir proprietário, conexão ativa, modelo permitido e orçamento. Resolver a chave no servidor e criar um cliente com a credencial explícita. Nunca trocar a variável global de ambiente para atender a uma pessoa.
3. Usar destinos predefinidos pelo adaptador. Manter o segredo fora do navegador após o cadastro, dos prompts, das versões, das filas, de URLs, logs, mensagens de erro, caches e exportações. Isolar o acesso aos resultados por usuário.
4. Registrar consumo, tentativas e modelo por execução. Separar custo estimado de custo confirmado. Reservar orçamento antes de iniciar chamadas paralelas. Antes de exceder qualquer limite, aplicar a [política de custos e retomada](custos.md) e informar o ponto de parada.
5. Se a chave expirar, for removida ou perder acesso, pausar os trabalhos dependentes. Nunca usar a chave do servidor ou de outra pessoa como alternativa. A remoção local impede novos usos pelo laboratório. A revogação no provedor é uma ação separada.

Para o desenho de armazenamento, rotação, auditoria e revogação, usar como referência o [guia de gestão de segredos da OWASP](https://cheatsheetseries.owasp.org/cheatsheets/Secrets_Management_Cheat_Sheet.html).

## Quanto trabalho representa outro provedor?

| Parte reaproveitável | Parte a validar por provedor |
|---|---|
| Proprietário, autorização e ciclo de vida do segredo | Forma de autenticação, endpoint oficial e permissões |
| Estratégia, agentes e instruções | Modelos disponíveis, parâmetros suportados e limites de contexto |
| Contrato da decisão e regras de risco | Formato de resposta estruturada, recusas e validação |
| Orçamento, histórico e relatório | Preços, unidades de consumo, cotas e códigos de erro |
| Controle de repetição e cancelamento | Quais falhas permitem nova tentativa e quais podem ter gerado cobrança |

Antes de habilitar outra marca, testar o adaptador com respostas gravadas. Bloquear combinações incompatíveis antes de iniciar o experimento. Trocar de modelo precisa ficar registrado, pois pode mudar o comportamento da estratégia.

## Critérios mínimos de aceite propostos

- Duas execuções simultâneas usam apenas as conexões selecionadas e autorizadas. Uma conexão de outra conta sem autorização é rejeitada antes da chamada.
- A clonagem exige nova vinculação. Um teste com um segredo fictício confirma que o valor não aparece em logs, erros, artefatos e exportações.
- Trocar ou desativar a chave afeta também tarefas na fila. Uma chamada já enviada pode ter custo. Um tempo limite não dispara automaticamente outra cobrança.
- Estratégias determinísticas e replays existentes continuam funcionando sem chave.
- O agendamento registra quem autorizou, com qual conexão, até quando e com qual limite. A autorização do ciclo atual não se estende a usuários novos.
