from marshmallow import Schema, fields
from flask_restful import fields as dto

from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy import String

from helpers.database import db

# Molde para formatar a saída JSON
avicola_fields = {
    'id': dto.Integer,
    'endereco': dto.String,
    'territorio': dto.String  # Mantido como String para evitar o erro PG type 25
}

class Avicola(db.Model):
    # ATENÇÃO: Mantemos o nome com 'u' aqui para não perder os dados do seu banco!
    __tablename__ = "tb_avicula"

    id: Mapped[int] = mapped_column("id", primary_key=True)
    endereco: Mapped[str] = mapped_column("endereco", String(), nullable=False)
    territorio: Mapped[str] = mapped_column("territorio", String(), nullable=False) 

    def __init__(self, endereco, territorio):
        self.endereco = endereco
        self.territorio = str(territorio)

class AvicolaSchema(Schema):
    endereco = fields.Str(required=True, error_messages={
        "required": "Adicione um endereço."
    })
    territorio = fields.Str(required=True, error_messages={
        "required": "Adicione a área do território."
    })