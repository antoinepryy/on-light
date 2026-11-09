"""
Leçon 2 : prédire un nombre (régression) avec scikit-learn
==========================================================

scikit-learn est LA bibliothèque de machine learning classique en Python.
Installation : pip install scikit-learn

Exemple : estimer le prix d'un appartement à partir de sa surface, du nombre de pièces
et de la distance au centre-ville.

Les étapes sont toujours les mêmes :
  1. préparer les données (X = ce qu'on connaît, y = ce qu'on veut prédire)
  2. séparer entraînement / test
  3. entraîner (fit)
  4. évaluer sur le test
  5. prédire (predict)
"""

from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, r2_score
from sklearn.model_selection import train_test_split

output_dir = Path(__file__).parent / "sorties"
output_dir.mkdir(exist_ok=True)

# --- 1. Des données (fictives) ----------------------------------------------------------------------------
rng = np.random.default_rng(42)
n = 300
surface = rng.uniform(20, 130, n)
rooms = np.clip(np.round(surface / 25 + rng.normal(0, 0.7, n)), 1, 6)
distance = rng.uniform(0, 15, n)
price = 2800 * surface + 9000 * rooms - 4500 * distance + 30000 + rng.normal(0, 25000, n)

flats = pd.DataFrame({"surface": surface.round(), "rooms": rooms, "distance_km": distance.round(1), "price": price.round(-3)})
print(flats.head())

# --- 2. X (les caractéristiques) et y (la cible) --------------------------------------------------------------
X = flats[["surface", "rooms", "distance_km"]]
y = flats["price"]

# --- 3. Séparer : 80 % pour apprendre, 20 % pour vérifier -----------------------------------------------------------
# Règle d'or : on évalue TOUJOURS sur des données que le modèle n'a jamais vues.
# Sinon c'est comme donner les réponses d'un examen avant l'examen.
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=0)
print(f"\nEntraînement : {len(X_train)} appartements, test : {len(X_test)}")

# --- 4. Entraîner ---------------------------------------------------------------------------------------------------------
model = LinearRegression()
model.fit(X_train, y_train)

print("\nCe que le modèle a appris :")
for name, coefficient in zip(X.columns, model.coef_):
    print(f"  {name:<12} : {coefficient:+10.0f} € par unité")
print(f"  {'constante':<12} : {model.intercept_:+10.0f} €")

# --- 5. Évaluer sur le test --------------------------------------------------------------------------------------------------
predictions = model.predict(X_test)
mae = mean_absolute_error(y_test, predictions)
r2 = r2_score(y_test, predictions)
print(f"\nErreur moyenne : {mae:,.0f} €".replace(",", " "))
print(f"Score R² : {r2:.2f}  (1 = parfait, 0 = pas mieux que prédire la moyenne)")

comparison = pd.DataFrame({"réel": y_test.values[:5], "prédit": predictions[:5].round(-3)})
print("\nQuelques exemples du test :")
print(comparison)

# --- 6. Prédire pour un nouvel appartement ------------------------------------------------------------------------------------
new_flat = pd.DataFrame({"surface": [65], "rooms": [3], "distance_km": [2.5]})
estimate = model.predict(new_flat)[0]
print(f"\nEstimation pour 65 m², 3 pièces, à 2,5 km : {estimate:,.0f} €".replace(",", " "))

# --- 7. Visualiser : prédit contre réel ------------------------------------------------------------------------------------------------
plt.figure(figsize=(7, 7))
plt.scatter(y_test, predictions, alpha=0.7)
limits = [y.min(), y.max()]
plt.plot(limits, limits, color="red", linestyle="--", label="Prédiction parfaite")
plt.title("Prix prédits contre prix réels (données de test)")
plt.xlabel("Prix réel (€)")
plt.ylabel("Prix prédit (€)")
plt.legend()
plt.grid(alpha=0.3)
plt.savefig(output_dir / "02_predit_vs_reel.png", dpi=120)
plt.close()
print("\nGraphique : sorties/02_predit_vs_reel.png")

# --- À retenir ------------------------------------------------------------------------------------------------------------------------------
# model = LinearRegression()   choisir un modèle
# model.fit(X_train, y_train)  apprendre
# model.predict(X_test)        prédire
# Ces trois lignes sont les mêmes pour presque tous les modèles de scikit-learn.
