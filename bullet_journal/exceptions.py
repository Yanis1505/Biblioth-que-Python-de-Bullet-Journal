"""Les erreurs propres à notre bibliothèque."""

import logging

logger = logging.getLogger(__name__)


class BulletJournalError(Exception):
    """Erreur de base : toutes nos autres erreurs en héritent."""

    def __init__(self, message: str) -> None:
        """Crée l'erreur et la note dans les logs."""
        super().__init__(message)
        # Toutes nos erreurs passent par ici : en les notant à cet endroit,
        # on est sûr de n'en oublier aucune, sans le répéter avant chaque
        # raise.
        logger.error(f"{type(self).__name__} : {message}")


class NomVideError(BulletJournalError):
    """Le nom d'une entrée est vide."""


class DateInvalideError(BulletJournalError):
    """La date donnée n'est pas correcte."""


class TransitionInterditeError(BulletJournalError):
    """Le changement de statut demandé n'est pas autorisé."""


class EntreeIntrouvableError(BulletJournalError):
    """Aucune entrée du journal n'a l'identifiant demandé."""
