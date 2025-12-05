# 🚀 Déploiement rapide sur serveur

## 📝 Guide complet : voir `DEPLOIEMENT_RAPIDE.md`

## Méthode la plus simple (résumé)

### 1. Transférer les fichiers

Transférez tout le dossier `BILLETERIE` sur votre serveur (via FTP, SCP, ou Git).

### 2. Sur le serveur

```bash
cd /chemin/vers/BILLETERIE

# Créer le fichier .env
cp env.example .env
nano .env  # Configurez avec vos clés Stripe et email

# Lancer avec Docker (Nginx inclus automatiquement!)
docker-compose up -d --build
```

**C'est tout !** L'application est accessible sur le port 80.

### 3. Nginx est déjà dans Docker !

Nginx est automatiquement lancé avec Docker Compose. L'application est accessible sur le port 80.

### 4. SSL/HTTPS (optionnel)

```bash
# Générer les certificats
sudo certbot certonly --standalone -d votre-domaine.com

# Copier dans nginx/ssl
mkdir -p nginx/ssl
sudo cp /etc/letsencrypt/live/votre-domaine.com/fullchain.pem nginx/ssl/cert.pem
sudo cp /etc/letsencrypt/live/votre-domaine.com/privkey.pem nginx/ssl/key.pem

# Décommentez les lignes SSL dans nginx/nginx.conf
# Puis redémarrez
docker-compose restart nginx
```

## ✅ C'est tout !

Votre application est maintenant accessible sur `https://votre-domaine.com`

## 📝 Configuration importante dans .env

- `APP_URL` : doit être `https://votre-domaine.com` (pas http://localhost)
- `STRIPE_PUBLIC_KEY` et `STRIPE_SECRET_KEY` : clés de PRODUCTION (pk_live_ et sk_live_)
- `STRIPE_WEBHOOK_SECRET` : obtenu après configuration du webhook sur Stripe

## 🔍 Vérifier que ça fonctionne

```bash
# Voir les logs
docker-compose logs -f web

# Vérifier le statut
docker-compose ps
```

