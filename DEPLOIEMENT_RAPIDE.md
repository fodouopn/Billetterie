# 🚀 Guide de déploiement rapide

## 📋 Étape 1 : Transférer les fichiers sur le serveur

### Option A : Via FTP/FileZilla (le plus simple)
1. Ouvrez FileZilla ou votre client FTP
2. Connectez-vous à votre serveur
3. Transférez TOUT le dossier `BILLETERIE` sur le serveur (dans `/opt/billeterie` par exemple)

### Option B : Via SCP (ligne de commande)
```bash
scp -r BILLETERIE user@votre-serveur.com:/opt/billeterie
```

### Option C : Via Git (si vous avez un repo)
```bash
# Sur le serveur
git clone <votre-repo-url> /opt/billeterie
cd /opt/billeterie
```

---

## 📋 Étape 2 : Se connecter au serveur

```bash
ssh user@votre-serveur.com
cd /opt/billeterie  # ou là où vous avez mis les fichiers
```

---

## 📋 Étape 3 : Vérifier que Docker est installé

```bash
docker --version
docker-compose --version
```

Si ce n'est pas installé :
```bash
# Ubuntu/Debian
sudo apt update
sudo apt install docker.io docker-compose

# CentOS/RHEL
sudo yum install docker docker-compose
```

---

## 📋 Étape 4 : Configurer le fichier .env

```bash
# Copier le fichier d'exemple
cp env.example .env

# Éditer avec nano ou vim
nano .env
```

**Configurez ces valeurs importantes :**

```env
# 1. Générer une clé secrète (sur le serveur)
# python3 -c "import secrets; print(secrets.token_hex(32))"
SECRET_KEY=votre-cle-generee-ici

# 2. Base de données (laissez tel quel pour Docker)
DATABASE_URL=postgresql://billeterie:password@db:5432/billeterie

# 3. STRIPE EN MODE PRODUCTION (important!)
# Récupérez sur https://dashboard.stripe.com/apikeys
STRIPE_PUBLIC_KEY=pk_live_...
STRIPE_SECRET_KEY=sk_live_...
STRIPE_WEBHOOK_SECRET=whsec_...

# 4. Configuration email
MAIL_SERVER=smtp.gmail.com
MAIL_PORT=587
MAIL_USERNAME=votre-email@gmail.com
MAIL_PASSWORD=votre-mot-de-passe-application
MAIL_FROM=votre-email@gmail.com

# 5. URL de votre site (IMPORTANT pour Stripe webhook!)
APP_URL=https://votre-domaine.com
APP_NAME=Billetterie
```

**Sauvegardez** (Ctrl+X, puis Y, puis Entrée avec nano)

---

## 📋 Étape 5 : Lancer l'application

```bash
# Construire et lancer tous les services
docker-compose up -d --build
```

Cela va :
- Construire l'image de l'application
- Lancer PostgreSQL (base de données)
- Lancer l'application Flask
- Lancer Nginx (reverse proxy)

---

## 📋 Étape 6 : Vérifier que ça fonctionne

```bash
# Voir le statut des services
docker-compose ps

# Voir les logs
docker-compose logs -f web
```

Vous devriez voir :
- ✅ `web` : Up
- ✅ `db` : Up  
- ✅ `nginx` : Up

---

## 📋 Étape 7 : Tester l'application

Ouvrez votre navigateur :
- `http://votre-serveur-ip` ou `http://votre-domaine.com`

Vous devriez voir la page d'inscription !

---

## 📋 Étape 8 : Configurer le webhook Stripe

1. Allez sur [Stripe Dashboard](https://dashboard.stripe.com/webhooks)
2. Cliquez sur "Ajouter un endpoint"
3. URL : `https://votre-domaine.com/api/payment/webhook`
4. Événement : `checkout.session.completed`
5. Copiez le "Signing secret" dans votre `.env` :
   ```
   STRIPE_WEBHOOK_SECRET=whsec_...
   ```
6. Redémarrez : `docker-compose restart web`

---

## 📋 Étape 9 : Ajouter HTTPS (optionnel mais recommandé)

### Générer les certificats SSL

```bash
# Installer certbot
sudo apt install certbot

# Arrêter temporairement Nginx pour laisser certbot utiliser le port 80
docker-compose stop nginx

# Générer les certificats
sudo certbot certonly --standalone -d votre-domaine.com

# Redémarrer Nginx
docker-compose start nginx
```

### Configurer Nginx pour SSL

```bash
# Créer le dossier SSL
mkdir -p nginx/ssl

# Copier les certificats
sudo cp /etc/letsencrypt/live/votre-domaine.com/fullchain.pem nginx/ssl/cert.pem
sudo cp /etc/letsencrypt/live/votre-domaine.com/privkey.pem nginx/ssl/key.pem

# Donner les permissions
sudo chmod 644 nginx/ssl/cert.pem
sudo chmod 600 nginx/ssl/key.pem
```

### Activer SSL dans Nginx

```bash
# Éditer la configuration
nano nginx/nginx.conf
```

**Décommentez ces lignes** (enlever le `#`) :
```nginx
# listen 443 ssl http2;  → listen 443 ssl http2;
# ssl_certificate ...    → ssl_certificate /etc/nginx/ssl/cert.pem;
# ssl_certificate_key ... → ssl_certificate_key /etc/nginx/ssl/key.pem;
# ssl_protocols ...       → ssl_protocols TLSv1.2 TLSv1.3;
```

**Et ajoutez la redirection HTTP → HTTPS** (décommentez) :
```nginx
server {
    listen 80;
    server_name _;
    return 301 https://$host$request_uri;
}
```

**Redémarrez Nginx** :
```bash
docker-compose restart nginx
```

---

## ✅ C'est terminé !

Votre application est maintenant :
- ✅ Accessible sur `https://votre-domaine.com`
- ✅ Avec paiements Stripe fonctionnels
- ✅ Avec envoi automatique d'emails
- ✅ Sécurisée avec HTTPS

---

## 🔧 Commandes utiles

```bash
# Voir les logs
docker-compose logs -f web

# Redémarrer
docker-compose restart

# Arrêter
docker-compose down

# Mettre à jour (après modification du code)
docker-compose up -d --build

# Voir l'utilisation des ressources
docker stats
```

---

## 🆘 Problèmes courants

### L'application ne démarre pas
```bash
docker-compose logs web
docker-compose logs nginx
```

### Erreur de base de données
```bash
docker-compose restart db
```

### Port 80 déjà utilisé
```bash
# Vérifier ce qui utilise le port 80
sudo lsof -i :80
# Arrêter le service qui l'utilise (souvent Apache)
sudo systemctl stop apache2
```

### Les emails ne sont pas envoyés
- Vérifiez les identifiants dans `.env`
- Pour Gmail, utilisez un "Mot de passe d'application" (pas votre mot de passe normal)

---

## 📞 Besoin d'aide ?

Consultez les logs : `docker-compose logs -f`

