from bullet_journal.tache import Tache

tache1 = Tache(
    "Réviser Python",
    "Apprendre les classes et les objets"
)

print(tache1.nom)
print(tache1.description)
print(tache1.statut)
print(tache1.id)

print("--- Après terminaison ---")
tache1.terminer()
print(tache1.statut)