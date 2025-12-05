"""
Service de génération de QR codes
"""
import qrcode
from io import BytesIO
import base64
from flask import current_app

class QRService:
    """Service pour générer des QR codes"""
    
    @staticmethod
    def generate_qr_code(unique_id):
        """
        Génère un QR code pour un identifiant unique
        
        Args:
            unique_id: Identifiant unique du billet
            
        Returns:
            BytesIO: Image du QR code en mémoire
        """
        qr = qrcode.QRCode(
            version=1,
            error_correction=qrcode.constants.ERROR_CORRECT_L,
            box_size=10,
            border=4,
        )
        qr.add_data(unique_id)
        qr.make(fit=True)
        
        img = qr.make_image(fill_color="black", back_color="white")
        
        # Convertir en BytesIO
        img_buffer = BytesIO()
        img.save(img_buffer, format='PNG')
        img_buffer.seek(0)
        
        return img_buffer
    
    @staticmethod
    def generate_qr_code_base64(unique_id):
        """
        Génère un QR code et le retourne en base64
        
        Args:
            unique_id: Identifiant unique du billet
            
        Returns:
            str: QR code encodé en base64
        """
        qr_buffer = QRService.generate_qr_code(unique_id)
        qr_base64 = base64.b64encode(qr_buffer.getvalue()).decode('utf-8')
        return f"data:image/png;base64,{qr_base64}"

