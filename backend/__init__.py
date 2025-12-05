"""
Initialisation de l'application Flask
"""
from flask import Flask, send_from_directory
import os
from backend.config import Config
from backend.models import db

# Flask-CORS optionnel
try:
    from flask_cors import CORS
    CORS_AVAILABLE = True
except ImportError:
    CORS_AVAILABLE = False

def create_app():
    """Factory pour créer l'application Flask"""
    app = Flask(__name__, 
                static_folder='../frontend/static',
                template_folder='../frontend')
    app.config.from_object(Config)
    
    # Initialiser les extensions
    db.init_app(app)
    if CORS_AVAILABLE:
        CORS(app)  # Permettre les requêtes cross-origin
    
    # Créer les tables
    with app.app_context():
        db.create_all()
    
    # Enregistrer les routes
    from backend.routes import main, payment, admin, validation
    app.register_blueprint(main.bp)
    app.register_blueprint(payment.bp)
    app.register_blueprint(admin.bp)
    app.register_blueprint(validation.bp)
    
    # Routes pour servir les pages HTML
    @app.route('/')
    def index():
        return send_from_directory(app.template_folder, 'index.html')
    
    @app.route('/confirmation.html')
    def confirmation_page():
        return send_from_directory(app.template_folder, 'confirmation.html')
    
    @app.route('/admin.html')
    def admin_page():
        return send_from_directory(app.template_folder, 'admin.html')
    
    @app.route('/validation.html')
    def validation_page():
        return send_from_directory(app.template_folder, 'validation.html')
    
    return app

