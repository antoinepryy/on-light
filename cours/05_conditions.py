"""
Leçon 5 : les conditions (if / elif / else)
===========================================

Une condition permet d'exécuter du code seulement si quelque chose est vrai.
IMPORTANT : le code "à l'intérieur" du if est décalé de 4 espaces (indentation).
"""

# --- 1. if simple ------------------------------------------------------------------
temperature = 30

if temperature > 25:
    print("Il fait chaud.")        # exécuté seulement si la condition est vraie
    print("Pense à boire de l'eau.")

print("Cette ligne s'affiche toujours (elle n'est pas indentée).")

# --- 2. if / else ------------------------------------------------------------------
age = 16

if age >= 18:
    print("Majeur")
else:
    print("Mineur")

# --- 3. if / elif / else : plusieurs cas ----------------------------------------------
grade = 14

if grade >= 16:
    mention = "Très bien"
elif grade >= 14:
    mention = "Bien"
elif grade >= 12:
    mention = "Assez bien"
elif grade >= 10:
    mention = "Passable"
else:
    mention = "Non admis"

print(f"Note {grade} -> {mention}")
# Python teste les cas dans l'ordre et s'arrête au PREMIER qui est vrai.

# --- 4. Combiner des conditions ------------------------------------------------------
is_member = True
cart_total = 45

if is_member and cart_total >= 40:
    print("Livraison gratuite")
elif cart_total >= 60:
    print("Livraison gratuite (panier > 60 €)")
else:
    print("Livraison : 4,90 €")

# --- 5. Conditions imbriquées --------------------------------------------------------
has_account = True
password_ok = False

if has_account:
    if password_ok:
        print("Connexion réussie")
    else:
        print("Mot de passe incorrect")
else:
    print("Créez un compte")

# --- 6. Tester si une valeur est vide ----------------------------------------------
name = ""

if name:                     # un texte vide est considéré comme faux
    print(f"Bonjour {name}")
else:
    print("Aucun nom saisi")

# --- 7. Condition sur une ligne (expression conditionnelle) -------------------------
number = 7
parity = "pair" if number % 2 == 0 else "impair"
print(f"{number} est {parity}")

# --- 8. match : choisir parmi des valeurs précises (Python 3.10+) ------------------------
day = "samedi"

match day:
    case "samedi" | "dimanche":
        print("C'est le week-end")
    case "mercredi":
        print("Milieu de semaine")
    case _:                          # _ = tous les autres cas
        print("Jour de semaine")

# --- Pièges fréquents ------------------------------------------------------------------
# - oublier les deux-points :  à la fin de if / elif / else
# - écrire = au lieu de ==  dans la condition
# - mauvaise indentation -> IndentationError
