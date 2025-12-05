"""
Routes pour la validation des billets (contrôle à l'entrée)
"""
from flask import Blueprint, request, jsonify, current_app
from backend.models import db, Ticket
from backend.services.qr_service import QRService
from datetime import datetime

bp = Blueprint('validation', __name__, url_prefix='/api/validation')

@bp.route('/validate/<unique_id>', methods=['POST'])
def validate_ticket(unique_id):
    """
    Valide un billet à l'entrée
    
    Retourne:
    - "valid" si le billet est valide et peut être utilisé
    - "already_used" si le billet a déjà été utilisé
    - "invalid" si le billet n'existe pas ou n'est pas payé
    """
    ticket = Ticket.query.filter_by(unique_id=unique_id).first()
    
    if not ticket:
        return jsonify({
            'status': 'invalid',
            'message': 'Billet non trouvé'
        }), 404
    
    if ticket.status == 'used':
        return jsonify({
            'status': 'already_used',
            'message': 'Ce billet a déjà été utilisé',
            'ticket': ticket.to_dict()
        }), 200
    
    if ticket.status != 'paid':
        return jsonify({
            'status': 'invalid',
            'message': f'Billet non payé (statut: {ticket.status})',
            'ticket': ticket.to_dict()
        }), 200
    
    # Valider le billet
    ticket.status = 'used'
    ticket.validated_at = datetime.utcnow()
    db.session.commit()
    
    return jsonify({
        'status': 'valid',
        'message': 'Billet validé avec succès',
        'ticket': ticket.to_dict()
    }), 200

@bp.route('/check/<unique_id>', methods=['GET'])
def check_ticket(unique_id):
    """
    Vérifie le statut d'un billet sans le valider
    """
    ticket = Ticket.query.filter_by(unique_id=unique_id).first()
    
    if not ticket:
        return jsonify({
            'status': 'invalid',
            'message': 'Billet non trouvé'
        }), 404
    
    return jsonify({
        'status': ticket.status,
        'ticket': ticket.to_dict()
    }), 200

@bp.route('/qr/<unique_id>', methods=['GET'])
def get_qr_code(unique_id):
    """
    Retourne le QR code d'un billet
    """
    ticket = Ticket.query.filter_by(unique_id=unique_id).first()
    
    if not ticket:
        return jsonify({'error': 'Billet non trouvé'}), 404
    
    qr_base64 = QRService.generate_qr_code_base64(unique_id)
    
    return jsonify({
        'unique_id': unique_id,
        'qr_code': qr_base64
    }), 200

