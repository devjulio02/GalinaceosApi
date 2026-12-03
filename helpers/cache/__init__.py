import redis
from helpers.enviroment import enviroment
from helpers.logger import logger

# Configuração da conexão com o Redis
REDIS_HOST = enviroment.get("REDIS_HOST", "localhost")
REDIS_PORT = int(enviroment.get("REDIS_PORT", 6379))
REDIS_DB = int(enviroment.get("REDIS_DB", 0))

# Cria o cliente Redis global
redis_client = redis.Redis(
    host=REDIS_HOST,
    port=REDIS_PORT,
    db=REDIS_DB,
    decode_responses=True  # Converte bytes para string automaticamente
)

def get_cache(key: str):
    #Busca um valor no cache.
    #Retorna None se a chave não existir ou se o Redis estiver offline.
    try:
        return redis_client.get(key)
    except redis.ConnectionError:
        logger.warning(f"Redis indisponível. Cache miss para: {key}")
        return None

def set_cache(key: str, value: str, ttl: int = 60):
    #Salva um valor no cache com tempo de expiração (TTL em segundos).
    #Padrão: 60 segundos.
    try:
        redis_client.setex(key, ttl, value)
    except redis.ConnectionError:
        logger.warning(f"Redis indisponível. Falha ao salvar cache: {key}")

def delete_cache(key: str):
    #Remove uma chave específica do cache (útil para invalidação).
    try:
        redis_client.delete(key)
    except redis.ConnectionError:
        logger.warning(f"Redis indisponível. Falha ao deletar cache: {key}")