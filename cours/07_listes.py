"""
Leçon 7 : les listes (tableaux)
===============================

Une liste range plusieurs valeurs dans une seule variable, dans un ordre précis.
On l'écrit entre crochets [ ], valeurs séparées par des virgules.
"""

# --- 1. Créer une liste --------------------------------------------------------------
grades = [12, 15, 9, 17]
names = ["Alice", "Bob", "Chloé"]
mixed = [42, "texte", True, 3.5]      # possible, mais rarement utile
empty = []

print(grades)
print(f"Nombre d'éléments : {len(grades)}")

# --- 2. Lire un élément (index qui commence à 0) ------------------------------------------
print(names[0])      # Alice
print(names[-1])     # Chloé (dernier)
print(grades[1:3])   # [15, 9] : découpage comme pour les textes

# print(names[10])   # ERREUR IndexError : cette position n'existe pas

# --- 3. Modifier une liste --------------------------------------------------------------
names[1] = "Bruno"             # remplacer
print(names)

names.append("David")          # ajouter à la fin
print(names)

names.insert(0, "Zoé")         # ajouter à une position
print(names)

names.remove("Chloé")          # retirer par valeur
print(names)

last = names.pop()             # retirer le dernier (et le récupérer)
print(f"Retiré : {last}, reste : {names}")

del names[0]                   # retirer par position
print(names)

# --- 4. Chercher dans une liste -------------------------------------------------------------
colors = ["rouge", "vert", "bleu", "vert"]

print("bleu" in colors)          # True
print(colors.index("vert"))      # position de la 1re occurrence : 1
print(colors.count("vert"))      # nombre d'occurrences : 2

# --- 5. Calculs sur une liste de nombres --------------------------------------------------------
print(f"Somme : {sum(grades)}")
print(f"Min : {min(grades)}, max : {max(grades)}")
print(f"Moyenne : {sum(grades) / len(grades):.2f}")

# --- 6. Trier ---------------------------------------------------------------------------------
numbers = [5, 2, 8, 1]

print(sorted(numbers))                # nouvelle liste triée, numbers ne change pas
print(sorted(numbers, reverse=True))  # ordre décroissant

numbers.sort()                        # trie la liste elle-même
print(numbers)

# --- 7. Parcourir une liste ----------------------------------------------------------------------
cart = ["pain", "lait", "œufs"]

for item in cart:
    print(f"- {item}")

for i, item in enumerate(cart):
    print(f"{i}: {item}")

# Filtrer : garder seulement certaines valeurs
all_grades = [12, 8, 15, 6, 19, 10]
passed = []
for g in all_grades:
    if g >= 10:
        passed.append(g)
print(f"Notes >= 10 : {passed}")

# --- 8. Listes en compréhension (écriture courte) ---------------------------------------------------
squares = [n * n for n in range(1, 6)]
print(squares)                                   # [1, 4, 9, 16, 25]

passed_short = [g for g in all_grades if g >= 10]
print(passed_short)                              # même résultat qu'au-dessus

# --- 9. Tableau à 2 dimensions (liste de listes) --------------------------------------------------------
# Comme un tableau Excel : une liste de lignes
grid = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9],
]

print(grid[1])       # 2e ligne : [4, 5, 6]
print(grid[1][2])    # 2e ligne, 3e colonne : 6

for row in grid:
    print(" ".join(str(value) for value in row))

# --- 10. Piège : copier une liste ----------------------------------------------------------------------
original = [1, 2, 3]
same = original            # ce n'est PAS une copie : deux noms pour la même liste
same.append(4)
print(original)            # [1, 2, 3, 4] : l'original a aussi changé !

copy = original.copy()     # vraie copie
copy.append(5)
print(original, copy)
