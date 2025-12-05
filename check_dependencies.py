"""
Script de vérification des dépendances
"""
import sys

required_modules = {
    'flask': 'Flask',
    'flask_sqlalchemy': 'Flask-SQLAlchemy',
    'stripe': 'stripe',
    'qrcode': 'qrcode[pil]',
    'reportlab': 'reportlab',
    'PIL': 'Pillow',
}

missing = []
for module, package in required_modules.items():
    try:
        __import__(module)
        print(f"✅ {package}")
    except ImportError:
        print(f"❌ {package} - MANQUANT")
        missing.append(package)

if missing:
    print(f"\n⚠️  {len(missing)} module(s) manquant(s)")
    print("\nPour installer les dépendances:")
    print("  pip install -r requirements.txt")
    print("\nOu si vous avez un problème de proxy:")
    print("  pip install --trusted-host pypi.org --trusted-host pypi.python.org --trusted-host files.pythonhosted.org -r requirements.txt")
    sys.exit(1)
else:
    print("\n✅ Toutes les dépendances sont installées!")
    sys.exit(0)

