from django.shortcuts import render

from .traductions import WHATSAPP_EN
from .data import (
    CERTIFICATS,
    COMPETENCES,
    EXPERIENCES,
    LANGUES,
    PARCOURS,
    PROFIL,
    filtres_disponibles,
    projets_avec_etudes,
)


def accueil(request):
    """Page unique du portfolio. Tout le contenu éditable vient de data.py."""
    projets = projets_avec_etudes()
    return render(
        request,
        "portfolio/home.html",
        {
            "profil": PROFIL,
            "competences": COMPETENCES,
            "experiences": EXPERIENCES,
            "parcours": PARCOURS,
            "certificats": CERTIFICATS,
            "langues": LANGUES,
            "projets": projets,
            "filtres": filtres_disponibles(),
            "whatsapp_en": WHATSAPP_EN,
        },
    )
