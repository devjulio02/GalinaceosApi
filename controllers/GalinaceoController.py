from flask import request
from flask_restful import Resource, marshal

from models.Galinaceo import galinaceo_fields
from services.GalinaceoService import GalinaceoService
from helpers.logger import logger

# Sempre em letras minúsculas para bater com os nomes das colunas no banco/model
CAMPOS_FILTRO = {"sist_cria", "niv_terr", "cod_terr", "nom_terr", "cl_gal"}

class GalinaceosController(Resource):
    def get(self):
        logger.info("Listando registros de galináceos com filtros")
        
        filtros = {}
        for k, v in request.args.items():
            chave_limpa = k.lower() # Converte SIST_CRIA para sist_cria automaticamente
            if chave_limpa in CAMPOS_FILTRO and v:
                filtros[chave_limpa] = v
                
        registros = GalinaceoService().getAll(filtros)
        return marshal(registros, galinaceo_fields), 200

class GalinaceoController(Resource):
    def get(self, galinaceo_id):
        logger.info(f"Listando galináceo pelo id: {galinaceo_id}")
        registro = GalinaceoService().getById(galinaceo_id)
        if registro is None:
            return {"mensagem": "O registro não foi encontrado"}, 404
        return marshal(registro, galinaceo_fields), 200