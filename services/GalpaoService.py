import json
from helpers.logger import logger
from helpers.cache import get_cache, set_cache, delete_cache
from repositories.GalpaoRepository import GalpaoRepository

class GalpoesService():
    def __init__(self):
        self.galpaoRepository = GalpaoRepository()

    def getAll(self, filtros: dict = None):
        chave_cache = f"galpoes:all:{json.dumps(filtros, sort_keys=True)}"
        
        dados_cache = get_cache(chave_cache)
        if dados_cache:
            logger.info(f"Cache HIT para {chave_cache}")
            return json.loads(dados_cache)

        logger.info(f"Cache MISS para {chave_cache}")
        galpoes = self.galpaoRepository.getAll(filtros)
        
        lista_dicts = [
            {
                "id": g.id, "nome": g.nome, 
                "capacidade": g.capacidade, "tipo": g.tipo
            } for g in galpoes
        ]
        
        set_cache(chave_cache, json.dumps(lista_dicts), ttl=60)
        return galpoes

    def getByIdGalpao(self, id):
        chave_cache = f"galpoes:{id}"
        
        dados_cache = get_cache(chave_cache)
        if dados_cache:
            logger.info(f"Cache HIT para {chave_cache}")
            return json.loads(dados_cache)

        logger.info(f"Cache MISS para {chave_cache}")
        galpao = self.galpaoRepository.getByIdGalpao(id)
        
        if galpao is not None:
            dict_galpao = {
                "id": galpao.id, "nome": galpao.nome, 
                "capacidade": galpao.capacidade, "tipo": galpao.tipo
            }
            set_cache(chave_cache, json.dumps(dict_galpao), ttl=60)
        
        return galpao
    
    def create(self, data):
        galpao = self.galpaoRepository.insert(
            data["nome"], data["capacidade"], data["tipo"]
        )
        logger.info(f"Galpão criado com id: {galpao.id}")
        return galpao