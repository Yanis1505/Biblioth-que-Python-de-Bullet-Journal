"""Le journal, qui contient toutes les entrées."""

from .entree import Entree
from .exceptions import EntreeIntrouvableError
from .tache import Tache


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
            raise TypeError("L'entrée doit être un objet de type Entree")

        self._entrees[entree.id] = entree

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
