"""Tests de la classe Journal."""

from datetime import date, datetime, time, timedelta

import pytest

from bullet_journal.entree import Signifiant
from bullet_journal.evenement import Evenement
from bullet_journal.exceptions import (
    DateInvalideError,
    EntreeIntrouvableError,
    TransitionInterditeError,
)
from bullet_journal.journal import Journal
from bullet_journal.note import Note
from bullet_journal.tache import StatutTache, Tache

LUNDI = date(2026, 12, 14)
MARDI = date(2026, 12, 15)
MERCREDI = date(2026, 12, 16)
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


@pytest.mark.parametrize(
    "methode",
    ["entrees_du_mois", "afficher_mois", "migrer_taches_du_mois"],
)
@pytest.mark.parametrize("annee, mois", [("2026", 12), (2026, "12")])
def test_annee_ou_mois_en_texte_refuse(
    journal: Journal, methode: str, annee: object, mois: object
) -> None:
    """Une année ou un mois écrits en texte donnent une erreur claire."""
    journal.ajouter_entree(Tache("Réviser", "Python", LUNDI))

    with pytest.raises(DateInvalideError):
        getattr(journal, methode)(annee, mois)


def test_migrer_entree(journal: Journal) -> None:
    """On peut migrer une tâche du journal grâce à son identifiant."""
    tache = Tache("Réviser", "Apprendre Python", LUNDI)
    journal.ajouter_entree(tache)

    assert journal.migrer_entree(tache.id, MARDI) is tache
    assert tache.statut == StatutTache.MIGREE
    assert tache.date_log == MARDI


@pytest.mark.parametrize(
    "entree",
    [
        Note("Une idée", date_log=LUNDI),
        Evenement("Réunion", "Groupe", NOEL, date_log=LUNDI),
    ],
)
def test_migrer_une_note_ou_un_evenement_refuse(
    journal: Journal, entree: Note | Evenement
) -> None:
    """Seules les tâches se migrent : l'entrée ne bouge pas."""
    journal.ajouter_entree(entree)

    with pytest.raises(TransitionInterditeError):
        journal.migrer_entree(entree.id, MARDI)

    assert entree.date_log == LUNDI


def test_migrer_taches_du_jour(journal: Journal) -> None:
    """Seules les tâches en cours de ce jour sont migrées."""
    a_faire = Tache("Réviser", "Apprendre Python", LUNDI)
    deja_migree = Tache("Courses", "Pain", date(2026, 12, 13))
    deja_migree.migrer(LUNDI)
    terminee = Tache("Ménage", "Cuisine", LUNDI)
    terminee.terminer()
    abandonnee = Tache("Sport", "Courir", LUNDI)
    abandonnee.abandonner()
    autre_jour = Tache("Lire", "Un livre", date(2026, 12, 10))
    idee = Note("Une idée", date_log=LUNDI)
    reunion = Evenement("Réunion", "Groupe", NOEL, date_log=LUNDI)
    for entree in (
        a_faire, deja_migree, terminee, abandonnee, autre_jour, idee, reunion
    ):
        journal.ajouter_entree(entree)

    migrees = journal.migrer_taches_du_jour(LUNDI, MARDI)

    assert migrees == [a_faire, deja_migree]
    assert journal.entrees_du_jour(MARDI) == [a_faire, deja_migree]
    restees = [terminee, abandonnee, idee, reunion]
    assert journal.entrees_du_jour(LUNDI) == restees
    assert autre_jour.date_log == date(2026, 12, 10)


def test_migrer_un_jour_sans_tache(journal: Journal) -> None:
    """Un jour sans tâche en cours ne migre rien."""
    journal.ajouter_entree(Note("Une idée", date_log=LUNDI))

    assert journal.migrer_taches_du_jour(LUNDI, MARDI) == []


@pytest.mark.parametrize("nouveau_jour", [LUNDI, date(2026, 12, 13)])
def test_migrer_vers_le_meme_jour_ou_avant_refuse(
    journal: Journal, nouveau_jour: date
) -> None:
    """Le nouveau jour doit être après l'ancien : aucune tâche ne bouge."""
    tache = Tache("Réviser", "Apprendre Python", LUNDI)
    journal.ajouter_entree(tache)

    with pytest.raises(DateInvalideError):
        journal.migrer_taches_du_jour(LUNDI, nouveau_jour)

    assert tache.date_log == LUNDI
    assert tache.statut == StatutTache.A_FAIRE


@pytest.mark.parametrize("valeur", ["2026-12-15", datetime(2026, 12, 15)])
def test_migrer_vers_un_jour_invalide_refuse(
    journal: Journal, valeur: object
) -> None:
    """Le nouveau jour doit être une vraie date."""
    with pytest.raises(DateInvalideError):
        journal.migrer_taches_du_jour(LUNDI, valeur)


