from sqlalchemy import select, cast, String, func

from helpers.database import db
from helpers.logger import logger
from models.Galinaceo import Galinaceo

class GalinaceoRepository:
    def getAll(self, filtros: dict = None):
        stmt = select(Galinaceo)
        if filtros:
            for chave, valor in filtros.items():
                coluna = getattr(Galinaceo, chave)
                # Busca parcial, ignorando maiúsculas, minúsculas e acentos para todos os filtros
                stmt = stmt.filter(func.unaccent(cast(coluna, String)).ilike(func.unaccent(f"%{valor}%")))
        return db.session.execute(stmt).scalars().all()

    def getById(self, id):
        logger.info("Consultando galináceo pelo id.")
        return db.session.get(Galinaceo, id)