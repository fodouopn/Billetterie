"""
Service d'envoi d'emails
"""
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from email.mime.base import MIMEBase
from email import encoders
from flask import current_app
from backend.services.qr_service import QRService
from backend.services.pdf_service import PDFService

class EmailService:
    """Service pour envoyer des emails"""
    
    @staticmethod
    def send_ticket_email(ticket):
        """
        Envoie le billet par email au participant
        
        Args:
            ticket: Objet Ticket
            
        Returns:
            bool: True si l'email a été envoyé avec succès
        """
        if not current_app.config.get('MAIL_USERNAME') or not current_app.config.get('MAIL_PASSWORD'):
            current_app.logger.warning("Configuration email non définie, email non envoyé")
            return False
        
        try:
            # Créer le message
            msg = MIMEMultipart()
            msg['From'] = current_app.config['MAIL_FROM']
            msg['To'] = ticket.email
            msg['Subject'] = f"Votre billet - {current_app.config['APP_NAME']}"
            
            # Corps du message
            ticket_type_config = current_app.config['TICKET_TYPES'].get(ticket.ticket_type, {})
            ticket_type_name = ticket_type_config.get('name', ticket.ticket_type)
            
            body = f"""
Bonjour {ticket.first_name} {ticket.last_name},

Votre paiement a été confirmé avec succès !

Voici les détails de votre billet :
- Type : {ticket_type_name}
- Quantité : {ticket.quantity}
- Identifiant unique : {ticket.unique_id}
- Date d'achat : {ticket.created_at.strftime('%d/%m/%Y %H:%M') if ticket.created_at else 'N/A'}

Votre billet est joint à cet email au format PDF.
Présentez-le (ou le QR code) à l'entrée de l'événement.

Merci et à bientôt !

L'équipe {current_app.config['APP_NAME']}
"""
            
            msg.attach(MIMEText(body, 'plain', 'utf-8'))
            
            # Attacher le PDF
            pdf_buffer = PDFService.generate_ticket_pdf(ticket)
            part = MIMEBase('application', 'octet-stream')
            part.set_payload(pdf_buffer.read())
            encoders.encode_base64(part)
            part.add_header(
                'Content-Disposition',
                f'attachment; filename= "billet_{ticket.unique_id}.pdf"'
            )
            msg.attach(part)
            
            # Envoyer l'email
            server = smtplib.SMTP(current_app.config['MAIL_SERVER'], current_app.config['MAIL_PORT'])
            server.starttls()
            server.login(current_app.config['MAIL_USERNAME'], current_app.config['MAIL_PASSWORD'])
            text = msg.as_string()
            server.sendmail(current_app.config['MAIL_FROM'], ticket.email, text)
            server.quit()
            
            current_app.logger.info(f"Email envoyé avec succès à {ticket.email}")
            return True
            
        except Exception as e:
            current_app.logger.error(f"Erreur lors de l'envoi de l'email: {e}")
            return False

