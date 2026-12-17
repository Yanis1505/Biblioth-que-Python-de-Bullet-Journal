"""Tests de la classe Journal."""

from datetime import date, datetime, timedelta

import pytest

from bullet_journal.evenement import Evenement
from bullet_journal.exceptions import DateInvalideError, EntreeIntrouvableError
from bullet_journal.journal import Journal
from bullet_journal.note import Note
from bullet_journal.tache import Tache

LUNDI = date(2026, 12, 14)
MARDI = date(2026, 12, 15)
NOEL = date(2026, 12, 25)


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


def test_entrees_du_jour(journal: Journal) -> None:
    """Le Daily Log contient les trois sortes d'entrées de ce jour, seules."""
    tache = Tache("Réviser", "Apprendre Python", LUNDI)
    reunion = Evenement("Réunion", "Groupe", NOEL, date_log=LUNDI)
    idee = Note("Une idée", date_log=LUNDI)
    for entree in (tache, Tache("Courses", "Pain", MARDI), reunion, idee):
        journal.ajouter_entree(entree)

    assert journal.entrees_du_jour(LUNDI) == [tache, reunion, idee]


def test_jour_sans_entree_est_vide(journal: Journal, tache: Tache) -> None:
    """Un jour où rien n'est noté donne une liste vide."""
    journal.ajouter_entree(tache)

    assert journal.entrees_du_jour(date(2000, 1, 1)) == []


def test_tache_migree_change_de_jour(journal: Journal) -> None:
    """Une tâche migrée quitte son ancien jour et arrive dans le nouveau."""
    tache = Tache("Réviser", "Apprendre Python", LUNDI)
    journal.ajouter_entree(tache)

    tache.migrer(MARDI)

    assert journal.entrees_du_jour(LUNDI) == []
    assert journal.entrees_du_jour(MARDI) == [tache]


@pytest.mark.parametrize("valeur", ["2026-12-14", datetime(2026, 12, 14)])
def test_jour_invalide_refuse(journal: Journal, valeur: object) -> None:
    """Un texte ou un datetime ne sont pas acceptés comme jour."""
    with pytest.raises(DateInvalideError):
        journal.entrees_du_jour(valeur)


def test_entrees_du_mois(journal: Journal) -> None:
    """Le Monthly Log contient les entrées du mois, rangées par jour."""
    noel = Tache("Cadeaux", "Pour Noël", date(2026, 12, 24))
    lundi = Tache("Réviser", "Apprendre Python", LUNDI)
    janvier = Tache("Soldes", "Vêtements", date(2027, 1, 10))
    an_dernier = Tache("Ancienne", "Même mois, autre année", date(2025, 12, 1))
    for entree in (noel, lundi, janvier, an_dernier):
        journal.ajouter_entree(entree)

    assert journal.entrees_du_mois(2026, 12) == [lundi, noel]


@pytest.mark.parametrize("mois", [0, 13])
def test_mois_invalide_refuse(journal: Journal, mois: int) -> None:
    """Un mois doit être entre 1 et 12."""
    with pytest.raises(DateInvalideError):
        journal.entrees_du_mois(2026, mois)
