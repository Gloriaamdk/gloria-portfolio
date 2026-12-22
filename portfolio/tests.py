import html
from pathlib import Path

from django.conf import settings
from django.core.management import call_command
from django.test import SimpleTestCase

from portfolio.traductions import traduire as traduire_en
from portfolio.data import (
    COMPETENCES,
    EXPERIENCES,
    LANGUES,
    PARCOURS,
    PROFIL,
    PROJETS,
    filtres_disponibles,
    projets_publies,
)


class DonneesPortfolioTests(SimpleTestCase):
    def test_sept_projets_sont_publies_dans_cet_ordre(self):
        self.assertEqual(
            [projet["titre"] for projet in projets_publies()],
            [
                "La Maison Gourmande",
                "Agrinyo",
                "Mobelia Decor",
                "CV — Gestion & IA",
                "COURRIER",
                "My_XSS_Project",
                "Analyse de vente",
            ],
        )

    def test_les_filtres_incluent_data_sans_onglet_vide(self):
        self.assertEqual(
            filtres_disponibles(),
            ["Tout", "Design & CM", "Code", "Sécurité", "Data"],
        )

    def test_analyse_vente_est_publiee_comme_projet_data(self):
        analyse = next(projet for projet in PROJETS if projet["id"] == "analyse-vente")
        self.assertTrue(analyse["publie"])
        self.assertEqual(projets_publies()[-1]["id"], "analyse-vente")
        self.assertEqual(analyse["categories"], ["Data"])
        self.assertIn(
            "https://github.com/Gloriaamdk/Analyse_vente",
            [lien["url"] for lien in analyse["liens"]],
        )

        simulation = [dict(projet) for projet in PROJETS]
        for projet in simulation:
            if projet["id"] == "analyse-vente":
                projet["publie"] = True
        self.assertEqual(
            filtres_disponibles(simulation),
            ["Tout", "Design & CM", "Code", "Sécurité", "Data"],
        )

    def test_chaque_projet_est_complet_et_ses_images_existent(self):
        champs = {
            "id",
            "titre",
            "categories",
            "publie",
            "role",
            "resume",
            "description",
            "tags",
            "liens",
            "images",
        }
        ids = []
        for projet in PROJETS:
            manque = champs - projet.keys()
            self.assertFalse(manque, projet.get("id"))
            self.assertTrue(projet["categories"])
            self.assertIsInstance(projet["publie"], bool)
            self.assertNotIn("|", " ".join(projet["categories"]))
            ids.append(projet["id"])
            for lien in projet["liens"]:
                self.assertTrue(lien["label"])
                self.assertTrue(lien["url"].startswith("https://"))
            for image in projet["images"]:
                chemin = Path(settings.BASE_DIR) / "portfolio" / "static" / image["src"]
                self.assertTrue(chemin.is_file(), chemin)
                self.assertGreater(chemin.stat().st_size, 10_000)
        self.assertEqual(len(ids), len(set(ids)))


