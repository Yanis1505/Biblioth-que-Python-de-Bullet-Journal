"""Tests de l'export en Markdown."""

import logging
from datetime import date, time
from pathlib import Path

import pytest

from bullet_journal.entree import Signifiant
from bullet_journal.evenement import Evenement
from bullet_journal.exceptions import DateInvalideError
from bullet_journal.export import (
    echapper,
    exporter_jour,
    exporter_mois,
    jour_en_markdown,
    mois_en_markdown,
)
from bullet_journal.journal import Journal
from bullet_journal.note import Note
from bullet_journal.tache import Tache

LUNDI = date(2026, 12, 14)
MERCREDI = date(2026, 12, 16)
NOEL = date(2026, 12, 25)


@pytest.fixture
def journal() -> Journal:
    """Prépare un journal avec les sortes d'entrées et de statuts du 16."""
    journal = Journal()
    reviser = Tache("Réviser", "Python", MERCREDI, Signifiant.PRIORITE)
    courses = Tache("Faire les courses", "Pain", MERCREDI)
    courses.terminer()
    sport = Tache("Sport", "Courir", MERCREDI, Signifiant.IDEE)
    sport.abandonner()
    reunion = Evenement("Réunion", "Groupe", NOEL, time(14, 30), MERCREDI)
    idee = Note("Une idée", date_log=MERCREDI, signifiant=Signifiant.IDEE)
    lire = Tache("Lire", "Un livre", LUNDI)
    for entree in (reviser, courses, sport, reunion, idee, lire):
        journal.ajouter_entree(entree)
    return journal


def test_echapper_les_caracteres_speciaux() -> None:
    """Les signes spéciaux du Markdown s'affichent tels quels."""
    assert echapper("* > a_b") == "\\* \\> a\\_b"
    assert echapper("Réunion (14h30) !") == "Réunion (14h30) !"


def test_jour_en_markdown(journal: Journal) -> None:
    """Le Daily Log devient un titre et une liste, avec les symboles."""
    assert jour_en_markdown(journal, MERCREDI) == (
        "# Daily Log du 16/12/2026\n"
        "\n"
        "- \\* • Réviser\n"
        "- × Faire les courses\n"
        "- ! ~~Sport~~\n"
        "- ○ Réunion (25/12/2026 à 14h30)\n"
        "- ! – Une idée\n"
    )


def test_tache_migree_ne_devient_pas_une_citation() -> None:
    """Le symbole > d'une tâche migrée est échappé."""
    journal = Journal()
    tache = Tache("Courses", "Pain", LUNDI)
    journal.ajouter_entree(tache)
    tache.migrer(MERCREDI)

    assert "- \\> Courses" in jour_en_markdown(journal, MERCREDI)


def test_jour_vide_en_markdown() -> None:
    """Un jour sans entrée le dit clairement."""
    assert jour_en_markdown(Journal(), LUNDI) == (
        "# Daily Log du 14/12/2026\n\n_Rien de noté._\n"
    )


def test_mois_en_markdown(journal: Journal) -> None:
    """Le Monthly Log a un titre, puis une partie par jour noté."""
    assert mois_en_markdown(journal, 2026, 12) == (
        "# Monthly Log – Décembre 2026\n"
        "\n"
        "## 14/12/2026\n"
        "\n"
        "- • Lire\n"
        "\n"
        "## 16/12/2026\n"
        "\n"
        "- \\* • Réviser\n"
        "- × Faire les courses\n"
        "- ! ~~Sport~~\n"
        "- ○ Réunion (25/12/2026 à 14h30)\n"
        "- ! – Une idée\n"
    )


def test_mois_vide_en_markdown() -> None:
    """Un mois sans entrée le dit clairement."""
    assert mois_en_markdown(Journal(), 2027, 2) == (
        "# Monthly Log – Février 2027\n\n_Rien de noté._\n"
    )


def test_exporter_jour_cree_le_fichier(
    journal: Journal, tmp_path: Path
) -> None:
    """Le fichier est créé, avec ses dossiers, et contient le Daily Log."""
    chemin = tmp_path / "exports" / "16-12.md"

    resultat = exporter_jour(journal, MERCREDI, chemin)

    assert resultat == chemin
    assert chemin.read_text(encoding="utf-8") == jour_en_markdown(
        journal, MERCREDI
    )


def test_exporter_mois_remplace_un_ancien_fichier(
    journal: Journal, tmp_path: Path
) -> None:
    """Exporter deux fois au même endroit garde seulement la dernière."""
    chemin = tmp_path / "decembre.md"
    chemin.write_text("ancien contenu", encoding="utf-8")

    exporter_mois(journal, 2026, 12, str(chemin))

    assert chemin.read_text(encoding="utf-8") == mois_en_markdown(
        journal, 2026, 12
    )


def test_l_export_est_note_dans_les_logs(
    journal: Journal, tmp_path: Path, caplog: pytest.LogCaptureFixture
) -> None:
    """Chaque export laisse une trace dans les logs."""
    with caplog.at_level(logging.INFO, logger="bullet_journal"):
        exporter_jour(journal, MERCREDI, tmp_path / "jour.md")

    assert "Export Markdown" in caplog.text


@pytest.mark.parametrize("jour", ["2026-12-16", None])
def test_exporter_un_jour_invalide_refuse(
    journal: Journal, tmp_path: Path, jour: object
) -> None:
    """Un jour invalide est refusé, et aucun fichier n'est créé."""
    chemin = tmp_path / "jour.md"

    with pytest.raises(DateInvalideError):
        exporter_jour(journal, jour, chemin)

    assert not chemin.exists()


@pytest.mark.parametrize("annee, mois", [(2026, 13), ("2026", 12)])
def test_exporter_un_mois_invalide_refuse(
    journal: Journal, tmp_path: Path, annee: object, mois: object
) -> None:
    """Un mois invalide est refusé, et aucun fichier n'est créé."""
    chemin = tmp_path / "mois.md"

    with pytest.raises(DateInvalideError):
        exporter_mois(journal, annee, mois, chemin)

    assert not chemin.exists()
