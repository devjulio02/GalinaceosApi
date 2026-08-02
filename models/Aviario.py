from marshmallow import Schema, fields, validate
from flask_restful import fields as dto

from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy import String, Integer

from helpers.database import db

# Molde para formatar a saída JSON
aviario_fields = {
    'id': dto.Integer,
    'nome': dto.String,
    'capacidade': dto.Integer
}

class Aviario(db.Model):
    __tablename__ = "tb_aviario"

    id: Mapped[int] = mapped_column("id", primary_key=True)
    nome: Mapped[str] = mapped_column("nome", String(), nullable=False)
    capacidade: Mapped[int] = mapped_column("capacidade", Integer(), nullable=False)

    def __init__(self, nome, capacidade):
        self.nome = nome
        self.capacidade = capacidade

class AviarioSchema(Schema):
    nome = fields.Str(required=True, error_messages={
        "required": "Adicione um nome para o aviário."
    })
    capacidade = fields.Int(required=True, error_messages={
        "required": "Adicione a capacidade do aviário.",
        "invalid": "A capacidade deve ser um número inteiro."
    })