from bulletin import mention, moyenne, est_admis

# mention : valeurs limites
assert mention(16) == "Très bien"
assert mention(15.99) == "Bien"
assert mention(14) == "Bien"
assert mention(12) == "Assez bien"
assert mention(10) == "Passable"
assert mention(9.99) == "Ajourné"

# moyenne pondérée
assert moyenne([10, 10], [1, 1]) == 10
assert moyenne([20, 10], [3, 1]) == 17.5
assert round(moyenne([15, 12, 14, 10], [3, 2, 2, 3]), 2) == 12.7

# admission
assert est_admis([12, 4], 11) == False
assert est_admis([12, 10], 11) == True
assert est_admis([15, 15], 9.5) == False
assert est_admis([5, 5], 10) == True

print("Tous les tests sont passés")