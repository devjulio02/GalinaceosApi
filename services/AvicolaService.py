import json
from helpers.logger import logger
from helpers.cache import get_cache, set_cache
from repositories.AvicolaRepository import AvicolaRepository

class AvicolasService():
    def __init__(self):
        self.avicolaRepository = AvicolaRepository()

    def getAll(self, filtros: dict = None):
        chave_cache = f"avicolas:all:{json.dumps(filtros, sort_keys=True)}"
        
        dados_cache = get_cache(chave_cache)
        if dados_cache:
            logger.info(f"Cache HIT para {chave_cache}")
            return json.loads(dados_cache)

        logger.info(f"Cache MISS para {chave_cache}")
        avicolas = self.avicolaRepository.getAll(filtros)
        
        lista_dicts = [
            {"id": a.id, "endereco": a.endereco, "territorio": a.territorio}
            for a in avicolas
        ]
        
        set_cache(chave_cache, json.dumps(lista_dicts), ttl=60)
        return avicolas

    def getByIdAvicola(self, id):
        chave_cache = f"avicolas:{id}"
        
        dados_cache = get_cache(chave_cache)
        if dados_cache:
            logger.info(f"Cache HIT para {chave_cache}")
            return json.loads(dados_cache)

        logger.info(f"Cache MISS para {chave_cache}")
        avicola = self.avicolaRepository.getByIdAvicola(id)
        
        if avicola is not None:
            dict_avicola = {"id": avicola.id, "endereco": avicola.endereco, "territorio": avicola.territorio}
            set_cache(chave_cache, json.dumps(dict_avicola), ttl=60)
        
        return avicola

    def create(self, data):
        avicola = self.avicolaRepository.insert(
            data["endereco"], data["territorio"]
        )
        logger.info(f"Avícola criada com id: {avicola.id}")
        return avicola

    def update(self, id, data):
        avicola = self.avicolaRepository.update(
            id, data["endereco"], data["territorio"]
        )
        if avicola is None:
            return None
        logger.info(f"Avícola {id} atualizada")
        return avicola

    def delete(self, id):
        removido = self.avicolaRepository.delete(id)
        logger.info(f"Avícola {id} removida: {removido}")
        return removido