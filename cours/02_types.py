"""
Leçon 2 : les types de données
==============================

Chaque valeur a un type. Le type dit ce qu'on peut faire avec la valeur
(on peut additionner deux nombres, mais pas un nombre et un texte).
"""

# --- 1. Les 4 types de base ----------------------------------------------------
quantity = 3            # int   : nombre entier
price = 19.99           # float : nombre à virgule (on écrit un POINT, pas une virgule)
product = "Cahier"      # str : texte (chaîne de caractères), entre guillemets
in_stock = True         # bool  : vrai ou faux (True / False, avec majuscule)

# type() indique le type d'une valeur
print(type(quantity))   # <class 'int'>
print(type(price))      # <class 'float'>
print(type(product))    # <class 'str'>
print(type(in_stock))   # <class 'bool'>

# --- 2. None : "pas de valeur" ---------------------------------------------------
discount = None
print(f"Remise : {discount}")

# --- 3. Pourquoi le type compte --------------------------------------------------
print(2 + 3)        # 5       -> addition de nombres
print("2" + "3")    # 23      -> collage de textes
print("ha" * 3)     # hahaha  -> répétition de texte

# print("Âge : " + 25)   # ERREUR : on ne peut pas coller un texte et un nombre

# --- 4. Convertir d'un type à l'autre ------------------------------------------
text_number = "42"
real_number = int(text_number)      # texte -> entier
print(real_number + 8)              # 50

print(float("3.5"))                 # texte -> nombre à virgule : 3.5
print(str(100) + " euros")          # nombre -> texte : "100 euros"
print(int(7.9))                     # float -> int : coupe la partie décimale : 7
print(round(7.9))                   # arrondi : 8

# Conversion impossible (décommenter pour voir l'erreur) :
# int("bonjour")    -> ValueError

# --- 5. input() renvoie toujours du texte ----------------------------------------
# Quand on demande une valeur à l'utilisateur, il faut la convertir :
#
#   answer = input("Quel âge as-tu ? ")   # answer est un str, ex : "25"
#   age = int(answer)                     # age est un int : 25
#   print(f"Dans 10 ans tu auras {age + 10} ans")

# --- 6. Valeurs "vraies" et "fausses" ------------------------------------------
# bool() dit si une valeur est considérée comme vraie ou fausse
print(bool(0), bool(""), bool(None))      # False False False : "vide" = faux
print(bool(5), bool("abc"), bool(-1))     # True True True

# --- À retenir -----------------------------------------------------------------
# - int, float, str, bool (+ None)
# - type(valeur) pour vérifier
# - int(), float(), str() pour convertir
# - input() donne toujours un str
