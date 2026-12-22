"""
Traductions anglaises du portfolio.

Le français est la langue de référence : chaque texte visible est écrit en
français dans data.py ou dans home.html. Ce fichier donne la version anglaise
de chaque texte français. Le gabarit ajoute les deux versions dans la page
(attributs data-fr / data-en) et main.js bascule de l'une à l'autre.

Si un texte français n'a pas de traduction ici, la page l'affiche en français
et la liste TEXTES_NON_TRADUITS le signale (les tests Django la vérifient).
"""

from urllib.parse import quote

TEXTES_NON_TRADUITS = set()

WHATSAPP_EN = (
    "https://wa.me/22897552231?text="
    + quote("Hello Gloria, I just viewed your portfolio and would like to connect with you.", safe="")
)

EN = {
    "Agrandir": "Enlarge",
    "Trois écrans mobiles d'Agrinyo (AgriLink) : accueil « La bonne machine, au bon moment. », liste des machines disponibles et suivi des réservations":
        "Three Agrinyo (AgriLink) mobile screens: home “La bonne machine, au bon moment.”, list of available machines and reservation tracking",
    "Agrinyo (AgriLink) — accueil, machines disponibles et réservations":
        "Agrinyo (AgriLink) — home, available machines and reservations",
    "Agrandir la capture : Agrinyo (AgriLink) — accueil, machines disponibles et réservations":
        "Enlarge screenshot: Agrinyo (AgriLink) — home, available machines and reservations",
    "Page Facturation de Mobelia Decor : liste des devis et factures et aperçu d'une facture":
        "Mobelia Decor billing page: list of quotes and invoices and preview of an invoice",
    "Mobelia Decor — page Facturation, devis et factures":
        "Mobelia Decor — billing page, quotes and invoices",
    "Agrandir la capture : Mobelia Decor — page Facturation, devis et factures":
        "Enlarge screenshot: Mobelia Decor — billing page, quotes and invoices",
    "Éditeur de CV de l'application CV : choix du modèle et formulaire avec les informations du CV":
        "CV app editor: template choice and form filled with the CV details",
    "CV — Gestion & IA — édition du CV et choix du modèle":
        "CV — Management & AI — editing the CV and choosing a template",
    "Agrandir la capture : CV — Gestion & IA — édition du CV et choix du modèle":
        "Enlarge screenshot: CV — Management & AI — editing the CV and choosing a template",
    "Tableau de bord de l'application COURRIER du Ministère du Tourisme : derniers courriers enregistrés, priorité et statut":
        "COURRIER app dashboard for the Ministry of Tourism: latest registered mail, priority and status",
    "COURRIER — tableau de bord du Secrétariat Central":
        "COURRIER — Central Secretariat dashboard",
    "Agrandir la capture : COURRIER — tableau de bord du Secrétariat Central":
        "Enlarge screenshot: COURRIER — Central Secretariat dashboard",
    "Page de démonstration de My_XSS_Project : pluie de caractères verts sur fond noir et message « PIÉGÉ ! »":
        "My_XSS_Project demo page: green characters raining on a black background and a “PIÉGÉ !” message",
    "My_XSS_Project — page de démonstration « PIÉGÉ ! »":
        "My_XSS_Project — “PIÉGÉ !” demo page",
    "Agrandir la capture : My_XSS_Project — page de démonstration « PIÉGÉ ! »":
        "Enlarge screenshot: My_XSS_Project — “PIÉGÉ !” demo page",
    # V2 éditorial Bento
    "Ouvrir l'étude de cas : La Maison Gourmande": "Open the case study: La Maison Gourmande",
    '3 points forts': '3 core strengths',
    'Activer le mode nuit': 'Switch to dark mode',
    'Activer le mode clair': 'Switch to light mode',
    "Amélioration du CV directement dans l'interface.": 'Improving the CV directly in the interface.',
    'Analyse de données avec Python (Pandas), Jupyter Notebook, SQL et Power BI.': 'Data analysis with Python (Pandas), Jupyter Notebook, SQL and Power BI.',
    'Animation de la communauté en ligne de la marque.': "Running the brand's online community.",
    'Application de gestion de courrier réalisée dans le cadre du programme de digitalisation du Ministère du Tourisme, de la Culture et des Arts, depuis août 2026.': 'Mail management application built as part of the digitalization program of the Ministry of Tourism, Culture and Arts, since August 2026.',
    'Application web de gestion de CV.': 'Web application for managing CVs.',
    'Application web métier pour Mobelia Decor, consacrée à la gestion des devis et des factures.': 'Business web application for Mobelia Decor, dedicated to managing quotes and invoices.',
    'Applications web en Python et Django ; JavaScript : bases.': 'Web applications in Python and Django; JavaScript: basics.',
    "Chiffre d'affaires, panier moyen, évolution mensuelle, jours et heures de forte affluence.": 'Revenue, average basket, monthly trends, busiest days and hours.',
    'Choisir un visuel': 'Choose a visual',
    'Community management en remote pour le Bénin': 'Remote community management for Benin',
    'Compréhension des vulnérabilités de type Cross-Site Scripting (XSS).': 'Understanding Cross-Site Scripting (XSS) vulnerabilities.',
    'Contexte': 'Context',
    'Data & BI : analyse en Python avec Pandas, dans Jupyter Notebook.': 'Data & BI: analysis in Python with Pandas, in Jupyter Notebook.',
    'Design Figma & community management en remote': 'Figma design & remote community management',
    'Direction visuelle de La Maison Gourmande sur Figma, en remote (Cotonou, Bénin).': 'Visual direction for La Maison Gourmande in Figma, remote (Cotonou, Benin).',
    'Direction visuelle et community management, en remote (Cotonou, Bénin).': 'Visual direction and community management, remote (Cotonou, Benin).',
    'Découverte et contrôle de la qualité des données, préparation des colonnes.': 'Data discovery and quality checks, column preparation.',
    'Démonstration de ces vulnérabilités.': 'Demonstrating these vulnerabilities.',
    'Détection des sections du CV.': 'Detecting the CV sections.',
    'Développement Python & Django': 'Python & Django development',
    'Développement Python & Django · Data & BI · Design Figma': 'Python & Django Development · Data & BI · Figma Design',
    'Développement en binôme : HTML/CSS et Python / Django.': 'Development in a pair: HTML/CSS and Python / Django.',
    'Développement web.': 'Web development.',
    'Enregistrement et suivi des courriers du ministère.': "Registering and tracking the ministry's mail.",
    'Formation': 'Education',
    'Gestion des devis et des factures.': 'Managing quotes and invoices.',
    "Import d'un CV existant au format Word ou PDF.": 'Importing an existing CV in Word or PDF format.',
    'Imprimer / Enregistrer la fiche en PDF': 'Print / Save this sheet as PDF',
    'Interface dessinée sur Figma, développement en Python.': 'Interface designed in Figma, development in Python.',
    'La Maison Gourmande est une marque de boissons gourmandes et de mini-pancakes au Bénin. Gloria y assure la direction visuelle et le community management, en remote.': 'La Maison Gourmande is a gourmet drinks and mini-pancakes brand in Benin. Gloria handles its visual direction and community management, remotely.',
    'La Maison Gourmande — Salted Caramel': 'La Maison Gourmande — Salted Caramel',
    'La Maison Gourmande — Story J-1': 'La Maison Gourmande — D-1 story',
    "Agrinyo — écrans de l'application": 'Agrinyo — app screens',
    'Liste des documents et aperçu du devis ou de la facture.': 'Document list and preview of the quote or invoice.',
    'Localisation': 'Location',
    'Me joindre': 'Get in touch',
    'Mise en relation entre agriculteurs et propriétaires de machines agricoles.': 'Connecting farmers with owners of agricultural machines.',
    'Mon rôle': 'My role',
    'Points clés': 'Highlights',
    'Produit mobile : interface dessinée sur Figma et développement en Python, en équipe.': 'Mobile product: interface designed in Figma and development in Python, as a team.',
    'Produit mobile réalisé en équipe (Tech Queens) pendant le NanaTech Summer Camp, pour mettre en relation des agriculteurs et des propriétaires de machines agricoles.': 'Mobile product built as a team (Tech Queens) during the NanaTech Summer Camp, to connect farmers with owners of agricultural machines.',
    'Produits et catégories les plus rentables, comparaison des 3 boutiques.': 'Most profitable products and categories, comparison of the 3 stores.',
    'Projet Data & BI à partir du jeu de données public Coffee Shop Sales (Maven Analytics) : 149 116 ventes enregistrées dans 3 boutiques de New York entre janvier et juin 2023.': 'Data & BI project based on the public Coffee Shop Sales dataset (Maven Analytics): 149,116 sales recorded in 3 New York stores between January and June 2023.',
    'Projet personnel consacré à la sécurité web.': 'Personal project dedicated to web security.',
    'Projets clés': 'Key projects',
    'Recommandations concrètes destinées au gérant du café.': 'Concrete recommendations for the coffee shop manager.',
    'Recruteur 30 s': 'Recruiter 30 s',
    'Remote international': 'International remote',
    'Stack & outils': 'Stack & tools',
    'Stack principale': 'Core stack',
    'Stories, affiches promotionnelles et visuels conçus sur Figma.': 'Stories, promotional posters and visuals designed in Figma.',
    'Sécurité web.': 'Web security.',
    'Tableau de bord avec référence, expéditeur, priorité et statut de chaque courrier.': 'Dashboard showing the reference, sender, priority and status of each mail.',
    "Travail d'équipe au sein des Tech Queens.": 'Teamwork within the Tech Queens.',
    'Travail en binôme depuis août 2026.': 'Pair work since August 2026.',
    'Vue Recruteur 30 s': '30-sec Recruiter View',
    'Étude de cas': 'Case study',
    "Étudiante en Bachelor 3 Systèmes d'Information à Lomé Business School": 'Bachelor 3 Information Systems student at Lomé Business School',
    # En-tête et navigation
    "Aller au contenu": "Skip to content",
    "Menu": "Menu",
    "Fermer": "Close",
    "Sections": "Sections",
    "Projets": "Projects",
    "Compétences": "Skills",
    "Parcours": "Background",
    "Contact": "Contact",
    "(nouvel onglet)": "(new tab)",
    "Choisir la langue": "Choose language",
    "Afficher le site en français": "View the site in French",
    "Afficher le site en anglais": "View the site in English",
    "Gloria Teko — Design, Code, Data et Community Management":
        "Gloria Teko — Design, Code, Data and Community Management",

    # Hero
    "Portfolio": "Portfolio",
    "Design · Code · Data · Community Management": "Design · Code · Data · Community Management",
    (
        "Étudiante en Bachelor 3 Systèmes d'Information à Lomé Business School, "
        "je conçois des interfaces, développe des applications web et j'explore "
        "la data avec Python, tout en animant la communauté et l'identité visuelle "
        "de La Maison Gourmande."
    ): (
        "Bachelor 3 Information Systems student at Lomé Business School, I design "
        "interfaces, build web applications and explore data with Python, while "
        "managing the community and visual identity of La Maison Gourmande."
    ),
    "Voir mes projets": "View my projects",
    "Me contacter": "Contact me",
    "Story La Maison Gourmande : J-1, on vous retrouve demain":
        "La Maison Gourmande story: D-1, see you tomorrow",
    "Story J-1 — direction visuelle": "D-1 story — visual direction",

    # Projets
    "Sélection": "Selected work",
    "Des réalisations en direction visuelle, en développement, en data et en sécurité web. Ouvrez une carte pour le détail et les liens.":
        "Work in visual direction, development, data and web security. Open a card for details and links.",
    "Des réalisations en direction visuelle, en développement et en sécurité web. Ouvrez une carte pour le détail et les liens.":
        "Work in visual direction, development and web security. Open a card for details and links.",
    "Filtrer les projets": "Filter projects",
    "Tout": "All",
    "Design & CM": "Design & CM",
    "Code": "Code",
    "Sécurité": "Security",
    "Data": "Data",
    "Voir le détail": "View details",
    "Aucun projet dans cette catégorie.": "No projects in this category.",

    # Fiches projet, galerie, lightbox
    "Agrandir : ": "Enlarge: ",
    "Précédent": "Previous",
    "Suivant": "Next",
    "Visuel précédent": "Previous visual",
    "Visuel suivant": "Next visual",
    "Cliquez sur le visuel pour l'afficher en grand, sans recadrage.":
        "Click the visual to view it full size, without cropping.",
    "Aperçu du visuel": "Visual preview",
    "Voir sur GitHub": "View on GitHub",
    "Voir sur Figma": "View on Figma",
    "Prototype Figma": "Figma prototype",

    # La Maison Gourmande
    "La Maison Gourmande": "La Maison Gourmande",
    "Direction visuelle & Community Management": "Visual direction & Community Management",
    "Création de visuels, stories et affiches promotionnelles sur Figma, et animation de la communauté en ligne.":
        "Creating visuals, stories and promotional posters in Figma, and managing the online community.",
    (
        "Direction visuelle et community management pour La Maison Gourmande. "
        "Les visuels, stories et affiches promotionnelles sont conçus sur Figma. "
        "Le travail comprend aussi l'animation de la communauté en ligne."
    ): (
        "Visual direction and community management for La Maison Gourmande. "
        "The visuals, stories and promotional posters are designed in Figma. "
        "The work also includes managing the online community."
    ),
    "Community Management": "Community Management",
    "Direction visuelle": "Visual direction",
    "Story Instagram La Maison Gourmande pour la boisson Salted Caramel":
        "La Maison Gourmande Instagram story for the Salted Caramel drink",
    "Story — Salted Caramel": "Story — Salted Caramel",
    "Story Instagram La Maison Gourmande, J-1, retour à The LOT Expo":
        "La Maison Gourmande Instagram story, D-1, back at The LOT Expo",
    "Story — J-1, on vous retrouve demain": "Story — D-1, see you tomorrow",
    "Visuel La Maison Gourmande annonçant la livraison sur Gozem":
        "La Maison Gourmande visual announcing delivery on Gozem",
    "Visuel livraison — Gozem": "Delivery visual — Gozem",

    # Agrinyo
    "Agrinyo": "Agrinyo",
    "Produit mobile · UI Figma et Python": "Mobile product · Figma UI and Python",
    (
        "Application mobile de mise en relation entre agriculteurs et "
        "propriétaires de machines agricoles, réalisée en équipe (Tech Queens) "
        "au NanaTech Summer Camp."
    ): (
        "Mobile app connecting farmers with owners of agricultural machinery, "
        "built as a team (Tech Queens) at the NanaTech Summer Camp."
    ),
    (
        "Produit mobile conçu en équipe (Tech Queens) pendant le NanaTech Summer Camp. "
        "L'application met en relation des agriculteurs et des propriétaires de "
        "machines agricoles. L'interface est dessinée sur Figma et le développement "
        "est fait en Python."
    ): (
        "Mobile product designed as a team (Tech Queens) during the NanaTech Summer Camp. "
        "The app connects farmers with owners of agricultural machinery. "
        "The interface is designed in Figma and development is done in Python."
    ),
    "Python": "Python",
    "Produit mobile": "Mobile product",

    # Mobelia Decor
    "Mobelia Decor": "Mobelia Decor",
    "Développement web": "Web development",
    "Application web métier en JavaScript pour la gestion des devis et des factures de Mobelia Decor.":
        "JavaScript business web app for managing Mobelia Decor's quotes and invoices.",
    "Application web métier développée en JavaScript pour Mobelia Decor. Elle sert à gérer les devis et les factures.":
        "Business web app developed in JavaScript for Mobelia Decor. It is used to manage quotes and invoices.",
    "JavaScript": "JavaScript",
    "Web App": "Web App",
    "UI": "UI",

    # CV
    "CV — Gestion & IA": "CV — Management & AI",
    (
        "Application web de gestion de CV permettant d'importer un CV existant "
        "(Word, PDF) pour en détecter les sections et l'améliorer directement "
        "dans l'interface."
    ): (
        "CV management web app that imports an existing CV (Word, PDF), "
        "detects its sections and lets you improve it directly in the interface."
    ),
    (
        "Application web de gestion de CV. Elle permet d'importer un CV existant "
        "au format Word ou PDF, d'en détecter les sections et de l'améliorer "
        "directement dans l'interface."
    ): (
        "CV management web app. It lets you import an existing CV in Word or PDF "
        "format, detects its sections and lets you improve it directly in the interface."
    ),
    "IA": "AI",

    # COURRIER
    "COURRIER": "COURRIER",
    "HTML/CSS · Python / Django, en binôme": "HTML/CSS · Python / Django, in a pair",
    (
        "Gestion de courrier pour le Ministère du Tourisme, de la Culture et des Arts, "
        "développée en binôme depuis août 2026 dans le programme de digitalisation."
    ): (
        "Mail management app for the Ministry of Tourism, Culture and Arts, "
        "developed in a pair since August 2026 as part of the digitization programme."
    ),
    (
        "Application de gestion de courrier réalisée en binôme depuis août 2026, "
        "dans le cadre du programme de digitalisation du Ministère du Tourisme, "
        "de la Culture et des Arts. La stack est HTML/CSS et Python / Django."
    ): (
        "Mail management application built in a pair since August 2026, "
        "as part of the digitization programme of the Ministry of Tourism, "
        "Culture and Arts. The stack is HTML/CSS and Python / Django."
    ),
    "Django": "Django",
    "HTML / CSS": "HTML / CSS",
    "HTML/CSS": "HTML/CSS",
    "Stage ministère": "Ministry internship",

    # My_XSS_Project
    "My_XSS_Project": "My_XSS_Project",
    "Sécurité web": "Web security",
    (
        "Projet personnel autour de la sécurité web et des failles XSS : "
        "compréhension et démonstration des vulnérabilités Cross-Site Scripting."
    ): (
        "Personal project on web security and XSS flaws: understanding and "
        "demonstrating Cross-Site Scripting vulnerabilities."
    ),
    (
        "Projet personnel consacré à la sécurité web. Il porte sur la "
        "compréhension et la démonstration des vulnérabilités de type "
        "Cross-Site Scripting (XSS)."
    ): (
        "Personal project dedicated to web security. It focuses on understanding "
        "and demonstrating Cross-Site Scripting (XSS) vulnerabilities."
    ),
    "Sécurité Web": "Web Security",
    "XSS": "XSS",
    "HTML/JS": "HTML/JS",

    # Analyse de vente
    "Analyse de vente": "Sales Analysis",
    "Data & BI · Python (Pandas) et Jupyter Notebook": "Data & BI · Python (Pandas) and Jupyter Notebook",
    (
        "Analyse exploratoire de 149 116 ventes d'un coffee shop (3 boutiques, "
        "janvier à juin 2023) en Python avec Pandas, dans Jupyter Notebook."
    ): (
        "Exploratory analysis of 149,116 coffee shop sales (3 stores, "
        "January to June 2023) in Python with Pandas, in Jupyter Notebook."
    ),
    (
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
    ): (
        "Data & BI project carried out in Python with Pandas and Jupyter Notebook, "
        "using the public Coffee Shop Sales dataset (Maven Analytics): "
        "149,116 sales recorded across 3 New York stores between January "
        "and June 2023. The analysis follows an analyst's approach: discovering and "
        "checking data quality, preparing columns (dates, revenue), then studying "
        "revenue and average basket, monthly trends, the busiest days and hours, "
        "the most profitable products and categories, and a comparison of the "
        "3 stores, to draw concrete recommendations for the coffee shop manager."
    ),
    "Pandas": "Pandas",
    "Jupyter Notebook": "Jupyter Notebook",
    "Matplotlib": "Matplotlib",
    "Data & BI": "Data & BI",

    # Compétences
    "Ce que je pratique": "What I work with",
    "Développement": "Development",
    "en apprentissage": "learning",
    "bases": "basics",
    "SQL": "SQL",
    "Git & GitHub": "Git & GitHub",
    "Power BI": "Power BI",
    "transformation & analyse": "transformation & analysis",
    "Excel": "Excel",
    "Python (Pandas)": "Python (Pandas)",
    "Réseaux & Systèmes": "Networks & Systems",
    "Cisco Packet Tracer": "Cisco Packet Tracer",
    "GNS3": "GNS3",
    "Wireshark": "Wireshark",
    "analyse de trafic": "traffic analysis",
    "Réseaux & Maintenance": "Networking & Maintenance",
    "NVR/Caméras IP, Wi-Fi, câblage": "NVR/IP cameras, Wi-Fi, cabling",
    "Design & Community Management": "Design & Community Management",
    "Figma": "Figma",
    "outil principal": "main tool",
    "Affiches & Stories": "Posters & Stories",
    "Animation de communauté": "Community engagement",
    "Création de contenu": "Content creation",
    "Canva": "Canva",
    "notions": "basic knowledge",

    # Parcours
    "Expériences et formation": "Experience and education",
    "Expériences": "Experience",
    "Stagiaire — Ministère du Tourisme, de la Culture et des Arts":
        "Intern — Ministry of Tourism, Culture and Arts",
    "Lomé, Togo": "Lomé, Togo",
    "08/2026 – aujourd'hui": "08/2026 – present",
    (
        "Participation au programme de digitalisation du ministère ; "
        "développement en binôme de l'application de gestion de courrier "
        "(HTML/CSS, Python\u2011Django)."
    ): (
        "Contributing to the ministry's digitization programme; "
        "developing the mail management application in a pair "
        "(HTML/CSS, Python\u2011Django)."
    ),
    "Community Manager — La Maison Gourmande": "Community Manager — La Maison Gourmande",
    "Remote (Cotonou, Bénin)": "Remote (Cotonou, Benin)",
    "En cours": "Ongoing",
    "Direction visuelle sur Figma (stories, affiches promotionnelles) et animation de la communauté en ligne.":
        "Visual direction in Figma (stories, promotional posters) and management of the online community.",
    "Stagiaire — Port Autonome de Lomé": "Intern — Port Autonome de Lomé (Port of Lomé)",
    "08/2025 – 10/2025": "08/2025 – 10/2025",
    (
        "Assistante câblages réseaux, vérification de la connectivité réseau "
        "dans les locaux, installation et configuration d'imprimantes en réseau."
    ): (
        "Assisting with network cabling, checking network connectivity "
        "across the premises, installing and configuring network printers."
    ),
    "Stagiaire — Nouveau Système Informatique (NSI)": "Intern — Nouveau Système Informatique (NSI)",
    "04/2025 – 07/2025": "04/2025 – 07/2025",
    (
        "Installation de systèmes de vidéosurveillance (NVR, Caméra IP), "
        "installation de modems Wi-Fi et prises réseau, maintenance de postes "
        "de travail et dépannage matériel/logiciel."
    ): (
        "Installing CCTV systems (NVR, IP cameras), "
        "installing Wi-Fi modems and network sockets, maintaining workstations "
        "and troubleshooting hardware and software issues."
    ),
    "Formation & Certificats": "Education & Certificates",
    "Bachelor 3 — Systèmes d'Information": "Bachelor 3 — Information Systems",
    "Lomé Business School (LBS), Lomé": "Lomé Business School (LBS), Lomé",
    "Parcours de Licence | Technologie Informatique de Gestion": "Undergraduate Track | Business IT",
    "ESAG-NDE, Lomé": "ESAG-NDE, Lomé",
    "2021–2024": "2021–2024",
    "Baccalauréat scientifique (Série D)": "Scientific Baccalaureate (Series D)",
    "Collège Notre Dame des Apôtres (NDA), Lomé": "Collège Notre Dame des Apôtres (NDA), Lomé",
    "2020–2021": "2020–2021",
    "Certificat Stanford Code in Place (Python)": "Stanford Code in Place Certificate (Python)",
    "Voir le certificat": "View certificate",
    "Certificat TOEIC": "TOEIC Certificate",
    "ETS Global": "ETS Global",
    "Langues": "Languages",
    "Français": "French",
    "(langue maternelle)": "(native)",
    "Anglais": "English",
    "intermédiaire": "intermediate",

    # Contact et pied de page
    "Écrivons-nous": "Let's talk",
    "Pour une collaboration, un stage ou simplement échanger sur un projet, écrivez-moi.":
        "For a collaboration, an internship or just to talk about a project, get in touch.",
    "Copier l'email": "Copy email",
    "Voir mon GitHub": "View my GitHub",
    "Voir mon LinkedIn": "View my LinkedIn",
    "Écrire sur WhatsApp": "Message on WhatsApp",
    "Activez JavaScript pour filtrer les projets, ouvrir les fiches et copier l'adresse e-mail. Les liens du pied de page restent disponibles.":
        "Enable JavaScript to filter projects, open project details and copy the email address. The footer links remain available.",

    # Messages générés par JavaScript
    "Email copié": "Email copied",
    "Copie impossible. L'adresse est sélectionnée.": "Copy failed. The address is selected.",
}


def traduire(texte):
    """Version anglaise d'un texte français (le texte lui-même s'il est inconnu)."""
    if texte is None:
        return ""
    texte = str(texte)
    if texte in EN:
        return EN[texte]
    if texte.strip():
        TEXTES_NON_TRADUITS.add(texte)
    return texte
