from flask_restful import Resource
from sqlalchemy import text
from sqlalchemy.exc import OperationalError

from helpers.database import db


class IndexController(Resource):
    def get(self):
        return {"versao": "1.0.1"}, 200


class HealthController(Resource):
    def get(self):
        try:
            # Substitui o get_conn() pela sessão do SQLAlchemy
            db.session.execute(text("SELECT 1;"))
            return {"status": "healthy", "message": "Database connection verified."}
        
        except OperationalError as e:
            # Captura erros de conexão diretamente pelo SQLAlchemy
            return {"status": "unhealthy", "message": f"Connection failed: {e}"}
            
        except Exception as e:
            # Captura qualquer outro erro inesperado
            return {"status": "unhealthy", "message": f"Unexpected error: {e}"}