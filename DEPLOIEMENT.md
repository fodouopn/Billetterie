# 🚀 Guide de déploiement sur serveur

## 📋 Prérequis sur le serveur

- **Docker et Docker Compose** installés
- **Domaine** configuré (optionnel mais recommandé)
- **Accès SSH** au serveur

---

## 🐳 Déploiement avec Docker (RECOMMANDÉ)

### Étape 1 : Transférer les fichiers sur le serveur

**Option A : Via Git (recommandé)**
```bash
# Sur le serveur
git clone <votre-repo> /opt/billeterie
cd /opt/billeterie
```

**Option B : Via SCP/FTP**
```bash
# Depuis votre machine locale
scp -r BILLETERIE user@votre-serveur.com:/opt/billeterie
```

**Option C : Archive**
```bash
# Créer une archive (exclure .git, .env, etc.)
tar -czf billeterie.tar.gz \
  --exclude='.git' \
  --exclude='__pycache__' \
  --exclude='*.pyc' \
  --exclude='.env' \
  --exclude='*.db' \
  backend/ frontend/ docker-compose.yml Dockerfile requirements.txt env.example README.md

# Transférer
scp billeterie.tar.gz user@votre-serveur.com:/opt/
# Sur le serveur
cd /opt
tar -xzf billeterie.tar.gz
cd billeterie
```

### Étape 2 : Configuration sur le serveur

1. **Connectez-vous au serveur** :
   ```bash
   ssh user@votre-serveur.com
   cd /opt/billeterie
   ```

2. **Créez le fichier `.env`** :
   ```bash
   cp env.example .env
   nano .env  # ou vim .env
   ```

3. **Configurez le `.env`** avec vos valeurs de PRODUCTION :
   ```env
   # Générer une clé secrète
   SECRET_KEY=votre-cle-secrete-generee-avec-python-secrets
   
   # Base de données (Docker gère automatiquement)
   DATABASE_URL=postgresql://billeterie:password@db:5432/billeterie
   
   # ⚠️ STRIPE EN MODE PRODUCTION (pas de test!)
   STRIPE_PUBLIC_KEY=pk_live_...
   STRIPE_SECRET_KEY=sk_live_...
   STRIPE_WEBHOOK_SECRET=whsec_...
   
   # Configuration email
   MAIL_SERVER=smtp.gmail.com
   MAIL_PORT=587
   MAIL_USE_TLS=true
   MAIL_USERNAME=votre-email@gmail.com
   MAIL_PASSWORD=votre-mot-de-passe-application
   MAIL_FROM=votre-email@gmail.com
   
   # ⚠️ IMPORTANT : URL publique de votre site (avec https://)
   APP_URL=https://votre-domaine.com
   APP_NAME=Billetterie
   ```

4. **Générez une clé secrète** :
   ```bash
   python3 -c "import secrets; print(secrets.token_hex(32))"
   ```
   Copiez le résultat dans `SECRET_KEY`

### Étape 3 : Lancement

```bash
# Construire et lancer
docker-compose up -d --build

# Vérifier que ça fonctionne
docker-compose ps
docker-compose logs -f web
```

### Étape 4 : Configuration SSL/HTTPS (optionnel)

Nginx est déjà configuré dans Docker ! L'application est accessible sur le port 80.

Pour ajouter HTTPS :

1. **Générez les certificats SSL** (sur le serveur, pas dans Docker) :
   ```bash
   sudo apt install certbot
   sudo certbot certonly --standalone -d votre-domaine.com
   ```

2. **Créez le dossier SSL** :
   ```bash
   mkdir -p nginx/ssl
   ```

3. **Copiez les certificats** :
   ```bash
   sudo cp /etc/letsencrypt/live/votre-domaine.com/fullchain.pem nginx/ssl/cert.pem
   sudo cp /etc/letsencrypt/live/votre-domaine.com/privkey.pem nginx/ssl/key.pem
   sudo chmod 644 nginx/ssl/cert.pem
   sudo chmod 600 nginx/ssl/key.pem
   ```

4. **Décommentez les lignes SSL** dans `nginx/nginx.conf`

5. **Redémarrez Nginx** :
   ```bash
   docker-compose restart nginx
   ```

### Étape 5 : Configuration Stripe Webhook

1. Allez sur [Stripe Dashboard](https://dashboard.stripe.com/webhooks)
2. Ajoutez un endpoint : `https://votre-domaine.com/api/payment/webhook`
3. Sélectionnez l'événement : `checkout.session.completed`
4. Copiez le **Signing secret** dans votre `.env`

---

## 🔧 Commandes utiles

```bash
# Voir les logs
docker-compose logs -f web

# Redémarrer
docker-compose restart

# Arrêter
docker-compose down

# Mettre à jour (après avoir modifié le code)
docker-compose up -d --build

# Accéder à la base de données
docker-compose exec db psql -U billeterie -d billeterie
```

---

## 🔒 Sécurité en production

1. ✅ Changez `SECRET_KEY` (généré aléatoirement)
2. ✅ Changez le mot de passe PostgreSQL dans `docker-compose.yml`
3. ✅ Utilisez HTTPS (Let's Encrypt)
4. ✅ Configurez un firewall (UFW)
5. ✅ Mettez à jour régulièrement : `docker-compose pull && docker-compose up -d`

---

## 🆘 Dépannage

### L'application ne démarre pas
```bash
docker-compose logs web
```

### Erreur de connexion à la base de données
```bash
docker-compose restart db
docker-compose logs db
```

### Les emails ne sont pas envoyés
- Vérifiez les identifiants SMTP dans `.env`
- Pour Gmail, utilisez un "Mot de passe d'application"

### Les paiements ne fonctionnent pas
- Vérifiez que le webhook Stripe est configuré
- Vérifiez que `APP_URL` est correct (avec https://)
- Consultez les logs Stripe dans le dashboard

---

## 📊 Monitoring

Pour surveiller l'application :
```bash
# Statistiques des conteneurs
docker stats

# Logs en temps réel
docker-compose logs -f

# Espace disque
df -h
docker system df
```
