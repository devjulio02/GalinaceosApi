from sqlalchemy import select, cast, String, func

from helpers.database import db
from helpers.logger import logger
from models.Endereco import Endereco

'''
  Manipulação do banco de dados para a entidade Endereco.
'''

class EnderecoRepository():
    def getAll(self, filtros: dict = None):
        stmt = select(Endereco)
        if filtros:
            for chave, valor in filtros.items():
                coluna = getattr(Endereco, chave)
                # Transforma a coluna em texto e busca ocorrências parciais ignorando caixa alta/baixa
                stmt = stmt.filter(func.unaccent(cast(coluna, String)).ilike(func.unaccent(f"%{valor}%")))
        return db.session.execute(stmt).scalars().all()

    def getByIdEndereco(self, id):
        logger.info("Consultando endereço pelo id.")
        return db.session.get(Endereco, id)

    def insert(self, logradouro, cep, numero, avicultor_id):
        endereco = Endereco(logradouro, cep, numero, avicultor_id)
        db.session.add(endereco)
        db.session.commit()
        logger.info(f"Endereço inserido com id: {endereco.id}")
        return endereco