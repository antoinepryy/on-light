"""
Leçon 6 : les boucles (for / while)
===================================

Une boucle répète du code plusieurs fois.
- for   : quand on sait combien de fois, ou pour parcourir une collection
- while : tant qu'une condition est vraie
"""

# --- 1. for avec range() --------------------------------------------------------------
# range(5) donne 0, 1, 2, 3, 4 (5 n'est pas inclus)
for i in range(5):
    print(f"Tour numéro {i}")

# range(début, fin)
for i in range(1, 4):
    print(i)             # 1, 2, 3

# range(début, fin, pas)
for i in range(0, 11, 5):
    print(i)             # 0, 5, 10

for i in range(3, 0, -1):
    print(f"{i}...")     # compte à rebours : 3, 2, 1
print("Décollage !")

# --- 2. for pour parcourir un texte ou une liste ------------------------------------------
for letter in "Salut":
    print(letter)

fruits = ["pomme", "banane", "kiwi"]
for fruit in fruits:
    print(f"J'aime la {fruit}")

# enumerate() donne la position ET la valeur
for position, fruit in enumerate(fruits, start=1):
    print(f"{position}. {fruit}")

# --- 3. Accumuler un résultat --------------------------------------------------------------
total = 0
for n in range(1, 11):
    total += n
print(f"Somme de 1 à 10 : {total}")    # 55

# Table de multiplication
number = 7
for i in range(1, 11):
    print(f"{number} x {i:>2} = {number * i:>2}")

# --- 4. while : répéter tant qu'une condition est vraie --------------------------------------
savings = 100
months = 0
while savings < 200:
    savings *= 1.1          # +10 % par mois
    months += 1
print(f"200 € atteints en {months} mois ({savings:.2f} €)")

# Attention à la boucle infinie : la condition doit finir par devenir fausse !
# while True:
#     print("Ne s'arrête jamais")

# --- 5. break et continue -------------------------------------------------------------------
# break : sortir immédiatement de la boucle
for n in range(1, 100):
    if n * n > 50:
        print(f"Premier nombre dont le carré dépasse 50 : {n}")
        break

# continue : passer directement au tour suivant
for n in range(1, 11):
    if n % 2 == 0:
        continue            # on saute les nombres pairs
    print(f"Impair : {n}")

# --- 6. Boucles imbriquées -------------------------------------------------------------------
for row in range(1, 4):
    line = ""
    for col in range(1, 4):
        line += f"{row * col:4}"
    print(line)

# Dessiner un triangle
for i in range(1, 6):
    print("*" * i)

# --- 7. Exemple typique avec input() (à tester dans un terminal) ---------------------------------
# secret = 7
# guess = 0
# while guess != secret:
#     guess = int(input("Devine le nombre (1-10) : "))
#     if guess < secret:
#         print("Plus grand")
#     elif guess > secret:
#         print("Plus petit")
# print("Bravo !")
