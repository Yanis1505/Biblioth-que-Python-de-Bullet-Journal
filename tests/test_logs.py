"""Tests de la configuration des logs."""

import logging
from collections.abc import Iterator
from datetime import date
from pathlib import Path

import pytest

from bullet_journal.exceptions import (
    EntreeIntrouvableError,
    TransitionInterditeError,
)
from bullet_journal.journal import Journal
from bullet_journal.logs import configurer_logs
from bullet_journal.tache import Tache

LOGGER = logging.getLogger("bullet_journal.essai")


@pytest.fixture
def dossier(tmp_path: Path) -> Iterator[Path]:
    """Écrit les logs dans un dossier temporaire, puis remet tout en place."""
    principal = logging.getLogger("bullet_journal")
    avant = list(principal.handlers)

    configurer_logs(tmp_path / "logs")
    yield tmp_path / "logs"

    # On ferme les fichiers pour que les autres tests n'écrivent pas dedans.
    for handler in principal.handlers:
        handler.close()
    principal.handlers = avant


def lire(fichier: Path) -> str:
    """Renvoie le contenu d'un fichier de log."""
    return fichier.read_text(encoding="utf-8")


def test_les_deux_fichiers_sont_crees(dossier: Path) -> None:
    """Le dossier et les deux fichiers de log existent."""
    assert (dossier / "debug.log").exists()
    assert (dossier / "erreurs.log").exists()


def test_une_action_va_seulement_dans_debug(dossier: Path) -> None:
    """Un message ordinaire n'est pas une erreur."""
    LOGGER.info("Tâche terminée")

    assert "INFO" in lire(dossier / "debug.log")
    assert "Tâche terminée" in lire(dossier / "debug.log")
    assert lire(dossier / "erreurs.log") == ""


@pytest.mark.parametrize("niveau", [logging.ERROR, logging.CRITICAL])
def test_une_erreur_va_dans_les_deux_fichiers(
    dossier: Path, niveau: int
) -> None:
    """Les erreurs sont aussi notées dans le fichier des erreurs."""
    LOGGER.log(niveau, "Entrée introuvable")

    assert "Entrée introuvable" in lire(dossier / "debug.log")
    assert "Entrée introuvable" in lire(dossier / "erreurs.log")


def test_configurer_deux_fois_n_ecrit_pas_en_double(dossier: Path) -> None:
    """Appeler configurer_logs une deuxième fois ne double pas les lignes."""
    configurer_logs(dossier)
    LOGGER.info("Une seule fois")

    assert lire(dossier / "debug.log").count("Une seule fois") == 1


def test_les_actions_sont_notees(dossier: Path) -> None:
    """Créer, ajouter, migrer, terminer et supprimer laissent une trace."""
    journal = Journal()
    tache = Tache("Réviser", "Apprendre Python", date(2026, 12, 14))
    journal.ajouter_entree(tache)
    tache.migrer(date(2026, 12, 15))
    tache.terminer()
    journal.supprimer_entree(tache.id)

    debug = lire(dossier / "debug.log")
    assert "Création : Tache « Réviser »" in debug
    assert "Ajout au journal" in debug
    assert "Tâche migrée : « Réviser » au 15/12/2026" in debug
    assert "Tâche terminée : « Réviser »" in debug
    assert "Suppression du journal" in debug
    assert lire(dossier / "erreurs.log") == ""


def test_les_erreurs_sont_notees(dossier: Path) -> None:
    """Nos erreurs sont notées dans les deux fichiers."""
    tache = Tache("Réviser", "Apprendre Python")
    tache.terminer()

    with pytest.raises(TransitionInterditeError):
        tache.abandonner()
    with pytest.raises(EntreeIntrouvableError):
        Journal().trouver_entree("inconnu")

    for fichier in ("debug.log", "erreurs.log"):
        assert "TransitionInterditeError" in lire(dossier / fichier)
        assert "EntreeIntrouvableError" in lire(dossier / fichier)


def test_ajouter_autre_chose_est_note(dossier: Path) -> None:
    """Le refus d'ajouter autre chose qu'une entrée est noté comme erreur."""
    with pytest.raises(TypeError):
        Journal().ajouter_entree("Réviser")

    assert "Ajout refusé" in lire(dossier / "erreurs.log")


def test_la_migration_de_toutes_les_taches_est_notee(dossier: Path) -> None:
    """La migration d'un jour ou d'un mois laisse un résumé dans les logs."""
    journal = Journal()
    journal.ajouter_entree(Tache("Réviser", "Python", date(2026, 12, 14)))

    journal.migrer_taches_du_jour(date(2026, 12, 14), date(2026, 12, 15))
    journal.migrer_taches_du_mois(2026, 12)

    debug = lire(dossier / "debug.log")
    assert "Migration du 14/12/2026 au 15/12/2026 : 1 tâche(s)" in debug
    assert "Migration du mois 12/2026 au 01/01/2027 : 1 tâche(s)" in debug
