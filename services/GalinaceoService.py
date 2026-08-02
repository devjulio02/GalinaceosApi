from helpers.logger import logger
from repositories.GalinaceoRepository import GalinaceoRepository

class GalinaceoService:
    def __init__(self):
        self.repository = GalinaceoRepository()

    def getAll(self, filtros: dict = None):
        registros = self.repository.getAll(filtros)
        logger.info(f"Retornando {len(registros)} registros de galináceos")
        return registros

    def getById(self, id):
        registro = self.repository.getById(id)
        logger.info("Lendo informações do resultado da consulta ao banco (Galináceos)")
        return registro