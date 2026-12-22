"""
Données du portfolio de Gloria Teko.

C'est le seul fichier à modifier pour changer les textes, les liens
ou la liste des projets. Le HTML et le CSS lisent ces dictionnaires.

Ajouter un projet
-----------------
1. Copiez le modèle ci-dessous dans la liste PROJETS
   (l'ordre de la liste est l'ordre d'affichage).
2. Choisissez un id court, en minuscules, sans espace.
3. categories : une ou plusieurs valeurs, écrites exactement ainsi :
       "Design & CM"    "Code"    "Sécurité"    "Data"
   Vous pouvez créer une nouvelle catégorie : son onglet apparaîtra
   tout seul, à condition qu'au moins un projet publié l'utilise.
   N'utilisez pas le caractère | dans un nom de catégorie.
4. publie : True pour l'afficher, False pour le garder en réserve.
5. images : laissez [] s'il n'y a pas de visuel.
   Sinon, placez le fichier dans portfolio/static/portfolio/images/
   et indiquez le chemin "portfolio/images/mon-fichier.webp".
6. Enregistrez le fichier et rechargez la page.

Les onglets de filtre (Tout, Design & CM, Code, Sécurité, Data…)
sont calculés à partir des projets publiés. Un onglet vide n'est
jamais affiché.

MODELE = {
    "id": "mon-projet",
    "titre": "Mon projet",
    "categories": ["Code"],
    "publie": True,
    "role": "Ce que j'ai fait",
    "resume": "Une ou deux phrases pour la carte.",
    "description": "Le texte de la fenêtre de détail.",
    "tags": ["Python", "Django"],
    "depot": "Gloriaamdk/mon-projet",  # facultatif
    "liens": [
        {"label": "Voir sur GitHub", "url": "https://github.com/Gloriaamdk/mon-projet"},
    ],
    "images": [],
    # "mise_en_avant": "large",  # ou "moyen" — uniquement la grille « Tout »
}
"""

# Ordre souhaité des onglets. Une catégorie absente des projets publiés
# n'est pas affichée. Une catégorie inconnue est ajoutée à la fin.
ORDRE_FILTRES = ["Design & CM", "Code", "Sécurité", "Data"]

PROFIL = {
    "nom": "Gloria Teko",
    "nom_complet": "Ayélé Gloria Ingrid Teko",
    "role": "Design · Code · Data · Community Management",
    "bio": (
        "Étudiante en Bachelor 3 Systèmes d'Information à Lomé Business School, "
        "je conçois des interfaces, développe des applications web et j'explore "
        "la data avec Python, tout en animant la communauté et l'identité visuelle "
        "de La Maison Gourmande."
    ),
    "email": "ayeleingrid@gmail.com",
    "github_url": "https://github.com/Gloriaamdk",
    "github_label": "Voir mon GitHub",
    "linkedin_url": "https://www.linkedin.com/in/gloria-ingrid-teko-288b21350",
    "linkedin_label": "Voir mon LinkedIn",
    "whatsapp_url": "https://wa.me/22897552231?text=Bonjour%20Gloria%2C%20je%20viens%20de%20voir%20votre%20portfolio%20et%20j%27aimerais%20%C3%A9changer%20avec%20vous.",
    "whatsapp_label": "Écrire sur WhatsApp",
}

COMPETENCES = [
    {
        "titre": "Développement",
        "mention": "",
        "items": [
            {"label": "Python", "note": ""},
            {"label": "Django", "note": ""},
            {"label": "HTML / CSS", "note": ""},
            {"label": "JavaScript", "note": "bases"},
            {"label": "SQL", "note": ""},
            {"label": "Git & GitHub", "note": ""},
        ],
    },
    {
        "titre": "Data & BI",
        "mention": "en apprentissage",
        "items": [
            {"label": "Power BI", "note": "transformation & analyse"},
            {"label": "SQL", "note": ""},
            {"label": "Excel", "note": ""},
            {"label": "Python (Pandas)", "note": ""},
            {"label": "Jupyter Notebook", "note": ""},
        ],
    },
    {
        "titre": "Réseaux & Systèmes",
        "mention": "",
        "items": [
            {"label": "Cisco Packet Tracer", "note": ""},
            {"label": "GNS3", "note": ""},
            {"label": "Wireshark", "note": "analyse de trafic"},
            {"label": "Réseaux & Maintenance", "note": "NVR/Caméras IP, Wi-Fi, câblage"},
        ],
    },
    {
        "titre": "Design & Community Management",
        "mention": "",
        "items": [
            {"label": "Figma", "note": "outil principal"},
            {"label": "Direction visuelle", "note": ""},
            {"label": "Affiches & Stories", "note": ""},
            {"label": "Animation de communauté", "note": ""},
            {"label": "Création de contenu", "note": ""},
            {"label": "Canva", "note": "notions"},
        ],
    },
]

