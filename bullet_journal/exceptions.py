"""Les erreurs propres à notre bibliothèque."""


class BulletJournalError(Exception):
    """Erreur de base : toutes nos autres erreurs en héritent."""


class NomVideError(BulletJournalError):
    """Le nom d'une entrée est vide."""


class DateInvalideError(BulletJournalError):
    """La date donnée n'est pas correcte."""


class TransitionInterditeError(BulletJournalError):
    """Le changement de statut demandé n'est pas autorisé."""


class EntreeIntrouvableError(BulletJournalError):
    """Aucune entrée du journal n'a l'identifiant demandé."""
