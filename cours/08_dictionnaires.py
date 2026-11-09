"""
Leçon 8 : les dictionnaires
===========================

Un dictionnaire associe des CLÉS à des VALEURS, comme un vrai dictionnaire
associe un mot à sa définition. On l'écrit entre accolades { }.
On accède aux valeurs par leur clé, pas par une position.
"""

# --- 1. Créer un dictionnaire -------------------------------------------------------------
student = {
    "name": "Alice",
    "age": 20,
    "city": "Metz",
}
print(student)

# --- 2. Lire une valeur ------------------------------------------------------------------
print(student["name"])                     # Alice
# print(student["email"])                  # ERREUR KeyError : la clé n'existe pas

print(student.get("email"))                # None au lieu d'une erreur
print(student.get("email", "non renseigné"))  # valeur par défaut

print("age" in student)                    # tester si une clé existe : True

# --- 3. Ajouter, modifier, supprimer -------------------------------------------------------
student["email"] = "alice@example.com"     # ajouter (clé nouvelle)
student["age"] = 21                        # modifier (clé existante)
del student["city"]                        # supprimer
print(student)

# --- 4. Parcourir un dictionnaire ---------------------------------------------------------------
prices = {"pain": 1.20, "lait": 0.95, "beurre": 2.40}

for product in prices:                     # parcourt les clés
    print(product)

for price in prices.values():              # parcourt les valeurs
    print(price)

for product, price in prices.items():      # clés ET valeurs
    print(f"{product:<8} {price:>5.2f} €")

print(list(prices.keys()))

# --- 5. Exemple : compter des éléments -------------------------------------------------------------
text = "le chat et le chien et le lapin"
counts = {}

for word in text.split():
    if word in counts:
        counts[word] += 1
    else:
        counts[word] = 1

print(counts)       # {'le': 3, 'chat': 1, 'et': 2, ...}

# --- 6. Liste de dictionnaires = une "table" de données ----------------------------------------------
# C'est la structure la plus courante pour représenter des lignes d'un tableau
students = [
    {"name": "Alice", "grade": 15},
    {"name": "Bob", "grade": 9},
    {"name": "Chloé", "grade": 18},
]

print(f"{'Nom':<8} | Note")
print("-" * 15)
for s in students:
    print(f"{s['name']:<8} | {s['grade']}")

# Moyenne de la classe
average = sum(s["grade"] for s in students) / len(students)
print(f"Moyenne : {average:.1f}")

# Trier par note (du meilleur au moins bon)
ranking = sorted(students, key=lambda s: s["grade"], reverse=True)
for rank, s in enumerate(ranking, start=1):
    print(f"{rank}. {s['name']} ({s['grade']})")

# --- 7. Dictionnaire contenant des listes ----------------------------------------------------------------
classes = {
    "maths": ["Alice", "Bob"],
    "anglais": ["Chloé"],
}
classes["anglais"].append("David")
print(classes)

# --- À retenir ----------------------------------------------------------------------------------------------
# - liste : ordre et position       -> notes[0]
# - dictionnaire : accès par un nom -> student["name"]
# - liste de dictionnaires : pour représenter un tableau de données