class PageAccueilTests(SimpleTestCase):
    def setUp(self):
        self.response = self.client.get("/")
        self.html = html.unescape(self.response.content.decode())

    def assertTexte(self, texte):
        self.assertIn(texte, self.html)

    def test_la_page_repond(self):
        self.assertEqual(self.response.status_code, 200)

    def test_le_profil_et_les_appels_a_l_action_sont_presents(self):
        self.assertContains(self.response, "Gloria Teko")
        self.assertContains(self.response, "Ayélé Gloria Ingrid Teko")
        self.assertContains(self.response, "Design · Code · Data · Community Management")
        self.assertTexte(
            "Étudiante en Bachelor 3 Systèmes d'Information à Lomé Business School",
        )
        self.assertContains(self.response, "Voir mes projets")
        self.assertContains(self.response, "Me contacter")
        self.assertContains(self.response, "mailto:ayeleingrid@gmail.com")
        self.assertContains(self.response, "Copier l'email")
        self.assertContains(self.response, "https://github.com/Gloriaamdk")

    def test_le_lien_whatsapp_est_present(self):
        url = (
            "https://wa.me/22897552231?text=Bonjour%20Gloria%2C%20je%20viens%20de%20voir%20"
            "votre%20portfolio%20et%20j%27aimerais%20%C3%A9changer%20avec%20vous."
        )
        self.assertContains(self.response, "Écrire sur WhatsApp")
        # Contact, pied de page, tuile « Me joindre » du hero et vue recruteur.
        self.assertEqual(self.html.count('href="' + url + '"'), 4)
        self.assertEqual(self.html.count('data-href-fr="' + url + '"'), 4)
        self.assertEqual(self.html.count(f'href="{url}"'), 4)
        self.assertIn(">WhatsApp<", self.html)

    def test_les_sept_projets_et_leurs_liens_sont_affiches(self):
        for titre in [
            "La Maison Gourmande",
            "Agrinyo",
            "Mobelia Decor",
            "CV — Gestion &amp; IA",
            "COURRIER",
            "My_XSS_Project",
            "Analyse de vente",
        ]:
            self.assertContains(self.response, titre)
        self.assertEqual(self.html.count('class="project-card'), 7)
        self.assertContains(self.response, "https://github.com/Gloriaamdk/Analyse_vente")
        self.assertContains(self.response, "https://www.figma.com/design/F9O21oocmkwPbPS16Y063V/Untitled")
        self.assertContains(self.response, "https://github.com/Agrinyoteam/Agrinyo")
        self.assertContains(
            self.response,
            "https://www.figma.com/proto/entDD8pf3L847zjvZ4pmpK/Untitled?node-id=142-5",
        )
        self.assertContains(self.response, "https://github.com/Gloriaamdk/mobelia-decor")
        self.assertContains(self.response, "https://github.com/Gloriaamdk/CV")
        self.assertContains(self.response, "https://github.com/Gloriaamdk/COURRIER")
        self.assertContains(self.response, "https://github.com/Gloriaamdk/My_XSS_Project")
        self.assertContains(self.response, "Voir sur Figma")
        self.assertContains(self.response, "Prototype Figma")
        self.assertContains(self.response, "maison-gourmande-salted-caramel.webp")
        self.assertContains(self.response, "maison-gourmande-j1.webp")
        self.assertContains(self.response, "maison-gourmande-livraison.webp")

    def test_analyse_vente_et_le_filtre_data_sont_affiches(self):
        self.assertContains(self.response, "Analyse_vente")
        self.assertContains(self.response, "Analyse de vente")
        self.assertContains(self.response, 'data-filter="Data"')
        self.assertContains(self.response, 'data-categories="Data"')
        self.assertContains(self.response, "7 projets")
        self.assertContains(self.response, 'data-filter="Tout"')
        self.assertContains(self.response, 'data-filter="Design &amp; CM"')
        self.assertContains(self.response, 'data-filter="Code"')
        self.assertContains(self.response, 'data-filter="Sécurité"')

    def test_les_competences_correspondent_au_cv(self):
        attendu = [
            (
                "Développement",
                "",
                [
                    ("Python", ""),
                    ("Django", ""),
                    ("HTML / CSS", ""),
                    ("JavaScript", "bases"),
                    ("SQL", ""),
                    ("Git & GitHub", ""),
                ],
            ),
            (
                "Data & BI",
                "en apprentissage",
                [
                    ("Power BI", "transformation & analyse"),
                    ("SQL", ""),
                    ("Excel", ""),
                    ("Python (Pandas)", ""),
                    ("Jupyter Notebook", ""),
                ],
            ),
            (
                "Réseaux & Systèmes",
                "",
                [
                    ("Cisco Packet Tracer", ""),
                    ("GNS3", ""),
                    ("Wireshark", "analyse de trafic"),
                    ("Réseaux & Maintenance", "NVR/Caméras IP, Wi-Fi, câblage"),
                ],
            ),
            (
                "Design & Community Management",
                "",
                [
                    ("Figma", "outil principal"),
                    ("Direction visuelle", ""),
                    ("Affiches & Stories", ""),
                    ("Animation de communauté", ""),
                    ("Création de contenu", ""),
                    ("Canva", "notions"),
                ],
            ),
        ]
        obtenu = [
            (
                groupe["titre"],
                groupe["mention"],
                [(item["label"], item["note"]) for item in groupe["items"]],
            )
            for groupe in COMPETENCES
        ]
        self.assertEqual(obtenu, attendu)
        libelles = [item["label"] for groupe in COMPETENCES for item in groupe["items"]]
        self.assertIn("Jupyter Notebook", libelles)
        self.assertNotIn("CapCut", libelles)

    def test_experiences_formation_langues_et_courrier(self):
        self.assertEqual(
            [etape["titre"] for etape in EXPERIENCES],
            [
                "Stagiaire — Ministère du Tourisme, de la Culture et des Arts",
                "Community Manager — La Maison Gourmande",
                "Stagiaire — Port Autonome de Lomé",
                "Stagiaire — Nouveau Système Informatique (NSI)",
            ],
        )
        self.assertEqual(
            [etape["periode"] for etape in EXPERIENCES],
            ["08/2026 – aujourd'hui", "En cours", "08/2025 – 10/2025", "04/2025 – 07/2025"],
        )
        self.assertEqual(
            [etape["titre"] for etape in PARCOURS],
            [
                "Bachelor 3 — Systèmes d'Information",
                "Parcours de Licence | Technologie Informatique de Gestion",
                "Baccalauréat scientifique (Série D)",
            ],
        )
        self.assertEqual(PARCOURS[1]["detail"], "ESAG-NDE, Lomé")
        self.assertEqual(PARCOURS[1]["precision"], "2021–2024")
        self.assertEqual(LANGUES, [
            {"label": "Français", "niveau": "(langue maternelle)"},
            {"label": "Anglais", "niveau": "intermédiaire"},
        ])
        courrier = next(projet for projet in PROJETS if projet["id"] == "courrier")
        self.assertEqual(
            courrier["tags"],
            ["Python", "Django", "HTML/CSS", "Stage ministère"],
        )
        self.assertIn("Ministère du Tourisme, de la Culture et des Arts", courrier["description"])
        self.assertIn("août 2026", courrier["description"])
        self.assertIn("Python / Django", courrier["description"])
        self.assertIn("HTML/CSS", courrier["description"])

    def test_competences_parcours_et_certificats(self):
        for texte in [
            "Développement",
            "Data & BI",
            "en apprentissage",
            "Power BI",
            "transformation & analyse",
            "Python (Pandas)",
            "Jupyter Notebook",
            "Réseaux & Systèmes",
            "Cisco Packet Tracer",
            "GNS3",
            "Wireshark",
            "analyse de trafic",
            "Réseaux & Maintenance",
            "NVR/Caméras IP, Wi-Fi, câblage",
            "Design & Community Management",
            "Figma",
            "outil principal",
            "Canva",
            "notions",
            "JavaScript",
            "Git & GitHub",
            "Expériences",
            "Formation & Certificats",
            "Stagiaire — Ministère du Tourisme, de la Culture et des Arts",
            "08/2026 – aujourd'hui",
            "développement en binôme de l'application de gestion de courrier (HTML/CSS, Python\u2011Django).",
            "Community Manager — La Maison Gourmande",
            "Direction visuelle sur Figma (stories, affiches promotionnelles) et animation de la communauté en ligne.",
            "Stagiaire — Port Autonome de Lomé",
            "08/2025 – 10/2025",
            "Assistante câblages réseaux",
            "Stagiaire — Nouveau Système Informatique (NSI)",
            "04/2025 – 07/2025",
            "Installation de systèmes de vidéosurveillance (NVR, Caméra IP)",
            "Bachelor 3 — Systèmes d'Information",
            "Lomé Business School (LBS), Lomé",
            "Parcours de Licence | Technologie Informatique de Gestion",
            "ESAG-NDE, Lomé",
            "2021–2024",
            "Baccalauréat scientifique (Série D)",
            "Collège Notre Dame des Apôtres (NDA), Lomé",
            "2020–2021",
            "Français",
            "(langue maternelle)",
            "Anglais",
            "intermédiaire",
            "Langues",
        ]:
            self.assertTexte(texte)
        self.assertEqual(self.html.count('data-fr="bases"'), 1)
        self.assertContains(self.response, "En cours")
        self.assertContains(self.response, "https://codeinplace.stanford.edu/cip6/certificate/ncgwmm")
        self.assertContains(self.response, "Certificat TOEIC")
        self.assertContains(self.response, "ETS Global")
        self.assertContains(self.response, "Stage ministère")
        self.assertContains(self.response, "Jupyter Notebook")
        # « Analyse exploratoire » décrit désormais le projet Analyse_vente,
        # mais ne doit pas apparaître comme compétence.
        libelles_competences = [
            item["label"] for groupe in COMPETENCES for item in groupe["items"]
        ]
        self.assertNotIn("Analyse exploratoire", libelles_competences)
        self.assertNotContains(self.response, "non soutenue")
        self.assertNotContains(self.response, "diplôme obtenu")
        self.assertNotContains(self.response, "CapCut")
        self.assertNotContains(self.response, "tel:")

    def test_la_palette_et_les_fichiers_statiques_sont_en_place(self):
        css = Path(settings.BASE_DIR, "portfolio/static/portfolio/css/styles.css").read_text()
        for couleur in ["#FAF9F6", "#FFFFFF", "#E8E4F3", "#1A1B2E", "#5E607A", "#7C6CF6", "#EDE9FE"]:
            self.assertIn(couleur, css)
        self.assertIn("Plus Jakarta Sans", css)
        self.assertIn("JetBrains Mono", css)
        self.assertContains(self.response, "portfolio/css/styles.css")
        self.assertContains(self.response, "portfolio/js/main.js")

    def test_la_configuration_django_est_saine(self):
        call_command("check")
        self.assertIn(
            "whitenoise.middleware.WhiteNoiseMiddleware",
            settings.MIDDLEWARE,
        )


