# Modelo de conexões e autorização de consumo de IA

[Plano](README.md) · [Conexões](provedores.md) · [Custos](custos.md) · [Permissões](permissoes.md) · DP-72 · Política aprovada, modelo relacional proposto

## Quem executa, quem autoriza e qual conta assume o custo

O perfil concede ações como executar um experimento. A autorização de consumo define de quem é a conexão, quem pode usá-la, para qual finalidade, em que prazo e até qual limite. A reserva compromete saldo para uma tentativa concreta. Essas três verificações são independentes.

Lucas pode patrocinar o uso de uma conexão pessoal por Matheus somente no projeto da equipe, para um modelo permitido e até US$ 5 por mês. Matheus continua identificado como executor e Lucas como autorizador. O projeto da conexão no provedor assume o consumo. O patrocínio é uma autorização sobre uma conexão existente, sem copiar a chave. O cadastro deve identificar o projeto de cobrança quando conhecido. Se duas chaves usam o mesmo projeto, permitir um teto comum a ambas.

## Desenho relacional proposto

| Tabela | Dados e restrições |
|---|---|
| `ai_connections` | Nome, provedor, workspace titular, responsável, estado e referência ao projeto no provedor. Conexão pessoal pertence ao espaço pessoal. Aceitar várias conexões do mesmo fornecedor |
| `credential_versions` | Conexão, versão, referência privada do segredo, validade, vínculo à sessão quando temporária, ativação e revogação. Preservar metadados para auditoria após remover o segredo |
| `usage_grants` | Conexão, autorizador, beneficiário, workspace de uso, operação ou recurso permitido, modelos, período, permissão de agendar e revogação. Restringir delegação e revalidar a participação |
| `run_bindings` | Execução, etapa ou grupo de agentes, executor, conexão e autorização escolhidas. Exibir antes de iniciar. Bloquear mudança automática de pagador |
| `budget_limits` | Escopo, teto, moeda, periodicidade, fuso e política ao atingir o limite. Abranger os cinco escopos da DP-48, equipe, conexão e patrocínio quando aplicáveis |
| `budget_periods` | Um registro por limite e início do período, com total confirmado e total comprometido. Conciliar uma resposta tardia no período da reserva |
| `inference_attempts` | Chamada lógica, tentativa física, vínculo, versão da credencial, modelo, tarifa usada, estado e identificador externo quando disponível. Unicidade por chamada e número de tentativa |
| `budget_reservations` | Uma linha por tentativa e período de limite atingido, com valor e estado. Um único custo pode consumir vários limites simultaneamente |
| `usage_events` | Eventos de consumo e ajustes por tentativa, com tokens, moeda, valores estimados ou confirmados e identificador único de conciliação. Somar o consumo uma vez, independentemente da quantidade de limites |

Usar valores monetários exatos com precisão suficiente para frações de centavo. Propor uma moeda por orçamento e impedir comparações diretas entre moedas diferentes. As tabelas representam responsabilidades iniciais. Detalhar chaves estrangeiras, índices e tabelas de associação no desenho físico.

## Segredos e ciclo de vida

Seguir a [DP-59](provedores.md) e as [orientações da OWASP](https://cheatsheetseries.owasp.org/cheatsheets/Secrets_Management_Cheat_Sheet.html). Guardar o segredo persistente em serviço dedicado e manter apenas a referência privada no banco. Vincular a credencial temporária à sessão e impedir seu uso em agendamentos. Usar credenciais fictícias no desenvolvimento até decidir o armazenamento local. A fila recebe identificadores. A chave não entra em versões, prompts, logs, eventos ou exportações.

Ao trocar a chave, registrar a versão usada em cada tentativa. Exigir nova autorização se mudar o projeto pagador. Revalidar direitos e validade antes do envio. Revogar uma autorização impede novas chamadas, inclusive em tarefas retomadas. Conciliar o que já foi enviado. Uma estratégia sem IA ou uma leitura de replay não precisa de conexão paga.

## Reserva concorrente no PostgreSQL

1. Mostrar previsão e limites antes de iniciar. Para um teto rígido, limitar os parâmetros da chamada e reservar um limite superior conservador segundo a tarifa e os itens cobrados. Se o custo não puder ser limitado, bloquear esse modo. A previsão média sozinha não garante o teto.
2. Em transação curta, validar a autorização, garantir unicidade da tentativa e bloquear os períodos aplicáveis em ordem estável. Verificar em todos o saldo `teto - confirmado - comprometido`. Se faltar saldo em um deles, aplicar a política da DP-48 sem deixar reservas parciais. Ver [bloqueios no PostgreSQL](https://www.postgresql.org/docs/current/explicit-locking.html).
3. Confirmar as reservas juntas e liberar a transação antes da chamada externa. Somente um worker pode assumir o envio da tentativa. Uma retomada deve consultar o estado antes de despachar de novo.
4. Conciliar uma única vez, atualizar os saldos e devolver eventual diferença. Em caso de resposta incerta, manter o valor comprometido até esclarecer o consumo. Não repetir automaticamente uma chamada potencialmente cobrada. Uma nova tentativa autorizada exige reserva própria.
5. Registrar divergências de tarifa ou cobrança e bloquear novos gastos afetados enquanto o saldo for insuficiente. Os limites internos cobrem apenas chamadas coordenadas pelo laboratório. O uso externo da mesma chave ou projeto pode alterar a fatura.

## Exemplo para a prova de concorrência

Restam US$ 1,00 no teto da equipe. A reserva de US$ 0,70 de A deixa US$ 0,30. B pede US$ 0,60 e aguarda sob a política de pausa. Se A confirmar US$ 0,40, libera US$ 0,30. B pode então reservar US$ 0,60 após revalidar todos os limites. Se A ficar com custo incerto, B permanece bloqueado.

Testar com dois workers reais, inverter a ordem de chegada, repetir uma confirmação e revogar a autorização durante uma pausa. Conferir que nenhuma operação duplica a cobrança contabilizada e que o saldo de outra conexão não é utilizado.

## DP-72 · Autorização híbrida

Permitir confirmação individual para uma execução ou autorização recorrente explícita com prazo, escopo e teto. Configurar por finalidade e combinar as duas modalidades, inclusive para exigir aprovação adicional acima de um valor. Antes do início, mostrar executor, autorizador, conexão pagadora, estimativa e limites. Um teste avulso pode exigir confirmação individual, enquanto um pipeline diário usa uma autorização recorrente válida.

- Limitar valores monetários por hora, dia, semana e mês, além dos escopos da DP-48. Configurar também limites de tokens, chamadas e tarefas simultâneas.
- Restringir usuários, perfis, workspaces, estratégias, agentes, pipelines, experimentos, execuções e modelos permitidos. Verificar todas as condições aplicáveis e a validade do acesso.
- Permitir alertas progressivos, aprovação adicional por valor, suspensão imediata de novas chamadas e revogação a qualquer momento. Preservar a contabilização de chamadas já enviadas. Um alerta ou uma confirmação individual não elimina os demais tetos.
- Na modelagem física, distinguir contadores por período de vagas simultâneas. Uma chamada finalizada devolve a vaga, preservando o consumo do período. Revalidar antes de cada nova chamada ou retomada.
