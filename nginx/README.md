# Configuration Nginx

Nginx est configuré comme reverse proxy devant l'application Flask.

## Configuration actuelle

- **Port 80** : HTTP (accessible depuis l'extérieur)
- **Port 443** : HTTPS (prêt pour SSL, à configurer)

## Ajouter SSL/HTTPS

### Option 1 : Avec Let's Encrypt (recommandé)

1. Installez certbot sur le serveur (pas dans Docker) :
   ```bash
   sudo apt install certbot
   ```

2. Générez les certificats :
   ```bash
   sudo certbot certonly --standalone -d votre-domaine.com
   ```

3. Copiez les certificats dans le dossier nginx :
   ```bash
   sudo cp /etc/letsencrypt/live/votre-domaine.com/fullchain.pem nginx/ssl/cert.pem
   sudo cp /etc/letsencrypt/live/votre-domaine.com/privkey.pem nginx/ssl/key.pem
   ```

4. Décommentez les lignes SSL dans `nginx.conf`

5. Redémarrez :
   ```bash
   docker-compose restart nginx
   ```

### Option 2 : Auto-renouvellement avec certbot dans Docker

Ajoutez un service certbot dans `docker-compose.yml` pour gérer automatiquement le renouvellement.

## Test de la configuration

```bash
# Tester la configuration Nginx
docker-compose exec nginx nginx -t

# Voir les logs
docker-compose logs nginx
```

