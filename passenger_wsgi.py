"""
Point d'entrée PythonAnywhere.

Dans l'onglet Web, indiquez ce fichier comme fichier WSGI
et définissez les variables d'environnement avant le rechargement :
  DJANGO_DEBUG=false
  DJANGO_SECRET_KEY=une longue clé aléatoire
  DJANGO_ALLOWED_HOSTS=votre-identifiant.pythonanywhere.com
"""

import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "config.settings")
os.environ.setdefault("DJANGO_DEBUG", "false")

from config.wsgi import application  # noqa: E402