def test_migrer_taches_du_mois(journal: Journal) -> None:
    """Les tâches en cours du mois passent au 1er du mois suivant."""
    debut = Tache("Réviser", "Apprendre Python", date(2026, 11, 3))
    fin = Tache("Courses", "Pain", date(2026, 11, 30))
    terminee = Tache("Ménage", "Cuisine", date(2026, 11, 5))
    terminee.terminer()
    decembre = Tache("Cadeaux", "Pour Noël", LUNDI)
    for entree in (debut, fin, terminee, decembre):
        journal.ajouter_entree(entree)

    migrees = journal.migrer_taches_du_mois(2026, 11)

    assert migrees == [debut, fin]
    assert debut.date_log == fin.date_log == date(2026, 12, 1)
    assert terminee.date_log == date(2026, 11, 5)
    assert decembre.date_log == LUNDI


def test_migrer_decembre_passe_a_janvier(journal: Journal) -> None:
    """Après décembre vient janvier de l'année suivante."""
    tache = Tache("Réviser", "Apprendre Python", LUNDI)
    journal.ajouter_entree(tache)

    journal.migrer_taches_du_mois(2026, 12)

    assert tache.date_log == date(2027, 1, 1)


@pytest.mark.parametrize("mois", [0, 13])
def test_migrer_un_mois_invalide_refuse(journal: Journal, mois: int) -> None:
    """Un mois doit être entre 1 et 12."""
    with pytest.raises(DateInvalideError):
        journal.migrer_taches_du_mois(2026, mois)


def test_afficher_jour(journal: Journal) -> None:
    """Le Daily Log montre la date, puis une ligne par entrée du jour."""
    reviser = Tache("Réviser", "Python", MERCREDI, Signifiant.PRIORITE)
    courses = Tache("Faire les courses", "Pain", MERCREDI)
    courses.terminer()
    reunion = Evenement("Réunion", "Groupe", NOEL, time(14, 30), MERCREDI)
    idee = Note("Une idée", date_log=MERCREDI, signifiant=Signifiant.IDEE)
    for entree in (reviser, courses, reunion, idee, Tache("Lire", "", LUNDI)):
        journal.ajouter_entree(entree)

    assert journal.afficher_jour(MERCREDI) == (
        "16/12/2026\n"
        "* • Réviser\n"
        "× Faire les courses\n"
        "○ Réunion (25/12/2026 à 14h30)\n"
        "! – Une idée"
    )


def test_afficher_jour_tache_abandonnee_barree(journal: Journal) -> None:
    """Une tâche abandonnée apparaît barrée dans le Daily Log."""
    tache = Tache("Sport", "Courir", LUNDI)
    tache.abandonner()
    journal.ajouter_entree(tache)

    assert journal.afficher_jour(LUNDI) == "14/12/2026\n\033[9mSport\033[0m"


def test_afficher_jour_vide(journal: Journal) -> None:
    """Un jour où rien n'est noté le dit clairement."""
    assert journal.afficher_jour(LUNDI) == "14/12/2026\n(rien de noté)"


def test_afficher_jour_invalide_refuse(journal: Journal) -> None:
    """Le jour doit être une vraie date."""
    with pytest.raises(DateInvalideError):
        journal.afficher_jour("2026-12-14")


def test_afficher_mois(journal: Journal) -> None:
    """Le Monthly Log montre le mois, puis chaque jour noté, dans l'ordre."""
    noel = Tache("Cadeaux", "Pour Noël", date(2026, 12, 24))
    lundi = Tache("Réviser", "Python", LUNDI)
    idee = Note("Une idée", date_log=LUNDI)
    janvier = Tache("Soldes", "Vêtements", date(2027, 1, 10))
    for entree in (noel, lundi, idee, janvier):
        journal.ajouter_entree(entree)

    assert journal.afficher_mois(2026, 12) == (
        "Décembre 2026\n"
        "\n"
        "14/12/2026\n"
        "• Réviser\n"
        "– Une idée\n"
        "\n"
        "24/12/2026\n"
        "• Cadeaux"
    )


def test_afficher_mois_vide(journal: Journal) -> None:
    """Un mois où rien n'est noté le dit clairement."""
    assert journal.afficher_mois(2027, 2) == "Février 2027\n(rien de noté)"


@pytest.mark.parametrize("mois", [0, 13])
def test_afficher_mois_invalide_refuse(journal: Journal, mois: int) -> None:
    """Un mois doit être entre 1 et 12."""
    with pytest.raises(DateInvalideError):
        journal.afficher_mois(2026, mois)
