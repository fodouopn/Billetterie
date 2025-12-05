# 🚀 Déploiement sur Render - Guide Rapide

## 📋 Étapes rapides

### 1. Pousser le code sur GitHub

```bash
git init
git add .
git commit -m "Ready for Render"
git remote add origin <votre-repo-url>
git push -u origin main
```

### 2. Sur Render Dashboard

1. **Créer PostgreSQL** :
   - "New +" → "PostgreSQL"
   - Nom : `billeterie-db`
   - Plan : Starter (gratuit)
   - Créer

2. **Créer Web Service** :
   - "New +" → "Web Service"
   - Connecter votre repo GitHub
   - Configuration :
     - **Name** : `billeterie`
     - **Runtime** : `Docker`
     - **Dockerfile Path** : `Dockerfile.render`
     - **Docker Context** : `.`

3. **Variables d'environnement** (dans l'onglet "Environment") :
   ```
   SECRET_KEY=<générer avec: python3 -c "import secrets; print(secrets.token_hex(32))">
   STRIPE_PUBLIC_KEY=pk_live_...
   STRIPE_SECRET_KEY=sk_live_...
   STRIPE_WEBHOOK_SECRET=whsec_...
   MAIL_USERNAME=votre-email@gmail.com
   MAIL_PASSWORD=votre-mot-de-passe-app
   MAIL_FROM=votre-email@gmail.com
   APP_URL=https://billeterie-xxxx.onrender.com
   ```
   (Note: `DATABASE_URL` est automatique)

4. **Lier la base de données** :
   - Dans "Environment", ajoutez `DATABASE_URL` avec la valeur de votre base PostgreSQL

5. **Créer** → Render déploie automatiquement !

### 3. Configurer Stripe Webhook

1. Allez sur [Stripe Dashboard](https://dashboard.stripe.com/webhooks)
2. Ajoutez : `https://votre-app.onrender.com/api/payment/webhook`
3. Événement : `checkout.session.completed`
4. Copiez le secret dans Render

### 4. C'est tout ! ✅

Votre app est sur : `https://votre-app.onrender.com`

---

## 📚 Guide complet

Voir `DEPLOIEMENT_RENDER.md` pour tous les détails.

