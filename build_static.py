"""
Génère une version statique du portfolio pour GitHub Pages.

Le site reste 100 % Python + Django : la page d'accueil est rendue par Django
(via le client de test), puis enregistrée dans _site/ avec les fichiers
statiques. Les liens vers /static/ deviennent ./static/ pour que le site
fonctionne aussi bien à la racine (/) que dans un sous-dossier
(/gloria-portfolio/ sur GitHub Pages).

Utilisation :
    python build_static.py
"""

import os
import re
import shutil
import sys
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
OUTPUT_DIR = BASE_DIR / "_site"
STATIC_SOURCE = BASE_DIR / "portfolio" / "static"

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "config.settings")

import django  # noqa: E402

django.setup()

from django.test import Client  # noqa: E402

# href="/static/...", src='/static/...', url(/static/...), etc.
STATIC_ATTR = re.compile(r"""(\b(?:href|src|srcset|poster|content|data-[\w-]+)\s*=\s*["'])/static/""")
STATIC_CSS_URL = re.compile(r"""(url\(\s*["']?)/static/""")


def rendre_page():
    """Rend la page d'accueil avec Django et renvoie le HTML."""
    reponse = Client().get("/", HTTP_HOST="localhost")
    if reponse.status_code != 200:
        raise SystemExit(f"La page d'accueil a répondu {reponse.status_code} au lieu de 200.")
    return reponse.content.decode(reponse.charset or "utf-8")


def rendre_relatif(html):
    """Réécrit les chemins /static/... en ./static/..."""
    html = STATIC_ATTR.sub(r"\1./static/", html)
    html = STATIC_CSS_URL.sub(r"\1./static/", html)
    return html


def verifier(sortie):
    """Vérifie que chaque fichier statique référencé existe dans la sortie."""
    html = (sortie / "index.html").read_text(encoding="utf-8")
    problemes = []
    if re.search(r"""["'(]/static/""", html):
        problemes.append("il reste des chemins absolus /static/ dans index.html")
    references = sorted(set(re.findall(r"""(?:href|src)=["']\./static/([^"'?#]+)""", html)))
    for chemin in references:
        if not (sortie / "static" / chemin).is_file():
            problemes.append(f"fichier statique manquant : ./static/{chemin}")
    return references, problemes


def main():
    html = rendre_relatif(rendre_page())

    if OUTPUT_DIR.exists():
        shutil.rmtree(OUTPUT_DIR)
    OUTPUT_DIR.mkdir(parents=True)
    (OUTPUT_DIR / "index.html").write_text(html, encoding="utf-8")
    shutil.copytree(STATIC_SOURCE, OUTPUT_DIR / "static")
    # Empêche GitHub Pages de traiter le site avec Jekyll.
    (OUTPUT_DIR / ".nojekyll").write_text("", encoding="utf-8")

    references, problemes = verifier(OUTPUT_DIR)
    if problemes:
        for probleme in problemes:
            print("ERREUR :", probleme, file=sys.stderr)
        raise SystemExit(1)

    fichiers = sum(1 for p in (OUTPUT_DIR / "static").rglob("*") if p.is_file())
    print(f"Site statique généré dans {OUTPUT_DIR}")
    print(f"  index.html : {len(html)} caractères")
    print(f"  fichiers statiques copiés : {fichiers}")
    print(f"  références ./static/ vérifiées : {len(references)}")
    for chemin in references:
        print(f"    ./static/{chemin}")


if __name__ == "__main__":
    main()
