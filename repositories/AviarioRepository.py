from sqlalchemy import select, cast, String, func

from helpers.database import db
from helpers.logger import logger
from models.Aviario import Aviario

class AviarioRepository():
    def getAll(self, filtros: dict = None):
        stmt = select(Aviario)
        if filtros:
            for chave, valor in filtros.items():
                coluna = getattr(Aviario, chave)
                # Transforma a coluna em texto e busca ocorrências parciais ignorando caixa alta/baixa
                stmt = stmt.filter(func.unaccent(cast(coluna, String)).ilike(func.unaccent(f"%{valor}%")))
        return db.session.execute(stmt).scalars().all()

    def getByIdAviario(self, id):
        logger.info("Consultando aviário pelo id.")
        return db.session.get(Aviario, id)

    def insert(self, nome, capacidade):
        aviario = Aviario(nome, capacidade)
        db.session.add(aviario)
        db.session.commit()
        logger.info(f"Aviário inserido com id: {aviario.id}")
        return aviario

    def update(self, id, nome, capacidade):
        aviario = db.session.get(Aviario, id)
        if aviario is None:
            return None
        aviario.nome = nome
        aviario.capacidade = capacidade
        db.session.commit()
        return aviario

    def delete(self, id):
        aviario = db.session.get(Aviario, id)
        if aviario is None:
            return False
        db.session.delete(aviario)
        db.session.commit()
        return True