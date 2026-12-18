"""Tests de la classe Tache."""

from datetime import date, datetime

import pytest

from bullet_journal.entree import Signifiant
from bullet_journal.exceptions import (
    DateInvalideError,
    NomVideError,
    TransitionInterditeError,
)
from bullet_journal.tache import StatutTache, Tache

LUNDI = date(2026, 12, 14)
MARDI = date(2026, 12, 15)


@pytest.fixture
def tache() -> Tache:
    """Prépare une tâche neuve, notée le lundi, pour chaque test."""
    return Tache("Réviser", "Apprendre Python", LUNDI)


def test_nouvelle_tache_est_a_faire(tache: Tache) -> None:
    """Une tâche qu'on vient de créer est à faire."""
    assert tache.statut == StatutTache.A_FAIRE
    assert tache.est_en_cours


def test_tache_garde_ses_informations(tache: Tache) -> None:
    """Le nom, la description et la date sont bien enregistrés."""
    assert tache.nom == "Réviser"
    assert tache.description == "Apprendre Python"
    assert tache.date_log == LUNDI


def test_tache_sans_date_est_notee_aujourd_hui() -> None:
    """Sans date précisée, la tâche est rangée au jour de sa création."""
    tache = Tache("Réviser", "Apprendre Python")

    assert tache.date_log == tache.date_creation.date()


def test_deux_taches_de_meme_nom_ont_un_id_different() -> None:
    """L'identifiant permet de distinguer deux tâches de même nom."""
    assert Tache("Réviser", "").id != Tache("Réviser", "").id


@pytest.mark.parametrize("nom", ["", "   "])
def test_nom_vide_refuse(nom: str) -> None:
    """Une tâche doit avoir un nom."""
    with pytest.raises(NomVideError):
        Tache(nom, "Apprendre Python")


@pytest.mark.parametrize(
    "nom, description", [(None, "Apprendre"), (42, "Apprendre"), ("A", None)]
)
def test_nom_ou_description_pas_texte_refuse(
    nom: object, description: object
) -> None:
    """Le nom et la description doivent être du texte."""
    with pytest.raises(TypeError):
        Tache(nom, description)


@pytest.mark.parametrize("valeur", ["2026-12-14", datetime(2026, 12, 14)])
def test_date_invalide_refusee(valeur: object) -> None:
    """Un texte ou un datetime ne sont pas acceptés comme date."""
    with pytest.raises(DateInvalideError):
        Tache("Réviser", "Apprendre Python", valeur)


def test_terminer_une_tache(tache: Tache) -> None:
    """Une tâche terminée n'est plus en cours."""
    tache.terminer()

    assert tache.statut == StatutTache.TERMINEE
    assert not tache.est_en_cours


def test_abandonner_une_tache(tache: Tache) -> None:
    """Une tâche abandonnée n'est plus en cours."""
    tache.abandonner()

    assert tache.statut == StatutTache.ABANDONNEE
    assert not tache.est_en_cours


def test_migrer_une_tache(tache: Tache) -> None:
    """Une tâche migrée change de jour et reste en cours."""
    tache.migrer(MARDI)

    assert tache.statut == StatutTache.MIGREE
    assert tache.date_log == MARDI
    assert tache.est_en_cours


def test_planifier_une_tache(tache: Tache) -> None:
    """Une tâche planifiée change de date et reste en cours."""
    tache.planifier(date(2027, 2, 1))

    assert tache.statut == StatutTache.PLANIFIEE
    assert tache.date_log == date(2027, 2, 1)
    assert tache.est_en_cours


def test_terminer_une_tache_migree(tache: Tache) -> None:
    """On peut terminer une tâche après l'avoir reportée."""
    tache.migrer(MARDI)
    tache.terminer()

    assert tache.statut == StatutTache.TERMINEE


@pytest.mark.parametrize("jour", [LUNDI, date(2026, 12, 13)])
def test_migrer_vers_le_meme_jour_ou_avant_refuse(
    tache: Tache, jour: date
) -> None:
    """Après un refus, la tâche n'a pas changé."""
    with pytest.raises(DateInvalideError):
        tache.migrer(jour)

    assert tache.statut == StatutTache.A_FAIRE
    assert tache.date_log == LUNDI


@pytest.mark.parametrize("fin", ["terminer", "abandonner"])
def test_tache_finie_ne_change_plus(tache: Tache, fin: str) -> None:
    """Une tâche terminée ou abandonnée ne peut plus changer de statut."""
    getattr(tache, fin)()

    with pytest.raises(TransitionInterditeError):
        tache.terminer()
    with pytest.raises(TransitionInterditeError):
        tache.abandonner()
    with pytest.raises(TransitionInterditeError):
        tache.migrer(MARDI)
    with pytest.raises(TransitionInterditeError):
        tache.planifier(MARDI)


def test_affichage(tache: Tache) -> None:
    """Le texte affiché contient le nom, la description et le statut."""
    assert str(tache) == "Tâche : Réviser - Apprendre Python (à faire)"


def test_ligne_tache_a_faire(tache: Tache) -> None:
    """Une tâche à faire affiche le symbole •."""
    assert tache.ligne() == "• Réviser"


def test_ligne_tache_terminee(tache: Tache) -> None:
    """Une tâche terminée affiche le symbole ×."""
    tache.terminer()

    assert tache.ligne() == "× Réviser"


def test_ligne_tache_migree(tache: Tache) -> None:
    """Une tâche migrée affiche le symbole >."""
    tache.migrer(MARDI)

    assert tache.ligne() == "> Réviser"


def test_ligne_tache_planifiee(tache: Tache) -> None:
    """Une tâche planifiée affiche le symbole <."""
    tache.planifier(date(2027, 2, 1))

    assert tache.ligne() == "< Réviser"


def test_ligne_tache_abandonnee(tache: Tache) -> None:
    """Une tâche abandonnée affiche son nom barré."""
    tache.abandonner()

    assert tache.ligne() == "\033[9mRéviser\033[0m"


def test_ligne_tache_avec_priorite() -> None:
    """Une tâche prioritaire affiche le symbole *."""
    tache = Tache(
        "Réviser",
        "Apprendre Python",
        LUNDI,
        signifiant=Signifiant.PRIORITE,
    )
    assert tache.ligne() == "* • Réviser"


def test_ligne_tache_avec_idee() -> None:
    """Une tâche avec une idée affiche le symbole !."""
    tache = Tache(
        "Réviser",
        "Apprendre Python",
        LUNDI,
        signifiant=Signifiant.IDEE,
    )
    assert tache.ligne() == "! • Réviser"
