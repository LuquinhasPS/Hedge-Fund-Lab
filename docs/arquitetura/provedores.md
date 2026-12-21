# Chaves pessoais e integração com provedores de IA

[Voltar ao plano](README.md) · **Proposta para a primeira integração** · Q3

## O que o usuário faria

Em Conexões, Lucas escolhe Gemini, dá um nome à conexão, informa a chave e confirma o teste após ver se haverá consumo. A plataforma exibe a situação da conexão e permite substituí-la ou desconectá-la. Ao executar uma estratégia, Lucas escolhe uma das próprias conexões compatíveis com o modelo.

Se Matheus clonar a estratégia, ele recebe a configuração e os prompts compartilháveis. Para fazer chamadas, precisa vincular uma conexão autorizada conforme a política do [workspace](workspaces.md). A cópia não transfere permissões, saldo, registros privados ou acesso à chave de Lucas.

Uma chave de API dá acesso aos recursos do projeto associado no provedor. Explicar ao usuário qual projeto ou conta pode consumir cota e gerar despesas, sem prometer cobertura por assinatura pessoal de chat. Consultar a [documentação de chaves do Gemini](https://ai.google.dev/gemini-api/docs/api-key).

## O que já temos no código

Na revisão 702bcd9, [LLMClient e GeminiLLMClient](../../src/agents/llm_client.py) já oferecem uma interface comum e aceitam uma chave explícita no cliente Gemini. O mesmo arquivo inclui AgentRouterLLMClient e um cliente simulado.

O [servidor](../../dashboard/server.py) carrega GEMINI_API_KEY no ambiente do processo. Há verificações dessa variável na [plataforma](../../dashboard/platform_api.py), no [gestor de carteira](../../dashboard/wallet_manager_api.py), no [Radar](../../scripts/multiasset_radar.py) e no [gestor global](../../scripts/run_global_pm.py). O uso atual é compartilhado pelo processo. A existência do cliente não significa que já haja cadastro individual ou isolamento entre usuários.

## Proposta para a primeira versão

Começar com um provedor e uma conexão ativa por usuário. Separar o modelo escolhido na estratégia da autorização para pagar por uma chamada. Para o primeiro fluxo, testar com credenciais fictícias e duas contas isoladas.

1. Autenticar a pessoa e verificar acesso à estratégia e à conexão no servidor. Receber a chave por conexão protegida, persistir em um serviço de segredos e manter no cadastro apenas proprietário, provedor, apelido, estado, referência privada e datas. Escolher o serviço durante o desenho técnico.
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

- Duas execuções simultâneas de usuários diferentes usam somente seus próprios clientes. Um identificador de conexão de outra conta é rejeitado antes da chamada.
- A clonagem exige nova vinculação. Um teste com um segredo fictício confirma que o valor não aparece em logs, erros, artefatos e exportações.
- Trocar ou desativar a chave afeta também tarefas na fila. Uma chamada já enviada pode ter custo. Um tempo limite não dispara automaticamente outra cobrança.
- Estratégias determinísticas e replays existentes continuam funcionando sem chave.
- O agendamento registra quem autorizou, com qual conexão, até quando e com qual limite. A autorização do ciclo atual não se estende a usuários novos.

## Decisão pendente · Q3

Definir quando usar a conexão pessoal, uma conexão do workspace ou uma autorização limitada de patrocínio. Distinguir o acesso para executar do acesso para administrar uma conexão.

Guardar chaves para execuções futuras permite agendar tarefas sem a presença do usuário. A alternativa é pedir a chave por sessão e adiar o agendamento de IA individual. Recomenda-se decidir essa questão junto com autenticação, política de gastos e responsabilidade por dados enviados ao provedor.
