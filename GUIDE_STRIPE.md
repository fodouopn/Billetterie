# 🎯 Guide de configuration Stripe

Ce guide vous explique comment configurer Stripe pour recevoir les paiements sur le compte de votre association.

## 📋 Étape 1 : Créer un compte Stripe

1. Allez sur [https://stripe.com](https://stripe.com)
2. Cliquez sur "Créer un compte"
3. Remplissez les informations de votre association
4. Vérifiez votre email

## 🔑 Étape 2 : Récupérer vos clés API

1. Connectez-vous au [tableau de bord Stripe](https://dashboard.stripe.com)
2. Allez dans **Développeurs** → **Clés API**
3. Vous verrez deux clés :
   - **Clé publique** (commence par `pk_test_` en mode test)
   - **Clé secrète** (commence par `sk_test_` en mode test)

⚠️ **Mode test vs Production** :
- **Mode test** : Pour tester sans vrais paiements (cartes de test)
- **Mode production** : Pour recevoir de vrais paiements (activez-le quand vous êtes prêt)

## 💳 Étape 3 : Tester avec des cartes de test

En mode test, utilisez ces cartes pour tester :

- **Carte valide** : `4242 4242 4242 4242`
- **Date d'expiration** : N'importe quelle date future (ex: 12/25)
- **CVC** : N'importe quel 3 chiffres (ex: 123)
- **Code postal** : N'importe quel code postal (ex: 75001)

## 🔔 Étape 4 : Configurer le webhook

Le webhook permet à Stripe de notifier votre application quand un paiement est confirmé.

### En développement local (avec ngrok)

1. Installez [ngrok](https://ngrok.com) : `ngrok http 5000`
2. Copiez l'URL HTTPS fournie (ex: `https://abc123.ngrok.io`)
3. Dans Stripe, allez dans **Développeurs** → **Webhooks**
4. Cliquez sur **Ajouter un endpoint**
5. URL de l'endpoint : `https://abc123.ngrok.io/api/payment/webhook`
6. Sélectionnez l'événement : `checkout.session.completed`
7. Cliquez sur **Ajouter un endpoint**
8. Copiez le **Signing secret** (commence par `whsec_`)

### En production

1. Dans Stripe, allez dans **Développeurs** → **Webhooks**
2. Cliquez sur **Ajouter un endpoint**
3. URL de l'endpoint : `https://votre-domaine.com/api/payment/webhook`
4. Sélectionnez l'événement : `checkout.session.completed`
5. Cliquez sur **Ajouter un endpoint**
6. Copiez le **Signing secret** (commence par `whsec_`)

## ⚙️ Étape 5 : Configurer votre application

Ajoutez les clés dans votre fichier `.env` :

```env
STRIPE_PUBLIC_KEY=pk_test_51AbCdEf...
STRIPE_SECRET_KEY=sk_test_51AbCdEf...
STRIPE_WEBHOOK_SECRET=whsec_AbCdEf...
```

## 💰 Étape 6 : Recevoir les paiements

### En mode test
- Les paiements sont simulés
- Aucun argent réel n'est transféré
- Parfait pour tester

### En mode production
1. Allez dans **Paramètres** → **Activer le mode production**
2. Remplissez les informations de votre association
3. Ajoutez un compte bancaire pour recevoir les paiements
4. Utilisez les clés de production (commencent par `pk_live_` et `sk_live_`)

## 📊 Suivre les paiements

Dans le tableau de bord Stripe :
- **Paiements** : Voir tous les paiements
- **Clients** : Voir tous les clients
- **Rapports** : Statistiques et exports

## 💡 Conseils

1. **Testez d'abord en mode test** avant de passer en production
2. **Les frais Stripe** : 1,4% + 0,25€ par transaction en Europe
3. **Délai de versement** : 2-7 jours ouvrables après le paiement
4. **Support** : Le support Stripe est excellent, n'hésitez pas à les contacter

## 🆘 Problèmes courants

### Le webhook ne fonctionne pas
- Vérifiez que l'URL est accessible publiquement (pas localhost)
- Vérifiez que le `STRIPE_WEBHOOK_SECRET` est correct
- Consultez les logs dans Stripe → Webhooks → Détails

### Les paiements ne sont pas confirmés
- Vérifiez que le webhook est bien configuré
- Vérifiez les logs de l'application
- Testez avec une carte de test

### Erreur "Invalid API Key"
- Vérifiez que vous utilisez les bonnes clés (test vs production)
- Vérifiez qu'il n'y a pas d'espaces dans les clés

## 📚 Ressources

- [Documentation Stripe](https://stripe.com/docs)
- [Guide de démarrage Stripe](https://stripe.com/docs/development/quickstart)
- [Support Stripe](https://support.stripe.com)

