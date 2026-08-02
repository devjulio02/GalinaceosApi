from marshmallow import Schema, fields, validate
from flask_restful import fields as dto

from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy import String, Integer

from helpers.database import db

# Molde para formatar a saída JSON
galpao_fields = {
    'id': dto.Integer,
    'nome': dto.String,
    'capacidade': dto.Integer,
    'tipo': dto.String
}

class Galpao(db.Model):
    __tablename__ = "tb_galpao"

    id: Mapped[int] = mapped_column("id", primary_key=True)
    nome: Mapped[str] = mapped_column("nome", String(), nullable=False)
    capacidade: Mapped[int] = mapped_column("capacidade", Integer(), nullable=False)
    tipo: Mapped[str] = mapped_column("tipo", String(), nullable=False)

    def __init__(self, nome, capacidade, tipo):
        self.nome = nome
        self.capacidade = capacidade
        self.tipo = tipo

class GalpaoSchema(Schema):
    nome = fields.Str(required=True, error_messages={
        "required": "Adicione um nome para o galpão."
    })
    capacidade = fields.Int(required=True, error_messages={
        "required": "Adicione a capacidade de aves.",
        "invalid": "A capacidade deve ser um número inteiro."
    })
    tipo = fields.Str(
        required=True, 
        validate=validate.OneOf(
            ["Pressão negativa", "Pressão ambiente", "Sistema de gaiolas"],
            error="Tipo inválido. Escolha entre: Pressão negativa, Pressão ambiente ou Sistema de gaiolas."
        ),
        error_messages={"required": "Adicione o tipo do galpão."}
    )