"""
Leçon 4 : les chaînes de caractères (textes)
============================================
"""

# --- 1. Écrire un texte ----------------------------------------------------------
single = 'Bonjour'
double = "Il fait beau aujourd'hui"      # guillemets doubles si le texte contient '
multi_line = """Ceci est
un texte sur
plusieurs lignes"""

print(single)
print(double)
print(multi_line)

print("Ligne 1\nLigne 2")    # \n = retour à la ligne
print("Col1\tCol2")          # \t = tabulation

# --- 2. Longueur et accès aux caractères -------------------------------------------
word = "Python"
print(len(word))      # nombre de caractères : 6

# Chaque caractère a une position (un index) qui commence à 0
#   P  y  t  h  o  n
#   0  1  2  3  4  5
#  -6 -5 -4 -3 -2 -1
print(word[0])        # P  (premier)
print(word[2])        # t
print(word[-1])       # n  (dernier)

# --- 3. Découper une partie (slicing) : [début:fin] (fin non incluse) ----------------
print(word[0:3])      # Pyt
print(word[2:])       # thon  (de l'index 2 jusqu'à la fin)
print(word[:2])       # Py    (du début jusqu'à l'index 2 exclu)
print(word[::-1])     # nohtyP (texte à l'envers)

# --- 4. Méthodes utiles ---------------------------------------------------------------
sentence = "  Le Python c'est Génial  "

print(sentence.upper())                # EN MAJUSCULES
print(sentence.lower())                # en minuscules
print(sentence.strip())                # enlève les espaces au début et à la fin
print(sentence.replace("Génial", "super"))
print(sentence.count("e"))             # nombre de "e"
print(sentence.strip().startswith("Le"))   # True

# Les méthodes ne modifient PAS la variable, elles renvoient un nouveau texte
print(sentence)                        # inchangé
cleaned = sentence.strip()             # il faut stocker le résultat
print(f"[{cleaned}]")

# --- 5. Chercher dans un texte ---------------------------------------------------------
email = "alice@example.com"
print("@" in email)                    # True
print(email.find("@"))                 # position du @ : 5
print(email.split("@"))                # découpe : ['alice', 'example.com']

# --- 6. Assembler des textes ---------------------------------------------------------------
first_name = "Alice"
last_name = "Martin"

print(first_name + " " + last_name)            # concaténation
print(f"{first_name} {last_name.upper()}")     # f-string (plus lisible)
print("-".join(["2026", "09", "17"]))          # 2026-09-17

# Mise en forme dans les f-strings
price = 7.5
print(f"Prix : {price:.2f} €")        # 7.50
print(f"[{'gauche':<10}]")            # aligné à gauche sur 10 caractères
print(f"[{'droite':>10}]")            # aligné à droite
print(f"[{'centre':^10}]")            # centré

# --- Exemple concret : créer un identifiant ------------------------------------------------
full_name = "  Jean DUPONT "
parts = full_name.strip().lower().split(" ")
username = parts[0][0] + parts[1]      # première lettre du prénom + nom
print(f"Identifiant : {username}")     # jdupont
