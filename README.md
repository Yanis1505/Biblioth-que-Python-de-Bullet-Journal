# Bibliothèque Python de Bullet Journal

Projet de groupe de Yanis, Adam et Naïm.

Un bullet journal est un carnet où l'on note ses tâches, ses événements et ses idées. Notre but est d'en faire une version en Python. Pour l'instant, tout reste en mémoire : quand le programme s'arrête, rien n'est sauvegardé.

On code chacun notre tour. Avant de commencer, lis la dernière entrée du [journal de bord](#journal-de-bord). Quand tu as fini, ajoutes-en une.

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
- **`Tache`, `Evenement` et `Note`** : les trois sortes d'entrées. Une tâche a un statut : `active`, `terminee` ou `abandonnee`.
- **`Journal`** : le carnet qui range les entrées dans une liste. Si on essaie d'y ajouter autre chose qu'une entrée, il affiche une erreur.
- **`main.py`** : une démonstration qui crée une tâche, un événement et une note, puis les ajoute au journal et les affiche.

**À quoi ça sert**

C'est le cœur du projet : on peut déjà créer des entrées et les ranger dans un journal.

**Ce qui reste vide ou à faire**

- `exceptions.py` est vide.
- Le dossier `tests` ne contient aucun test. Pour l'instant, on vérifie le résultat à l'œil avec `main.py`.

**Prochaine étape** : installer les outils pour tester et vérifier le code.

### 12 décembre – Yanis

**Ce qui a été ajouté**

- **`requirements.txt`** : la liste des outils du projet, avec leur version. C'est comme une liste de courses : une seule commande installe tout, et on a tous les trois les mêmes versions.
- **Trois outils** : pytest, flake8 et pydocstyle (expliqués plus haut).
- **Ce README** : pour que chacun comprenne où en est le projet avant de reprendre.
- **Nos propres erreurs** (`exceptions.py`) : le programme donne un message clair, par exemple « Le nom ne peut pas être vide ».
- **Les cinq statuts d'une tâche** : à faire, terminée, migrée (reportée à un autre jour), planifiée (prévue pour plus tard) et abandonnée.
- **Des règles** : une tâche terminée ou abandonnée ne change plus. On ne peut reporter une tâche qu'à une date plus tardive.
- **Le journal** : on peut retrouver ou supprimer une entrée grâce à son identifiant, et lister les tâches en cours.
- **25 tests** pour les tâches et le journal.

**Ce qui a changé dans le code d'Adam**

- `nom` et `description` sont maintenant dans `Entree`, car toutes les entrées en ont besoin.
- Le statut n'est plus un texte comme `"active"`, mais `StatutTache.A_FAIRE`. Une faute de frappe est donc signalée tout de suite.
- `journal.entrees` n'existe plus : il faut utiliser `journal.lister_entrees()`.

**À quoi ça sert**

La partie « tâches » du niveau 1 est terminée. Les tests restent dans le projet : à chaque changement, on les relance tous pour vérifier que rien n'est cassé.

**Prochaine étape** : la liste ci-dessous.

## À faire pour finir le niveau 1

À faire dans cet ordre. Pars toujours de la dernière version des fichiers sur GitHub. Le rendu est le 15 décembre.

### 1. Les événements (`bullet_journal/evenement.py`)

- `date_evenement` doit être une vraie date, comme `date(2026, 12, 25)`, et non un texte. Utiliser `valider_date`, qui existe déjà dans `entree.py`.
- Ajouter une heure facultative (`heure: time | None = None`) et l'afficher si elle existe.
- Permettre de choisir `date_log`, comme dans `Tache`.
- Dans `main.py`, remplacer la date de la réunion, qui est encore un texte.
- Écrire `tests/test_evenement.py` : avec heure, sans heure, date invalide, nom vide.

### 2. Les notes (`bullet_journal/note.py`)

- Permettre d'ajouter une description et de choisir `date_log`, comme dans `Tache`.
- Écrire `tests/test_note.py` : note normale et note vide.

### 3. Le code propre

- Dans `evenement.py` et `note.py`, ajouter les types (`nom: str`) et les docstrings. Prendre `tache.py` comme modèle.
- flake8 et pydocstyle ne doivent plus rien afficher.

### 4. Les logs

Les logs sont des fichiers où le programme note ce qu'il fait, comme un carnet de bord.

- Avec le module `logging` de Python, créer deux fichiers : `logs/debug.log` pour tout, et `logs/erreurs.log` seulement pour les erreurs (`ERROR` et `CRITICAL`).
- Noter les actions importantes : ajouter, supprimer, terminer, reporter, planifier ou abandonner, et les erreurs.
- Le sujet demande de rendre les fichiers de logs : il faut donc les envoyer sur GitHub.

### 5. La vérification automatique (CI)

- Créer `.github/workflows/ci.yml`. À chaque envoi de code, GitHub installe `requirements.txt` avec Python 3.11, puis lance les trois commandes de la partie « Lancer les tests et les vérifications ».
- Sur GitHub, l'onglet **Actions** doit afficher une coche verte.

### 6. La documentation

- Ajouter dans ce README une partie « Utiliser la bibliothèque » avec de petits exemples : créer une tâche, la terminer, la reporter, la supprimer et lister les tâches en cours.
- Ajouter une entrée dans le journal de bord pour la séance.

### Le niveau 1 est fini quand

- tous les tests réussissent ;
- flake8 et pydocstyle n'affichent rien ;
- la coche est verte sur GitHub ;
- chacun de nous sait expliquer le code.
