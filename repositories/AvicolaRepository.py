from sqlalchemy import select, cast, String, func

from helpers.database import db
from helpers.logger import logger
from models.Avicola import Avicola

class AvicolaRepository():
    def getAll(self, filtros: dict = None):
        stmt = select(Avicola)
        if filtros:
            for chave, valor in filtros.items():
                coluna = getattr(Avicola, chave)
                # Transforma a coluna em texto e busca ocorrências parciais ignorando caixa alta/baixa
                stmt = stmt.filter(func.unaccent(cast(coluna, String)).ilike(func.unaccent(f"%{valor}%")))
        return db.session.execute(stmt).scalars().all()

    def getByIdAvicola(self, id):
        logger.info("Consultando avícola pelo id.")
        return db.session.get(Avicola, id)

    def insert(self, endereco, territorio):
        avicola = Avicola(endereco, territorio)
        db.session.add(avicola)
        db.session.commit()
        logger.info(f"Avícola inserida com id: {avicola.id}")
        return avicola

    def update(self, id, endereco, territorio):
        avicola = db.session.get(Avicola, id)
        if avicola is None:
            return None
        avicola.endereco = endereco
        avicola.territorio = str(territorio)
        db.session.commit()
        return avicola

    def delete(self, id):
        avicola = db.session.get(Avicola, id)
        if avicola is None:
            return False
        db.session.delete(avicola)
        db.session.commit()
        return True