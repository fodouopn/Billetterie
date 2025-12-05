"""
Service de gestion des paiements Stripe
"""
import stripe
from flask import current_app
from datetime import datetime
from backend.models import db, Ticket, Payment

class PaymentService:
    """Service pour gérer les paiements via Stripe"""
    
    @staticmethod
    def initialize_stripe():
        """Initialise Stripe avec la clé secrète"""
        stripe.api_key = current_app.config['STRIPE_SECRET_KEY']
    
    @staticmethod
    def create_checkout_session(ticket_id, success_url, cancel_url):
        """
        Crée une session de checkout Stripe
        
        Args:
            ticket_id: ID du ticket
            success_url: URL de redirection en cas de succès
            cancel_url: URL de redirection en cas d'annulation
            
        Returns:
            Session Stripe
        """
        PaymentService.initialize_stripe()
        
        ticket = Ticket.query.get(ticket_id)
        if not ticket:
            raise ValueError("Ticket non trouvé")
        
        # Récupérer le prix depuis la config
        ticket_type_config = current_app.config['TICKET_TYPES'].get(ticket.ticket_type)
        if not ticket_type_config:
            raise ValueError(f"Type de billet invalide: {ticket.ticket_type}")
        
        price = ticket_type_config['price'] * ticket.quantity
        
        # Créer la session Stripe
        try:
            session = stripe.checkout.Session.create(
                payment_method_types=['card'],
                line_items=[{
                    'price_data': {
                        'currency': 'eur',
                        'product_data': {
                            'name': f"Billet {ticket_type_config['name']} - {current_app.config['APP_NAME']}",
                            'description': f"{ticket.first_name} {ticket.last_name}",
                        },
                        'unit_amount': ticket_type_config['price'],  # Prix unitaire en centimes
                    },
                    'quantity': ticket.quantity,
                }],
                mode='payment',
                success_url=success_url,
                cancel_url=cancel_url,
                customer_email=ticket.email,
                metadata={
                    'ticket_id': ticket_id,
                    'ticket_unique_id': ticket.unique_id
                }
            )
            
            # Enregistrer la session dans la base de données
            payment = Payment.query.filter_by(ticket_id=ticket_id).first()
            if not payment:
                payment = Payment(
                    ticket_id=ticket_id,
                    amount=price,
                    status='pending'
                )
                db.session.add(payment)
            
            payment.stripe_session_id = session.id
            db.session.commit()
            
            return session
            
        except stripe.error.StripeError as e:
            current_app.logger.error(f"Erreur Stripe: {e}")
            raise
    
    @staticmethod
    def handle_webhook(event):
        """
        Gère les événements webhook de Stripe
        
        Args:
            event: Événement Stripe
            
        Returns:
            True si traité avec succès
        """
        PaymentService.initialize_stripe()
        
        if event['type'] == 'checkout.session.completed':
            session = event['data']['object']
            ticket_id = session['metadata'].get('ticket_id')
            
            if ticket_id:
                payment = Payment.query.filter_by(stripe_session_id=session['id']).first()
                if payment:
                    payment.status = 'succeeded'
                    payment.stripe_payment_intent_id = session.get('payment_intent')
                    payment.completed_at = datetime.utcnow()
                    
                    # Mettre à jour le statut du ticket
                    ticket = payment.ticket
                    ticket.status = 'paid'
                    
                    db.session.commit()
                    
                    return True
        
        elif event['type'] == 'payment_intent.payment_failed':
            payment_intent = event['data']['object']
            payment = Payment.query.filter_by(
                stripe_payment_intent_id=payment_intent['id']
            ).first()
            
            if payment:
                payment.status = 'failed'
                payment.ticket.status = 'cancelled'
                db.session.commit()
                
                return True
        
        return False