# Ordre d'affichage : du plus récent au plus ancien.
EXPERIENCES = [
    {
        "titre": "Stagiaire — Ministère du Tourisme, de la Culture et des Arts",
        "lieu": "Lomé, Togo",
        "periode": "08/2026 – aujourd'hui",
        "en_cours": True,
        "description": (
            "Participation au programme de digitalisation du ministère ; "
            "développement en binôme de l'application de gestion de courrier "
            "(HTML/CSS, Python\u2011Django)."
        ),
    },
    {
        "titre": "Community Manager — La Maison Gourmande",
        "lieu": "Remote (Cotonou, Bénin)",
        "periode": "En cours",
        "en_cours": True,
        "description": (
            "Direction visuelle sur Figma (stories, affiches promotionnelles) "
            "et animation de la communauté en ligne."
        ),
    },
    {
        "titre": "Stagiaire — Port Autonome de Lomé",
        "lieu": "Lomé, Togo",
        "periode": "08/2025 – 10/2025",
        "en_cours": False,
        "description": (
            "Assistante câblages réseaux, vérification de la connectivité réseau "
            "dans les locaux, installation et configuration d'imprimantes en réseau."
        ),
    },
    {
        "titre": "Stagiaire — Nouveau Système Informatique (NSI)",
        "lieu": "Lomé, Togo",
        "periode": "04/2025 – 07/2025",
        "en_cours": False,
        "description": (
            "Installation de systèmes de vidéosurveillance (NVR, Caméra IP), "
            "installation de modems Wi-Fi et prises réseau, maintenance de postes "
            "de travail et dépannage matériel/logiciel."
        ),
    },
]

# La licence reste un parcours : ne pas la marquer comme diplôme obtenu
# et ne pas écrire « non soutenue ».
PARCOURS = [
    {
        "titre": "Bachelor 3 — Systèmes d'Information",
        "detail": "Lomé Business School (LBS), Lomé",
        "precision": "En cours",
        "en_cours": True,
    },
    {
        "titre": "Parcours de Licence | Technologie Informatique de Gestion",
        "detail": "ESAG-NDE, Lomé",
        "precision": "2021–2024",
        "en_cours": False,
    },
    {
        "titre": "Baccalauréat scientifique (Série D)",
        "detail": "Collège Notre Dame des Apôtres (NDA), Lomé",
        "precision": "2020–2021",
        "en_cours": False,
    },
]

LANGUES = [
    {"label": "Français", "niveau": "(langue maternelle)"},
    {"label": "Anglais", "niveau": "intermédiaire"},
]

CERTIFICATS = [
    {
        "titre": "Certificat Stanford Code in Place (Python)",
        "detail": "Voir le certificat",
        "url": "https://codeinplace.stanford.edu/cip6/certificate/ncgwmm",
    },
    {
        "titre": "Certificat TOEIC",
        "detail": "ETS Global",
        "url": "",
    },
]

