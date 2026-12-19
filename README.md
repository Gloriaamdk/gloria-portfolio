# Portfolio de Gloria Teko

Site personnel en français : design, code, data et community management.
Le projet est en **Python + Django**, avec des templates HTML, une feuille CSS
et un peu de JavaScript (filtres, fiches projet, menu mobile, copie de l'e-mail).

## Lancer le site en local

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python manage.py runserver
```

Ouvrir [http://127.0.0.1:8000/](http://127.0.0.1:8000/).

Vérifier le projet :

```bash
python manage.py check
python manage.py test
```

## Ajouter un projet

Tout le contenu éditable est dans [`portfolio/data.py`](portfolio/data.py) :
profil, compétences, expériences, formation, langues, certificats et projets.

1. Copier le modèle indiqué en haut de `PROJETS`.
2. Renseigner le titre, le résumé, la description, les tags et les liens.
3. Choisir une ou plusieurs catégories : `Design & CM`, `Code`, `Sécurité`, `Data`.
4. Mettre `publie` à `True`.
5. Enregistrer et recharger la page.

Les onglets de filtre sont calculés tout seuls. Un onglet n'apparaît que s'il
contient au moins un projet publié : il n'y a pas d'onglet vide.

### Analyse de vente

Le projet `Analyse_vente` est déjà décrit à la fin de `PROJETS`, avec
`"publie": False`. Quand l'analyse est terminée, passez cette valeur à `True`.
La carte s'affiche, et l'onglet **Data** apparaît avec elle.

Pour un visuel, placez le fichier dans `portfolio/static/portfolio/images/`
puis ajoutez-le dans la liste `images` du projet. Les trois affiches de
La Maison Gourmande sont déjà dans ce dossier.

## Mise en ligne

Le dépôt contient WhiteNoise (fichiers statiques) et Gunicorn.

Variables à définir chez l'hébergeur :

| Variable | Exemple |
| --- | --- |
| `DJANGO_DEBUG` | `false` |
| `DJANGO_SECRET_KEY` | une longue clé aléatoire |
| `DJANGO_ALLOWED_HOSTS` | `mon-site.onrender.com` |

Commande de démarrage :

```bash
pip install -r requirements.txt
python manage.py collectstatic --noinput
gunicorn config.wsgi:application --bind 0.0.0.0:$PORT
```

- **Render** : le fichier `render.yaml` décrit le service (build, Gunicorn, variables).
- **PythonAnywhere** : pointez l'onglet Web vers `passenger_wsgi.py`, le virtualenv du projet, puis lancez `python manage.py collectstatic --noinput`.
- **Autre hébergeur Python** : la commande ci-dessus suffit. Le `Procfile` reprend la même commande Gunicorn.

## GitHub Pages (gratuit)

Le workflow [`.github/workflows/deploy-pages.yml`](.github/workflows/deploy-pages.yml)
publie automatiquement le site sur **GitHub Pages** à chaque `push` sur `main`
(ou manuellement depuis l'onglet Actions). Il installe Python 3.12, lance les
tests, puis `python build_static.py` : Django rend la page d'accueil et le
résultat est écrit dans `_site/` avec les fichiers statiques, en chemins
relatifs (`./static/...`) pour fonctionner sous `/gloria-portfolio/`.

Le site reste 100 % Python + Django. `python manage.py runserver` en local,
ainsi que Render et PythonAnywhere, fonctionnent exactement comme avant.

Pour générer la version statique en local : `python build_static.py`, puis
ouvrir le dossier `_site/`.

Pour activer Pages la première fois : Settings → Pages → Source : **GitHub Actions**.
