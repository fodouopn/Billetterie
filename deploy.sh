#!/bin/bash
# Script de déploiement automatique

set -e

echo "🚀 Déploiement de l'application de billetterie"
echo ""

# Vérifier que Docker est installé
if ! command -v docker &> /dev/null; then
    echo "❌ Docker n'est pas installé"
    exit 1
fi

if ! command -v docker-compose &> /dev/null; then
    echo "❌ Docker Compose n'est pas installé"
    exit 1
fi

# Vérifier que le fichier .env existe
if [ ! -f .env ]; then
    echo "⚠️  Le fichier .env n'existe pas"
    echo "Création depuis env.example..."
    cp env.example .env
    echo "⚠️  IMPORTANT: Éditez le fichier .env avec vos configurations!"
    read -p "Appuyez sur Entrée après avoir configuré .env..."
fi

# Construire et lancer
echo "📦 Construction des images..."
docker-compose build

echo "🚀 Démarrage des services..."
docker-compose up -d

echo "⏳ Attente du démarrage..."
sleep 5

# Vérifier que les services sont en cours d'exécution
if docker-compose ps | grep -q "Up"; then
    echo ""
    echo "✅ Application déployée avec succès!"
    echo ""
    echo "📊 Statut des services:"
    docker-compose ps
    echo ""
    echo "📋 Logs:"
    echo "   docker-compose logs -f web"
    echo ""
    echo "🌐 L'application devrait être accessible sur le port 5000"
else
    echo "❌ Erreur lors du démarrage"
    echo "Consultez les logs: docker-compose logs"
    exit 1
fi
