"""Tests de la classe Journal."""

from datetime import timedelta

import pytest

from bullet_journal.exceptions import EntreeIntrouvableError
from bullet_journal.journal import Journal
from bullet_journal.note import Note
from bullet_journal.tache import Tache


@pytest.fixture
def journal() -> Journal:
    """Prépare un journal vide pour chaque test."""
    return Journal()


@pytest.fixture
def tache() -> Tache:
    """Prépare une tâche neuve pour chaque test."""
    return Tache("Réviser", "Apprendre Python")


def test_nouveau_journal_est_vide(journal: Journal) -> None:
    """Un journal qu'on vient de créer ne contient rien."""
    assert journal.lister_entrees() == []


def test_ajouter_et_trouver(journal: Journal, tache: Tache) -> None:
    """Une entrée ajoutée se retrouve avec son identifiant."""
    journal.ajouter_entree(tache)

    assert journal.lister_entrees() == [tache]
    assert journal.trouver_entree(tache.id) is tache


def test_ajouter_autre_chose_refuse(journal: Journal) -> None:
    """On ne peut ajouter que des entrées."""
    with pytest.raises(TypeError):
        journal.ajouter_entree("Réviser")


def test_supprimer_la_bonne_tache(journal: Journal, tache: Tache) -> None:
    """Seule la tâche demandée est supprimée, même si les noms sont égaux."""
    jumelle = Tache("Réviser", "Apprendre Python")
    journal.ajouter_entree(tache)
    journal.ajouter_entree(jumelle)

    journal.supprimer_entree(tache.id)

    assert journal.lister_entrees() == [jumelle]


def test_entree_introuvable(journal: Journal) -> None:
    """Un identifiant inconnu provoque une erreur claire."""
    with pytest.raises(EntreeIntrouvableError):
        journal.trouver_entree("inconnu")
    with pytest.raises(EntreeIntrouvableError):
        journal.supprimer_entree("inconnu")


def test_lister_taches_en_cours(journal: Journal, tache: Tache) -> None:
    """Les notes et les tâches finies ne sont pas dans la liste."""
    migree = Tache("Courses", "Pain")
    migree.migrer(migree.date_log + timedelta(days=1))
    terminee = Tache("Ménage", "Cuisine")
    terminee.terminer()
    abandonnee = Tache("Sport", "Courir")
    abandonnee.abandonner()
    for entree in (tache, migree, terminee, abandonnee, Note("Une idée")):
        journal.ajouter_entree(entree)

    assert journal.lister_taches_en_cours() == [tache, migree]


def test_modifier_la_liste_ne_change_pas_le_journal(
    journal: Journal, tache: Tache
) -> None:
    """La liste renvoyée est une copie : le journal est protégé."""
    journal.ajouter_entree(tache)

    journal.lister_entrees().clear()

    assert journal.lister_entrees() == [tache]
