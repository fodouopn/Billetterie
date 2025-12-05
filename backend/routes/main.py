"""
Routes principales (inscription, confirmation)
"""
from flask import Blueprint, request, jsonify, current_app
from backend.models import db, Ticket, Payment
from backend.services.payment_service import PaymentService
from backend.services.email_service import EmailService
from datetime import datetime

bp = Blueprint('main', __name__)

@bp.route('/api/ticket-types', methods=['GET'])
def get_ticket_types():
    """Retourne les types de billets disponibles"""
    ticket_types = current_app.config['TICKET_TYPES']
    return jsonify(ticket_types)

@bp.route('/api/register', methods=['POST'])
def register():
    """
    Crée un nouveau ticket et initie le processus de paiement
    """
    try:
        data = request.get_json()
        
        # Validation des données
        required_fields = ['first_name', 'last_name', 'email', 'ticket_type']
        for field in required_fields:
            if not data.get(field):
                return jsonify({'error': f'Le champ {field} est requis'}), 400
        
        # Vérifier que le type de billet existe
        ticket_types = current_app.config['TICKET_TYPES']
        if data['ticket_type'] not in ticket_types:
            return jsonify({'error': 'Type de billet invalide'}), 400
        
        # Créer le ticket
        ticket = Ticket(
            first_name=data['first_name'],
            last_name=data['last_name'],
            email=data['email'],
            ticket_type=data['ticket_type'],
            quantity=data.get('quantity', 1),
            status='pending'
        )
        
        # Calculer le montant
        ticket_type_config = ticket_types[data['ticket_type']]
        ticket.amount_paid = ticket_type_config['price'] * ticket.quantity
        
        db.session.add(ticket)
        db.session.commit()
        
        # Si le billet est gratuit (prix = 0), le valider directement
        if ticket.amount_paid == 0:
            ticket.status = 'paid'
            db.session.commit()
            
            # Envoyer l'email
            EmailService.send_ticket_email(ticket)
            
            return jsonify({
                'success': True,
                'ticket_id': ticket.id,
                'unique_id': ticket.unique_id,
                'free_ticket': True
            }), 201
        
        # Créer la session de paiement Stripe
        app_url = current_app.config['APP_URL']
        success_url = f"{app_url}/confirmation?session_id={{CHECKOUT_SESSION_ID}}"
        cancel_url = f"{app_url}/?cancelled=true"
        
        session = PaymentService.create_checkout_session(
            ticket.id,
            success_url,
            cancel_url
        )
        
        return jsonify({
            'success': True,
            'ticket_id': ticket.id,
            'unique_id': ticket.unique_id,
            'checkout_url': session.url,
            'session_id': session.id
        }), 201
        
    except Exception as e:
        current_app.logger.error(f"Erreur lors de l'inscription: {e}")
        return jsonify({'error': str(e)}), 500

@bp.route('/api/ticket/<unique_id>', methods=['GET'])
def get_ticket(unique_id):
    """Récupère les informations d'un billet"""
    ticket = Ticket.query.filter_by(unique_id=unique_id).first()
    
    if not ticket:
        return jsonify({'error': 'Billet non trouvé'}), 404
    
    return jsonify(ticket.to_dict()), 200

@bp.route('/api/confirmation', methods=['GET'])
def confirmation():
    """Vérifie le statut d'un paiement après redirection"""
    session_id = request.args.get('session_id')
    
    if not session_id:
        return jsonify({'error': 'Session ID manquant'}), 400
    
    payment = Payment.query.filter_by(stripe_session_id=session_id).first()
    
    if not payment:
        return jsonify({'error': 'Paiement non trouvé'}), 404
    
    ticket = payment.ticket
    
    return jsonify({
        'success': payment.status == 'succeeded',
        'ticket': ticket.to_dict(),
        'payment': payment.to_dict()
    }), 200

