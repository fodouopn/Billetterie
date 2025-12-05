// Configuration
const API_URL = window.location.origin + '/api';

// Initialisation
document.addEventListener('DOMContentLoaded', () => {
    checkConfirmation();
});

// Vérifier la confirmation
async function checkConfirmation() {
    const urlParams = new URLSearchParams(window.location.search);
    const sessionId = urlParams.get('session_id');
    const ticketId = urlParams.get('ticket_id');
    
    const loading = document.getElementById('loading');
    const successMessage = document.getElementById('success-message');
    const errorMessage = document.getElementById('error-message');
    
    try {
        let ticket;
        
        if (sessionId) {
            // Vérifier via la session Stripe
            const response = await fetch(`${API_URL}/confirmation?session_id=${sessionId}`);
            const result = await response.json();
            
            if (!result.success) {
                throw new Error('Paiement non confirmé');
            }
            
            ticket = result.ticket;
        } else if (ticketId) {
            // Récupérer directement le ticket (billet gratuit)
            const response = await fetch(`${API_URL}/ticket/${ticketId}`);
            if (!response.ok) {
                throw new Error('Billet non trouvé');
            }
            ticket = await response.json();
        } else {
            throw new Error('Paramètres manquants');
        }
        
        // Afficher les informations
        displayTicketInfo(ticket);
        
        // Charger le QR code
        loadQRCode(ticket.unique_id);
        
        loading.style.display = 'none';
        successMessage.style.display = 'block';
        
    } catch (error) {
        loading.style.display = 'none';
        errorMessage.style.display = 'block';
        document.getElementById('error-text').textContent = error.message;
    }
}

// Afficher les informations du billet
function displayTicketInfo(ticket) {
    document.getElementById('unique-id').textContent = ticket.unique_id;
    document.getElementById('ticket-name').textContent = `${ticket.first_name} ${ticket.last_name}`;
    document.getElementById('ticket-type').textContent = ticket.ticket_type;
}

// Charger le QR code
async function loadQRCode(uniqueId) {
    try {
        const response = await fetch(`${API_URL}/validation/qr/${uniqueId}`);
        const result = await response.json();
        
        if (result.qr_code) {
            document.getElementById('qr-code-img').src = result.qr_code;
        }
    } catch (error) {
        console.error('Erreur lors du chargement du QR code:', error);
    }
}

