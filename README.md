## Atividade 3 - Criação de Dockerfile para aplicações Front e Back

**Aluno:** Júlio Soares da Silva  
**Disciplina:** Gerência e Configuração de Serviços para Internet  

## Sobre o Projeto

A **GalinaceosApi** é uma API RESTful desenvolvida em Flask em outra disciplina para gerenciamento de dados de avicultura. O foco desta atividade é a **containerização** desta aplicação, criando um ambiente isolado para a API e para o Banco de Dados utilizando Docker.

## Tecnologias Utilizadas
- **Python 3.12**
- **Flask** e **Flask-RESTful**
- **SQLAlchemy** (ORM)
- **PostgreSQL** (Banco de Dados)
- **Docker** (Containerização)

---

## Clonando e executando o projeto

```bash
git clone https://github.com/SsJulio/GalinaceosApi
cd GalinaceosApi
git checkout feat/galinaceos-dockerfile
```
---

## Como executar o projeto (Ambiente Docker)

Para executar o projeto, precisamos subir o banco de dados e a API em containers separados e garantir que eles se comuniquem.

### Passo 1: Subir o Banco de Dados (PostgreSQL)

O primeiro passo é criar o container do banco. Utilize o comando abaixo (lembre-se de substituir os `parâmetros` por credenciais, que devem ser idênticas às do seu arquivo `.env`):

```bash
docker run -d \
  --name postgres_galinaceos \
  -e POSTGRES_USER=seu_usuario \
  -e POSTGRES_PASSWORD=sua_senha \
  -e POSTGRES_DB=galinaceos_db \
  -p 5436:5432 \
  postgres:18.4-alpine3.23
```

### Passo 2: Construir a imagem da API

Com o banco rodando, vamos construir a imagem da nossa API. O comando deve ser executado na raiz deste projeto:

```bash
docker build -t galinaceos-api .
```

### Passo 3: Conectar a API ao Banco de Dados

Para que a API encontre o banco, precisamos configurar o `DB_HOST` no arquivo `.env`. Existem diferentes formas de fazer isso, e abaixo documentamos as duas abordagens testadas.

#### Abordagem A: Comunicação via IP do Container (Bridge Network)
A API precisa do IP interno do container do banco. Para descobrir esse IP, você pode usar duas técnicas:

**Técnica 1 (Comando Docker):**
```bash
docker inspect -f '{{range .NetworkSettings.Networks}}{{.IPAddress}}{{end}}' postgres_galinaceos
```

**Técnica 2 (Entrando no container):**
```bash
docker exec -it postgres_galinaceos /bin/bash
hostname -I
exit
```

Com o IP em mãos (ex: `172.17.0.2`), edite o seu `.env`:
```env
DB_HOST=172.17.0.2
DB_PORT=5432  # Nota: Deve ser a porta interna do container (5432), e não a mapeada no host (5436)
```

Suba o container da API passando as variáveis de ambiente:
```bash
docker run -d \
  --name galinaceos-api-container \
  -p 5000:5000 \
  --env-file .env \
  galinaceos-api
```

#### Abordagem B: Comunicação via Network Host
Nesta abordagem, o container da API usa a rede do próprio computador (host). Assim, ele consegue enxergar o banco na porta mapeada (5436) via `localhost`.

Edite o seu `.env`:
```env
DB_HOST=localhost
DB_PORT=5436
```

Suba o container sem mapear portas (o `--network host` já expõe a porta 5000 automaticamente):
```bash
docker run -d \
  --name galinaceos-api-container \
  --network host \
  --env-file .env \
  galinaceos-api
```

*(Nota: Embora seja possível copiar o arquivo `.env` diretamente para dentro da imagem no Dockerfile, isso não é uma boa prática de segurança. Por isso, foi usado o `--env-file` no momento da execução).*

### Passo 4: Testar a API

Com a API rodando, acesse os endpoints no seu navegador:

- Health Check: http://localhost:5000/health
- Aviários: http://localhost:5000/avicultores
- Galpões: http://localhost:5000/galpoes
- Galináceos: http://localhost:5000/galinaceos

---

## 📋 Endpoints Disponíveis

Mapeamento das rotas implementadas no `app.py`:

| Método | Endpoint | Descrição |
| :--- | :--- | :--- |
| GET | `/health` | Verifica a saúde da API |
| GET | `/avicultores` | Lista todos os avicultores |
| GET | `/avicultores/<id>` | Busca um avicultor específico |
| GET | `/avicola` | Lista os dados da avícola |
| GET | `/enderecos` | Lista os endereços |
| GET | `/galpoes` | Lista os galpões |
| GET | `/galinaceos` | Lista os galináceos |