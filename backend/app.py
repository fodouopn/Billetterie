"""
Point d'entrée de l'application
"""
import os
from backend import create_app

app = create_app()

if __name__ == '__main__':
    # Port depuis variable d'environnement (pour Render, Heroku, etc.)
    port = int(os.environ.get('PORT', 5000))
    app.run(debug=True, host='0.0.0.0', port=port)

