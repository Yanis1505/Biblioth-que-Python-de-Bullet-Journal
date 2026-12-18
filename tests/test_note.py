"""Tests de la classe Note."""

from datetime import date, datetime

import pytest

from bullet_journal.entree import Signifiant
from bullet_journal.exceptions import DateInvalideError, NomVideError
from bullet_journal.note import Note

MERCREDI = date(2026, 12, 16)


@pytest.fixture
def note() -> Note:
    """Prépare une note avec description, notée le mercredi."""
    return Note("Une idée", "Ranger le journal par mois", MERCREDI)


def test_note_garde_ses_informations(note: Note) -> None:
    """Le nom, la description et la date sont bien enregistrés."""
    assert note.nom == "Une idée"
    assert note.description == "Ranger le journal par mois"
    assert note.date_log == MERCREDI


def test_note_simple() -> None:
    """Un seul texte suffit pour créer une note."""
    note = Note("Une idée")

    assert note.nom == "Une idée"
    assert note.description == ""


def test_note_sans_date_est_notee_aujourd_hui() -> None:
    """Sans date précisée, la note est rangée au jour de sa création."""
    note = Note("Une idée")

    assert note.date_log == note.date_creation.date()


@pytest.mark.parametrize("nom", ["", "   "])
def test_nom_vide_refuse(nom: str) -> None:
    """Une note doit avoir un texte."""
    with pytest.raises(NomVideError):
        Note(nom)


@pytest.mark.parametrize("valeur", ["2026-12-16", datetime(2026, 12, 16)])
def test_date_invalide_refusee(valeur: object) -> None:
    """Un texte ou un datetime ne sont pas acceptés comme date."""
    with pytest.raises(DateInvalideError):
        Note("Une idée", date_log=valeur)


def test_affichage(note: Note) -> None:
    """Le texte affiché contient le nom et la description."""
    assert str(note) == "Note : Une idée - Ranger le journal par mois"


def test_affichage_sans_description() -> None:
    """Sans description, seul le nom est affiché."""
    assert str(Note("Une idée")) == "Note : Une idée"


def test_symbole_note(note: Note) -> None:
    """Une note affiche le symbole –."""
    assert note.symbole == "–"


def test_ligne_note(note: Note) -> None:
    """Une note affiche son symbole et son nom."""
    assert note.ligne() == "– Une idée"


def test_ligne_note_prioritaire() -> None:
    """Une note prioritaire affiche le signifiant *."""
    note = Note("Une idée", signifiant=Signifiant.PRIORITE)

    assert note.ligne() == "* – Une idée"


def test_ligne_note_idee() -> None:
    """Une note associée à une idée affiche le signifiant !."""
    note = Note("Une idée", signifiant=Signifiant.IDEE)

    assert note.ligne() == "! – Une idée"
