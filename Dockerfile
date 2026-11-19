# ETAPA 1: Builder 
FROM python:3.12 AS builder

WORKDIR /app

# Copia o requirements e instala as dependências
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# ETAPA 2: Production Execução
FROM python:3.12

WORKDIR /app

# Copia as dependências instaladas da ETAPA 1 para cá
COPY --from=builder /usr/local/lib/python3.12/site-packages /usr/local/lib/python3.12/site-packages
COPY --from=builder /usr/local/bin /usr/local/bin

# Copia o código-fonte
COPY . .

EXPOSE 5000

# Roda o Flask
CMD ["flask", "run", "--host=0.0.0.0", "--port=5000"]