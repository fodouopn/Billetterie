// Configuration
const API_URL = window.location.origin + '/api/validation';

// Valider un billet manuellement
async function validateManual() {
    const uniqueId = document.getElementById('manual-id').value.trim();
    
    if (!uniqueId) {
        alert('Veuillez saisir un identifiant');
        return;
    }
    
    await validateTicket(uniqueId);
}

// Valider un billet
async function validateTicket(uniqueId) {
    const resultDiv = document.getElementById('validation-result');
    const resultIcon = document.getElementById('result-icon');
    const resultTitle = document.getElementById('result-title');
    const resultMessage = document.getElementById('result-message');
    const resultDetails = document.getElementById('result-details');
    
    resultDiv.style.display = 'block';
    resultIcon.className = 'result-icon';
    resultDetails.innerHTML = '';
    
    try {
        const response = await fetch(`${API_URL}/validate/${uniqueId}`, {
            method: 'POST'
        });
        
        const result = await response.json();
        
        if (result.status === 'valid') {
            resultIcon.className = 'result-icon valid';
            resultIcon.textContent = '✓';
            resultTitle.textContent = 'Billet valide';
            resultMessage.textContent = result.message;
            resultMessage.style.color = '#4caf50';
            
            // Afficher les détails
            const ticket = result.ticket;
            resultDetails.innerHTML = `
                <div class="info-row">
                    <span class="label">Nom:</span>
                    <span class="value">${ticket.last_name} ${ticket.first_name}</span>
                </div>
                <div class="info-row">
                    <span class="label">Email:</span>
                    <span class="value">${ticket.email}</span>
                </div>
                <div class="info-row">
                    <span class="label">Type:</span>
                    <span class="value">${ticket.ticket_type}</span>
                </div>
                <div class="info-row">
                    <span class="label">ID:</span>
                    <span class="value">${ticket.unique_id}</span>
                </div>
            `;
            
        } else if (result.status === 'already_used') {
            resultIcon.className = 'result-icon used';
            resultIcon.textContent = '⚠';
            resultTitle.textContent = 'Billet déjà utilisé';
            resultMessage.textContent = result.message;
            resultMessage.style.color = '#ff9800';
            
            if (result.ticket) {
                const ticket = result.ticket;
                resultDetails.innerHTML = `
                    <div class="info-row">
                        <span class="label">Utilisé le:</span>
                        <span class="value">${ticket.validated_at ? new Date(ticket.validated_at).toLocaleString('fr-FR') : 'N/A'}</span>
                    </div>
                `;
            }
            
        } else {
            resultIcon.className = 'result-icon invalid';
            resultIcon.textContent = '✗';
            resultTitle.textContent = 'Billet invalide';
            resultMessage.textContent = result.message;
            resultMessage.style.color = '#f44336';
        }
        
        // Réinitialiser le champ
        document.getElementById('manual-id').value = '';
        
    } catch (error) {
        resultIcon.className = 'result-icon invalid';
        resultIcon.textContent = '✗';
        resultTitle.textContent = 'Erreur';
        resultMessage.textContent = 'Erreur lors de la validation: ' + error.message;
        resultMessage.style.color = '#f44336';
    }
}

// Réinitialiser la validation
function resetValidation() {
    document.getElementById('validation-result').style.display = 'none';
    document.getElementById('manual-id').value = '';
    document.getElementById('manual-id').focus();
}

// Permettre la validation avec Enter
document.getElementById('manual-id').addEventListener('keypress', (e) => {
    if (e.key === 'Enter') {
        validateManual();
    }
});

