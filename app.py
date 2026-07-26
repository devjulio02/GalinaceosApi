from helpers.application import app
from helpers.logger import logger

# 1. Importação dos controllers de ambas as APIs
from controllers.GalinaceoController import galinaceos_bp
from controllers.AvicultorController import avicultor_bp
from controllers.AviculaController import avicula_bp
from controllers.GalpaoController import galpao_bp
from controllers.AviarioController import aviario_bp

# 2. Registro dos Blueprints 
app.register_blueprint(galinaceos_bp)
app.register_blueprint(avicultor_bp)
app.register_blueprint(avicula_bp)
app.register_blueprint(galpao_bp)
app.register_blueprint(aviario_bp)

# 3. Rotas base utilitárias herdadas do FlaskApi
@app.get("/")
def index():
    return '{"versao":"1.0.1", "api":"Galinaceos + FlaskApi Integrados"}', 200

@app.get("/health")
def healthCheck():
    return '{"online": true}', 200

# 4. Inicialização da aplicação
if __name__ == '__main__':
    logger.info("Iniciando a API Integrada (Galinaceos + FlaskApi)...")
    app.run(host='0.0.0.0', port=5000, debug=True)