# Stack proposta para a primeira versão local

[Plano](README.md) · [Q7](decisoes.md) · [Arquitetura técnica](tecnica.md)

O plano já prevê repositório novo, Docker Compose, armazenamento local, backend modular, motor compartilhado e [fila em PostgreSQL](central.md). As escolhas abaixo são recomendações para validação antes da implementação.

| Parte | Proposta | Aplicação no laboratório |
|---|---|---|
| Interface | React, TypeScript e Vite | Aplicação web com telas de carteiras, experimentos e execução |
| Interface e dados | Tailwind CSS, shadcn/ui e TanStack Query | Componentes visuais compartilhados e consultas com atualização controlada |
| Editor e gráficos | [React Flow](https://reactflow.dev/learn/customization/custom-nodes) e Apache ECharts | Nós personalizados, parâmetros, conexões e séries de desempenho. Separar o layout do JSON executável |
| API | Python, FastAPI e Pydantic | Validar contratos no servidor e gerar tipos do cliente a partir de OpenAPI |
| Comunicação | REST e [eventos enviados pelo servidor](https://fastapi.tiangolo.com/tutorial/server-sent-events/) | Comandos por HTTP e progresso da Central por SSE, com consulta do estado após reconexão |
| Persistência | PostgreSQL, SQLAlchemy, Psycopg e Alembic | Usar o mesmo banco da fila para dados relacionais, versões em JSONB e resumos. Controlar mudanças de esquema por migrações |
| Motor e worker | Python, asyncio e processos limitados | Sobrepor esperas de rede. Isolar cálculos pesados e respeitar a ordem temporal de cada carteira |
| Séries e arquivos | [Polars](https://docs.pola.rs/user-guide/lazy/sources_sinks/), NumPy e Parquet com Zstandard | Filtrar séries por período e colunas. Armazenar evidências textuais extensas separadamente e medir o ganho real |
| IA | SDK oficial Google Gen AI através de um adaptador | Começar com Gemini e usar respostas simuladas nos testes locais |
| Qualidade | pytest, Ruff, Vitest e Playwright | Testes do motor, banco real de teste, componentes e fluxos completos |
| Ambiente | uv, pnpm e Docker Compose | Fixar dependências e iniciar web, API, worker e PostgreSQL. API e worker compartilham a imagem |

## Ordem de validação

Começar com uma estratégia de médias móveis, dados congelados e um experimento sem IA. Gravar progresso no PostgreSQL, interromper e retomar o worker, conferir caixa e posições e abrir um único pregão sem carregar o replay inteiro. Medir tempo, memória e bytes lidos. Validar o editor em uma prova pequena de conexão entre componentes, mantendo a interface completa para uma etapa posterior.

Manter versões exatas dos pacotes para a criação do repositório, quando será possível testar compatibilidade e gravar arquivos de dependências. Definir autenticação e gestão de credenciais antes da integração real com provedores e dos testes colaborativos.
