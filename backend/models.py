"""
Modèles de base de données
"""
from datetime import datetime
from flask_sqlalchemy import SQLAlchemy
import uuid

db = SQLAlchemy()

class Ticket(db.Model):
    """Modèle pour les billets"""
    __tablename__ = 'tickets'
    
    id = db.Column(db.Integer, primary_key=True)
    unique_id = db.Column(db.String(36), unique=True, nullable=False, default=lambda: str(uuid.uuid4()))
    first_name = db.Column(db.String(100), nullable=False)
    last_name = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(255), nullable=False)
    ticket_type = db.Column(db.String(50), nullable=False)
    quantity = db.Column(db.Integer, default=1)
    amount_paid = db.Column(db.Integer, nullable=False)  # En centimes
    status = db.Column(db.String(20), default='pending')  # pending, paid, cancelled, used
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    validated_at = db.Column(db.DateTime, nullable=True)
    
    # Relations
    payment = db.relationship('Payment', backref='ticket', uselist=False, cascade='all, delete-orphan')
    
    def to_dict(self):
        """Convertit le ticket en dictionnaire"""
        return {
            'id': self.id,
            'unique_id': self.unique_id,
            'first_name': self.first_name,
            'last_name': self.last_name,
            'email': self.email,
            'ticket_type': self.ticket_type,
            'quantity': self.quantity,
            'amount_paid': self.amount_paid / 100,  # Convertir en euros
            'status': self.status,
            'created_at': self.created_at.isoformat() if self.created_at else None,
            'validated_at': self.validated_at.isoformat() if self.validated_at else None
        }
    
    def __repr__(self):
        return f'<Ticket {self.unique_id}>'


class Payment(db.Model):
    """Modèle pour les paiements"""
    __tablename__ = 'payments'
    
    id = db.Column(db.Integer, primary_key=True)
    ticket_id = db.Column(db.Integer, db.ForeignKey('tickets.id'), nullable=False)
    stripe_session_id = db.Column(db.String(255), unique=True, nullable=True)
    stripe_payment_intent_id = db.Column(db.String(255), unique=True, nullable=True)
    amount = db.Column(db.Integer, nullable=False)  # En centimes
    currency = db.Column(db.String(3), default='eur')
    status = db.Column(db.String(20), default='pending')  # pending, succeeded, failed, cancelled
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    completed_at = db.Column(db.DateTime, nullable=True)
    
    def to_dict(self):
        """Convertit le paiement en dictionnaire"""
        return {
            'id': self.id,
            'ticket_id': self.ticket_id,
            'stripe_session_id': self.stripe_session_id,
            'stripe_payment_intent_id': self.stripe_payment_intent_id,
            'amount': self.amount / 100,
            'currency': self.currency,
            'status': self.status,
            'created_at': self.created_at.isoformat() if self.created_at else None,
            'completed_at': self.completed_at.isoformat() if self.completed_at else None
        }
    
    def __repr__(self):
        return f'<Payment {self.stripe_session_id}>'

