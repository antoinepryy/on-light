"""
Leçon 10 : les fonctions
========================

Une fonction est un bloc de code auquel on donne un nom, pour le réutiliser.
- def  : définir la fonction
- les paramètres : les valeurs qu'on lui donne
- return : la valeur qu'elle renvoie
"""

# --- 1. Fonction sans paramètre --------------------------------------------------------------
def say_hello():
    print("Bonjour !")

say_hello()          # on "appelle" la fonction avec des parenthèses
say_hello()

# --- 2. Fonction avec paramètres ----------------------------------------------------------------
def greet(name):
    print(f"Bonjour {name} !")

greet("Alice")
greet("Bob")

# --- 3. return : renvoyer un résultat -------------------------------------------------------------
def add(a, b):
    return a + b

result = add(3, 4)          # on récupère la valeur renvoyée
print(result)               # 7
print(add(10, 20) * 2)      # 60

# Différence print / return :
# - print affiche à l'écran, mais la valeur est perdue
# - return renvoie la valeur pour pouvoir la réutiliser

def area_rectangle(width, height):
    return width * height

total_area = area_rectangle(4, 5) + area_rectangle(2, 3)
print(f"Surface totale : {total_area} m²")

# --- 4. Paramètres avec valeur par défaut -------------------------------------------------------------
def price_with_tax(price, rate=0.20):
    return price * (1 + rate)

print(price_with_tax(100))          # utilise rate=0.20 -> 120.0
print(price_with_tax(100, 0.055))   # taux réduit -> 105.5
print(price_with_tax(price=50, rate=0.10))   # paramètres nommés

# --- 5. Renvoyer plusieurs valeurs --------------------------------------------------------------------
def min_max(numbers):
    return min(numbers), max(numbers)

lowest, highest = min_max([8, 3, 12, 5])
print(f"Min : {lowest}, max : {highest}")

# --- 6. Fonction qui utilise une condition et une boucle ---------------------------------------------------
def is_even(n):
    return n % 2 == 0

def average(values):
    if not values:              # liste vide : éviter la division par zéro
        return 0
    return sum(values) / len(values)

print(is_even(4), is_even(7))
print(average([12, 15, 18]))
print(average([]))

# --- 7. Documenter une fonction ------------------------------------------------------------------------
def celsius_to_fahrenheit(celsius):
    """Convertit une température de degrés Celsius en Fahrenheit."""
    return celsius * 9 / 5 + 32

print(celsius_to_fahrenheit(20))
# help(celsius_to_fahrenheit)   # affiche la documentation

# --- 8. Portée des variables ----------------------------------------------------------------------------
def demo_scope():
    local_value = "je n'existe que dans la fonction"
    print(local_value)

demo_scope()
# print(local_value)    # ERREUR NameError : la variable n'existe pas en dehors

# --- 9. Exemple concret : découper un programme en fonctions ------------------------------------------------
def get_mention(grade):
    if grade >= 16:
        return "Très bien"
    if grade >= 14:
        return "Bien"
    if grade >= 12:
        return "Assez bien"
    if grade >= 10:
        return "Passable"
    return "Non admis"

def print_report(students):
    for name, grade in students.items():
        print(f"{name:<8} {grade:>5}  {get_mention(grade)}")

print_report({"Alice": 17, "Bob": 11, "Chloé": 8})
