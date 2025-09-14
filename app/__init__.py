from flask import Flask
from flask_jwt_extended import JWTManager
from app.routes.auth import auth_bp
from app.routes.expenses import expenses_bp  # Import your expenses blueprint

def create_app():
    app = Flask(__name__)
    app.config['JWT_SECRET_KEY'] = 'supersecretkey123'  # Or load from config.py
    jwt = JWTManager(app)

    # Register blueprints
    app.register_blueprint(auth_bp, url_prefix='/auth')      # Auth endpoints
    app.register_blueprint(expenses_bp, url_prefix='/expenses')   # Expenses endpoints

    return app
