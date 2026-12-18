"""Les tâches du journal et leurs statuts."""

import logging
from datetime import date
from enum import Enum

from .entree import Entree, Signifiant, valider_date
from .exceptions import DateInvalideError, TransitionInterditeError

logger = logging.getLogger(__name__)


class StatutTache(Enum):
    """Les cinq statuts possibles d'une tâche."""

    A_FAIRE = "à faire"
    TERMINEE = "terminée"
    MIGREE = "migrée"
    PLANIFIEE = "planifiée"
    ABANDONNEE = "abandonnée"


class Tache(Entree):
    """Une chose à faire."""

    def __init__(
        self,
        nom: str,
        description: str,
        date_log: date | None = None,
        signifiant: Signifiant | None = None,
    ) -> None:
        """Crée une tâche avec le statut « à faire »."""
        super().__init__(nom, description, date_log, signifiant=signifiant)
        self._statut: StatutTache = StatutTache.A_FAIRE

    @property
    def statut(self) -> StatutTache:
        """Statut actuel, modifiable seulement par les méthodes ci-dessous."""
        return self._statut

    @property
    def est_en_cours(self) -> bool:
        """Indique si la tâche n'est ni terminée ni abandonnée."""
        return self._statut not in (
            StatutTache.TERMINEE,
            StatutTache.ABANDONNEE,
        )

    @property
    def symbole(self) -> str:
        """Renvoie le symbole correspondant au statut de la tâche."""
        symboles = {
            StatutTache.A_FAIRE: "•",
            StatutTache.TERMINEE: "×",
            StatutTache.MIGREE: ">",
            StatutTache.PLANIFIEE: "<",
            StatutTache.ABANDONNEE: "",
        }
        return symboles[self._statut]

    def terminer(self) -> None:
        """Marque la tâche comme terminée."""
        self._verifier_en_cours()
        self._statut = StatutTache.TERMINEE
        logger.info(f"Tâche terminée : « {self.nom} »")

    def abandonner(self) -> None:
        """Marque la tâche comme abandonnée."""
        self._verifier_en_cours()
        self._statut = StatutTache.ABANDONNEE
        logger.info(f"Tâche abandonnée : « {self.nom} »")

    def migrer(self, nouvelle_date: date) -> None:
        """Reporte la tâche à un autre jour."""
        self._deplacer(nouvelle_date, StatutTache.MIGREE)

    def planifier(self, nouvelle_date: date) -> None:
        """Prévoit la tâche pour plus tard, dans les mois à venir."""
        self._deplacer(nouvelle_date, StatutTache.PLANIFIEE)

    def _deplacer(self, nouvelle_date: date, statut: StatutTache) -> None:
        """Change la date et le statut de la tâche."""
        self._verifier_en_cours()
        if valider_date(nouvelle_date) <= self.date_log:
            raise DateInvalideError(
                "La nouvelle date doit être après la date actuelle de la tâche"
            )
        self.date_log = nouvelle_date
        self._statut = statut
        # migrer() et planifier() passent toutes les deux par ici.
        logger.info(
            f"Tâche {statut.value} : « {self.nom} » "
            f"au {nouvelle_date.strftime('%d/%m/%Y')}"
        )

    def _verifier_en_cours(self) -> None:
        """Lève une erreur si la tâche est déjà terminée ou abandonnée."""
        if not self.est_en_cours:
            raise TransitionInterditeError(
                f"La tâche « {self.nom} » est déjà {self._statut.value}"
            )

    def __str__(self) -> str:
        """Renvoie le texte à afficher pour cette tâche."""
        return f"Tâche : {self.nom} - {self.description} ({self.statut.value})"

    def ligne(self) -> str:
        """Renvoie la ligne de la tâche avec son symbole et son signifiant."""
        if self.statut == StatutTache.ABANDONNEE:
            # Une tâche abandonnée n'a pas de symbole : son nom est barré.
            # \033[9m commence le texte barré dans le terminal, \033[0m
            # le termine.
            return f"{self._prefixe()}\033[9m{self.nom}\033[0m"
        return super().ligne()
