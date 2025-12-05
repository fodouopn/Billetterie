"""
Configuration du projet
"""
import os

# dotenv optionnel
try:
    from dotenv import load_dotenv
    load_dotenv()
except ImportError:
    pass  # Pas de fichier .env, on utilise les variables d'environnement système

class Config:
    """Configuration de base"""
    SECRET_KEY = os.environ.get('SECRET_KEY') or 'dev-secret-key-change-in-production'
    SQLALCHEMY_DATABASE_URI = os.environ.get('DATABASE_URL') or 'sqlite:///billeterie.db'
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    
    # Stripe
    STRIPE_PUBLIC_KEY = os.environ.get('STRIPE_PUBLIC_KEY')
    STRIPE_SECRET_KEY = os.environ.get('STRIPE_SECRET_KEY')
    STRIPE_WEBHOOK_SECRET = os.environ.get('STRIPE_WEBHOOK_SECRET')
    
    # Email
    MAIL_SERVER = os.environ.get('MAIL_SERVER') or 'smtp.gmail.com'
    MAIL_PORT = int(os.environ.get('MAIL_PORT') or 587)
    MAIL_USE_TLS = os.environ.get('MAIL_USE_TLS', 'true').lower() == 'true'
    MAIL_USERNAME = os.environ.get('MAIL_USERNAME')
    MAIL_PASSWORD = os.environ.get('MAIL_PASSWORD')
    MAIL_FROM = os.environ.get('MAIL_FROM') or MAIL_USERNAME
    
    # Application
    APP_NAME = os.environ.get('APP_NAME') or 'Billetterie'
    APP_URL = os.environ.get('APP_URL') or 'http://localhost:5000'
    
    # Types de billets (configurables)
    TICKET_TYPES = {
        'membre': {'name': 'Membre', 'price': 0},  # Prix en centimes
        'non_membre': {'name': 'Non membre', 'price': 2000}  # 20€ = 2000 centimes
    }

