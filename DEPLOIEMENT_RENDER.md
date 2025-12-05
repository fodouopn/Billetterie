# 🚀 Déploiement sur Render

Guide complet pour déployer l'application de billetterie sur Render.

## 📋 Prérequis

- Compte Render (gratuit disponible sur [render.com](https://render.com))
- Compte Stripe avec clés de production
- Compte email pour l'envoi automatique

---

## 🚀 Méthode 1 : Déploiement automatique (recommandé)

### Étape 1 : Préparer le repository

1. **Poussez votre code sur GitHub/GitLab/Bitbucket**
   ```bash
   git init
   git add .
   git commit -m "Initial commit"
   git remote add origin <votre-repo-url>
   git push -u origin main
   ```

### Étape 2 : Créer les services sur Render

1. **Connectez-vous à [Render Dashboard](https://dashboard.render.com)**

2. **Créer la base de données PostgreSQL** :
   - Cliquez sur "New +" → "PostgreSQL"
   - Nom : `billeterie-db`
   - Plan : Starter (gratuit) ou Standard
   - Région : Choisissez la plus proche
   - Cliquez sur "Create Database"
   - **Notez l'URL de connexion** (elle sera automatiquement utilisée)

3. **Créer le service Web** :
   - Cliquez sur "New +" → "Web Service"
   - Connectez votre repository GitHub
   - Sélectionnez le repository `BILLETERIE`
   - Configuration :
     - **Name** : `billeterie`
     - **Runtime** : `Docker`
     - **Dockerfile Path** : `Dockerfile.render`
     - **Docker Context** : `.` (point)
     - **Plan** : Starter (gratuit) ou Standard

4. **Configurer les variables d'environnement** :
   
   Dans l'onglet "Environment" du service web, ajoutez :
   
   ```env
   SECRET_KEY=votre-cle-secrete-generee
   STRIPE_PUBLIC_KEY=pk_live_...
   STRIPE_SECRET_KEY=sk_live_...
   STRIPE_WEBHOOK_SECRET=whsec_...
   MAIL_USERNAME=votre-email@gmail.com
   MAIL_PASSWORD=votre-mot-de-passe-application
   MAIL_FROM=votre-email@gmail.com
   APP_URL=https://billeterie.onrender.com
   ```
   
   **Important** :
   - `DATABASE_URL` sera automatiquement fourni par Render (ne pas l'ajouter manuellement)
   - `APP_URL` : utilisez l'URL fournie par Render (format : `https://votre-service.onrender.com`)

5. **Lier la base de données** :
   - Dans les variables d'environnement, Render détectera automatiquement la base de données
   - Ou ajoutez manuellement : `DATABASE_URL` avec la valeur de la base de données créée

6. **Déployer** :
   - Cliquez sur "Create Web Service"
   - Render va automatiquement construire et déployer votre application

---

## 🚀 Méthode 2 : Avec render.yaml (avancé)

Si vous avez un fichier `render.yaml` dans votre repo :

1. **Créez le service Web** :
   - "New +" → "Web Service"
   - Connectez votre repository
   - Render détectera automatiquement `render.yaml`
   - Cliquez sur "Apply"

2. **Configurez les variables d'environnement** dans l'interface Render (même que ci-dessus)

---

## ⚙️ Configuration après déploiement

### 1. Obtenir l'URL de votre application

Une fois déployé, Render vous donnera une URL comme :
- `https://billeterie-xxxx.onrender.com`

**Mettez à jour** la variable `APP_URL` dans Render avec cette URL.

### 2. Configurer le webhook Stripe

1. Allez sur [Stripe Dashboard](https://dashboard.stripe.com/webhooks)
2. Cliquez sur "Add endpoint"
3. URL : `https://votre-app.onrender.com/api/payment/webhook`
4. Événement : `checkout.session.completed`
5. Copiez le "Signing secret" et ajoutez-le dans Render comme `STRIPE_WEBHOOK_SECRET`
6. Redéployez (Render redéploie automatiquement après modification des variables)

### 3. Vérifier le déploiement

1. Allez sur votre URL Render
2. Vous devriez voir la page d'inscription
3. Testez avec un billet gratuit (type "Membre")

---

## 🔧 Configuration des types de billets

Les types de billets sont dans `backend/config.py`. Pour les modifier :

1. Modifiez le fichier localement
2. Commitez et poussez sur GitHub
3. Render redéploie automatiquement

---

## 📊 Monitoring et logs

### Voir les logs

1. Dans le Dashboard Render
2. Cliquez sur votre service web
3. Onglet "Logs" pour voir les logs en temps réel

### Statistiques

- Onglet "Metrics" : CPU, mémoire, requêtes
- Onglet "Events" : historique des déploiements

---

## 🔒 Sécurité

### Variables sensibles

- ✅ Toutes les clés sont dans les variables d'environnement Render
- ✅ Le fichier `.env` n'est pas nécessaire (Render gère tout)
- ✅ La base de données est automatiquement sécurisée

### HTTPS

- ✅ Render fournit HTTPS automatiquement
- ✅ Pas besoin de configurer SSL manuellement

---

## 💰 Coûts Render

### Plan gratuit (Starter)

- **Web Service** : Gratuit (avec limitations)
  - S'endort après 15 min d'inactivité
  - Redémarre au premier accès (peut prendre 30-60 secondes)
- **PostgreSQL** : Gratuit (90 jours, puis $7/mois)
  - 1 GB de stockage
  - Sauvegarde quotidienne

### Plan Standard (recommandé pour production)

- **Web Service** : $7/mois
  - Toujours actif (pas de mise en veille)
  - Démarrage instantané
- **PostgreSQL** : $7/mois
  - 10 GB de stockage
  - Sauvegarde continue

---

## 🆘 Dépannage

### L'application ne démarre pas

1. **Vérifiez les logs** dans Render Dashboard
2. **Vérifiez les variables d'environnement** :
   - `SECRET_KEY` est défini
   - `DATABASE_URL` est correct
   - `APP_URL` correspond à votre URL Render

### Erreur de connexion à la base de données

1. Vérifiez que la base de données est créée
2. Vérifiez que `DATABASE_URL` est correct dans les variables
3. Vérifiez que le service web est lié à la base de données

### Les paiements ne fonctionnent pas

1. Vérifiez que `STRIPE_WEBHOOK_SECRET` est configuré
2. Vérifiez que le webhook Stripe pointe vers la bonne URL
3. Vérifiez les logs Stripe dans le dashboard Stripe

### Les emails ne sont pas envoyés

1. Vérifiez `MAIL_USERNAME` et `MAIL_PASSWORD`
2. Pour Gmail, utilisez un "Mot de passe d'application"
3. Vérifiez les logs de l'application

---

## 🔄 Mise à jour de l'application

### Mise à jour automatique

Render redéploie automatiquement quand vous poussez sur GitHub :
```bash
git add .
git commit -m "Mise à jour"
git push
```

### Mise à jour manuelle

Dans Render Dashboard :
1. Cliquez sur votre service
2. "Manual Deploy" → "Deploy latest commit"

---

## 📝 Checklist de déploiement

- [ ] Code poussé sur GitHub/GitLab
- [ ] Base de données PostgreSQL créée sur Render
- [ ] Service web créé sur Render
- [ ] Variables d'environnement configurées
- [ ] `APP_URL` configuré avec l'URL Render
- [ ] Webhook Stripe configuré
- [ ] Application accessible et fonctionnelle
- [ ] Test d'inscription réussi
- [ ] Test de paiement réussi (avec carte de test)

---

## ✅ C'est terminé !

Votre application est maintenant :
- ✅ Déployée sur Render
- ✅ Accessible via HTTPS automatiquement
- ✅ Avec base de données PostgreSQL
- ✅ Prête à recevoir des paiements Stripe

**URL de votre application** : `https://votre-service.onrender.com`

