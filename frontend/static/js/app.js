// Configuration
const API_URL = window.location.origin + '/api';

// Initialisation
document.addEventListener('DOMContentLoaded', () => {
    loadTicketTypes();
    setupFormListeners();
    checkCancelled();
});

// Charger les types de billets
async function loadTicketTypes() {
    try {
        const response = await fetch(`${API_URL}/ticket-types`);
        const types = await response.json();
        
        const select = document.getElementById('ticket_type');
        Object.entries(types).forEach(([key, value]) => {
            const option = document.createElement('option');
            option.value = key;
            option.textContent = `${value.name} - ${(value.price / 100).toFixed(2)} €`;
            select.appendChild(option);
        });
    } catch (error) {
        showAlert('Erreur lors du chargement des types de billets', 'error');
    }
}

// Configurer les listeners du formulaire
function setupFormListeners() {
    const form = document.getElementById('registration-form');
    const ticketType = document.getElementById('ticket_type');
    const quantity = document.getElementById('quantity');
    const priceDisplay = document.getElementById('price-display');
    const totalPrice = document.getElementById('total-price');
    
    // Calculer le prix total
    function updatePrice() {
        const selectedType = ticketType.value;
        if (!selectedType) {
            priceDisplay.style.display = 'none';
            return;
        }
        
        fetch(`${API_URL}/ticket-types`)
            .then(res => res.json())
            .then(types => {
                const type = types[selectedType];
                const qty = parseInt(quantity.value) || 1;
                const total = (type.price * qty) / 100;
                
                if (total > 0) {
                    totalPrice.textContent = total.toFixed(2);
                    priceDisplay.style.display = 'block';
                } else {
                    priceDisplay.style.display = 'none';
                }
            });
    }
    
    ticketType.addEventListener('change', updatePrice);
    quantity.addEventListener('input', updatePrice);
    
    // Soumettre le formulaire
    form.addEventListener('submit', async (e) => {
        e.preventDefault();
        await submitForm();
    });
}

// Soumettre le formulaire
async function submitForm() {
    const form = document.getElementById('registration-form');
    const submitBtn = document.getElementById('submit-btn');
    const loading = document.getElementById('loading');
    
    // Désactiver le bouton
    submitBtn.disabled = true;
    form.style.display = 'none';
    loading.style.display = 'block';
    
    try {
        const formData = new FormData(form);
        const data = {
            first_name: formData.get('first_name'),
            last_name: formData.get('last_name'),
            email: formData.get('email'),
            ticket_type: formData.get('ticket_type'),
            quantity: parseInt(formData.get('quantity')) || 1
        };
        
        const response = await fetch(`${API_URL}/register`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify(data)
        });
        
        const result = await response.json();
        
        if (result.success) {
            if (result.free_ticket) {
                // Billet gratuit, rediriger vers la confirmation
                window.location.href = `/confirmation.html?ticket_id=${result.unique_id}`;
            } else if (result.checkout_url) {
                // Rediriger vers Stripe
                window.location.href = result.checkout_url;
            } else {
                showAlert('Erreur: URL de paiement non disponible', 'error');
                form.style.display = 'block';
                loading.style.display = 'none';
                submitBtn.disabled = false;
            }
        } else {
            throw new Error(result.error || 'Erreur lors de l\'inscription');
        }
    } catch (error) {
        showAlert(error.message, 'error');
        form.style.display = 'block';
        loading.style.display = 'none';
        submitBtn.disabled = false;
    }
}

// Vérifier si le paiement a été annulé
function checkCancelled() {
    const urlParams = new URLSearchParams(window.location.search);
    if (urlParams.get('cancelled') === 'true') {
        showAlert('Paiement annulé. Vous pouvez réessayer.', 'error');
    }
}

// Afficher une alerte
function showAlert(message, type = 'error') {
    const alert = document.getElementById('alert');
    alert.textContent = message;
    alert.className = `alert ${type}`;
    alert.style.display = 'block';
    
    setTimeout(() => {
        alert.style.display = 'none';
    }, 5000);
}

