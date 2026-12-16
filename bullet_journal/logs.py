"""Les logs : les fichiers où la bibliothèque note ce qu'elle fait."""

import logging
from pathlib import Path

FORMAT = "%(asctime)s - %(levelname)s - %(name)s - %(message)s"


def configurer_logs(dossier: str | Path = "logs") -> None:
    """Écrit les logs dans debug.log (tout) et erreurs.log (les erreurs).

    Args:
        dossier: Le dossier où créer les deux fichiers. Il est créé s'il
            n'existe pas encore.
    """
    dossier = Path(dossier)
    dossier.mkdir(parents=True, exist_ok=True)

    # Tous les fichiers de la bibliothèque écrivent dans des « loggers » dont
    # le nom commence par bullet_journal : régler celui-ci les règle tous.
    logger = logging.getLogger("bullet_journal")
    logger.setLevel(logging.DEBUG)

    # Si on appelle la fonction deux fois, chaque ligne ne doit pas être
    # écrite en double : on retire d'abord les anciens fichiers.
    for ancien in list(logger.handlers):
        ancien.close()
        logger.removeHandler(ancien)

    for nom_fichier, niveau in (
        ("debug.log", logging.DEBUG),
        ("erreurs.log", logging.ERROR),
    ):
        fichier = logging.FileHandler(dossier / nom_fichier, encoding="utf-8")
        fichier.setLevel(niveau)
        fichier.setFormatter(logging.Formatter(FORMAT))
        logger.addHandler(fichier)