class NouveautesPortfolioTests(SimpleTestCase):
    """Les 5 retouches : lieu remote, Analyse_vente, langues, LinkedIn, FR/EN."""

    def setUp(self):
        self.response = self.client.get("/")
        self.html = html.unescape(self.response.content.decode())

    def test_la_maison_gourmande_est_indiquee_en_remote(self):
        lmg = next(e for e in EXPERIENCES if "La Maison Gourmande" in e["titre"])
        self.assertEqual(lmg["lieu"], "Remote (Cotonou, Bénin)")
        self.assertIn("Remote (Cotonou, Bénin)", self.html)
        self.assertIn('data-en="Remote (Cotonou, Benin)"', self.html)
        autres = [e["lieu"] for e in EXPERIENCES if "La Maison Gourmande" not in e["titre"]]
        self.assertEqual(autres, ["Lomé, Togo"] * 3)

    def test_analyse_vente_est_presentee_comme_projet_data_bi(self):
        analyse = next(p for p in PROJETS if p["id"] == "analyse-vente")
        self.assertTrue(analyse["publie"])
        self.assertEqual(analyse["categories"], ["Data"])
        self.assertIn("Data & BI", analyse["role"])
        self.assertIn("Jupyter Notebook", analyse["tags"])
        self.assertEqual(len(projets_publies()), 7)
        self.assertNotIn("En cours", analyse["role"] + analyse["resume"] + analyse["description"])
        self.assertIn('data-en="Sales Analysis"', self.html)

    def test_francais_langue_maternelle(self):
        self.assertEqual(LANGUES[0], {"label": "Français", "niveau": "(langue maternelle)"})
        self.assertEqual(LANGUES[1], {"label": "Anglais", "niveau": "intermédiaire"})
        self.assertIn("langue maternelle", self.html)
        self.assertNotIn("courant", self.html)
        self.assertIn('data-en="(native)"', self.html)
        self.assertIn('data-en="French"', self.html)

    def test_linkedin_dans_contact_et_pied_de_page(self):
        url = "https://www.linkedin.com/in/gloria-ingrid-teko-288b21350"
        self.assertEqual(PROFIL["linkedin_url"], url)
        # Contact, pied de page, tuile « Me joindre » du hero et vue recruteur.
        self.assertEqual(self.html.count(f'href="{url}"'), 4)
        contact = self.html.split('id="contact"')[1].split("</section>")[0]
        pied = self.html.split('<footer class="site-footer">')[1]
        self.assertIn(url, contact)
        self.assertIn(url, pied)
        self.assertIn("Voir mon LinkedIn", contact)
        self.assertIn("wa.me/22897552231", contact)
        self.assertIn("https://github.com/Gloriaamdk", contact)
        self.assertIn("mailto:ayeleingrid@gmail.com", contact)

    def test_pas_d_email_de_l_ecole(self):
        self.assertNotIn("lomebs.com", self.html)
        self.assertEqual(PROFIL["email"], "ayeleingrid@gmail.com")

    def test_bouton_fr_en_dans_la_barre_de_navigation(self):
        entete = self.html.split("<header")[1].split("</header>")[0]
        self.assertIn('class="lang-toggle"', entete)
        self.assertIn('data-set-lang="fr"', entete)
        self.assertIn('data-set-lang="en"', entete)
        self.assertIn('aria-pressed="true"', entete)
        self.assertIn('<html lang="fr">', self.html)

    def test_les_textes_anglais_sont_dans_la_page(self):
        for texte in [
            'data-en="Projects"',
            'data-en="Skills"',
            'data-en="Background"',
            'data-en="View my projects"',
            'data-en="Contact me"',
            'data-en="All"',
            'data-en="Security"',
            'data-en="View details"',
            'data-en="Sales Analysis"',
            'data-en="CV — Management & AI"',
            'data-en="basics"',
            'data-en="learning"',
            'data-en="main tool"',
            'data-en="Undergraduate Track | Business IT"',
            'data-en="Scientific Baccalaureate (Series D)"',
            'data-en="Intern — Ministry of Tourism, Culture and Arts"',
            'data-en="08/2026 – present"',
            'data-en="Copy email"',
            'data-en="Message on WhatsApp"',
            'data-en="View my LinkedIn"',
            'data-en="Gloria Teko — Design, Code, Data and Community Management"',
            'data-en="Close"',
            'data-en="Previous"',
            'data-en="Next"',
            "Hello%20Gloria%2C%20I%20just%20viewed%20your%20portfolio",
        ]:
            self.assertIn(texte, self.html)
        self.assertIn("Jupyter Notebook", self.html)
        self.assertNotIn("CapCut", self.html)
        self.assertNotIn("non soutenue", self.html)
        self.assertNotIn("Bachelor's degree", self.html)

    def test_la_formation_esag_nde_reste_un_parcours(self):
        self.assertEqual(PARCOURS[1]["titre"], "Parcours de Licence | Technologie Informatique de Gestion")
        self.assertEqual(traduire_en(PARCOURS[1]["titre"]), "Undergraduate Track | Business IT")
        self.assertEqual(traduire_en("Baccalauréat scientifique (Série D)"), "Scientific Baccalaureate (Series D)")

    def test_chaque_texte_visible_a_une_traduction_anglaise(self):
        from portfolio import traductions

        traductions.TEXTES_NON_TRADUITS.clear()
        self.client.get("/")
        self.assertEqual(sorted(traductions.TEXTES_NON_TRADUITS), [])

    def test_le_script_gere_la_langue_et_la_memorise(self):
        js = Path(settings.BASE_DIR, "portfolio/static/portfolio/js/main.js").read_text()
        for fragment in ["localStorage", "URLSearchParams", '"lang"', "applyLanguage", "data-set-lang"]:
            self.assertIn(fragment, js)

    def test_les_captures_de_projets_sont_reelles_et_bilingues(self):
        attendus = {
            "agrinyo": "projet-agrinyo.webp",
            "mobelia-decor": "projet-mobelia-decor.webp",
            "cv": "projet-cv.webp",
            "courrier": "projet-courrier.webp",
            "my-xss-project": "projet-xss.webp",
        }
        par_id = {projet["id"]: projet for projet in PROJETS}
        for pid, fichier in attendus.items():
            projet = par_id[pid]
            self.assertEqual(projet["capture"], f"portfolio/images/{fichier}")
            chemin = Path(settings.BASE_DIR) / "portfolio" / "static" / projet["capture"]
            self.assertTrue(chemin.is_file(), chemin)
            self.assertGreater(chemin.stat().st_size, 10_000)
            self.assertTrue(projet["capture_alt"])
            self.assertNotEqual(traduire_en(projet["capture_alt"]), projet["capture_alt"])
            self.assertNotEqual(traduire_en(projet["capture_legende"]), projet["capture_legende"])
            self.assertIn(projet["capture"], self.html)
            self.assertIn(projet["capture_alt"], self.html)
            self.assertIn(traduire_en(projet["capture_alt"]), self.html)
        for pid in ("analyse-vente", "maison-gourmande"):
            self.assertNotIn("capture", par_id[pid])
        self.assertIn("data-capture", self.html)
        self.assertEqual(self.html.count("data-capture"), 10)
        self.assertIn("maison-gourmande-salted-caramel.webp", self.html)


