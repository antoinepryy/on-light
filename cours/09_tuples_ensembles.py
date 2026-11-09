"""
Leçon 9 : tuples et ensembles
=============================

Deux autres collections utiles :
- tuple    ( )  : comme une liste, mais NON modifiable
- ensemble { }  : collection SANS doublons et sans ordre (set en anglais)
"""

# --- 1. Tuples --------------------------------------------------------------------------
point = (3, 5)
print(point[0], point[1])

# point[0] = 10          # ERREUR : un tuple ne se modifie pas

# Déballage : récupérer les valeurs dans des variables
x, y = point
print(f"x = {x}, y = {y}")

# Usage typique : une fonction qui renvoie plusieurs valeurs (voir leçon 10)
rgb_red = (255, 0, 0)
print(f"Rouge : {rgb_red}")

# --- 2. Ensembles (set) ---------------------------------------------------------------------
visitors = ["Alice", "Bob", "Alice", "Chloé", "Bob"]
unique_visitors = set(visitors)            # supprime les doublons
print(unique_visitors)
print(f"{len(unique_visitors)} visiteurs différents")

tags = {"python", "débutant"}
tags.add("cours")
tags.add("python")                         # déjà présent : ignoré
print(tags)

print("python" in tags)                    # test très rapide, même sur de gros ensembles

# --- 3. Opérations sur les ensembles ----------------------------------------------------------
maths = {"Alice", "Bob", "Chloé"}
english = {"Bob", "David"}

print(maths & english)     # dans les deux (intersection) : {'Bob'}
print(maths | english)     # dans l'un ou l'autre (union)
print(maths - english)     # en maths mais pas en anglais (différence)

# --- 4. Récapitulatif des collections ------------------------------------------------------------
#
#   Type          Syntaxe            Ordonné  Modifiable  Doublons
#   list          [1, 2, 3]          oui      oui         oui
#   tuple         (1, 2, 3)          oui      non         oui
#   set           {1, 2, 3}          non      oui         non
#   dict          {"a": 1, "b": 2}   oui      oui         clés uniques
#
# Attention : {} tout seul crée un dictionnaire vide. Ensemble vide : set()
print(type({}), type(set()))
