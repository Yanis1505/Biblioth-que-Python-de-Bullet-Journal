from bullet_journal.tache import Tache
from bullet_journal.evenement import Evenement
from bullet_journal.note import Note
from bullet_journal.journal import Journal


tache = Tache("Réviser Python", "Apprendre la POO")

evenement = Evenement(
    "Réunion",
    "Réunion avec le groupe",
    "2026-12-10"
)

note = Note("Penser à terminer le projet")


print("--- Test de la tâche ---")
print(tache)

print("--- Test de terminaison ---")
tache.terminer()
print(tache.statut)

print("--- Test des entrées ---")
print(tache)
print(evenement)
print(note)

print("--- Test du journal ---")
journal = Journal()

journal.ajouter_entree(tache)
journal.ajouter_entree(evenement)
journal.ajouter_entree(note)

for entree in journal.lister_entrees():
    print(entree)

print("Nombre d'entrées :", len(journal.entrees))
