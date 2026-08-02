from sqlalchemy import select, cast, String, func

from helpers.database import db
from helpers.logger import logger
from models.Galpao import Galpao

class GalpaoRepository():
    def getAll(self, filtros: dict = None):
        stmt = select(Galpao)
        if filtros:
            for chave, valor in filtros.items():
                coluna = getattr(Galpao, chave)
                # Transforma a coluna em texto e busca ocorrências parciais ignorando caixa alta/baixa
                stmt = stmt.filter(func.unaccent(cast(coluna, String)).ilike(func.unaccent(f"%{valor}%")))
        return db.session.execute(stmt).scalars().all()

    def getByIdGalpao(self, id):
        logger.info("Consultando galpão pelo id.")
        return db.session.get(Galpao, id)

    def insert(self, nome, capacidade, tipo):
        galpao = Galpao(nome, capacidade, tipo)
        db.session.add(galpao)
        db.session.commit()
        logger.info(f"Galpão inserido com id: {galpao.id}")
        return galpao

    def update(self, id, nome, capacidade, tipo):
        galpao = db.session.get(Galpao, id)
        if galpao is None:
            return None
        galpao.nome = nome
        galpao.capacidade = capacidade
        galpao.tipo = tipo
        db.session.commit()
        return galpao

    def delete(self, id):
        galpao = db.session.get(Galpao, id)
        if galpao is None:
            return False
        db.session.delete(galpao)
        db.session.commit()
        return True