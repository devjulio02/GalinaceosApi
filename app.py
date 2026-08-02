from helpers.application import app, api
from helpers.database import db
from sqlalchemy import text

# 1. Importação dos controllers
from controllers.IndexController import IndexController, HealthController
from controllers.AvicultorController import AvicultoresController, AvicultorController
from controllers.EnderecoController import EnderecosController, EnderecoController
from controllers.AviarioController import AviariosController, AviarioController
from controllers.AvicolaController import AvicolasController, AvicolaController
from controllers.GalpaoController import GalpoesController, GalpaoController
from controllers.GalinaceoController import GalinaceosController, GalinaceoController

# app.register_blueprint(index_bp)
api.add_resource(IndexController, '/')
api.add_resource(HealthController, '/health')
# app.register_blueprint(avicultor_bp)
api.add_resource(AvicultoresController, "/avicultores")
api.add_resource(AvicultorController, "/avicultores/<int:avicultor_id>")
# app.register_blueprint(endereco_bp)
api.add_resource(EnderecosController, "/enderecos")
api.add_resource(EnderecoController, "/enderecos/<int:endereco_id>")
# app.register_blueprint(aviario_bp)
api.add_resource(AviariosController, "/aviarios")
api.add_resource(AviarioController, "/aviarios/<int:aviario_id>")
# app.register_blueprint(avicula_bp)
api.add_resource(AvicolasController, "/avicolas")
api.add_resource(AvicolaController, "/avicolas/<int:avicola_id>")
# app.register_blueprint(avicula_bp)
api.add_resource(GalpoesController, "/galpoes")
api.add_resource(GalpaoController, "/galpoes/<int:galpao_id>")
# app.register_blueprint(galinaceo_bp)
api.add_resource(GalinaceosController, "/galinaceos")
api.add_resource(GalinaceoController, "/galinaceos/<int:galinaceo_id>")

with app.app_context():
    # consultas sem acento
    db.session.execute(text("CREATE EXTENSION IF NOT EXISTS unaccent;"))
    db.session.commit()
    db.create_all()
