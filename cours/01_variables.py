"""
Leçon 1 : les variables
=======================

Une variable est une "boîte" avec un nom, dans laquelle on range une valeur.
On crée une variable avec le signe = (qui veut dire "ranger dans", pas "égal").

Lancer ce fichier :  python3 01_variables.py
"""

# --- 1. Créer une variable ---------------------------------------------------
age = 25
first_name = "Alice"

print(age)          # affiche 25
print(first_name)   # affiche Alice

# --- 2. Afficher du texte et des variables ensemble ---------------------------
# Méthode simple : séparer par des virgules
print("Prénom :", first_name, "- âge :", age)

# Méthode recommandée : les f-strings (un f devant les guillemets)
print(f"{first_name} a {age} ans.")

# --- 3. Changer la valeur d'une variable --------------------------------------
score = 10
print(f"Score de départ : {score}")

score = 15                 # on remplace l'ancienne valeur
print(f"Nouveau score : {score}")

score = score + 5          # on part de l'ancienne valeur pour calculer la nouvelle
print(f"Après bonus : {score}")

score += 5                 # raccourci pour : score = score + 5
print(f"Après un 2e bonus : {score}")

# --- 4. Règles de nommage ------------------------------------------------------
# Autorisé : lettres, chiffres, underscore _ (mais pas de chiffre au début)
# Convention Python : tout en minuscules, mots séparés par _  (snake_case)
total_price = 42.5
user_2 = "Bob"

# Interdit (décommenter pour voir l'erreur) :
# 2user = "Bob"        -> commence par un chiffre
# total price = 42.5   -> espace
# class = "A"          -> mot réservé de Python

# Python distingue majuscules et minuscules : ce sont deux variables différentes
city = "Metz"
City = "Nancy"
print(city, City)

# --- 5. Affectations pratiques -------------------------------------------------
x, y = 3, 7                 # plusieurs variables d'un coup
print(f"x = {x}, y = {y}")

x, y = y, x                 # échanger deux valeurs
print(f"Après échange : x = {x}, y = {y}")

a = b = 0                   # même valeur pour plusieurs variables
print(a, b)

# --- À retenir -----------------------------------------------------------------
# - nom = valeur  crée ou modifie une variable
# - print(f"... {variable} ...") pour afficher proprement
# - des noms clairs en snake_case : total_price plutôt que tp
