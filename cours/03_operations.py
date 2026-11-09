"""
Leçon 3 : les opérations
========================

Calculs, comparaisons et opérateurs logiques.
"""

# --- 1. Opérations mathématiques -------------------------------------------------
a = 17
b = 5

print(f"{a} + {b} = {a + b}")     # addition        : 22
print(f"{a} - {b} = {a - b}")     # soustraction    : 12
print(f"{a} * {b} = {a * b}")     # multiplication  : 85
print(f"{a} / {b} = {a / b}")     # division        : 3.4 (toujours un float)
print(f"{a} // {b} = {a // b}")   # division entière : 3
print(f"{a} % {b} = {a % b}")     # reste (modulo)   : 2
print(f"{a} ** 2 = {a ** 2}")     # puissance        : 289

# Le modulo sert souvent à tester si un nombre est pair
number = 14
print(f"{number} % 2 = {number % 2}  -> 0 veut dire pair")

# Priorité des opérations : comme en maths, parenthèses d'abord
print(2 + 3 * 4)      # 14
print((2 + 3) * 4)    # 20

# --- 2. Opérateurs raccourcis ----------------------------------------------------
counter = 10
counter += 1     # counter = counter + 1  -> 11
counter -= 3     # counter = counter - 3  -> 8
counter *= 2     # counter = counter * 2  -> 16
print(f"Compteur : {counter}")

# --- 3. Comparaisons : le résultat est True ou False -------------------------------
print(5 == 5)     # égal à            (attention : == et pas =)
print(5 != 3)     # différent de
print(5 > 3)      # plus grand que
print(5 < 3)      # plus petit que
print(5 >= 5)     # plus grand ou égal
print(5 <= 4)     # plus petit ou égal

print("abc" == "abc")    # on peut comparer des textes
print("Abc" == "abc")    # False : majuscules et minuscules comptent

# --- 4. Opérateurs logiques : and, or, not -----------------------------------------
age = 20
has_ticket = True

print(age >= 18 and has_ticket)    # True si les DEUX sont vrais
print(age < 12 or age > 65)        # True si AU MOINS UN est vrai
print(not has_ticket)              # inverse : False

# Encadrement : Python permet d'écrire comme en maths
temperature = 22
print(18 <= temperature <= 25)     # True

# --- 5. Quelques fonctions utiles ----------------------------------------------------
print(abs(-7))            # valeur absolue : 7
print(max(4, 9, 2))       # le plus grand : 9
print(min(4, 9, 2))       # le plus petit : 2
print(round(3.14159, 2))  # arrondi à 2 décimales : 3.14

# --- Exemple concret : calcul d'un prix TTC -----------------------------------------
price_excl_tax = 50
vat_rate = 0.20
price_incl_tax = price_excl_tax * (1 + vat_rate)
print(f"Prix HT : {price_excl_tax} €, prix TTC : {price_incl_tax:.2f} €")
# :.2f dans une f-string = afficher 2 chiffres après la virgule
