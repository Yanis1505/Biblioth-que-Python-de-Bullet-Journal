# Bibliothèque Python de Bullet Journal

Projet de groupe de Yanis, Adam et Naim.

Un bullet journal est un carnet où l'on note ses tâches, ses événements et ses idées. Notre but est d'en faire une version en Python. Pour l'instant, tout reste en mémoire : quand le programme s'arrête, rien n'est sauvegardé.

On code chacun notre tour. Si tu reprends le projet, lis dans cet ordre :

1. [Où en est le projet](#où-en-est-le-projet) : ce qui est fait et ce qui ne l'est pas.
2. La dernière séance du [journal de bord](#journal-de-bord) : ce qui vient de changer.
3. [À faire maintenant](#à-faire-maintenant--rendre-le-projet) : ton travail, avec le résultat attendu.

Quand tu as fini, ajoute ta séance dans le journal de bord et mets à jour les listes.

## Où en est le projet

Le sujet est découpé en niveaux. Le niveau 1 est fini : on peut passer au niveau 2. Le projet est à rendre le **vendredi 18 décembre**.

| Partie du niveau 1 | État |
| --- | --- |
| Structure du projet et outils | Fait |
| Tâches : créer, terminer, abandonner, reporter, planifier | Fait |
| Journal : ajouter, retrouver, supprimer, lister les tâches en cours | Fait |
| Nos propres erreurs | Fait |
| Événements (avec date et heure facultative) et notes | Fait |
| Tests : tâches, journal, événements, notes et logs | Fait : 55 tests, tout le code est testé |
| Logs | Fait |
| Vérification automatique sur GitHub (CI) | Fait : coche verte |
| Documentation | Fait : ce README |

| Partie du niveau 2 | État |
| --- | --- |
| Ranger par jour et par mois (Daily Log, Monthly Log) | Fait |
| Reporter toutes les tâches en cours d'un jour ou d'un mois | À faire |
| Signifiants (`*` priorité, `!` idée) | Fait |
| Affichage avec les symboles du Bullet Journal | Fait |

## Ce qui existe déjà

Une **classe** est un modèle qui sert à créer des objets. Par exemple, la classe `Tache` permet de créer autant de tâches qu'on veut.

| Fichier | Classe | Rôle |
| --- | --- | --- |
| `bullet_journal/entree.py` | `Entree` | La base commune : donne à chaque entrée un nom, une description, un identifiant unique, une date de création et la date du jour où elle est rangée. |
| `bullet_journal/tache.py` | `Tache` | Une chose à faire. On peut la terminer, l'abandonner, la reporter ou la planifier. Le fichier contient aussi `StatutTache`, la liste des cinq statuts possibles. |
| `bullet_journal/evenement.py` | `Evenement` | Quelque chose de prévu à une date, comme une réunion, avec une heure facultative. |
| `bullet_journal/note.py` | `Note` | Un simple texte à retenir, avec une description facultative. |
| `bullet_journal/journal.py` | `Journal` | Le carnet : on y ajoute des entrées, on peut les retrouver, les supprimer, lister les tâches en cours, et lister les entrées d'un jour (Daily Log) ou d'un mois (Monthly Log). |
| `bullet_journal/exceptions.py` | cinq erreurs | Nos propres erreurs, par exemple `NomVideError` quand un nom est vide. Chaque erreur est notée dans les logs. |
| `bullet_journal/logs.py` | aucune | La fonction `configurer_logs()`, qui écrit les logs dans deux fichiers. |
| `bullet_journal/__init__.py` | aucune | Indique à Python que le dossier est un paquet, c'est-à-dire un dossier de code qu'on peut importer. Il empêche aussi la bibliothèque d'écrire des logs tant qu'on ne l'a pas demandé. |
| `main.py` | aucune | Une démonstration qui crée des entrées, les affiche, montre le Daily Log du jour et le Monthly Log du mois, et remplit les logs. |
| `tests/` | aucune | Nos tests : un fichier par partie (`test_tache.py`, `test_journal.py`, `test_evenement.py`, `test_note.py`, `test_logs.py`). |
| `logs/` | aucune | Les fichiers de logs produits par `python main.py` : `debug.log` (tout) et `erreurs.log` (les erreurs). Le sujet demande de les rendre. |
| `.github/workflows/ci.yml` | aucune | Les instructions du robot de GitHub qui vérifie le code à chaque envoi (la CI). |
| `requirements.txt` | aucune | La liste des outils à installer. |

`Tache`, `Evenement` et `Note` **héritent** de `Entree` : elles récupèrent automatiquement ce qu'elle contient, sans recopier le code.

## Lancer le projet

Il faut Python 3.11 ou plus récent. Toutes les commandes se tapent dans un terminal ouvert dans le dossier du projet.

Attention sur Mac : la commande `python3` lance souvent le Python 3.9 livré avec le Mac, trop ancien pour ce projet. Le code plante alors dès le début avec `TypeError: unsupported operand type(s) for |`. Utilise un des deux environnements ci-dessous, et tape `python` une fois l'environnement activé.

### 1. Installer les outils (une seule fois)

Il y a deux façons de faire. Choisis-en une.

**Avec Anaconda** (l'outil demandé par le sujet) :

```bash
conda create -n bujo python=3.11
conda activate bujo
python -m pip install -r requirements.txt
```

La première ligne crée un **environnement** appelé `bujo` : une boîte séparée du reste de l'ordinateur, avec Python 3.11. La deuxième y entre. La troisième y installe les outils du projet. Si l'environnement `bujo` existe déjà, saute la première ligne.

À chaque nouveau terminal, refais seulement `conda activate bujo`. Si `(bujo)` s'affiche au début de la ligne, c'est bon. Si le terminal répond `conda: command not found`, tape `conda init zsh` (sur Mac), puis ouvre un nouveau terminal.

**Avec venv** (inclus dans Python, si tu n'as pas Anaconda) :

Sur Windows (PowerShell) :

```powershell
python -m venv .venv
.venv\Scripts\activate
python -m pip install -r requirements.txt
```

Sur Mac (avec un Python 3.11 ou plus récent installé depuis python.org) :

```bash
python3.11 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

La première ligne crée un **environnement virtuel** : un dossier `.venv` qui contient les outils de ce projet, séparés du reste de l'ordinateur. La deuxième l'active. La troisième installe les outils.

À chaque nouveau terminal, refais seulement la deuxième ligne. Si `(.venv)` s'affiche au début de la ligne, c'est bon.

Si Windows refuse d'activer l'environnement (message rouge), tape cette commande, puis réessaie. Elle ne vaut que pour le terminal ouvert :

```powershell
Set-ExecutionPolicy -Scope Process RemoteSigned
```

Pour vérifier : `python --version` doit afficher 3.11 ou plus.

**Dans VS Code** : appuie sur Cmd + Shift + P (Ctrl + Shift + P sur Windows), tape **Python: Select Interpreter** et choisis `bujo` ou `.venv`. Sinon, VS Code peut souligner en rouge du code qui est correct.

### 2. Lancer la démonstration

```bash
python main.py
```

Elle affiche des entrées dans le terminal et écrit ce qu'elle fait dans `logs/debug.log`. L'erreur de la fin de la démonstration est aussi dans `logs/erreurs.log`. Chaque lancement **ajoute** des lignes à la fin des fichiers sans effacer les anciennes : c'est normal, les logs gardent l'historique.

### 3. Lancer les tests et les vérifications

```bash
python -m pytest
python -m flake8 bullet_journal tests main.py
python -m pydocstyle --convention=google bullet_journal main.py
```

- **pytest** lance tous nos tests. `63 passed` veut dire que les 63 tests sont réussis. S'il affiche `failed`, quelque chose est cassé, et il indique où.
- **flake8** vérifie que le code est bien présenté (espaces, lignes vides, lignes de 79 caractères au plus...). C'est la règle PEP 8 demandée par le sujet.
- **pydocstyle** vérifie les **docstrings**, les petits textes qui expliquent à quoi sert une classe ou une fonction.

Si flake8 et pydocstyle n'affichent rien, tout est bon.

Ces trois commandes sont aussi lancées automatiquement par GitHub à chaque envoi de code (voir la séance du 15 décembre). Le résultat s'affiche dans l'onglet **Actions** du dépôt, et dans la case **Checks** de chaque Pull Request.

## Utiliser la bibliothèque

Tous les exemples commencent par ces lignes :

```python
from datetime import date, time

from bullet_journal.evenement import Evenement
from bullet_journal.exceptions import BulletJournalError
from bullet_journal.journal import Journal
from bullet_journal.logs import configurer_logs
from bullet_journal.note import Note
from bullet_journal.tache import Tache

configurer_logs()   # facultatif : écrit ce qui se passe dans le dossier logs/
journal = Journal()
```

### Les tâches

```python
tache = Tache("Réviser", "Apprendre Python")              # notée aujourd'hui
autre = Tache("Courses", "Pain", date(2026, 12, 14))      # notée le 14
journal.ajouter_entree(tache)

tache.migrer(date(2026, 12, 20))      # reportée au 20 : statut « migrée »
tache.planifier(date(2027, 2, 1))     # prévue pour février : « planifiée »
tache.terminer()                      # « terminée »
autre.abandonner()                    # « abandonnée »
print(tache.statut.value)             # terminée
print(tache.est_en_cours)             # False
```

La nouvelle date de `migrer()` et `planifier()` doit être **après** la date actuelle de la tâche. Une tâche terminée ou abandonnée ne peut plus changer.

### Les événements

```python
reunion = Evenement("Réunion", "Avec le groupe", date(2026, 12, 25), time(14, 30))
print(reunion)        # Événement : Réunion - Avec le groupe (25/12/2026 à 14h30)

sans_heure = Evenement("Rendu", "Projet Python", date(2026, 12, 18))
print(sans_heure)     # Événement : Rendu - Projet Python (18/12/2026)

# Noté le 16 dans le journal, pour un événement qui a lieu le 25 :
Evenement("Réunion", "Avec le groupe", date(2026, 12, 25), date_log=date(2026, 12, 16))
```

`date_evenement` est le jour où l'événement **a lieu**. `date_log` est le jour où on l'**écrit** dans le journal.

### Les notes

```python
idee = Note("Une idée")
print(idee)           # Note : Une idée

detail = Note("Une idée", "Ranger le journal par mois")
print(detail)         # Note : Une idée - Ranger le journal par mois
```

### Le journal

```python
journal.ajouter_entree(reunion)
journal.ajouter_entree(idee)

for entree in journal.lister_entrees():          # tout, dans l'ordre d'ajout
    print(entree)
for en_cours in journal.lister_taches_en_cours():  # ni terminées ni abandonnées
    print(en_cours)

retrouvee = journal.trouver_entree(idee.id)      # par identifiant, pas par nom
journal.supprimer_entree(idee.id)
```

On retrouve et on supprime une entrée avec son **identifiant** (`id`), jamais avec son nom : deux tâches peuvent porter le même nom.

### Le Daily Log et le Monthly Log

```python
lundi = Tache("Réviser", "Apprendre Python", date(2026, 12, 14))
noel = Tache("Cadeaux", "Pour Noël", date(2026, 12, 24))
journal.ajouter_entree(noel)
journal.ajouter_entree(lundi)

for entree in journal.entrees_du_jour(date(2026, 12, 14)):  # Daily Log du 14
    print(entree)             # Tâche : Réviser - Apprendre Python (à faire)

for entree in journal.entrees_du_mois(2026, 12):   # Monthly Log de décembre
    print(entree)             # rangées par jour : Réviser (14) avant Cadeaux (24)
```

Les deux se basent sur la `date_log`, le jour où l'entrée est rangée dans le journal. Une tâche migrée change donc de jour : elle quitte le Daily Log de l'ancien jour et arrive dans celui du nouveau. Le Monthly Log range les entrées par jour, et garde l'ordre d'ajout pour celles d'un même jour.

Un jour écrit en texte, ou un mois qui n'est pas entre 1 et 12, donne une `DateInvalideError`.

### Les erreurs

```python
try:
    tache.abandonner()                # déjà terminée : c'est interdit
except BulletJournalError as erreur:
    print("Erreur :", erreur)         # La tâche « Réviser » est déjà terminée
```

| Erreur | Quand elle arrive |
| --- | --- |
| `NomVideError` | On crée une entrée sans nom. |
| `DateInvalideError` | La date est un texte, l'heure est un texte, ou on reporte une tâche au même jour ou avant. |
| `TransitionInterditeError` | On veut changer une tâche déjà terminée ou abandonnée. |
| `EntreeIntrouvableError` | L'identifiant demandé n'est pas dans le journal. |

`except BulletJournalError` les attrape toutes. Deux cas donnent une `TypeError`, une erreur de Python : ajouter au journal autre chose qu'une entrée, et créer une entrée dont le nom ou la description n'est pas du texte (`Tache(None, "x")`).

Seules les tâches se migrent : une note ou un événement n'a pas de méthode `migrer()`. Essayer donne une `AttributeError`, une erreur de Python. On a choisi de ne pas leur donner cette méthode plutôt que de la créer juste pour la refuser : migrer une note est alors impossible à écrire, et non seulement interdit.

### Les logs

`configurer_logs()` crée le dossier `logs/` et deux fichiers :

- `debug.log` reçoit tout : créations (`DEBUG`), actions (`INFO`) et erreurs (`ERROR`) ;
- `erreurs.log` ne reçoit que les erreurs (`ERROR` et `CRITICAL`).

On peut choisir un autre dossier : `configurer_logs("mon_dossier")`. Sans appel à `configurer_logs()`, la bibliothèque n'écrit rien.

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

`evenement.py` et `note.py` ont seulement été adaptés à ces changements. Il reste à les compléter (c'est fait depuis, voir le 15 décembre).

**Prochaine étape** : finir le niveau 1 (événements, notes, logs, CI, documentation).

### 15 décembre – Naim

Fin du niveau 1. Chaque partie a été faite sur sa propre **branche**, puis ajoutée à `main` par une **Pull Request** (PR #4 à #8). Une branche est une copie du projet où l'on travaille sans déranger les autres. Une Pull Request demande d'ajouter cette branche à `main` : les autres peuvent relire avant.

**1. Les événements (`evenement.py`)** – PR #4

- La date doit être une vraie date, `date(2026, 12, 25)`, et non un texte. On réutilise `valider_date` d'`entree.py` : la règle n'est écrite qu'à un seul endroit. Une vraie date permet à Python de comparer et de trier les jours, ce dont le niveau 2 aura besoin.
- Une heure facultative : `heure: time | None = None`. Une heure écrite en texte (`"14:30"`) est refusée avec `DateInvalideError`.
- On peut choisir `date_log`, comme pour une tâche.
- L'affichage montre la date au format français, et l'heure si elle existe : `(25/12/2026 à 14h30)`.
- `tests/test_evenement.py` : 10 tests.

**2. Les notes (`note.py`)** – PR #5

- Une note peut avoir une description facultative et une `date_log` choisie. `Note("Une idée")` marche toujours.
- `Note` n'a plus de `__init__` : quand une classe n'en a pas, Python utilise celui de la classe parente, `Entree`, qui fait déjà exactement ce qu'il faut. `Tache` et `Evenement` en gardent un parce qu'elles ajoutent des choses (le statut, la date et l'heure).
- L'affichage ne montre la description que si elle existe, pour éviter un tiret qui pend : `Note : Une idée`.
- `tests/test_note.py` : 9 tests. À partir d'ici, flake8 et pydocstyle n'affichent plus rien sur tout le projet.

**3. Les logs (`logs.py`)** – PR #6

Les logs sont des fichiers où le programme note ce qu'il fait. Si quelque chose ne marche pas, on les lit pour comprendre.

- `configurer_logs()` crée deux fichiers : `logs/debug.log` pour tout, et `logs/erreurs.log` seulement pour `ERROR` et `CRITICAL`. Une erreur est donc écrite dans les deux.
- Chaque fichier du code a son propre « logger » (`logging.getLogger(__name__)`). Leurs noms commencent tous par `bullet_journal` : régler celui-là les règle tous. Chaque ligne dit donc quel fichier l'a écrite.
- Les actions sont notées **après** avoir été faites : le fichier ne dit jamais « Tâche terminée » pour une tâche qu'on a refusé de terminer.

| Ce qui est noté | Où | Niveau |
| --- | --- | --- |
| Chaque création d'entrée | `entree.py` | `DEBUG` |
| Ajout et suppression | `journal.py` | `INFO` |
| Terminer, abandonner, migrer, planifier | `tache.py` | `INFO` |
| Toutes nos erreurs | `exceptions.py` | `ERROR` |

- `tests/test_logs.py` : 8 tests. Ils écrivent dans un dossier temporaire, jamais dans le vrai `logs/`.
- Les fichiers `logs/debug.log` et `logs/erreurs.log` sont sur GitHub : le sujet demande de les rendre.

**4. La vérification automatique (CI)** – PR #7

La CI est un robot de GitHub : à chaque envoi de code (`push`), sur n'importe quelle branche, il prend un ordinateur vide, installe Python 3.11 et `requirements.txt`, puis lance les trois commandes de la partie « Lancer les tests et les vérifications ». Cela couvre ce que demande le sujet : PEP 8, docstrings et tests.

- Le fichier est `.github/workflows/ci.yml`. Le point de `.github` en fait un dossier caché : le Finder ne l'affiche pas, mais VS Code et GitHub le voient.
- Une coche verte veut dire que tout passe. Une croix rouge veut dire qu'il y a quelque chose à corriger : cliquer dessus pour voir quoi.
- Chaque Pull Request affiche maintenant ce résultat dans sa case **Checks**, avant même la fusion.

**5. La documentation** – PR #8

Ce README : la partie [Utiliser la bibliothèque](#utiliser-la-bibliothèque), l'installation avec Anaconda, les tableaux du début, cette séance et l'organisation du niveau 2.

**6. Les dernières vérifications** – PR #9

On a tout relancé sur une copie neuve du dépôt téléchargée depuis GitHub, comme le prof la verra : tout passe. Les tests exécutent 100 % des lignes du code (mesuré avec l'outil `coverage`). En essayant des saisies bizarres, on a trouvé deux trous, maintenant bouchés :

- un nom qui n'est pas du texte (`Tache(None, "x")`) donnait un message incompréhensible de Python ;
- une description qui n'est pas du texte était acceptée, et `Tache("a", None)` affichait `Tâche : a - None`.

Les deux donnent maintenant une `TypeError` claire, notée dans les logs. La vérification est dans `Entree` : elle protège d'un coup les tâches, les événements et les notes. 3 tests de plus dans `test_tache.py`, soit 55 tests.

**Ce qui a changé dans le code existant**

| Avant | Maintenant | Pourquoi |
| --- | --- | --- |
| `Evenement(nom, description, "2026-12-10")` | `Evenement(nom, description, date(2026, 12, 10), heure, date_log)` | Une vraie date, une heure facultative, le choix du jour de rangement. |
| `Note(contenu)`, avec le texte dans `note.contenu` | `Note(nom, description="", date_log=None)`, avec le texte dans `note.nom` | Le texte était rangé deux fois (`nom` et `contenu`). |
| `BulletJournalError` était une erreur simple | Elle note chaque erreur dans les logs dès sa création | Toutes nos erreurs en héritent : aucune n'est oubliée, sans répéter le code avant chaque `raise`. |
| `__init__.py` ne contenait qu'une docstring | Il ajoute un `NullHandler` | Une bibliothèque ne doit rien écrire tant que le programme qui l'utilise ne l'a pas demandé. |
| `main.py` n'écrivait aucun log | Il appelle `configurer_logs()` au début | C'est lui qui décide d'écrire dans `logs/`. |
| `Entree` acceptait n'importe quoi comme nom ou description | Le nom et la description doivent être du texte | Un message clair au lieu d'une erreur obscure ou d'un affichage faux. |

**Le niveau 1 est fini** : les 55 tests réussissent, flake8 et pydocstyle n'affichent rien, `python main.py` remplit les logs, la coche est verte sur GitHub et ce README est à jour.

**Prochaine étape** : rendre le projet, puis le niveau 2 (parties ci-dessous).

### 17 décembre – Naim

Début du niveau 2. On s'est réparti les trois parties de l'étape 1 : Adam fait la partie A (signifiants et symboles), Naim la partie B (Daily Log et Monthly Log) et Yanis la partie C (migration de toutes les tâches).

**Partie B : le Daily Log et le Monthly Log (`journal.py`)**

Dans un Bullet Journal, le Daily Log est la page d'un jour, et le Monthly Log celle d'un mois. Chaque entrée a déjà une `date_log`, le jour où elle est rangée : il suffit de demander au journal les entrées d'une date.

- `entrees_du_jour(jour)` renvoie les entrées dont la `date_log` est ce jour, dans l'ordre d'ajout. Le jour passe par `valider_date`, comme partout : un texte est refusé.
- `entrees_du_mois(annee, mois)` renvoie les entrées de ce mois, rangées par jour avec `sorted`. On compare l'**année** et le mois : sinon, décembre 2025 se mélangerait avec décembre 2026. Un mois qui n'est pas entre 1 et 12 est refusé avec `DateInvalideError`.
- Les deux méthodes sont ajoutées à la fin de `journal.py`, pour ne pas toucher les mêmes lignes que la partie C, qui modifie aussi ce fichier.
- Elles ne font que lire le journal, sans rien changer : elles n'écrivent rien dans les logs, comme `lister_entrees()`.
- `main.py` montre le Daily Log du jour et le Monthly Log du mois. La tâche migrée au lendemain n'est pas dans le Daily Log, mais elle est dans le Monthly Log.
- `tests/test_journal.py` : 8 tests de plus, soit 63 tests. Ils vérifient les trois sortes d'entrées, un jour vide, une tâche migrée qui change de jour, un même mois d'une autre année, un jour ou un mois invalide.

**Pour la partie C** : `entrees_du_jour()` et `entrees_du_mois()` donnent déjà les entrées d'un jour ou d'un mois. La migration n'a plus qu'à garder les tâches en cours et appeler `migrer()` sur chacune. Avant de commencer, faire `git switch main` puis `git pull` pour partir de cette version de `journal.py`.

**Prochaine étape** : les parties A et C, puis l'étape 2 (afficher un log avec les symboles).

## À faire maintenant : rendre le projet

À faire avant le **vendredi 18 décembre à minuit** :

- Relire ce README en entier, et vérifier que `python main.py` et les trois commandes de vérification marchent sur chacun de nos ordinateurs.
- Si on veut des logs propres : supprimer le dossier `logs/`, relancer `python main.py` une seule fois, puis envoyer les deux fichiers sur GitHub.
- Rendre le dépôt GitHub **public** : sur GitHub, **Settings** → **General**, tout en bas dans **Danger Zone** → **Change visibility** → **Public**. Seul le propriétaire du dépôt (Yanis) peut le faire.
- Envoyer le lien du dépôt au prof, à l'adresse indiquée dans le sujet.

**Résultat attendu** : le prof ouvre le lien sans compte et voit le code, les tests, les logs, la CI verte et ce README.

Si le niveau 2 n'est pas fini le 18 : on rend ce qui est dans `main`. Le sujet le dit : un niveau 1 propre et complet vaut mieux qu'un niveau supérieur inachevé. Ne jamais fusionner dans `main` une partie qui n'est pas finie et testée.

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

Pour le niveau 3, on décidera ensemble à la fin.

### Comment s'organiser à trois

Au niveau 1, on codait chacun notre tour. Pour le niveau 2, on peut travailler **en même temps**, chacun sur sa partie et sur sa branche.

**Les règles pour ne pas se gêner**

1. Avant de commencer, partir de la dernière version de `main` :
   ```bash
   git switch main
   git pull
   git switch -c nom-de-la-branche
   ```
2. Une partie = une branche = une Pull Request. Faire de petits commits avec un message en français qui dit ce qui a été fait, par exemple « Ajoute les entrées du jour au journal ».
3. Avant chaque commit, lancer les trois commandes de vérification. Tout doit passer.
4. Dans la PR, ajouter un des deux autres comme relecteur (**Reviewers**). Fusionner seulement si la case **Checks** est verte.
5. Après chaque fusion, les deux autres refont `git switch main` puis `git pull`, pour récupérer le travail.
6. Garder le même style que `tache.py` : noms en français, types et docstrings partout. Copier la forme des tests de `test_tache.py` (fixture, constantes de date comme `LUNDI`, `parametrize`).
7. À la fin de sa partie, ajouter sa séance dans le journal de bord et mettre à jour le tableau du niveau 2.

**Étape 0 : se mettre d'accord (ensemble, 15 minutes)**

Avant de coder, choisir ensemble les noms ci-dessous (on peut garder ceux proposés). Si on les change, les écrire ici : chacun pourra alors utiliser le travail des autres sans attendre.

**Étape 1 : trois parties en même temps (une par personne)**

Répartition : Adam fait la partie A, Naim la partie B (faite, voir le 17 décembre), Yanis la partie C.

| Partie | Branche | Fichiers | Ce qu'il faut faire |
| --- | --- | --- | --- |
| A. Signifiants et symboles | `symboles` | `entree.py`, `tache.py`, `evenement.py`, `note.py` | Un `Signifiant` (liste de choix comme `StatutTache` : `PRIORITE = "*"`, `IDEE = "!"`), rangé dans chaque entrée, facultatif. Une propriété `symbole` dans chaque classe : `•` `×` `>` `<` pour une tâche selon son statut, `○` pour un événement, `–` pour une note. Une méthode `ligne()` qui renvoie par exemple `* • Réviser`. Une tâche abandonnée est barrée : `~~Réviser~~`. |
| B. Daily Log et Monthly Log | `logs-par-date` | `journal.py` | `entrees_du_jour(jour)` : les entrées dont la `date_log` est ce jour. `entrees_du_mois(annee, mois)` : celles de ce mois. |
| C. Migration de toutes les tâches | `migration` | `journal.py` | `migrer_taches_du_jour(jour, nouveau_jour)` : migre toutes les tâches en cours de ce jour. `migrer_taches_du_mois(annee, mois)` : migre celles du mois au 1er du mois suivant (attention, décembre passe à janvier de l'année suivante). Les deux renvoient la liste des tâches migrées. |

Chaque partie a ses tests, dans le fichier de test qui correspond (`test_tache.py`, `test_journal.py`...).

- La partie A, qui touche le plus de fichiers, est la seule à toucher les entrées : elle ne gêne personne.
- B et C modifient toutes les deux `journal.py`. Pour éviter un **conflit** (deux personnes qui changent les mêmes lignes), chacun ajoute ses méthodes **à la fin** du fichier, et B fait sa Pull Request en premier, car c'est la plus courte. Avant sa PR, C récupère le travail de B : `git pull origin main` sur sa branche, puis relance les tests.
- Pour la partie C, penser aux cas d'erreur : une tâche terminée ou abandonnée ne doit pas être migrée (elle n'est plus « en cours »), et le nouveau jour doit être après l'ancien.

**Résultat attendu** : trois PR fusionnées, la coche toujours verte.

**Étape 2 : afficher un log (une personne, quand A et B sont dans `main`)**

- Dans `journal.py` : `afficher_jour(jour)` et `afficher_mois(annee, mois)`, qui renvoient le texte du log, une `ligne()` par entrée, avec les symboles.
- Les tests de ces deux méthodes.

**Résultat attendu** :

```text
16/12/2026
* • Réviser
× Faire les courses
○ Réunion (25/12/2026 à 14h30)
! – Une idée
```

**Étape 3 : finir (ensemble)**

- Compléter `main.py` pour montrer le niveau 2 : un Daily Log, une migration, les symboles.
- Ajouter les logs des nouvelles actions (migration de toutes les tâches), relancer `python main.py` et envoyer les fichiers de logs.
- Compléter la partie [Utiliser la bibliothèque](#utiliser-la-bibliothèque) avec un exemple par nouveauté, et mettre à jour les tableaux du début.

**Si on manque de temps** : faire B et C en premier. Organiser par jour et migrer les tâches est le cœur de la méthode Bullet Journal. Les symboles viennent après.

### 17 décembre – Adam : symboles et signifiants (branche `symboles`)

Cette séance correspond à ma contribution au niveau 2 du projet. J'ai travaillé sur ma propre branche Git, `symboles`, afin de ne pas modifier directement le travail des autres membres du groupe.

**1. Les signifiants (`entree.py`)**

J'ai ajouté une énumération `Signifiant`, qui contient les deux marques facultatives du Bullet Journal :

| Signifiant | Signification |
| --- | --- |
| `*` (`PRIORITE`) | Une entrée importante ou prioritaire |
| `!` (`IDEE`) | Une idée à retenir |

J'ai également ajouté le paramètre facultatif `signifiant` au constructeur de `Entree`, ainsi que sa validation. Chaque entrée peut donc posséder un signifiant ou ne pas en avoir.

**2. Les symboles des tâches (`tache.py`)**

J'ai ajouté une propriété `symbole` qui renvoie un symbole différent selon le statut de la tâche :

| Statut | Symbole |
| --- | --- |
| À faire | `•` |
| Terminée | `×` |
| Migrée | `>` |
| Planifiée | `<` |
| Abandonnée | Nom barré |

J'ai ajouté la méthode `ligne()`, qui construit une ligne avec le symbole, le nom et éventuellement le signifiant.

Exemples :
- `• Réviser`
- `× Réviser`
- `* • Réviser` : tâche prioritaire.
- `! • Réviser` : tâche associée à une idée.

Pour les tâches abandonnées, j'ai utilisé les séquences ANSI pour obtenir un effet de texte barré dans les terminaux compatibles.

**3. Les symboles des événements et des notes**

J'ai adapté les deux autres classes pour qu'elles utilisent le même fonctionnement :

- Dans `evenement.py`, la propriété `symbole` renvoie `○`.
- Dans `note.py`, elle renvoie `–`.
- Les deux classes possèdent une méthode `ligne()` qui prend également en compte les signifiants.

Exemples :
- `○ Réunion`
- `* ○ Réunion`
- `– Une idée`
- `! – Une idée`

J'ai conservé les méthodes `__str__()` existantes : elles continuent à afficher les informations détaillées des entrées, notamment la description, la date et l'heure éventuelle d'un événement.

**4. Les tests ajoutés**

J'ai complété les fichiers de tests :
- `tests/test_tache.py` : tests des symboles et des signifiants des tâches.
- `tests/test_evenement.py` : tests du symbole et des signifiants des événements.
- `tests/test_note.py` : tests du symbole et des signifiants des notes.

Les tests vérifient les cas classiques, les deux signifiants et les différents symboles.

Le nombre total de tests est passé de **55 à 70**, soit 15 tests supplémentaires.

**5. Les problèmes rencontrés et leurs corrections**

Pendant le développement, plusieurs erreurs ont été rencontrées. Elles m'ont permis de mieux comprendre le fonctionnement des constructeurs, des attributs hérités et des tests automatisés.

| Problème rencontré | Cause | Solution apportée |
| --- | --- | --- |
| `TypeError: Tache.__init__() got an unexpected keyword argument 'signifiant'` | Le constructeur de `Tache` n'acceptait pas encore le nouveau paramètre. | Ajout de `signifiant` dans la signature du constructeur et transmission à `Entree` avec `super()`. |
| Les tests attendaient `* • Réviser`, mais obtenaient `• Réviser`. | Le signifiant était enregistré dans l'objet, mais n'était pas utilisé par `ligne()`. | Ajout d'un préfixe qui récupère `self.signifiant.value` lorsqu'un signifiant existe. |
| Le constructeur d'`Evenement` utilisait `signifiant` sans le déclarer dans ses paramètres lors de la première modification. | Le paramètre avait été oublié dans la signature. | Ajout du paramètre facultatif après `date_log`, sans modifier l'ordre des anciens paramètres. |
| `zsh: command not found: flake8` | L'outil flake8 n'était pas installé dans l'environnement virtuel. | Installation avec `python -m pip install flake8`. |
| Plusieurs erreurs flake8 (`E122`, `E302`, `W293`, `W292`). | Problèmes d'indentation, de lignes vides, d'espaces inutiles et de retour à la ligne en fin de fichier. | Correction de la présentation du code et des fichiers de tests. |
| `pydocstyle` signalait `D401` dans la docstring de `migrer()`. | La première phrase de la documentation n'était pas formulée à l'impératif. | Modification de la docstring pour commencer par « Déplacer la tâche à un autre jour ». |

Une difficulté importante a été de comprendre qu'ajouter un attribut à une classe ne suffit pas pour qu'il apparaisse dans l'affichage : il faut également l'utiliser explicitement dans la méthode `ligne()`.

**6. Vérifications finales**

Avant de créer la Pull Request, j'ai effectué les vérifications suivantes :

```bash
python -m pytest
python -m flake8 bullet_journal tests
python -m pydocstyle bullet_journal
```

Résultats :
- **70 tests réussis** (`70 passed`).
- Flake8 : aucune erreur.
- Pydocstyle : aucune erreur.

**7. Travail avec Git et intégration dans le projet**

J'ai suivi le processus de travail collaboratif demandé :

1. Travail sur la branche `symboles`.
2. Modifications des quatre fichiers du package : `entree.py`, `tache.py`, `evenement.py` et `note.py`.
3. Ajout des tests dans les trois fichiers correspondants.
4. Création d'un commit intitulé `Ajout des symboles et signifiants aux entrees`.
5. Envoi de la branche sur GitHub.
6. Création de la Pull Request « Ajout des symboles et signifiants aux entrées ».
7. Vérification automatique réussie sur GitHub.
8. Fusion de la Pull Request dans `main`.

La Pull Request a été **fusionnée avec succès le 17 décembre 2026**. Elle comportait 7 fichiers modifiés, avec 177 lignes ajoutées et 4 supprimées. Le contrôle automatique GitHub était vert.

**Bilan de la séance**

La partie A du niveau 2, consacrée aux signifiants et aux symboles des entrées, est terminée et intégrée dans `main`.

Cette séance m'a permis de pratiquer :
- L'héritage et la transmission de paramètres avec `super()`.
- Les énumérations (`Enum`) et les propriétés (`@property`).
- La construction de chaînes de caractères avec les f-strings.
- L'écriture et l'exécution de tests unitaires avec pytest.
- La correction d'erreurs de style avec flake8 et pydocstyle.
- Le travail collaboratif avec Git, les branches et les Pull Requests.

**Ce qui reste à faire dans le niveau 2 :**
- Organiser les entrées par jour et par mois (Daily Log et Monthly Log)
- Ajouter la migration groupée des tâches d'un jour ou d'un mois.
- Développer l'affichage complet des Daily Logs et Monthly Logs avec les symboles.

### 18 décembre – Yanis : fin du niveau 2

Avant de commencer, on a tout revérifié sur la dernière version de GitHub. Le travail du 15 et du 17 décembre est correct : les 78 tests réussissent, flake8 et pydocstyle n'affichent rien, et la coche était verte sur GitHub.

Chaque partie a sa propre branche et sa Pull Request, comme prévu.

**1. Partie C : migrer toutes les tâches (`journal.py`)** – branche `migration`

En fin de journée ou de mois, dans un Bullet Journal, on reporte toutes les tâches pas encore faites.

- `migrer_taches_du_jour(jour, nouveau_jour)` reporte toutes les tâches en cours d'un jour. Elle utilise `entrees_du_jour()` de Naim, puis appelle `migrer()` sur chaque tâche.
- `migrer_taches_du_mois(annee, mois)` les reporte au 1er du mois suivant. Après décembre, on passe à janvier de l'année suivante.
- `migrer_entree(identifiant, nouvelle_date)` reporte une seule entrée du journal. Pour une note ou un événement, elle donne une `TransitionInterditeError` : c'est l'exemple « migrer une note » du sujet.
- **Tout ou rien** : la date est vérifiée **avant** de toucher aux tâches. Si le nouveau jour n'est pas après l'ancien, aucune tâche ne bouge, au lieu d'en avoir la moitié déplacée.
- Seules les tâches **en cours** bougent : les tâches terminées ou abandonnées, les événements et les notes restent à leur jour.
- Le tri « tâche en cours » est écrit une seule fois (`_garder_taches_en_cours`), et utilisé par `lister_taches_en_cours()` et les deux migrations. Le `_` au début du nom veut dire que la méthode sert seulement à l'intérieur de la classe.
- Chaque migration laisse un résumé dans les logs : `Migration du 14/12/2026 au 15/12/2026 : 2 tâche(s)`.

```python
migrees = journal.migrer_taches_du_jour(date(2026, 12, 14), date(2026, 12, 15))
print(len(migrees))                          # nombre de tâches reportées au 15
journal.migrer_taches_du_mois(2026, 12)      # reportées au 1er janvier 2027
journal.migrer_entree(tache.id, date(2026, 12, 20))   # une seule tâche
```

**2. Étape 2 : afficher un log (`journal.py`)** – branche `affichage`

- `afficher_jour(jour)` renvoie le texte du Daily Log : la date, puis la `ligne()` de chaque entrée.
- `afficher_mois(annee, mois)` renvoie le nom du mois en français, puis le Daily Log de chaque jour noté.
- Un jour ou un mois vide affiche `(rien de noté)`, plutôt qu'une page vide qui ferait croire à un bug.

```python
print(journal.afficher_jour(date(2026, 12, 16)))
```

```text
16/12/2026
* • Réviser
× Faire les courses
○ Réunion (25/12/2026 à 14h30)
! – Une idée
```

Le texte barré d'une tâche abandonnée marche dans le terminal de VS Code et sur Mac. Dans une vieille fenêtre PowerShell de Windows, il peut s'afficher avec des caractères bizarres comme `[9m` : le code marche quand même.

**3. Étape 3 : finir** – branche `fin-niveau-2`

- `main.py` montre maintenant le niveau 2 : les symboles, une migration à demain, le Monthly Log, et l'erreur « migrer une note ».
- Les fichiers de `logs/` ont été effacés puis recréés avec un seul lancement de `python main.py`.
- Cette séance dans le journal de bord.

**Ce qui a changé dans le code d'Adam**

| Avant | Maintenant | Pourquoi |
| --- | --- | --- |
| `ligne()` était écrite trois fois, presque pareille, dans `Tache`, `Evenement` et `Note` | Elle est écrite une fois, dans `Entree` | C'est le **polymorphisme** demandé par le sujet : la même méthode `ligne()` affiche `•`, `○` ou `–`, car chaque classe donne son propre `symbole`. |
| Rien n'obligeait une nouvelle sorte d'entrée à avoir un symbole | `symbole` est obligatoire dans `Entree`, comme `__str__` | Si on oublie le symbole dans une nouvelle classe, Python le signale tout de suite. |
| La ligne d'un événement était `○ Réunion` | `○ Réunion (25/12/2026 à 14h30)` | C'est le résultat attendu à l'étape 2 : dans un log, on veut savoir quand a lieu l'événement. Trois tests d'Adam ont été mis à jour. |

`Tache` garde sa propre `ligne()` pour une seule raison : une tâche abandonnée n'a pas de symbole, son nom est barré.

**Les tests**

22 tests de plus dans `test_journal.py` et `test_logs.py`, soit **100 tests**. Ils vérifient surtout la migration, comme le demande le sujet :

- seules les tâches en cours bougent ;
- un jour sans tâche ne migre rien ;
- une mauvaise date est refusée sans rien déplacer ;
- décembre passe bien à janvier.

Les tests passent par 99 % des lignes du code (mesuré avec l'outil `coverage`).

**Le niveau 2 est fini** : les 100 tests réussissent, flake8 et pydocstyle n'affichent rien, et `python main.py` montre tout le niveau 2.

**Prochaine étape**

- Mettre à jour le haut du README : les tableaux « Où en est le projet » (tout le niveau 2 est fait), `100 passed` dans « Lancer les tests », et la partie « Utiliser la bibliothèque » avec les signifiants, l'affichage et la migration (les exemples ci-dessus peuvent servir).
- Rendre le projet (partie « À faire maintenant : rendre le projet »).
- Pour le niveau 3, on décidera ensemble.
