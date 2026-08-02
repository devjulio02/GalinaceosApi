from flask_restful import fields as dto
from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy import String, Integer

from helpers.database import db

# Molde para formatar a saída JSON
galinaceo_fields = {
    'id': dto.Integer,
    'sist_cria': dto.String,
    'niv_terr': dto.String,
    'cod_terr': dto.String,
    'nom_terr': dto.String,
    'cl_gal': dto.String,
    'nom_cl_gal': dto.String,
    'gal_total': dto.Integer
}

class Galinaceo(db.Model):
    __tablename__ = "tb_galinaceos"

    id: Mapped[int] = mapped_column(primary_key=True)
    sist_cria: Mapped[str] = mapped_column(String(), nullable=False)
    niv_terr: Mapped[str] = mapped_column(String(), nullable=False)
    cod_terr: Mapped[str] = mapped_column(String(), nullable=True)
    nom_terr: Mapped[str] = mapped_column(String(), nullable=False)
    cl_gal: Mapped[str] = mapped_column(String(), nullable=False)
    nom_cl_gal: Mapped[str] = mapped_column(String(), nullable=False)
    gal_total: Mapped[int] = mapped_column(Integer(), nullable=True)