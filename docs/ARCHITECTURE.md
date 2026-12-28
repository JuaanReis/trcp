# Arquitetura

## Organização

| Caminho | Responsabilidade |
| --- | --- |
| `core/` | Catálogo, geografia, consultas, mapeamento, busca, prioridades e exportação |
| `provider/` | Interface pública das funções, configuração, acesso HTTP e persistência |
| `provider/conf/` | Carregamento de `config.json` |
| `provider/network/` | Cliente HTTP, cabeçalhos, tentativas e transporte Overpass |
| `provider/database/` | Conexão SQLite, esquema, consultas, gravação e estatísticas |
| `interface/cli/` | Menus Questionary e apresentação no terminal |
| `interface/api/` | Aplicação FastAPI, tratamento de erros e inicialização Uvicorn |
| `interface/api/routes/` | Rotas de prospecção, banco e exportação |
| `data/` | Banco SQLite local |

## Fluxo de prospecção

1. A CLI ou a API recebe categorias e coordenadas.
2. `core/service.py` valida as regiões e coordena consultas com `ThreadPoolExecutor`.
3. `core/query.py` monta a consulta e `provider/network/transport.py` consulta a Overpass.
4. `core/mapping.py` reúne objetos OSM e cria instâncias de `Lead`.
5. `core/new_prospecting.py` coordena busca, salvamento opcional e priorização.
6. A interface apresenta ou serializa o resultado.

Uma falha de região interrompe a busca agregada. Tarefas já iniciadas podem continuar até terminar. A deduplicação por objeto OSM ocorre dentro da busca.

## Persistência e exportação

`provider/database/connection.py` gerencia transações e fecha conexões. O esquema é criado por `init_db`. Os dados de redes sociais são armazenados como JSON. As funções de leitura, gravação e estatísticas ficam em módulos separados.

`core/lead_export.py` gera bytes nos formatos CSV, JSON, XLSX e DOCX. A rota de exportação devolve esses bytes como download HTTP. A CLI possui sua própria interface interativa de exportação.

## Configuração e limites

O arquivo `provider/conf/config.json` concentra opções de rede, API e terminal. O cliente HTTP usa `httpx`. O transporte Overpass trata falhas temporárias e respeita `Retry-After` nas novas tentativas. O número de workers limita a concorrência de cada busca.

A API usa rotas síncronas para operações bloqueantes. O servidor padrão não implementa autenticação. Restrinja o acesso de rede antes de expor o serviço a terceiros.
