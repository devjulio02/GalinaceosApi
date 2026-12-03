## Atividade 4 - Cache e Serviços com Redis

**Aluno:** Júlio Soares da Silva  
**Disciplina:** Gerência e Configuração de Serviços para Internet  

## Sobre o Projeto

Este projeto é uma evolução da **GalinaceosApi**, uma API RESTful desenvolvida em Flask para gerenciamento de dados de avicultura. O foco desta atividade é a implementação de **Cache com Redis** para otimizar a leitura de dados e a orquestração de todos os serviços (API, Banco de Dados e Cache) utilizando **Docker Compose**.

A solução adota o padrão **Cache-Aside**: a API consulta o Redis antes de ir ao banco de dados. Se o dado estiver no cache (Hit), ele é retornado instantaneamente. Se não (Miss), a API busca no PostgreSQL, salva no Redis com um tempo de expiração (TTL) e retorna a resposta.

## Tecnologias e Ferramentas
- **Python 3.12** e **Flask**
- **PostgreSQL** (Banco de Dados Relacional)
- **Redis** (Cache em Memória)
- **Docker** e **Docker Compose** (Orquestração)

---

## Arquitetura da Solução

A infraestrutura é composta por **3 serviços** interconectados por uma rede interna do Docker (`galinaceos-net`):

1.  **`db`**: Container PostgreSQL (responsável pela persistência).
2.  **`cache`**: Container Redis (responsável pelo cache).
3.  **`api`**: Container da aplicação Flask (que se comunica com os dois anteriores).

A API **não expõe** o banco nem o Redis para o host. Apenas a porta 5001 da API é mapeada para o seu computador.

---

## Clonando e executando o projeto

```bash
git clone https://github.com/SsJulio/GalinaceosApi
cd GalinaceosApi
git checkout feat/galinaceos-redis
```
---

## Como executar o projeto (Docker Compose)

### Pré-requisitos
- Docker e Docker Compose instalados.
- O arquivo `.env` na raiz do projeto com as credenciais do banco (`DB_USER`, `DB_PASSWORD`, `DB_NAME`).

### Passo 1: Subir o ambiente
Na raiz do projeto, execute:

```bash
docker compose up -d --build
```
*(O `--build` garante que a imagem da API seja reconstruída com a nova dependência do Redis).*

### Passo 2: Verificar o status
```bash
docker ps
```
Você deve ver os 3 containers com status `Up`: `galinaceos-db-compose`, `galinaceos-redis-compose` e `galinaceos-api-compose`.

### Passo 3: Popular o Banco de Dados
Como o container do Compose cria um volume novo e vazio, é necessário popular as tabelas, você pode usar o Insomnia ou `curl` para fazer os POSTs nas rotas, conforme a seção de Endpoints.

### Exemplos de posts

```json
//POST de endereço 
{
  "logradouro": "Rua das Galinhas",
  "cep": "58000000",
  "numero": 123,
  "avicultor_id": 1
}

//POST de galpão
{
  "nome": "Galpão A",
  "capacidade": 1000,
  "tipo": "Pressão negativa"
}

//POST de avícola
{
  "endereco": "Sítio Boa Esperança, Km 12",
  "territorio": "10.5"
}
```

### Passo 4: Testar o Cache
A API está disponível em `http://localhost:5001`. Para ver o cache em ação, faça uma requisição `GET` duas vezes seguidas para o mesmo endpoint. O log da API mostrará a diferença:

```bash
# Acompanhe os logs em tempo real
docker compose logs -f api
```

- **1ª requisição:** `Cache MISS` (busca no PostgreSQL).
- **2ª requisição:** `Cache HIT` (busca no Redis, muito mais rápido).

**Teste de performance (opcional):** No Insomnia, observe o tempo de resposta. O `Cache HIT` será na casa dos **2-5 ms**, enquanto o `MISS` será de **30-50 ms**.

---

## Entidades com Cache Implementado

Para garantir a integridade da arquitetura original e o foco no escopo da atividade, o cache foi implementado nas seguintes entidades:

| Entidade | Endpoints com Cache | Justificativa |
| :--- | :--- | :--- |
| **Galpões** | `GET /galpoes` e `GET /galpoes/<id>` | Entidade principal, com CRUD completo. |
| **Avícolas** | `GET /avicola` e `GET /avicola/<id>` | Entidade principal, com CRUD completo. |
| **Endereços** | `GET /enderecos` e `GET /enderecos/<id>` | Entidade de suporte, com criação e leitura. |

**Decisões de Projeto:**

- **Galináceos:** A versão original do projeto foi concebida como uma tabela de consulta/relatório, **sem métodos de criação (`POST`)**. Para preservar essa característica e não alterar o escopo original, o cache não foi implementado no `GalinaceoService`, a tabela permanece vazia no ambiente de testes.
- **Avicultores:** A entidade possui um campo `nascimento` do tipo `datetime`. O Redis armazena dados como strings (JSON). Para manter a compatibilidade com o `marshal` do Flask-RESTful e **preservar a estrutura original do Controller**, a implementação do cache nesta entidade foi postergada. A solução exigiria uma refatoração do Controller o que fugiria ao escopo da atividade ou uma conversão complexa de tipos no Service.

---

## Estrutura do Docker Compose

O arquivo `docker-compose.yml` define os 3 serviços e a rede isolada. As variáveis de ambiente da API são injetadas diretamente no YAML (`DB_HOST=db`, `REDIS_HOST=cache`), sobrescrevendo o `.env` local para garantir a comunicação interna.

*(Nota: O volume do PostgreSQL 18+ deve ser montado em `/var/lib/postgresql` e não em `/data`, conforme a documentação oficial da imagem).*

---

## Comandos de Gerenciamento

```bash
# Parar os containers
docker stop

# Iniciar os containers novamente
docker start

#Derrubar mantendo os volumes
docker compose down

# Derrubar tudo (remove containers, rede e volumes)
docker compose down -v

#subir os containers
docker compose up -d

# Ver os logs de um serviço específico
docker compose logs -f api
```