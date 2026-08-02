from helpers.logger import logger
from repositories.GalpaoRepository import GalpaoRepository

class GalpoesService():
    def __init__(self):
        self.galpaoRepository = GalpaoRepository()

    def getAll(self, filtros: dict = None):
        galpoes = self.galpaoRepository.getAll(filtros)
        logger.info(f"Retornando {len(galpoes)} galpões")
        return galpoes

    def getByIdGalpao(self, id):
        galpao = self.galpaoRepository.getByIdGalpao(id)
        logger.info("Lendo informações do resultado da consulta ao banco (Galpão)")
        return galpao

    def create(self, data):
        galpao = self.galpaoRepository.insert(
            data["nome"], data["capacidade"], data["tipo"]
        )
        logger.info(f"Galpão criado com id: {galpao.id}")
        return galpao

    def update(self, id, data):
        galpao = self.galpaoRepository.update(
            id, data["nome"], data["capacidade"], data["tipo"]
        )
        if galpao is None:
            return None
        logger.info(f"Galpão {id} atualizado")
        return galpao

    def delete(self, id):
        removido = self.galpaoRepository.delete(id)
        logger.info(f"Galpão {id} removido: {removido}")
        return removido