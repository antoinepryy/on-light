"""
Exercices
=========

Complète chaque fonction à la place de `pass`, puis lance :
    python3 exercices.py

Le programme vérifie automatiquement tes réponses.
Les solutions sont dans solutions.py (à ne regarder qu'après avoir essayé !).
"""


# --- Leçons 1 à 3 : variables et opérations ------------------------------------------------

def rectangle_perimeter(width, height):
    """Renvoie le périmètre d'un rectangle."""
    pass


def price_incl_tax(price_excl_tax):
    """Renvoie le prix TTC (TVA 20 %), arrondi à 2 décimales."""
    pass


# --- Leçon 4 : chaînes ---------------------------------------------------------------------------

def initials(first_name, last_name):
    """"jean", "dupont" -> "J.D." """
    pass


def is_palindrome(word):
    """Renvoie True si le mot se lit pareil dans les deux sens ("radar"). Ignorer les majuscules."""
    pass


# --- Leçon 5 : conditions -------------------------------------------------------------------------

def ticket_price(age):
    """Moins de 12 ans : 5 €, 65 ans et plus : 7 €, sinon : 10 €."""
    pass


# --- Leçon 6 : boucles ---------------------------------------------------------------------------------

def sum_up_to(n):
    """Renvoie 1 + 2 + ... + n (avec une boucle)."""
    pass


def count_vowels(text):
    """Compte les voyelles (a, e, i, o, u, y) dans un texte, majuscules comprises."""
    pass


# --- Leçon 7 : listes -----------------------------------------------------------------------------------

def only_positive(numbers):
    """Renvoie une nouvelle liste avec seulement les nombres strictement positifs."""
    pass


def second_largest(numbers):
    """Renvoie le 2e plus grand nombre de la liste (on suppose au moins 2 valeurs différentes)."""
    pass


# --- Leçon 8 : dictionnaires -----------------------------------------------------------------------------

def cart_total(cart, prices):
    """
    cart   = {"pain": 2, "lait": 1}          (quantités)
    prices = {"pain": 1.20, "lait": 0.95}    (prix unitaires)
    Renvoie le total arrondi à 2 décimales : 3.35
    """
    pass


def best_student(grades):
    """grades = {"Alice": 15, "Bob": 18} -> renvoie "Bob" """
    pass


# --- Défi : tout réunir (chaînes + boucles + dictionnaires) ----------------------------------------

def format_usernames(full_names):
    """
    Crée un identifiant pour chaque personne : initiale du prénom + "." + nom, en minuscules.
    Le prénom est le premier mot, le nom est le dernier mot.
        "Jean Dupont" -> "j.dupont"
    Si un identifiant existe déjà, on ajoute un numéro à partir de 2 :
        ["Jean Dupont", "Julie Dupont", "Jacques Dupont"] -> ["j.dupont", "j.dupont2", "j.dupont3"]
    Astuce : un dictionnaire peut compter combien de fois chaque identifiant a déjà servi.
    """
    pass


# ------------------------------------------------------------------------------------------------
# Vérification automatique (ne pas modifier)
# ------------------------------------------------------------------------------------------------

def check(label, func, args, expected):
    try:
        result = func(*args)
    except Exception as error:
        print(f"  [ERREUR] {label}{args} -> {type(error).__name__}: {error}")
        return False
    if result == expected:
        print(f"  [OK]     {label}{args} = {result!r}")
        return True
    print(f"  [FAUX]   {label}{args} = {result!r}, attendu {expected!r}")
    return False


def run_checks(module):
    tests = [
        ("rectangle_perimeter", (4, 3), 14),
        ("price_incl_tax", (19.99,), 23.99),
        ("initials", ("jean", "dupont"), "J.D."),
        ("is_palindrome", ("Radar",), True),
        ("is_palindrome", ("python",), False),
        ("ticket_price", (8,), 5),
        ("ticket_price", (30,), 10),
        ("ticket_price", (65,), 7),
        ("sum_up_to", (10,), 55),
        ("count_vowels", ("Bonjour Python",), 5),
        ("only_positive", ([3, -1, 0, 8, -5],), [3, 8]),
        ("second_largest", ([4, 9, 2, 7],), 7),
        ("cart_total", ({"pain": 2, "lait": 1}, {"pain": 1.20, "lait": 0.95}), 3.35),
        ("best_student", ({"Alice": 15, "Bob": 18, "Chloé": 12},), "Bob"),
        ("format_usernames", (["Jean Dupont"],), ["j.dupont"]),
        ("format_usernames", (["Jean Dupont", "julie DUPONT", "Marie-Claire Durand", "Jacques Dupont"],),
         ["j.dupont", "j.dupont2", "m.durand", "j.dupont3"]),
    ]
    passed = sum(check(name, getattr(module, name), args, expected) for name, args, expected in tests)
    print(f"\nScore : {passed}/{len(tests)}")


if __name__ == "__main__":
    import sys
    run_checks(sys.modules[__name__])
