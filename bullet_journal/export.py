"""L'export d'un Daily Log ou d'un Monthly Log au format Markdown."""

import logging
from datetime import date
from pathlib import Path

from .entree import Entree
from .journal import NOMS_DES_MOIS, Journal
from .tache import StatutTache, Tache

logger = logging.getLogger(__name__)

# Les caractères qui ont un sens spécial en Markdown : devant chacun, on
# met un \ pour qu'il s'affiche tel quel. Sinon, « * • Réviser » deviendrait
# une liste dans une liste, et « > Courses » une citation.
CARACTERES_SPECIAUX = "\\`*_[]<>#~|"
RIEN_DE_NOTE = "_Rien de noté._"


def echapper(texte: str) -> str:
    """Renvoie le texte avec une barre oblique devant chaque signe spécial."""
    return "".join(
        "\\" + caractere if caractere in CARACTERES_SPECIAUX else caractere
        for caractere in texte
    )


def ligne_markdown(entree: Entree) -> str:
    """Renvoie la ligne de l'entrée sous forme d'élément de liste Markdown."""
    if isinstance(entree, Tache) and entree.statut == StatutTache.ABANDONNEE:
        # Dans le terminal, le nom est barré avec un code spécial. En
        # Markdown, on le barre avec ~~ de chaque côté.
        prefixe = ""
        if entree.signifiant is not None:
            prefixe = echapper(entree.signifiant.value) + " "
        return f"- {prefixe}~~{echapper(entree.nom)}~~"
    return f"- {echapper(entree.ligne())}"


def jour_en_markdown(journal: Journal, jour: date) -> str:
    """Renvoie le Daily Log de ce jour au format Markdown."""
    lignes = [
        ligne_markdown(entree) for entree in journal.entrees_du_jour(jour)
    ]
    if not lignes:
        lignes = [RIEN_DE_NOTE]
    titre = f"# Daily Log du {jour.strftime('%d/%m/%Y')}"
    return "\n".join([titre, ""] + lignes) + "\n"


def mois_en_markdown(journal: Journal, annee: int, mois: int) -> str:
    """Renvoie le Monthly Log de ce mois au format Markdown."""
    entrees = journal.entrees_du_mois(annee, mois)
    blocs = [f"# Monthly Log – {NOMS_DES_MOIS[mois - 1]} {annee}"]
    if not entrees:
        blocs.append(RIEN_DE_NOTE)
    jours_deja_vus = []
    for entree in entrees:
        if entree.date_log not in jours_deja_vus:
            jours_deja_vus.append(entree.date_log)
            lignes = [
                ligne_markdown(du_jour)
                for du_jour in journal.entrees_du_jour(entree.date_log)
            ]
            titre = f"## {entree.date_log.strftime('%d/%m/%Y')}"
            blocs.append("\n".join([titre, ""] + lignes))
    return "\n\n".join(blocs) + "\n"


def enregistrer(texte: str, chemin: str | Path) -> Path:
    """Écrit le texte dans un fichier, en créant ses dossiers si besoin.

    Args:
        texte: Le contenu à écrire, par exemple un Daily Log en Markdown.
        chemin: Le fichier à créer, par exemple "exports/decembre.md".
            S'il existe déjà, il est remplacé.

    Returns:
        Le chemin du fichier écrit.
    """
    chemin = Path(chemin)
    chemin.parent.mkdir(parents=True, exist_ok=True)
    chemin.write_text(texte, encoding="utf-8")
    logger.info(f"Export Markdown : {chemin}")
    return chemin


def exporter_jour(journal: Journal, jour: date, chemin: str | Path) -> Path:
    """Enregistre le Daily Log de ce jour dans un fichier Markdown."""
    return enregistrer(jour_en_markdown(journal, jour), chemin)


def exporter_mois(
    journal: Journal, annee: int, mois: int, chemin: str | Path
) -> Path:
    """Enregistre le Monthly Log de ce mois dans un fichier Markdown."""
    return enregistrer(mois_en_markdown(journal, annee, mois), chemin)