PROJETS = [
    {
        "id": "maison-gourmande",
        "titre": "La Maison Gourmande",
        "categories": ["Design & CM"],
        "publie": True,
        "mise_en_avant": "large",
        "role": "Direction visuelle & Community Management",
        "resume": (
            "Création de visuels, stories et affiches promotionnelles sur Figma, "
            "et animation de la communauté en ligne."
        ),
        "description": (
            "Direction visuelle et community management pour La Maison Gourmande. "
            "Les visuels, stories et affiches promotionnelles sont conçus sur Figma. "
            "Le travail comprend aussi l'animation de la communauté en ligne."
        ),
        "tags": ["Figma", "Community Management", "Direction visuelle"],
        "liens": [
            {
                "label": "Voir sur Figma",
                "url": "https://www.figma.com/design/F9O21oocmkwPbPS16Y063V/Untitled",
            },
        ],
        "images": [
            {
                "src": "portfolio/images/maison-gourmande-salted-caramel.webp",
                "alt": "Story Instagram La Maison Gourmande pour la boisson Salted Caramel",
                "legende": "Story — Salted Caramel",
                "largeur": 1080,
                "hauteur": 1920,
            },
            {
                "src": "portfolio/images/maison-gourmande-j1.webp",
                "alt": "Story Instagram La Maison Gourmande, J-1, retour à The LOT Expo",
                "legende": "Story — J-1, on vous retrouve demain",
                "largeur": 1080,
                "hauteur": 1920,
            },
            {
                "src": "portfolio/images/maison-gourmande-livraison.webp",
                "alt": "Visuel La Maison Gourmande annonçant la livraison sur Gozem",
                "legende": "Visuel livraison — Gozem",
                "largeur": 1080,
                "hauteur": 1350,
            },
        ],
    },
    {
        "id": "agrinyo",
        "titre": "Agrinyo",
        "categories": ["Design & CM", "Code"],
        "publie": True,
        "mise_en_avant": "moyen",
        "role": "Produit mobile · UI Figma et Python",
        "resume": (
            "Application mobile de mise en relation entre agriculteurs et "
            "propriétaires de machines agricoles, réalisée en équipe (Tech Queens) "
            "au NanaTech Summer Camp."
        ),
        "description": (
            "Produit mobile conçu en équipe (Tech Queens) pendant le NanaTech Summer Camp. "
            "L'application met en relation des agriculteurs et des propriétaires de "
            "machines agricoles. L'interface est dessinée sur Figma et le développement "
            "est fait en Python."
        ),
        "tags": ["Figma", "Python", "Produit mobile"],
        "depot": "Agrinyoteam/Agrinyo",
        "liens": [
            {
                "label": "Voir sur GitHub",
                "url": "https://github.com/Agrinyoteam/Agrinyo",
            },
            {
                "label": "Prototype Figma",
                "url": "https://www.figma.com/proto/entDD8pf3L847zjvZ4pmpK/Untitled?node-id=142-5",
            },
        ],
        "capture": "portfolio/images/projet-agrinyo.webp",
        "capture_alt": "Trois écrans mobiles d'Agrinyo (AgriLink) : accueil « La bonne machine, au bon moment. », liste des machines disponibles et suivi des réservations",
        "capture_legende": "Agrinyo (AgriLink) — accueil, machines disponibles et réservations",
        "images": [],
    },
    {
        "id": "mobelia-decor",
        "titre": "Mobelia Decor",
        "categories": ["Code"],
        "publie": True,
        "role": "Développement web",
        "resume": (
            "Application web métier en JavaScript pour la gestion des devis "
            "et des factures de Mobelia Decor."
        ),
        "description": (
            "Application web métier développée en JavaScript pour Mobelia Decor. "
            "Elle sert à gérer les devis et les factures."
        ),
        "tags": ["JavaScript", "Web App", "UI"],
        "depot": "Gloriaamdk/mobelia-decor",
        "liens": [
            {
                "label": "Voir sur GitHub",
                "url": "https://github.com/Gloriaamdk/mobelia-decor",
            },
        ],
        "capture": "portfolio/images/projet-mobelia-decor.webp",
        "capture_alt": "Page Facturation de Mobelia Decor : liste des devis et factures et aperçu d'une facture",
        "capture_legende": "Mobelia Decor — page Facturation, devis et factures",
        "images": [],
    },
    {
        "id": "cv",
        "titre": "CV — Gestion & IA",
        "categories": ["Code"],
        "publie": True,
        "role": "Développement web",
        "resume": (
            "Application web de gestion de CV permettant d'importer un CV existant "
            "(Word, PDF) pour en détecter les sections et l'améliorer directement "
            "dans l'interface."
        ),
        "description": (
            "Application web de gestion de CV. Elle permet d'importer un CV existant "
            "au format Word ou PDF, d'en détecter les sections et de l'améliorer "
            "directement dans l'interface."
        ),
        "tags": ["JavaScript", "Web App", "IA"],
        "depot": "Gloriaamdk/CV",
        "liens": [
            {
                "label": "Voir sur GitHub",
                "url": "https://github.com/Gloriaamdk/CV",
            },
        ],
        "capture": "portfolio/images/projet-cv.webp",
        "capture_alt": "Éditeur de CV de l'application CV : choix du modèle et formulaire avec les informations du CV",
        "capture_legende": "CV — Gestion & IA — édition du CV et choix du modèle",
        "images": [],
    },
    {
        "id": "courrier",
        "titre": "COURRIER",
        "categories": ["Code"],
        "publie": True,
        "role": "HTML/CSS · Python / Django, en binôme",
        "resume": (
            "Gestion de courrier pour le Ministère du Tourisme, de la Culture et des Arts, "
            "développée en binôme depuis août 2026 dans le programme de digitalisation."
        ),
        "description": (
            "Application de gestion de courrier réalisée en binôme depuis août 2026, "
            "dans le cadre du programme de digitalisation du Ministère du Tourisme, "
            "de la Culture et des Arts. La stack est HTML/CSS et Python / Django."
        ),
        "tags": ["Python", "Django", "HTML/CSS", "Stage ministère"],
        "depot": "Gloriaamdk/COURRIER",
        "liens": [
            {
                "label": "Voir sur GitHub",
                "url": "https://github.com/Gloriaamdk/COURRIER",
            },
        ],
        "capture": "portfolio/images/projet-courrier.webp",
        "capture_alt": "Tableau de bord de l'application COURRIER du Ministère du Tourisme : derniers courriers enregistrés, priorité et statut",
        "capture_legende": "COURRIER — tableau de bord du Secrétariat Central",
        "images": [],
    },
    {
        "id": "my-xss-project",
        "titre": "My_XSS_Project",
        "categories": ["Code", "Sécurité"],
        "publie": True,
        "role": "Sécurité web",
        "resume": (
            "Projet personnel autour de la sécurité web et des failles XSS : "
            "compréhension et démonstration des vulnérabilités Cross-Site Scripting."
        ),
        "description": (
            "Projet personnel consacré à la sécurité web. Il porte sur la "
            "compréhension et la démonstration des vulnérabilités de type "
            "Cross-Site Scripting (XSS)."
        ),
        "tags": ["Sécurité Web", "XSS", "HTML/JS"],
        "depot": "Gloriaamdk/My_XSS_Project",
        "liens": [
            {
                "label": "Voir sur GitHub",
                "url": "https://github.com/Gloriaamdk/My_XSS_Project",
            },
        ],
        "capture": "portfolio/images/projet-xss.webp",
        "capture_alt": "Page de démonstration de My_XSS_Project : pluie de caractères verts sur fond noir et message « PIÉGÉ ! »",
        "capture_legende": "My_XSS_Project — page de démonstration « PIÉGÉ ! »",
        "images": [],
    },
    {
        "id": "analyse-vente",
        "titre": "Analyse de vente",
        "categories": ["Data"],
        "publie": True,
        "role": "Data & BI · Python (Pandas) et Jupyter Notebook",
        "resume": (
            "Analyse exploratoire de 149 116 ventes d'un coffee shop (3 boutiques, "
            "janvier à juin 2023) en Python avec Pandas, dans Jupyter Notebook."
        ),
        "description": (
            "Projet Data & BI réalisé en Python avec Pandas et Jupyter Notebook, "
            "à partir du jeu de données public Coffee Shop Sales (Maven Analytics) : "
            "149 116 ventes enregistrées dans 3 boutiques de New York entre janvier "
            "et juin 2023. L'analyse suit une démarche d'analyste : découverte et "
            "contrôle de la qualité des données, préparation des colonnes (dates, "
            "chiffre d'affaires), puis étude du chiffre d'affaires et du panier moyen, "
            "de l'évolution mensuelle, des jours et heures de forte affluence, des "
            "produits et catégories les plus rentables et de la comparaison des "
            "3 boutiques, pour en tirer des recommandations concrètes "
            "destinées au gérant du café."
        ),
        "tags": ["Python", "Pandas", "Jupyter Notebook", "Matplotlib", "Data & BI"],
        "depot": "Gloriaamdk/Analyse_vente",
        "liens": [
            {
                "label": "Voir sur GitHub",
                "url": "https://github.com/Gloriaamdk/Analyse_vente",
            },
        ],
        "images": [],
    },
]