class V2EditorialBentoTests(SimpleTestCase):
    """Maquette v2 : Bento, panneau d'étude de cas, thème, vue recruteur."""

    def setUp(self):
        self.response = self.client.get("/")
        self.html = html.unescape(self.response.content.decode())
        self.css = Path(settings.BASE_DIR, "portfolio/static/portfolio/css/styles.css").read_text()
        self.js = Path(settings.BASE_DIR, "portfolio/static/portfolio/js/main.js").read_text()

    def test_bento_hero_et_typographie_editoriale(self):
        for fragment in [
            'class="bento"',
            "Développement Python & Django · Data & BI · Design Figma",
            "Lomé, Togo",
            "Remote international",
            "Vue Recruteur 30 s",
            "Stack principale",
            "Me joindre",
            "data-showcase",
        ]:
            self.assertIn(fragment, self.html)
        for outil in ["Python", "Django", "Figma", "SQL", "Power BI"]:
            self.assertIn(f"<li>{outil}</li>", self.html)
        self.assertIn("Instrument Serif", self.css)
        self.assertTrue(
            (Path(settings.BASE_DIR) / "portfolio/static/portfolio/fonts/InstrumentSerif-Regular.ttf").is_file()
        )
        for index in ["01", "02", "03", "04"]:
            self.assertIn(f'<span class="kicker-index">{index}</span>', self.html)

    def test_panneau_etude_de_cas_bilingue(self):
        self.assertIn('id="modal" class="modal drawer"', self.html)
        self.assertEqual(self.html.count('class="case-study"'), 7)
        for texte in ["Contexte", "Mon rôle", "Stack & outils", "Points clés", "Étude de cas"]:
            self.assertIn(texte, self.html)
        for texte in ["Context", "My role", "Stack & tools", "Highlights", "Case study"]:
            self.assertIn(texte, self.html)

    def test_mode_nuit_et_vue_recruteur(self):
        self.assertIn("data-theme-toggle", self.html)
        self.assertIn('id="recruiter"', self.html)
        self.assertIn("data-print", self.html)
        for couleur in ["#0F1020", "#17192E", "#262945", "#F4F2FA", "#A79BFF"]:
            self.assertIn(couleur, self.css)
        self.assertIn("gloria-portfolio-theme", self.js)
        self.assertIn("IntersectionObserver", self.js)
        self.assertIn("prefers-reduced-motion", self.css)
        self.assertIn("@media print", self.css)
        self.assertIn("window.print()", self.js)
        for texte in ["30-sec Recruiter View", "Print / Save this sheet as PDF", "native", "intermediate"]:
            self.assertIn(texte, self.html)
        self.assertIn("Français (langue maternelle)".split(" (")[0], self.html)

    def test_aucun_pdf_de_cv_ni_email_ecole(self):
        self.assertNotIn("lomebs", self.html.lower())
        fichiers = Path(settings.BASE_DIR) / "portfolio/static/portfolio/files"
        self.assertFalse(fichiers.exists())
        self.assertNotIn(".pdf", self.html.lower())


class V2CorrectionsTests(SimpleTestCase):
    def setUp(self):
        self.html = self.client.get("/").content.decode()

    def test_legendes_et_formation_sans_faute(self):
        self.assertIn("machines disponibles et réservations", self.html)
        self.assertNotIn("etréservations", self.html)
        self.assertIn("Lomé Business School (LBS), Lomé", self.html)
        self.assertNotIn("School(LBS)", self.html)
        self.assertNotIn("Lome Business", self.html)
        self.assertNotIn("lomebs", self.html.lower())

    def test_fleches_vitrine_hero(self):
        self.assertIn('data-showcase-step="1"', self.html)
        self.assertIn('data-showcase-step="-1"', self.html)
        js = (Path(__file__).resolve().parent / "static" / "portfolio" / "js" / "main.js").read_text()
        self.assertIn("[data-showcase-step]", js)
