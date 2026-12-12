# Bibliothèque Python de Bullet Journal

Projet de groupe de Yanis, Adam et Naïm.

Un bullet journal est un carnet où l'on note ses tâches, ses événements et ses idées. Notre but est d'en faire une version en Python. Pour l'instant, tout reste en mémoire : quand le programme s'arrête, rien n'est sauvegardé.

On code chacun notre tour. Si tu reprends le projet, lis dans cet ordre :

1. [Où en est le projet](#où-en-est-le-projet) : ce qui est fait et ce qui ne l'est pas.
2. La dernière séance du [journal de bord](#journal-de-bord) : ce qui vient de changer.
3. [À faire maintenant](#à-faire-maintenant--finir-le-niveau-1) : ton travail, avec le résultat attendu.

Quand tu as fini, ajoute ta séance dans le journal de bord et mets à jour les listes.

## Où en est le projet

Le sujet est découpé en niveaux. On finit le niveau 1, puis on passe au niveau 2.

| Partie du niveau 1 | État |
| --- | --- |
| Structure du projet et outils | Fait |
| Tâches : créer, terminer, abandonner, reporter, planifier | Fait |
| Journal : ajouter, retrouver, supprimer, lister les tâches en cours | Fait |
| Nos propres erreurs | Fait |
| Tests des tâches et du journal | Fait |
| Événements et notes | Commencé : une première version simple existe, sans tests |
| Logs | À faire |
| Vérification automatique sur GitHub (CI) | À faire |
| Documentation | Commencée : ce README |

## Ce qui existe déjà

Une **classe** est un modèle qui sert à créer des objets. Par exemple, la classe `Tache` permet de créer autant de tâches qu'on veut.

| Fichier | Classe | Rôle |
| --- | --- | --- |
| `bullet_journal/entree.py` | `Entree` | La base commune : donne à chaque entrée un nom, une description, un identifiant unique, une date de création et la date du jour où elle est rangée. |
| `bullet_journal/tache.py` | `Tache` | Une chose à faire. On peut la terminer, l'abandonner, la reporter ou la planifier. Le fichier contient aussi `StatutTache`, la liste des cinq statuts possibles. |
| `bullet_journal/evenement.py` | `Evenement` | Quelque chose de prévu à une date, comme une réunion. |
| `bullet_journal/note.py` | `Note` | Un simple texte à retenir. |
| `bullet_journal/journal.py` | `Journal` | Le carnet : on y ajoute des entrées, on peut les retrouver, les supprimer, et lister les tâches en cours. |
| `bullet_journal/exceptions.py` | cinq erreurs | Nos propres erreurs, par exemple `NomVideError` quand un nom est vide. |
| `bullet_journal/__init__.py` | aucune | Presque vide, c'est normal : il indique à Python que le dossier est un paquet, c'est-à-dire un dossier de code qu'on peut importer. |
| `main.py` | aucune | Une démonstration qui crée des entrées et les affiche. |
| `tests/` | aucune | Nos tests : `test_tache.py` pour les tâches, `test_journal.py` pour le journal. |
| `requirements.txt` | aucune | La liste des outils à installer. |

`Tache`, `Evenement` et `Note` **héritent** de `Entree` : elles récupèrent automatiquement ce qu'elle contient, sans recopier le code.

## Lancer le projet

Il faut Python 3.11 ou plus récent. Toutes les commandes se tapent dans un terminal ouvert dans le dossier du projet.

### 1. Installer les outils (une seule fois)

Sur Windows (PowerShell) :

```powershell
python -m venv .venv
.venv\Scripts\activate
python -m pip install -r requirements.txt
```

Sur Mac :

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

La première ligne crée un **environnement virtuel** : un dossier `.venv` qui contient les outils de ce projet, séparés du reste de l'ordinateur. La deuxième l'active. La troisième installe les outils.

À chaque nouveau terminal, refais seulement la deuxième ligne. Si `(.venv)` s'affiche au début de la ligne, c'est bon.

Si Windows refuse d'activer l'environnement (message rouge), tape cette commande, puis réessaie. Elle ne vaut que pour le terminal ouvert :

```powershell
Set-ExecutionPolicy -Scope Process RemoteSigned
```

### 2. Lancer la démonstration

```bash
python main.py
```

### 3. Lancer les tests et les vérifications

```bash
python -m pytest
python -m flake8 bullet_journal tests main.py
python -m pydocstyle --convention=google bullet_journal main.py
```

- **pytest** lance tous nos tests. `25 passed` veut dire que les 25 tests sont réussis. S'il affiche `failed`, quelque chose est cassé, et il indique où.
- **flake8** vérifie que le code est bien présenté (espaces, lignes vides...).
- **pydocstyle** vérifie les **docstrings**, les petits textes qui expliquent à quoi sert une classe ou une fonction.

Si flake8 et pydocstyle n'affichent rien, tout est bon. Aujourd'hui, il reste des choses à corriger dans `evenement.py` et `note.py` : le code marche quand même.

## Journal de bord

La séance la plus récente est en bas.

### 5 décembre – Adam

**Ce qui a été ajouté**

- **La structure du projet** : le dossier `bullet_journal` pour le code, `tests` pour les tests, et `.gitignore`, qui liste les fichiers à ne pas envoyer sur GitHub.
- **`Entree`** : la base commune à tout ce qu'on écrit dans le journal.
- **`Tache`, `Evenement` et `Note`** : les trois sortes d'entrées. Une tâche avait alors trois statuts : `active`, `terminee` ou `abandonnee`.
- **`Journal`** : le carnet qui range les entrées dans une liste. Si on essaie d'y ajouter autre chose qu'une entrée, il affiche une erreur.
- **`main.py`** : une démonstration qui crée une tâche, un événement et une note, puis les ajoute au journal et les affiche.

**À quoi ça sert**

C'est le cœur du projet : on peut déjà créer des entrées et les ranger dans un journal.

**Ce qui restait à faire à la fin de cette séance** (c'est fait depuis, voir le 12 décembre)

- `exceptions.py` était vide.
- Le dossier `tests` ne contenait aucun test. On vérifiait le résultat à l'œil avec `main.py`.

**Prochaine étape** : installer les outils pour tester et vérifier le code.

### 12 décembre – Yanis

**1. Les outils et le README**

- `requirements.txt` est la liste des outils du projet, avec leur version. C'est comme une liste de courses : une seule commande installe tout, et on a tous les trois les mêmes versions.
- Les trois outils sont pytest, flake8 et pydocstyle (expliqués plus haut).
- Ce README sert à comprendre où en est le projet avant de reprendre.

**2. Nos propres erreurs (`exceptions.py`)**

Quand quelque chose ne va pas, le programme s'arrête avec un message clair au lieu de continuer avec des données fausses.

| Erreur | Quand elle arrive |
| --- | --- |
| `NomVideError` | On crée une entrée sans nom. |
| `DateInvalideError` | La date est un texte, ou on reporte une tâche au même jour ou avant. |
| `TransitionInterditeError` | On veut changer une tâche déjà terminée ou abandonnée. |
| `EntreeIntrouvableError` | L'identifiant demandé n'est pas dans le journal. |

Elles héritent toutes de `BulletJournalError`, la cinquième, ce qui permet de les attraper toutes d'un coup.

**3. Les tâches (`tache.py`)**

Une tâche a maintenant cinq statuts possibles :

| Statut | Sens | Comment y arriver |
| --- | --- | --- |
| à faire | Le statut de départ | Créer la tâche |
| terminée | C'est fait | `tache.terminer()` |
| migrée | Reportée à un autre jour | `tache.migrer(nouvelle_date)` |
| planifiée | Prévue pour plus tard | `tache.planifier(nouvelle_date)` |
| abandonnée | Elle ne sert plus à rien | `tache.abandonner()` |

Une tâche à faire, migrée ou planifiée est « en cours » : il faut encore la faire. Une tâche terminée ou abandonnée ne peut plus changer.

**4. Le journal (`journal.py`)**

On peut maintenant retrouver une entrée, la supprimer et lister les tâches en cours. On utilise son identifiant (`id`) et non son nom, car deux tâches peuvent avoir le même nom.

**Un exemple complet**

```python
from datetime import date

from bullet_journal.journal import Journal
from bullet_journal.tache import Tache

journal = Journal()
tache = Tache("Réviser", "Apprendre Python", date(2026, 12, 14))
journal.ajouter_entree(tache)

tache.migrer(date(2026, 12, 15))      # reportée au lendemain
for en_cours in journal.lister_taches_en_cours():
    print(en_cours)                   # affiche la tâche, « migrée »
tache.terminer()                      # elle n'est plus en cours
journal.supprimer_entree(tache.id)    # elle n'est plus dans le journal
```

**5. Les tests (dossier `tests`)**

Un test est un petit programme qui vérifie que le code fait bien ce qu'on veut. Il y en a 25, pour les tâches et le journal. On les garde, et on en ajoute à chaque nouveauté : en les relançant tous, on voit tout de suite si un changement a cassé quelque chose.

**Ce qui a changé dans le code d'Adam**

| Avant | Maintenant | Pourquoi |
| --- | --- | --- |
| `nom` et `description` étaient dans `Tache` et `Evenement` | Ils sont dans `Entree` | Toutes les entrées en ont besoin : on l'écrit une seule fois. |
| Le statut était un texte : `"active"` | C'est un choix dans une liste : `StatutTache.A_FAIRE` | Une faute de frappe est signalée tout de suite. |
| On pouvait écrire `tache.statut = ...` | Il faut passer par `terminer()`, `migrer()`... | Les règles sont toujours vérifiées. |
| `journal.entrees` | `journal.lister_entrees()` | Le contenu du journal ne peut pas être modifié par erreur. |
| On pouvait créer une `Entree` toute seule | On crée une `Tache`, un `Evenement` ou une `Note` | `Entree` n'est qu'un modèle commun. |

`evenement.py` et `note.py` ont seulement été adaptés à ces changements. Il reste à les compléter.

**Prochaine étape** : la partie ci-dessous.

## À faire maintenant : finir le niveau 1

**Avant de commencer**

- Pars de la dernière version des fichiers sur GitHub.
- Garde le même style que `tache.py` : noms en français, types (`nom: str`) et docstrings partout.
- Les 25 tests actuels doivent continuer à réussir. Par exemple, `Note("Une idée")` doit toujours marcher avec un seul texte.

### 1. Les événements (`bullet_journal/evenement.py`)

- `date_evenement` doit être une vraie date, comme `date(2026, 12, 25)`, et non un texte. Utiliser `valider_date`, qui existe déjà dans `entree.py`.
- Ajouter une heure facultative (`heure: time | None = None`).
- Permettre de choisir `date_log`, comme dans `Tache`. Attention : `date_log` est le jour où on écrit l'événement dans le journal, `date_evenement` est le jour où il a lieu.
- Afficher la date, et l'heure si elle existe.
- Dans `main.py`, la date de la réunion est encore un texte : la remplacer par une vraie date.
- Ajouter les types et les docstrings.
- Écrire `tests/test_evenement.py` : avec heure, sans heure, date invalide, nom vide.

**Résultat attendu** : `Evenement("Réunion", "Avec le groupe", date(2026, 12, 25), time(14, 30))` crée un événement qui affiche sa date et son heure. Avec `"2026-12-25"` (un texte), on obtient `DateInvalideError`.

### 2. Les notes (`bullet_journal/note.py`)

- Permettre d'ajouter une description facultative et de choisir `date_log`, comme dans `Tache`.
- Ajouter les types et les docstrings.
- Écrire `tests/test_note.py` : note simple, note avec description, note vide.

**Résultat attendu** : `Note("Une idée")` marche toujours, et `Note("")` donne `NomVideError`. À partir d'ici, flake8 et pydocstyle n'affichent plus rien.

### 3. Les logs

Les logs sont des fichiers où le programme note ce qu'il fait. Si quelque chose ne marche pas, on les lit pour comprendre.

- Créer `bullet_journal/logs.py`, avec une fonction `configurer_logs()` qui utilise le module `logging` de Python. `main.py` l'appelle au début.
- Elle crée deux fichiers : `logs/debug.log` pour tout, et `logs/erreurs.log` seulement pour les erreurs (`ERROR` et `CRITICAL`).
- Noter les actions : ajouter, supprimer, terminer, migrer, planifier, abandonner. Noter aussi les erreurs.
- Les envoyer sur GitHub avec le reste : le sujet demande de rendre les fichiers de logs.

**Résultat attendu** : après `python main.py`, les actions sont dans `logs/debug.log`, et l'erreur de la démonstration est dans les deux fichiers.

### 4. La vérification automatique (CI)

La CI est un robot de GitHub : à chaque envoi de code, il lance les tests et les vérifications à notre place.

- Créer `.github/workflows/ci.yml`. À chaque envoi (`push`), il installe `requirements.txt` avec Python 3.11, puis lance les trois commandes de la partie « Lancer les tests et les vérifications ».

**Résultat attendu** : une coche verte dans l'onglet **Actions** de GitHub. Une croix rouge veut dire qu'il y a quelque chose à corriger : cliquer dessus pour voir quoi.

### 5. La documentation

- Ajouter dans ce README une partie « Utiliser la bibliothèque », avec un petit exemple pour chaque action : tâche, événement, note et journal.
- Mettre à jour les tableaux du début et ajouter ta séance dans le journal de bord.

**Résultat attendu** : quelqu'un qui ne connaît pas le projet peut l'utiliser en lisant seulement le README.

### Le niveau 1 est fini quand

- tous les tests réussissent, les anciens et les nouveaux ;
- flake8 et pydocstyle n'affichent rien ;
- `python main.py` marche et remplit les logs ;
- la coche est verte sur GitHub ;
- ce README est à jour.

## À faire ensuite : le niveau 2

À commencer seulement quand le niveau 1 est fini.

- **Ranger par jour et par mois** : afficher le journal d'un jour (Daily Log) ou d'un mois (Monthly Log). Chaque entrée a déjà une `date_log` pour ça.
- **Reporter toutes les tâches en cours** d'un jour à un autre, ou d'un mois au suivant. `migrer()` le fait déjà pour une seule tâche.
- **Ajouter des marques** (les « signifiants ») : `*` pour une priorité, `!` pour une idée.
- **Afficher avec les symboles du Bullet Journal** :

| Symbole | Sens |
| --- | --- |
| `•` | Tâche à faire |
| `×` | Tâche terminée |
| `>` | Tâche migrée |
| `<` | Tâche planifiée |
| ~~texte barré~~ | Tâche abandonnée |
| `○` | Événement |
| `–` | Note |

- **Écrire les tests** de tout ça, surtout du report des tâches.

Pour le niveau 3, on décidera ensemble à la fin. Avant de rendre le projet, il faudra aussi rendre le dépôt GitHub public.
