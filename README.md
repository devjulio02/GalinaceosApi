# GalinaceosApi - Atividade 3 (Unificação das APIs)

API desenvolvida com Flask para extração, persistência e filtragem de dados sobre a avicultura, unificando os domínios de Avicultor e Galináceos e utilizando as melhores práticas de mapeamento objeto-relacional.

## Funcionalidades do Projeto

* **ORM e Padrão RESTful**: Arquitetura totalmente refatorada para utilizar **SQLAlchemy** como framework principal de banco de dados e **Flask-RESTful** para estruturação padronizada das rotas e recursos.
* **Filtros Dinâmicos Sensíveis**: Endpoints de listagem aplicam filtros avançados via *Query Parameters* dinamicamente, permitindo buscas parciais e ignorando acentos/maiúsculas utilizando `ilike` e `unaccent` nativo do PostgreSQL.
* **Processo de ETL**: Script automatizado (`extracao_csv.py`) que consome dados brutos diretamente do arquivo `.csv` do IBGE, realizando a limpeza e formatação usando Pandas.
* **Persistência Relacional**: Armazenamento robusto estruturado em banco de dados PostgreSQL executado em container isolado via Docker.

## Endpoints e Métodos HTTP Disponíveis

A API segue estritamente a especificação de endpoints solicitada:

- `/health` [GET]
- `/avicultores` [GET, POST, PUT, DELETE]
- `/avicultores/<id>` [GET]
- `/avicola` [GET, POST, PUT, DELETE]
- `/avicola/<id>` [GET]
- `/enderecos` [GET, POST]
- `/galpoes` [GET, POST]
- `/galpoes/<id>` [GET]
- `/galinaceos` [GET]

Todos os métodos de listagem de entidades suportam filtragem baseada em seus atributos diretos.