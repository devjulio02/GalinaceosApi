import json
from marshmallow import ValidationError

from helpers.logger import logger
from helpers.cache import get_cache, set_cache
from repositories.EnderecoRepository import EnderecoRepository
from services.AvicultorService import AvilcultorService


class EnderecoService():
    def __init__(self):
        self.enderecoRepository = EnderecoRepository()

    def _validarAvicultor(self, avicultor_id):
        avicultor = AvilcultorService().getByIdAvicultor(avicultor_id)
        if avicultor is None:
            raise ValidationError({"avicultor_id": ["Avicultor não encontrado."]})

    def getAll(self, filtros: dict = None):
        chave_cache = f"enderecos:all:{json.dumps(filtros, sort_keys=True)}"
        
        dados_cache = get_cache(chave_cache)
        if dados_cache:
            logger.info(f"Cache HIT para {chave_cache}")
            return json.loads(dados_cache)

        logger.info(f"Cache MISS para {chave_cache}")
        enderecos = self.enderecoRepository.getAll(filtros)
        
        lista_dicts = [
            {
                "id": e.id, 
                "logradouro": e.logradouro, 
                "cep": e.cep, 
                "numero": e.numero, 
                "avicultor_id": e.avicultor_id
            } for e in enderecos
        ]
        
        set_cache(chave_cache, json.dumps(lista_dicts), ttl=60)
        return enderecos

    def getByIdEndereco(self, id):
        chave_cache = f"enderecos:{id}"
        
        dados_cache = get_cache(chave_cache)
        if dados_cache:
            logger.info(f"Cache HIT para {chave_cache}")
            return json.loads(dados_cache)

        logger.info(f"Cache MISS para {chave_cache}")
        endereco = self.enderecoRepository.getByIdEndereco(id)
        
        if endereco is not None:
            dict_endereco = {
                "id": endereco.id, 
                "logradouro": endereco.logradouro, 
                "cep": endereco.cep, 
                "numero": endereco.numero, 
                "avicultor_id": endereco.avicultor_id
            }
            set_cache(chave_cache, json.dumps(dict_endereco), ttl=60)
        
        return endereco

    def create(self, data):
        self._validarAvicultor(data["avicultor_id"])
        endereco = self.enderecoRepository.insert(
            data.get("logradouro"), data["cep"], data.get("numero"), data["avicultor_id"]
        )
        logger.info(f"Endereço criado com id: {endereco.id}")
        return endereco
