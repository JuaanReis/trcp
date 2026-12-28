# TRCP

O TRCP encontra estabelecimentos por categoria e área geográfica usando dados do OpenStreetMap via Overpass. Permite salvar leads em SQLite, consultar registros, priorizar resultados e exportar arquivos. Há uma interface de terminal e uma API HTTP com FastAPI.

## Instalação

Na raiz do projeto, com Python 3.12 e PowerShell

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

É necessário acesso à internet para prospecção e para a localização por IP. A configuração fica em `provider/conf/config.json`.

## Executar

Terminal interativo

```powershell
.\.venv\Scripts\python.exe -m interface.cli
```

API

```powershell
.\.venv\Scripts\python.exe -m interface.api
```

Na configuração padrão, a API usa a porta 5300. A documentação interativa fica em [http://127.0.0.1:5300/docs](http://127.0.0.1:5300/docs). O host padrão `0.0.0.0` aceita conexões pelas interfaces de rede. Para acesso apenas local, altere `api.host` para `127.0.0.1`.

## Documentação

- [Guia de uso](docs/USAGE.md) — terminal, API, exemplos e exportação.
- [Arquitetura](docs/ARCHITECTURE.md) — módulos, fluxo de dados e dependências.

## Observações

Os resultados dependem da cobertura e atualização do OpenStreetMap. Cidade e estado são rótulos; as coordenadas definem a área pesquisada. A ausência de um contato no cadastro não comprova que ele não exista.
