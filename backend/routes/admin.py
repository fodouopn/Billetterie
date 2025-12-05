"""
Routes pour l'interface d'administration
"""
from flask import Blueprint, request, jsonify, current_app
from backend.models import db, Ticket, Payment
from sqlalchemy import or_

bp = Blueprint('admin', __name__, url_prefix='/api/admin')

# TODO: Ajouter une authentification pour protéger ces routes
# Pour l'instant, elles sont accessibles sans authentification

@bp.route('/tickets', methods=['GET'])
def list_tickets():
    """Liste tous les billets avec filtres"""
    page = request.args.get('page', 1, type=int)
    per_page = request.args.get('per_page', 50, type=int)
    search = request.args.get('search', '')
    status = request.args.get('status', '')
    
    query = Ticket.query
    
    # Filtre de recherche
    if search:
        query = query.filter(
            or_(
                Ticket.first_name.ilike(f'%{search}%'),
                Ticket.last_name.ilike(f'%{search}%'),
                Ticket.email.ilike(f'%{search}%'),
                Ticket.unique_id.ilike(f'%{search}%')
            )
        )
    
    # Filtre par statut
    if status:
        query = query.filter(Ticket.status == status)
    
    # Pagination
    pagination = query.order_by(Ticket.created_at.desc()).paginate(
        page=page, per_page=per_page, error_out=False
    )
    
    tickets = [ticket.to_dict() for ticket in pagination.items]
    
    return jsonify({
        'tickets': tickets,
        'total': pagination.total,
        'page': page,
        'per_page': per_page,
        'pages': pagination.pages
    }), 200

@bp.route('/tickets/<int:ticket_id>', methods=['GET'])
def get_ticket_details(ticket_id):
    """Récupère les détails d'un billet"""
    ticket = Ticket.query.get(ticket_id)
    
    if not ticket:
        return jsonify({'error': 'Billet non trouvé'}), 404
    
    ticket_dict = ticket.to_dict()
    if ticket.payment:
        ticket_dict['payment'] = ticket.payment.to_dict()
    
    return jsonify(ticket_dict), 200

@bp.route('/stats', methods=['GET'])
def get_stats():
    """Retourne les statistiques globales"""
    total_tickets = Ticket.query.count()
    paid_tickets = Ticket.query.filter_by(status='paid').count()
    used_tickets = Ticket.query.filter_by(status='used').count()
    pending_tickets = Ticket.query.filter_by(status='pending').count()
    
    # Revenus totaux
    total_revenue = db.session.query(
        db.func.sum(Ticket.amount_paid)
    ).filter(Ticket.status == 'paid').scalar() or 0
    
    return jsonify({
        'total_tickets': total_tickets,
        'paid_tickets': paid_tickets,
        'used_tickets': used_tickets,
        'pending_tickets': pending_tickets,
        'total_revenue': total_revenue / 100  # Convertir en euros
    }), 200

@bp.route('/export', methods=['GET'])
def export_tickets():
    """Exporte les billets en CSV"""
    import csv
    from io import StringIO
    from flask import Response
    
    tickets = Ticket.query.order_by(Ticket.created_at.desc()).all()
    
    output = StringIO()
    writer = csv.writer(output)
    
    # En-têtes
    writer.writerow([
        'ID', 'Identifiant unique', 'Nom', 'Prénom', 'Email',
        'Type de billet', 'Quantité', 'Montant (€)', 'Statut',
        'Date de création', 'Date de validation'
    ])
    
    # Données
    for ticket in tickets:
        writer.writerow([
            ticket.id,
            ticket.unique_id,
            ticket.last_name,
            ticket.first_name,
            ticket.email,
            ticket.ticket_type,
            ticket.quantity,
            ticket.amount_paid / 100,
            ticket.status,
            ticket.created_at.strftime('%Y-%m-%d %H:%M:%S') if ticket.created_at else '',
            ticket.validated_at.strftime('%Y-%m-%d %H:%M:%S') if ticket.validated_at else ''
        ])
    
    output.seek(0)
    
    return Response(
        output.getvalue(),
        mimetype='text/csv',
        headers={'Content-Disposition': 'attachment; filename=tickets.csv'}
    )

