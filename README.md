# 🎫 Système de Billetterie en Ligne

Système complet de billetterie en ligne avec paiement Stripe, génération de QR codes, envoi automatique d'emails et interface d'administration.

## ✨ Fonctionnalités

- ✅ Formulaire d'inscription simple et intuitif
- 💳 Paiement en ligne sécurisé via Stripe (cartes bancaires)
- 📧 Envoi automatique des billets par email (PDF + QR code)
- 📱 Interface de validation des billets (QR code ou identifiant)
- 🎫 Génération automatique de QR codes et PDF
- 👨‍💼 Interface d'administration complète
- 📊 Statistiques et export CSV
- 🐳 Déploiement facile avec Docker

## 🚀 Installation rapide

### Prérequis

- Docker et Docker Compose installés
- Compte Stripe (gratuit pour commencer)
- Compte email pour l'envoi automatique (Gmail, SendGrid, etc.)

### 1. Configuration Stripe

1. Créez un compte sur [Stripe](https://stripe.com)
2. Récupérez vos clés API dans le [tableau de bord Stripe](https://dashboard.stripe.com/apikeys)
   - **Clé publique** (commence par `pk_test_` en mode test)
   - **Clé secrète** (commence par `sk_test_` en mode test)

3. Configurez le webhook Stripe :
   - Allez dans [Webhooks](https://dashboard.stripe.com/webhooks)
   - Ajoutez un endpoint : `https://votre-domaine.com/api/payment/webhook`
   - Sélectionnez l'événement : `checkout.session.completed`
   - Copiez le "Signing secret" (commence par `whsec_`)

### 2. Configuration du projet

1. Clonez ou téléchargez le projet

2. Copiez le fichier `.env.example` vers `.env` :
   ```bash
   cp .env.example .env
   ```

3. Éditez le fichier `.env` et remplissez vos configurations :
   ```env
   SECRET_KEY=votre-cle-secrete-generee
   STRIPE_PUBLIC_KEY=pk_test_...
   STRIPE_SECRET_KEY=sk_test_...
   STRIPE_WEBHOOK_SECRET=whsec_...
   MAIL_USERNAME=votre-email@gmail.com
   MAIL_PASSWORD=votre-mot-de-passe-application
   APP_URL=https://votre-domaine.com
   ```

### 3. Lancement avec Docker

```bash
docker-compose up -d
```

L'application sera accessible sur `http://localhost:5000`

### 4. Configuration des types de billets

Les types de billets sont configurables dans `backend/config.py` :

```python
TICKET_TYPES = {
    'membre': {'name': 'Membre', 'price': 0},  # Gratuit
    'non_membre': {'name': 'Non membre', 'price': 2000}  # 20€
}
```

Les prix sont en **centimes** (2000 centimes = 20€).

## 📖 Utilisation

### Page d'inscription
- Accédez à `http://localhost:5000`
- Remplissez le formulaire
- Redirection automatique vers Stripe pour le paiement
- Après paiement, le billet est envoyé par email

### Interface d'administration
- Accédez à `http://localhost:5000/admin.html`
- Visualisez tous les billets
- Recherchez par nom, email ou ID
- Exportez en CSV
- Consultez les statistiques

### Validation des billets
- Accédez à `http://localhost:5000/validation.html`
- Saisissez l'identifiant unique du billet
- Le système vérifie et marque le billet comme utilisé

## 🔧 Développement local (sans Docker)

### Installation

```bash
# Créer un environnement virtuel
python -m venv venv
source venv/bin/activate  # Sur Windows: venv\Scripts\activate

# Installer les dépendances
pip install -r requirements.txt

# Configurer les variables d'environnement
cp .env.example .env
# Éditez .env avec vos configurations

# Lancer l'application
python backend/app.py
```

## 📧 Configuration Email

### Gmail

1. Activez l'authentification à deux facteurs sur votre compte Gmail
2. Générez un [mot de passe d'application](https://myaccount.google.com/apppasswords)
3. Utilisez ce mot de passe dans `MAIL_PASSWORD`

### Autres services

- **SendGrid** : `MAIL_SERVER=smtp.sendgrid.net`, `MAIL_PORT=587`
- **Mailgun** : Consultez la documentation Mailgun
- **SMTP personnalisé** : Configurez selon votre fournisseur

## 🔒 Sécurité

- ⚠️ **IMPORTANT** : Changez `SECRET_KEY` en production
- ⚠️ Ne commitez jamais le fichier `.env`
- ⚠️ Utilisez HTTPS en production (requis pour Stripe)
- ⚠️ Protégez l'interface admin avec une authentification (à implémenter)

## 🎯 Déploiement en production

### Sur un serveur VPS

1. Installez Docker et Docker Compose
2. Clonez le projet
3. Configurez `.env` avec vos vraies clés Stripe (mode production)
4. Configurez `APP_URL` avec votre domaine
5. Configurez un reverse proxy (Nginx) pour HTTPS
6. Lancez avec `docker-compose up -d`

### Configuration Nginx (exemple)

```nginx
server {
    listen 80;
    server_name votre-domaine.com;
    
    location / {
        proxy_pass http://localhost:5000;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
    }
}
```

Puis configurez SSL avec Let's Encrypt.

## 📝 Structure du projet

```
BILLETERIE/
├── backend/
│   ├── __init__.py          # Initialisation Flask
│   ├── app.py               # Point d'entrée
│   ├── config.py            # Configuration
│   ├── models.py            # Modèles de base de données
│   ├── routes/              # Routes API
│   │   ├── main.py          # Inscription, confirmation
│   │   ├── payment.py       # Webhooks Stripe
│   │   ├── admin.py         # Interface admin
│   │   └── validation.py    # Validation billets
│   └── services/            # Services métier
│       ├── payment_service.py
│       ├── qr_service.py
│       ├── pdf_service.py
│       └── email_service.py
├── frontend/
│   ├── index.html           # Page d'inscription
│   ├── confirmation.html    # Page de confirmation
│   ├── admin.html           # Interface admin
│   ├── validation.html      # Validation billets
│   └── static/
│       ├── css/style.css
│       └── js/
├── docker-compose.yml
├── Dockerfile
├── requirements.txt
└── README.md
```

## 🐛 Dépannage

### Les emails ne sont pas envoyés
- Vérifiez les identifiants SMTP dans `.env`
- Pour Gmail, utilisez un mot de passe d'application
- Vérifiez les logs : `docker-compose logs web`

### Les paiements ne sont pas confirmés
- Vérifiez que le webhook Stripe est configuré
- Vérifiez que `APP_URL` correspond à votre domaine
- Vérifiez les logs Stripe dans le tableau de bord

### Erreur de base de données
- Vérifiez que PostgreSQL est démarré : `docker-compose ps`
- Réinitialisez la base : `docker-compose down -v && docker-compose up -d`

## 📞 Support

Pour toute question ou problème, consultez la documentation Stripe ou créez une issue.

## 📄 Licence

Ce projet est fourni tel quel pour usage associatif.

