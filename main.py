from bullet_journal.tache import Tache

tache1 = Tache(
    "Réviser Python",
    "Apprendre les classes et les objets"
)

print(tache1.nom)
print(tache1.description)
print(tache1.statut)
print(tache1.id)

print("Après terminaison")
tache1.terminer()
print(tache1.statut)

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

print(tache.nom)
print(evenement.nom)
print(note.contenu)

journal = Journal()
journal.ajouter_entree(tache)
journal.ajouter_entree(evenement)
journal.ajouter_entree(note)

for entree in journal.lister_entrees():
    print(entree)
print(len(journal.entrees))