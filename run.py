"""
Script de lancement de l'application
"""
import sys
import os

# Ajouter le répertoire racine au PYTHONPATH
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from backend import create_app

app = create_app()

if __name__ == '__main__':
    print("=" * 50)
    print("🚀 Démarrage de l'application de billetterie")
    print("=" * 50)
    print("\n🌐 L'application sera accessible sur:")
    print("   → http://localhost:5000")
    print("   → http://localhost:5000/admin.html")
    print("   → http://localhost:5000/validation.html")
    print("\n⏹️  Appuyez sur Ctrl+C pour arrêter\n")
    app.run(debug=True, host='0.0.0.0', port=5000)

