"""Le journal, qui contient toutes les entrées."""

import logging
from collections.abc import Iterable
from datetime import date

from .entree import Entree, valider_date
from .exceptions import (
    DateInvalideError,
    EntreeIntrouvableError,
    TransitionInterditeError,
)
from .tache import Tache

logger = logging.getLogger(__name__)

NOMS_DES_MOIS = (
    "Janvier", "Février", "Mars", "Avril", "Mai", "Juin", "Juillet",
    "Août", "Septembre", "Octobre", "Novembre", "Décembre",
)
RIEN_DE_NOTE = "(rien de noté)"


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
        return self._garder_taches_en_cours(self._entrees.values())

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
        if not isinstance(annee, int) or not isinstance(mois, int):
            raise DateInvalideError(
                "L'année et le mois doivent être des nombres, "
                "par exemple 2026 et 12"
            )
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

    def migrer_entree(self, identifiant: str, nouvelle_date: date) -> Tache:
        """Migre une tâche du journal vers un autre jour.

        Seules les tâches se migrent : demander de migrer une note ou un
        événement est une transition interdite.
        """
        entree = self.trouver_entree(identifiant)
        if not isinstance(entree, Tache):
            raise TransitionInterditeError(
                f"Seules les tâches se migrent, pas « {entree.nom} »"
            )
        entree.migrer(nouvelle_date)
        return entree

    def migrer_taches_du_jour(
        self, jour: date, nouveau_jour: date
    ) -> list[Tache]:
        """Migre toutes les tâches en cours d'un jour vers un autre jour.

        Returns:
            Les tâches migrées. Les tâches terminées ou abandonnées, les
            événements et les notes restent à leur place.
        """
        valider_date(nouveau_jour)
        taches = self._garder_taches_en_cours(self.entrees_du_jour(jour))
        # On vérifie la date avant de toucher aux tâches : soit elles sont
        # toutes migrées, soit aucune.
        if nouveau_jour <= jour:
            raise DateInvalideError("Le nouveau jour doit être après l'ancien")
        for tache in taches:
            tache.migrer(nouveau_jour)
        logger.info(
            f"Migration du {jour.strftime('%d/%m/%Y')} au "
            f"{nouveau_jour.strftime('%d/%m/%Y')} : {len(taches)} tâche(s)"
        )
        return taches

    def migrer_taches_du_mois(self, annee: int, mois: int) -> list[Tache]:
        """Migre toutes les tâches en cours d'un mois au 1er du mois suivant.

        Returns:
            Les tâches migrées.
        """
        taches = self._garder_taches_en_cours(
            self.entrees_du_mois(annee, mois)
        )
        # Après décembre (12), on passe à janvier (1) de l'année suivante.
        if mois == 12:
            premier_jour_suivant = date(annee + 1, 1, 1)
        else:
            premier_jour_suivant = date(annee, mois + 1, 1)
        for tache in taches:
            tache.migrer(premier_jour_suivant)
        logger.info(
            f"Migration du mois {mois:02d}/{annee} au "
            f"{premier_jour_suivant.strftime('%d/%m/%Y')} : "
            f"{len(taches)} tâche(s)"
        )
        return taches

    @staticmethod
    def _garder_taches_en_cours(entrees: Iterable[Entree]) -> list[Tache]:
        """Garde seulement les tâches ni terminées ni abandonnées."""
        return [
            entree
            for entree in entrees
            if isinstance(entree, Tache) and entree.est_en_cours
        ]

    def afficher_jour(self, jour: date) -> str:
        """Renvoie le texte du Daily Log : la date, puis une ligne par entrée.

        Exemple::

            16/12/2026
            * • Réviser
            ○ Réunion (25/12/2026 à 14h30)
        """
        lignes = [entree.ligne() for entree in self.entrees_du_jour(jour)]
        if not lignes:
            lignes = [RIEN_DE_NOTE]
        return "\n".join([jour.strftime("%d/%m/%Y")] + lignes)

    def afficher_mois(self, annee: int, mois: int) -> str:
        """Renvoie le texte du Monthly Log : le mois, puis chaque jour noté."""
        entrees = self.entrees_du_mois(annee, mois)
        titre = f"{NOMS_DES_MOIS[mois - 1]} {annee}"
        if not entrees:
            return f"{titre}\n{RIEN_DE_NOTE}"
        # Les entrées sont déjà rangées par jour : on garde chaque jour une
        # seule fois, dans cet ordre, et on affiche son Daily Log.
        blocs = [titre]
        jours_deja_vus = []
        for entree in entrees:
            if entree.date_log not in jours_deja_vus:
                jours_deja_vus.append(entree.date_log)
                blocs.append(self.afficher_jour(entree.date_log))
        return "\n\n".join(blocs)
