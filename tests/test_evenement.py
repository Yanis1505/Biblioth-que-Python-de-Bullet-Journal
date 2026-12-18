"""Tests de la classe Evenement."""

from datetime import date, datetime, time

import pytest

from bullet_journal.evenement import Evenement
from bullet_journal.exceptions import DateInvalideError, NomVideError
from bullet_journal.entree import Signifiant

MERCREDI = date(2026, 12, 16)
NOEL = date(2026, 12, 25)


@pytest.fixture
def reunion() -> Evenement:
    """Prépare une réunion à Noël à 14h30, notée le mercredi."""
    return Evenement("Réunion", "Avec le groupe", NOEL, time(14, 30), MERCREDI)


def test_evenement_garde_ses_informations(reunion: Evenement) -> None:
    """Le nom, la description, les deux dates et l'heure sont enregistrés."""
    assert reunion.nom == "Réunion"
    assert reunion.description == "Avec le groupe"
    assert reunion.date_evenement == NOEL
    assert reunion.heure == time(14, 30)
    assert reunion.date_log == MERCREDI


def test_evenement_sans_heure() -> None:
    """L'heure est facultative."""
    reunion = Evenement("Réunion", "Avec le groupe", NOEL)

    assert reunion.heure is None


def test_evenement_sans_date_log_est_note_aujourd_hui() -> None:
    """Sans date précisée, l'événement est rangé au jour de sa création."""
    reunion = Evenement("Réunion", "Avec le groupe", NOEL)

    assert reunion.date_log == reunion.date_creation.date()


@pytest.mark.parametrize("nom", ["", "   "])
def test_nom_vide_refuse(nom: str) -> None:
    """Un événement doit avoir un nom."""
    with pytest.raises(NomVideError):
        Evenement(nom, "Avec le groupe", NOEL)


@pytest.mark.parametrize("valeur", ["2026-12-25", datetime(2026, 12, 25)])
def test_date_invalide_refusee(valeur: object) -> None:
    """Un texte ou un datetime ne sont pas acceptés comme date."""
    with pytest.raises(DateInvalideError):
        Evenement("Réunion", "Avec le groupe", valeur)


def test_heure_invalide_refusee() -> None:
    """Un texte n'est pas accepté comme heure."""
    with pytest.raises(DateInvalideError):
        Evenement("Réunion", "Avec le groupe", NOEL, "14:30")


def test_affichage(reunion: Evenement) -> None:
    """Le texte affiché contient le nom, la description, la date et l'heure."""
    assert str(reunion) == (
        "Événement : Réunion - Avec le groupe (25/12/2026 à 14h30)"
    )


def test_affichage_sans_heure() -> None:
    """Sans heure, seule la date est affichée."""
    reunion = Evenement("Réunion", "Avec le groupe", NOEL)

    assert str(reunion) == "Événement : Réunion - Avec le groupe (25/12/2026)"


def test_symbole_evenement(reunion: Evenement) -> None:
    """Un événement affiche le symbole ○."""
    assert reunion.symbole == "○"


def test_ligne_evenement(reunion: Evenement) -> None:
    """Un événement affiche son symbole, son nom, sa date et son heure."""
    assert reunion.ligne() == "○ Réunion (25/12/2026 à 14h30)"


def test_ligne_evenement_prioritaire() -> None:
    """Un événement prioritaire affiche le signifiant *."""
    evenement = Evenement(
        "Réunion",
        "Avec le groupe",
        NOEL,
        signifiant=Signifiant.PRIORITE,
    )
    assert evenement.ligne() == "* ○ Réunion (25/12/2026)"


def test_ligne_evenement_idee() -> None:
    """Un événement associé à une idée affiche le signifiant !."""
    evenement = Evenement(
        "Réunion",
        "Avec le groupe",
        NOEL,
        signifiant=Signifiant.IDEE,
    )
    assert evenement.ligne() == "! ○ Réunion (25/12/2026)"
