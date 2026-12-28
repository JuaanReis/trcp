# Guia de uso

Execute os comandos na raiz do projeto. Os exemplos HTTP usam a porta 5300 conforme `provider/conf/config.json`.

## Terminal

```powershell
python -m interface.cli
```

Use as setas para navegar, Espaço para marcar categorias e Enter para confirmar. A nova prospecção solicita categorias, cidade, estado e coordenadas. O modo paralelo divide a área em regiões e limita as consultas simultâneas conforme a configuração.

As opções de leads salvos e pesquisa consultam o SQLite. Os filtros ajudam a localizar registros por contatos. Estatísticas mostram contagens e médias dos registros. A exportação permite escolher CSV, JSON, Excel ou Word e o destino.

## API

```powershell
python -m interface.api
```

Abra [Swagger](http://127.0.0.1:5300/docs) ou consulte as rotas abaixo.

| Método | Caminho | Uso |
| --- | --- | --- |
| GET | /categories | Catálogo completo |
| GET | /categories/suggest?text=cafe&limit=20 | Buscar categorias |
| GET | /area?radius_km=1 | Estimar área pelo IP da máquina servidora |
| POST | /new-prospecting | Buscar e, por padrão, salvar leads |
| POST | /search-businesses | Buscar sem salvar |
| POST | /search-regions | Buscar em regiões explícitas |
| POST | /prioritize | Separar leads por preferências |
| POST | /matches-preferences | Verificar preferências de cada lead |
| GET | /leads | Listar registros salvos |
| POST | /leads | Salvar uma lista de leads |
| GET | /statistics | Consultar estatísticas |
| GET | /leads/export?format=csv | Baixar os leads salvos |

### Nova prospecção

Exemplo PowerShell com JSON UTF-8. Consulte os IDs disponíveis em `/categories/suggest` antes de escolher categorias.

```powershell
$body = @'
{
  "categories": ["leisure:fitness_centre"],
  "city": "São Paulo",
  "state": "SP",
  "bbox": [-23.60, -46.70, -23.50, -46.60],
  "max_workers": 2,
  "parts": 2,
  "preferences": {"website": "present", "phone": "any"},
  "save": true
}
'@
[System.IO.File]::WriteAllText("$PWD\body.json", $body, [System.Text.UTF8Encoding]::new($false))
curl.exe -X POST "http://127.0.0.1:5300/new-prospecting" `
  -H "Content-Type: application/json" `
  --data-binary "@body.json"
```

`bbox` contém sul, oeste, norte e leste, nessa ordem. Use ponto decimal, sul menor que norte e oeste menor que leste. Cidade e estado rotulam os resultados. A área é determinada pelas coordenadas.

`parts` divide o retângulo em faixas de latitude. `max_workers` limita a concorrência. A API aceita até 100 partes e 50 workers. Comece com valores baixos para reduzir a carga na Overpass.

`save: false` desativa o salvamento. A resposta contém `leads`, `saved`, `preferred` e `remaining`. Preferências organizam os resultados e não excluem registros salvos. Para site, use `any`, `present` ou `missing`. Para telefone, também existem `nine_digits` e `eight_digits`.

### Outras buscas

`/search-businesses` recebe categorias, cidade, estado, bbox e opções de partes e workers. `/search-regions` recebe categorias, uma lista `regions` de objetos com `city`, `state` e `bbox`, e `max_workers`. Ambos retornam leads sem salvar automaticamente.

Para priorizar, envie `{"leads": [...], "preferences": {"website": "present"}}` a `/prioritize` ou `/matches-preferences`. Para salvar, envie a lista de objetos diretamente a `POST /leads`.

### Exportar

```powershell
curl.exe "http://127.0.0.1:5300/leads/export?format=xlsx" -o leads.xlsx
```

Os formatos aceitos são `csv`, `json`, `xlsx` e `docx`. A exportação inclui todos os registros salvos e não modifica o banco.

## Configuração e problemas comuns

Em `provider/conf/config.json`, ajuste `api.host`, `api.port` e os parâmetros de rede. A configuração é carregada na inicialização. Reinicie o processo após alterações.

- HTTP 422 indica corpo ou parâmetros incompatíveis com o esquema.
- HTTP 400 pode indicar categoria ou coordenadas inválidas.
- HTTP 502 pode indicar falha na consulta externa. Confira a conexão e reduza a concorrência.
- Sem resultados, confira o bbox e os IDs de categoria. A cobertura do OpenStreetMap varia.
- A configuração atual pode consultar um serviço de localização por IP na inicialização quando `system.bounding_box` está vazio.

O banco fica em `data/leads.sqlite3`. Repetir uma busca pode inserir registros repetidos. Faça backup do SQLite antes de operações externas no arquivo.
