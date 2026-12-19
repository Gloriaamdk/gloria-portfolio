import html
from pathlib import Path

from django.conf import settings
from django.core.management import call_command
from django.test import SimpleTestCase

from portfolio.data import (
    COMPETENCES,
    EXPERIENCES,
    LANGUES,
    PARCOURS,
    PROJETS,
    filtres_disponibles,
    projets_publies,
)


class DonneesPortfolioTests(SimpleTestCase):
    def test_six_projets_sont_publies_dans_cet_ordre(self):
        self.assertEqual(
            [projet["titre"] for projet in projets_publies()],
            [
                "La Maison Gourmande",
                "Agrinyo",
                "Mobelia Decor",
                "CV — Gestion & IA",
                "COURRIER",
                "My_XSS_Project",
            ],
        )

    def test_les_filtres_n_affichent_pas_un_onglet_vide(self):
        self.assertEqual(
            filtres_disponibles(),
            ["Tout", "Design & CM", "Code", "Sécurité"],
        )
        self.assertNotIn("Data", filtres_disponibles())

    def test_analyse_vente_est_prete_mais_masquee(self):
        analyse = next(projet for projet in PROJETS if projet["id"] == "analyse-vente")
        self.assertFalse(analyse["publie"])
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
        self.assertEqual(self.html.count(url), 2)
        self.assertEqual(
            self.html.count(f'href="{url}" target="_blank" rel="noopener noreferrer"'),
            2,
        )
        self.assertIn(">WhatsApp<", self.html)

    def test_les_six_projets_et_leurs_liens_sont_affiches(self):
        for titre in [
            "La Maison Gourmande",
            "Agrinyo",
            "Mobelia Decor",
            "CV — Gestion &amp; IA",
            "COURRIER",
            "My_XSS_Project",
        ]:
            self.assertContains(self.response, titre)
        self.assertEqual(self.html.count('class="project-card'), 6)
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

    def test_analyse_vente_et_le_filtre_data_sont_absents_de_la_page(self):
        self.assertNotContains(self.response, "Analyse_vente")
        self.assertNotContains(self.response, "Analyse de vente")
        self.assertNotContains(self.response, 'data-filter="Data"')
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
            {"label": "Français", "niveau": "courant"},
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
            "courant",
            "Anglais",
            "intermédiaire",
            "Langues",
        ]:
            self.assertTexte(texte)
        self.assertEqual(self.html.count('class="note">bases'), 1)
        self.assertContains(self.response, "En cours")
        self.assertContains(self.response, "https://codeinplace.stanford.edu/cip6/certificate/ncgwmm")
        self.assertContains(self.response, "Certificat TOEIC")
        self.assertContains(self.response, "ETS Global")
        self.assertContains(self.response, "Stage ministère")
        self.assertContains(self.response, "Jupyter Notebook")
        self.assertNotContains(self.response, "Analyse exploratoire")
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
