"""Balises de gabarit pour afficher chaque texte en français et en anglais."""

from django import template
from django.utils.html import conditional_escape, format_html
from django.utils.safestring import mark_safe

from portfolio.traductions import traduire

register = template.Library()


def _paire(fr, en):
    fr = "" if fr is None else str(fr)
    if en is None:
        en = traduire(fr)
    return fr, str(en)


@register.simple_tag
def bi(fr, en=None):
    """<span> portant les deux versions ; le français est affiché par défaut."""
    fr, en = _paire(fr, en)
    return format_html('<span data-fr="{}" data-en="{}">{}</span>', fr, en, fr)


@register.simple_tag
def bi_attr(nom, fr, en=None):
    """Attribut (alt, aria-label, content…) avec ses variantes data-<nom>-fr/en."""
    fr, en = _paire(fr, en)
    return format_html(
        '{0}="{1}" data-{0}-fr="{1}" data-{0}-en="{2}"',
        nom,
        fr,
        en,
    )


@register.simple_tag
def bi_href(fr, en):
    """Lien (ex. WhatsApp) avec une adresse par langue."""
    return format_html('href="{}" data-href-fr="{}" data-href-en="{}"', fr, fr, en)


@register.filter
def en(fr):
    """Version anglaise, utile pour les comparaisons dans le gabarit."""
    return traduire(fr)
