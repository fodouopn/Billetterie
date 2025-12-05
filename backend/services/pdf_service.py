"""
Service de génération de PDF pour les billets
"""
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.pdfgen import canvas
from reportlab.lib.utils import ImageReader
from io import BytesIO
from datetime import datetime
from flask import current_app
from backend.services.qr_service import QRService

class PDFService:
    """Service pour générer des PDF de billets"""
    
    @staticmethod
    def generate_ticket_pdf(ticket):
        """
        Génère un PDF pour un billet
        
        Args:
            ticket: Objet Ticket
            
        Returns:
            BytesIO: PDF en mémoire
        """
        buffer = BytesIO()
        c = canvas.Canvas(buffer, pagesize=A4)
        width, height = A4
        
        # Couleurs
        c.setFillColorRGB(0.2, 0.4, 0.8)  # Bleu
        c.setStrokeColorRGB(0.2, 0.4, 0.8)
        
        # En-tête
        c.setFont("Helvetica-Bold", 24)
        c.drawString(50, height - 50, current_app.config['APP_NAME'])
        
        # Ligne de séparation
        c.setLineWidth(2)
        c.line(50, height - 70, width - 50, height - 70)
        
        # Informations du billet
        y_position = height - 120
        c.setFont("Helvetica", 12)
        c.setFillColorRGB(0, 0, 0)
        
        ticket_type_config = current_app.config['TICKET_TYPES'].get(ticket.ticket_type, {})
        ticket_type_name = ticket_type_config.get('name', ticket.ticket_type)
        
        info_lines = [
            f"Nom: {ticket.last_name}",
            f"Prénom: {ticket.first_name}",
            f"Email: {ticket.email}",
            f"Type de billet: {ticket_type_name}",
            f"Quantité: {ticket.quantity}",
            f"Identifiant unique: {ticket.unique_id}",
            f"Date d'achat: {ticket.created_at.strftime('%d/%m/%Y %H:%M') if ticket.created_at else 'N/A'}",
        ]
        
        for line in info_lines:
            c.drawString(50, y_position, line)
            y_position -= 25
        
        # QR Code
        qr_buffer = QRService.generate_qr_code(ticket.unique_id)
        qr_image = ImageReader(qr_buffer)
        
        # Positionner le QR code (centré, en bas)
        qr_size = 80
        qr_x = (width - qr_size) / 2
        qr_y = 150
        
        c.drawImage(qr_image, qr_x, qr_y, width=qr_size, height=qr_size)
        
        # Texte sous le QR code
        c.setFont("Helvetica", 10)
        c.drawString(qr_x, qr_y - 20, "Présentez ce QR code à l'entrée")
        
        # Pied de page
        c.setFont("Helvetica", 8)
        c.setFillColorRGB(0.5, 0.5, 0.5)
        c.drawString(50, 50, f"Billet généré le {datetime.now().strftime('%d/%m/%Y %H:%M')}")
        
        c.save()
        buffer.seek(0)
        return buffer

