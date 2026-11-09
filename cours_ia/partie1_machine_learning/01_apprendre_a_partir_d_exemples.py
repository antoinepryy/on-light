"""
Leçon 1 : qu'est-ce qu'"apprendre" pour une machine ?
=====================================================

Programmation classique : on écrit les RÈGLES, la machine calcule le résultat.
Apprentissage automatique (machine learning) : on donne des EXEMPLES,
la machine trouve elle-même la règle.

Ici, on le fait à la main, sans bibliothèque d'IA, pour comprendre le principe :
trouver la droite qui relie les heures de révision à la note obtenue.
"""

import random
from pathlib import Path

import matplotlib.pyplot as plt

output_dir = Path(__file__).parent / "sorties"
output_dir.mkdir(exist_ok=True)
random.seed(0)

# --- 1. Les exemples (les "données d'entraînement") --------------------------------------------------
# Pour chaque élève : heures de révision -> note obtenue
hours = [random.uniform(0, 10) for _ in range(30)]
grades = [5 + 1.3 * h + random.gauss(0, 1.5) for h in hours]     # la "vraie" règle est cachée ici

for h, g in list(zip(hours, grades))[:5]:
    print(f"{h:4.1f} h de révision -> note {g:4.1f}")

# --- 2. Le modèle : une droite  note = a * heures + b ------------------------------------------------------
# a et b sont les PARAMÈTRES du modèle. Apprendre = trouver les bons a et b.
def predict(a, b, x):
    return a * x + b


# --- 3. Mesurer l'erreur ---------------------------------------------------------------------------------------
# Pour chaque exemple : écart entre la prédiction et la vraie note, au carré (pour qu'il soit positif).
# On fait la moyenne : c'est l'erreur quadratique moyenne (MSE).
def mean_squared_error(a, b):
    total = 0
    for x, y in zip(hours, grades):
        total += (predict(a, b, x) - y) ** 2
    return total / len(hours)


print(f"\nErreur avec a=0, b=10 (on prédit toujours 10) : {mean_squared_error(0, 10):.2f}")
print(f"Erreur avec a=1, b=5                         : {mean_squared_error(1, 5):.2f}")

# --- 4. Apprendre : ajuster a et b petit à petit pour réduire l'erreur ----------------------------------------------
# Méthode de la "descente de gradient" : on regarde dans quel sens l'erreur diminue,
# et on fait un petit pas dans ce sens. On recommence beaucoup de fois.
a, b = 0.0, 0.0
learning_rate = 0.01          # taille des pas
history = []

for step in range(2001):
    # direction dans laquelle l'erreur augmente (dérivées), calculée sur tous les exemples
    grad_a = sum(2 * (predict(a, b, x) - y) * x for x, y in zip(hours, grades)) / len(hours)
    grad_b = sum(2 * (predict(a, b, x) - y) for x, y in zip(hours, grades)) / len(hours)

    # on fait un pas dans la direction opposée
    a -= learning_rate * grad_a
    b -= learning_rate * grad_b

    if step in (0, 10, 50, 200, 2000):
        history.append((step, a, b))
        print(f"Étape {step:>4} : a = {a:5.2f}, b = {b:5.2f}, erreur = {mean_squared_error(a, b):6.2f}")

print(f"\nRègle apprise : note = {a:.2f} x heures + {b:.2f}")
print("(la règle cachée était : note = 1.30 x heures + 5.00, plus un peu de hasard)")

# --- 5. Utiliser le modèle sur un nouvel élève ------------------------------------------------------------------------
new_hours = 6
print(f"Prédiction pour {new_hours} h de révision : {predict(a, b, new_hours):.1f}/20")

# --- 6. Visualiser l'apprentissage -----------------------------------------------------------------------------------------
plt.figure(figsize=(9, 6))
plt.scatter(hours, grades, color="gray", label="Exemples")
for step, step_a, step_b in history:
    plt.plot([0, 10], [predict(step_a, step_b, 0), predict(step_a, step_b, 10)], label=f"Étape {step}")
plt.title("La droite s'ajuste aux exemples au fil de l'apprentissage")
plt.xlabel("Heures de révision")
plt.ylabel("Note")
plt.legend()
plt.grid(alpha=0.3)
plt.savefig(output_dir / "01_apprentissage.png", dpi=120)
plt.close()
print("\nGraphique : sorties/01_apprentissage.png")

# --- Vocabulaire ---------------------------------------------------------------------------------------------------------------
# - données d'entraînement : les exemples dont on connaît la réponse
# - modèle                 : la forme de la règle (ici une droite)
# - paramètres             : les valeurs que le modèle apprend (a et b)
# - erreur (ou "perte")    : ce qu'on cherche à rendre la plus petite possible
# - entraînement           : la boucle qui ajuste les paramètres
# - prédiction             : utiliser le modèle sur un cas nouveau
#
# Toutes les IA, y compris ChatGPT ou Claude, reposent sur ce principe,
# avec des milliards de paramètres au lieu de deux.
