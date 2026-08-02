from flask import request, jsonify
from flask_restful import Resource, marshal
from marshmallow import ValidationError

from models.Galpao import GalpaoSchema, galpao_fields
from services.GalpaoService import GalpoesService
from helpers.logger import logger

CAMPOS_FILTRO = {"nome", "capacidade", "tipo"}

class GalpoesController(Resource):
    def get(self):
        logger.info("Listando todos os galpões")
        filtros = {k: v for k, v in request.args.items()
                   if k in CAMPOS_FILTRO and v}
        galpoes = GalpoesService().getAll(filtros)
        return marshal(galpoes, galpao_fields), 200

    def post(self):
        try:
            data = GalpaoSchema().load(request.get_json())
            galpao = GalpoesService().create(data)
            return marshal(galpao, galpao_fields), 201
        except ValidationError as err:
            return jsonify(err.messages), 400

class GalpaoController(Resource):
    def get(self, galpao_id):
        logger.info(f"Listando galpão pelo id: {galpao_id}")
        galpao = GalpoesService().getByIdGalpao(galpao_id)
        if galpao is None:
            return {"mensagem": "O galpão não foi encontrado"}, 404
        return marshal(galpao, galpao_fields), 200

    def put(self, galpao_id):
        try:
            data = GalpaoSchema().load(request.get_json())
            galpao = GalpoesService().update(galpao_id, data)
            if galpao is None:
                return {"mensagem": "O galpão não foi encontrado"}, 404
            return marshal(galpao, galpao_fields), 200
        except ValidationError as err:
            return jsonify(err.messages), 400

    def delete(self, galpao_id):
        logger.info(f"Removendo galpão id: {galpao_id}")
        removido = GalpoesService().delete(galpao_id)
        if not removido:
            return {"mensagem": "O galpão não foi encontrado"}, 404
        return {"mensagem": "Galpão removido com sucesso!"}, 200