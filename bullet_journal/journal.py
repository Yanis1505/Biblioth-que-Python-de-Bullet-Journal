"""Le journal, qui contient toutes les entrées."""

import logging
from datetime import date

from .entree import Entree, valider_date
from .exceptions import DateInvalideError, EntreeIntrouvableError
from .tache import Tache

logger = logging.getLogger(__name__)


class Journal:
    """Le carnet dans lequel on range les entrées."""

    def __init__(self) -> None:
        """Crée un journal vide."""
        # Un dictionnaire {identifiant: entrée} permet de retrouver une entrée
        # directement, même si deux entrées portent le même nom.
        self._entrees: dict[str, Entree] = {}

    def ajouter_entree(self, entree: Entree) -> None:
        """Ajoute une tâche, un événement ou une note au journal."""
        if not isinstance(entree, Entree):
            # TypeError n'est pas une de nos erreurs : on la note nous-mêmes.
            logger.error(f"Ajout refusé : {entree!r} n'est pas une entrée")
            raise TypeError("L'entrée doit être un objet de type Entree")

        self._entrees[entree.id] = entree
        logger.info(f"Ajout au journal : {entree}")

    def trouver_entree(self, identifiant: str) -> Entree:
        """Renvoie l'entrée qui a cet identifiant."""
        if identifiant not in self._entrees:
            raise EntreeIntrouvableError(
                f"Aucune entrée avec l'identifiant {identifiant}"
            )
        return self._entrees[identifiant]

    def supprimer_entree(self, identifiant: str) -> None:
        """Supprime du journal l'entrée qui a cet identifiant."""
        entree = self.trouver_entree(identifiant)
        del self._entrees[entree.id]
        logger.info(f"Suppression du journal : {entree}")

    def lister_entrees(self) -> list[Entree]:
        """Renvoie toutes les entrées, dans l'ordre d'ajout."""
        return list(self._entrees.values())

    def lister_taches_en_cours(self) -> list[Tache]:
        """Renvoie les tâches ni terminées ni abandonnées."""
        return [
            entree
            for entree in self._entrees.values()
            if isinstance(entree, Tache) and entree.est_en_cours
        ]

    def entrees_du_jour(self, jour: date) -> list[Entree]:
        """Renvoie les entrées rangées à ce jour (Daily Log)."""
        valider_date(jour)
        return [
            entree
            for entree in self._entrees.values()
            if entree.date_log == jour
        ]

    def entrees_du_mois(self, annee: int, mois: int) -> list[Entree]:
        """Renvoie les entrées rangées dans ce mois (Monthly Log)."""
        if not 1 <= mois <= 12:
            raise DateInvalideError("Le mois doit être entre 1 et 12")
        du_mois = [
            entree
            for entree in self._entrees.values()
            if entree.date_log.year == annee and entree.date_log.month == mois
        ]
        # Dans un mois, on range les entrées par jour. Le tri garde l'ordre
        # d'ajout pour les entrées d'un même jour.
        return sorted(du_mois, key=lambda entree: entree.date_log)
