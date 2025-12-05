// Configuration
const API_URL = window.location.origin + '/api/admin';

let currentPage = 1;
let currentSearch = '';
let currentStatus = '';

// Initialisation
document.addEventListener('DOMContentLoaded', () => {
    loadStats();
    loadTickets();
});

// Charger les statistiques
async function loadStats() {
    try {
        const response = await fetch(`${API_URL}/stats`);
        const stats = await response.json();
        
        document.getElementById('stat-total').textContent = stats.total_tickets;
        document.getElementById('stat-paid').textContent = stats.paid_tickets;
        document.getElementById('stat-used').textContent = stats.used_tickets;
        document.getElementById('stat-revenue').textContent = stats.total_revenue.toFixed(2) + ' €';
    } catch (error) {
        console.error('Erreur lors du chargement des stats:', error);
    }
}

// Charger les billets
async function loadTickets(page = 1) {
    currentPage = page;
    currentSearch = document.getElementById('search-input').value;
    currentStatus = document.getElementById('status-filter').value;
    
    const tbody = document.getElementById('tickets-tbody');
    tbody.innerHTML = '<tr><td colspan="9" class="loading">Chargement...</td></tr>';
    
    try {
        const params = new URLSearchParams({
            page: page,
            per_page: 50
        });
        
        if (currentSearch) {
            params.append('search', currentSearch);
        }
        
        if (currentStatus) {
            params.append('status', currentStatus);
        }
        
        const response = await fetch(`${API_URL}/tickets?${params}`);
        const data = await response.json();
        
        if (data.tickets.length === 0) {
            tbody.innerHTML = '<tr><td colspan="9" class="loading">Aucun billet trouvé</td></tr>';
            return;
        }
        
        tbody.innerHTML = data.tickets.map(ticket => `
            <tr>
                <td>${ticket.id}</td>
                <td>${ticket.last_name} ${ticket.first_name}</td>
                <td>${ticket.email}</td>
                <td>${ticket.ticket_type}</td>
                <td>${ticket.quantity}</td>
                <td>${ticket.amount_paid.toFixed(2)} €</td>
                <td><span class="status-badge status-${ticket.status}">${ticket.status}</span></td>
                <td>${new Date(ticket.created_at).toLocaleDateString('fr-FR')}</td>
                <td>
                    <button onclick="viewTicket(${ticket.id})" class="btn btn-secondary" style="padding: 5px 10px; font-size: 0.9em;">Voir</button>
                </td>
            </tr>
        `).join('');
        
        // Pagination
        updatePagination(data.page, data.pages);
        
    } catch (error) {
        tbody.innerHTML = `<tr><td colspan="9" class="loading">Erreur: ${error.message}</td></tr>`;
    }
}

// Mettre à jour la pagination
function updatePagination(currentPage, totalPages) {
    const pagination = document.getElementById('pagination');
    
    if (totalPages <= 1) {
        pagination.innerHTML = '';
        return;
    }
    
    let html = '';
    
    // Bouton précédent
    if (currentPage > 1) {
        html += `<button onclick="loadTickets(${currentPage - 1})">Précédent</button>`;
    }
    
    // Numéros de page
    for (let i = 1; i <= totalPages; i++) {
        if (i === 1 || i === totalPages || (i >= currentPage - 2 && i <= currentPage + 2)) {
            html += `<button onclick="loadTickets(${i})" class="${i === currentPage ? 'active' : ''}">${i}</button>`;
        } else if (i === currentPage - 3 || i === currentPage + 3) {
            html += `<span>...</span>`;
        }
    }
    
    // Bouton suivant
    if (currentPage < totalPages) {
        html += `<button onclick="loadTickets(${currentPage + 1})">Suivant</button>`;
    }
    
    pagination.innerHTML = html;
}

// Voir les détails d'un billet
function viewTicket(ticketId) {
    fetch(`${API_URL}/tickets/${ticketId}`)
        .then(res => res.json())
        .then(ticket => {
            alert(`Détails du billet:\n\nID: ${ticket.unique_id}\nNom: ${ticket.last_name} ${ticket.first_name}\nEmail: ${ticket.email}\nStatut: ${ticket.status}`);
        })
        .catch(error => {
            alert('Erreur: ' + error.message);
        });
}

// Exporter en CSV
function exportTickets() {
    window.location.href = `${API_URL}/export`;
}

// Recherche au clavier
document.getElementById('search-input').addEventListener('keypress', (e) => {
    if (e.key === 'Enter') {
        loadTickets(1);
    }
});