def projets_publies():
    """Projets réellement affichés, dans l'ordre de la liste PROJETS."""
    return [projet for projet in PROJETS if projet["publie"]]


def filtres_disponibles(projets=None):
    """
    Onglets à afficher.

    « Tout » est toujours présent. Ensuite, seulement les catégories
    utilisées par au moins un projet publié — jamais d'onglet vide.
    """
    if projets is None:
        source = projets_publies()
    else:
        source = [projet for projet in projets if projet.get("publie")]

    presentes = []
    for projet in source:
        for categorie in projet["categories"]:
            if categorie not in presentes:
                presentes.append(categorie)

    connues = [categorie for categorie in ORDRE_FILTRES if categorie in presentes]
    autres = [categorie for categorie in presentes if categorie not in ORDRE_FILTRES]
    return ["Tout", *connues, *autres]

# Mini études de cas affichées dans le panneau latéral de chaque projet.
# Uniquement des faits déjà présents dans les descriptions ci-dessus.
ETUDES = {
    "maison-gourmande": {
        "contexte": (
            "La Maison Gourmande est une marque de boissons gourmandes et de mini-pancakes "
            "au Bénin. Gloria y assure la direction visuelle et le community management, en remote."
        ),
        "role": "Direction visuelle et community management, en remote (Cotonou, Bénin).",
        "stack": ["Figma", "Community Management", "Direction visuelle"],
        "points": [
            "Stories, affiches promotionnelles et visuels conçus sur Figma.",
            "Animation de la communauté en ligne de la marque.",
        ],
    },
    "agrinyo": {
        "contexte": (
            "Produit mobile réalisé en équipe (Tech Queens) pendant le NanaTech Summer Camp, "
            "pour mettre en relation des agriculteurs et des propriétaires de machines agricoles."
        ),
        "role": "Produit mobile : interface dessinée sur Figma et développement en Python, en équipe.",
        "stack": ["Figma", "Python", "Produit mobile"],
        "points": [
            "Mise en relation entre agriculteurs et propriétaires de machines agricoles.",
            "Interface dessinée sur Figma, développement en Python.",
            "Travail d'équipe au sein des Tech Queens.",
        ],
    },
    "mobelia-decor": {
        "contexte": "Application web métier pour Mobelia Decor, consacrée à la gestion des devis et des factures.",
        "role": "Développement web.",
        "stack": ["JavaScript", "Web App", "UI"],
        "points": [
            "Gestion des devis et des factures.",
            "Liste des documents et aperçu du devis ou de la facture.",
        ],
    },
    "cv": {
        "contexte": "Application web de gestion de CV.",
        "role": "Développement web.",
        "stack": ["JavaScript", "Web App", "IA"],
        "points": [
            "Import d'un CV existant au format Word ou PDF.",
            "Détection des sections du CV.",
            "Amélioration du CV directement dans l'interface.",
        ],
    },
    "courrier": {
        "contexte": (
            "Application de gestion de courrier réalisée dans le cadre du programme de "
            "digitalisation du Ministère du Tourisme, de la Culture et des Arts, depuis août 2026."
        ),
        "role": "Développement en binôme : HTML/CSS et Python / Django.",
        "stack": ["Python", "Django", "HTML/CSS"],
        "points": [
            "Enregistrement et suivi des courriers du ministère.",
            "Tableau de bord avec référence, expéditeur, priorité et statut de chaque courrier.",
            "Travail en binôme depuis août 2026.",
        ],
    },
    "my-xss-project": {
        "contexte": "Projet personnel consacré à la sécurité web.",
        "role": "Sécurité web.",
        "stack": ["Sécurité Web", "XSS", "HTML/JS"],
        "points": [
            "Compréhension des vulnérabilités de type Cross-Site Scripting (XSS).",
            "Démonstration de ces vulnérabilités.",
        ],
    },
    "analyse-vente": {
        "contexte": (
            "Projet Data & BI à partir du jeu de données public Coffee Shop Sales (Maven Analytics) : "
            "149 116 ventes enregistrées dans 3 boutiques de New York entre janvier et juin 2023."
        ),
        "role": "Data & BI : analyse en Python avec Pandas, dans Jupyter Notebook.",
        "stack": ["Python", "Pandas", "Jupyter Notebook", "Matplotlib"],
        "points": [
            "Découverte et contrôle de la qualité des données, préparation des colonnes.",
            "Chiffre d'affaires, panier moyen, évolution mensuelle, jours et heures de forte affluence.",
            "Produits et catégories les plus rentables, comparaison des 3 boutiques.",
            "Recommandations concrètes destinées au gérant du café.",
        ],
    },
}


def projets_avec_etudes():
    """Projets publiés, chacun enrichi de sa mini étude de cas."""
    projets = []
    for projet in projets_publies():
        copie = dict(projet)
        copie["etude"] = ETUDES.get(projet["id"])
        projets.append(copie)
    return projets
