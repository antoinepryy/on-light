"""
Leçon 11 : lire et gérer les erreurs
====================================

Les erreurs sont normales ! Il faut apprendre à les LIRE puis à les GÉRER.
"""

# --- 1. Lire un message d'erreur ---------------------------------------------------------
# Exemple de message :
#
#   Traceback (most recent call last):
#     File "exemple.py", line 3, in <module>
#       print(10 / 0)
#   ZeroDivisionError: division by zero
#
# -> la DERNIÈRE ligne dit le type d'erreur et la cause,
# -> la ligne "line 3" dit où chercher.

# --- 2. Les erreurs les plus fréquentes ------------------------------------------------------
# SyntaxError      : code mal écrit (deux-points, parenthèse ou guillemet oublié)
# IndentationError : mauvais décalage des lignes
# NameError        : variable inconnue (faute de frappe, pas encore créée)
# TypeError        : opération impossible entre types ("a" + 1)
# ValueError       : bon type mais mauvaise valeur (int("abc"))
# IndexError       : position inexistante dans une liste
# KeyError         : clé inexistante dans un dictionnaire
# ZeroDivisionError: division par zéro

# --- 3. try / except : prévoir une erreur ------------------------------------------------------
def to_int(text):
    try:
        return int(text)
    except ValueError:
        print(f"'{text}' n'est pas un nombre entier")
        return None

print(to_int("42"))
print(to_int("quarante-deux"))

# --- 4. Plusieurs types d'erreurs ---------------------------------------------------------------
def safe_divide(a, b):
    try:
        return a / b
    except ZeroDivisionError:
        print("Impossible de diviser par zéro")
    except TypeError:
        print("Il faut deux nombres")
    return None

print(safe_divide(10, 2))
safe_divide(10, 0)
safe_divide(10, "2")

# --- 5. else et finally ---------------------------------------------------------------------------
try:
    value = int("7")
except ValueError:
    print("Erreur de conversion")
else:
    print(f"Conversion réussie : {value}")   # seulement s'il n'y a pas eu d'erreur
finally:
    print("finally s'exécute dans tous les cas")

# --- 6. Redemander tant que la saisie est invalide (à tester dans un terminal) -----------------------
# while True:
#     try:
#         age = int(input("Ton âge : "))
#         break
#     except ValueError:
#         print("Merci d'entrer un nombre.")
# print(f"Tu as {age} ans")

# --- Conseil -------------------------------------------------------------------------------------------
# Ne pas mettre de try/except partout : seulement là où une erreur est prévisible
# (saisie utilisateur, fichier, conversion). Sinon, mieux vaut voir l'erreur et corriger le code.
