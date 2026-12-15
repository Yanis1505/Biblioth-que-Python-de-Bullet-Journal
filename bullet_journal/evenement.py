"""Les événements du journal : ce qui est prévu à une date précise."""

from datetime import date

from .entree import Entree, valider_date


class Evenement(Entree):
    """Quelque chose de prévu à une date précise, comme une réunion."""

    def __init__(
        self,
        nom: str,
        description: str,
        date_evenement: date,
    ) -> None:
        """Crée un événement qui a lieu à la date donnée."""
        super().__init__(nom, description)
        # valider_date refuse un texte comme "2026-12-25" : on veut une
        # vraie date, pour pouvoir plus tard trier et comparer les jours.
        self.date_evenement: date = valider_date(date_evenement)

    def __str__(self) -> str:
        """Renvoie le texte à afficher pour cet événement."""
        return f"Événement : {self.nom} - {self.description}"
