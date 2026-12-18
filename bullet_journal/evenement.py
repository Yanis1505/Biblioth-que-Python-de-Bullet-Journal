"""Les événements du journal : ce qui est prévu à une date précise."""

from datetime import date, time

from .entree import Entree, Signifiant, valider_date
from .exceptions import DateInvalideError


class Evenement(Entree):
    """Quelque chose de prévu à une date précise, comme une réunion.

    Attention à ne pas confondre les deux dates : date_evenement est le jour
    où l'événement a lieu, date_log est le jour où on l'écrit dans le journal.
    """

    def __init__(
        self,
        nom: str,
        description: str,
        date_evenement: date,
        heure: time | None = None,
        date_log: date | None = None,
        signifiant: Signifiant | None = None,
    ) -> None:
        """Crée un événement à la date donnée, avec ou sans heure."""
        super().__init__(nom, description, date_log, signifiant=signifiant)
        # valider_date refuse un texte comme "2026-12-25" : on veut une
        # vraie date, pour pouvoir plus tard trier et comparer les jours.
        self.date_evenement: date = valider_date(date_evenement)
        if heure is not None and not isinstance(heure, time):
            raise DateInvalideError(
                "L'heure doit être de type time, par exemple time(14, 30)"
            )
        self.heure: time | None = heure

    @property
    def symbole(self) -> str:
        """Renvoie le symbole associé à un événement."""
        return "○"

    def ligne(self) -> str:
        """Renvoie la ligne du log, avec la date et l'heure éventuelle."""
        return f"{super().ligne()} ({self._quand()})"

    def _quand(self) -> str:
        """Renvoie la date de l'événement, et son heure si elle existe."""
        quand = self.date_evenement.strftime("%d/%m/%Y")
        if self.heure is not None:
            quand += self.heure.strftime(" à %Hh%M")
        return quand

    def __str__(self) -> str:
        """Renvoie le texte à afficher, avec la date et l'heure éventuelle."""
        return f"Événement : {self.nom} - {self.description} ({self._quand()})"
