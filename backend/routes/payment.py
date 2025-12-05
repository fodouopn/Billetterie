"""
Routes pour la gestion des paiements (webhooks Stripe)
"""
from flask import Blueprint, request, jsonify, current_app
from backend.models import db
from backend.services.payment_service import PaymentService
from backend.services.email_service import EmailService
import stripe

bp = Blueprint('payment', __name__, url_prefix='/api/payment')

@bp.route('/webhook', methods=['POST'])
def webhook():
    """
    Webhook Stripe pour recevoir les notifications de paiement
    """
    payload = request.data
    sig_header = request.headers.get('Stripe-Signature')
    webhook_secret = current_app.config.get('STRIPE_WEBHOOK_SECRET')
    
    if not webhook_secret:
        current_app.logger.warning("STRIPE_WEBHOOK_SECRET non configuré")
        return jsonify({'error': 'Webhook secret non configuré'}), 500
    
    try:
        PaymentService.initialize_stripe()
        event = stripe.Webhook.construct_event(
            payload, sig_header, webhook_secret
        )
    except ValueError as e:
        current_app.logger.error(f"Erreur de parsing webhook: {e}")
        return jsonify({'error': 'Invalid payload'}), 400
    except stripe.error.SignatureVerificationError as e:
        current_app.logger.error(f"Erreur de signature webhook: {e}")
        return jsonify({'error': 'Invalid signature'}), 400
    
    # Traiter l'événement
    try:
        success = PaymentService.handle_webhook(event)
        
        if success and event['type'] == 'checkout.session.completed':
            # Envoyer l'email de confirmation
            session = event['data']['object']
            ticket_id = session['metadata'].get('ticket_id')
            
            if ticket_id:
                from backend.models import Ticket
                ticket = Ticket.query.get(ticket_id)
                if ticket:
                    EmailService.send_ticket_email(ticket)
        
        return jsonify({'success': True}), 200
        
    except Exception as e:
        current_app.logger.error(f"Erreur lors du traitement du webhook: {e}")
        return jsonify({'error': str(e)}), 500

