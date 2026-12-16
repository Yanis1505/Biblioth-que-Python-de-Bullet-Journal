"""Tests de la configuration des logs."""

import logging
from collections.abc import Iterator
from pathlib import Path

import pytest

from bullet_journal.logs import configurer_logs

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
