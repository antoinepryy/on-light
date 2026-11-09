"""
Leçon 7 : apprentissage NON supervisé - regrouper des clients
=============================================================

Jusqu'ici, les exemples avaient une réponse connue (le prix, l'espèce, le sentiment) :
c'est l'apprentissage SUPERVISÉ.

Parfois, on n'a pas de réponse : on veut que la machine trouve seule des groupes.
C'est l'apprentissage NON SUPERVISÉ. Exemple : segmenter une clientèle.

Algorithme : K-means
  1. placer K centres au hasard
  2. rattacher chaque client au centre le plus proche
  3. déplacer chaque centre au milieu de ses clients
  4. recommencer jusqu'à ce que ça ne bouge plus
"""

from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler

pd.set_option("display.width", 120)
output_dir = Path(__file__).parent / "sorties"
output_dir.mkdir(exist_ok=True)

# --- 1. Des clients (fictifs) : âge et dépenses annuelles -----------------------------------------------------------
rng = np.random.default_rng(7)
profiles = [(22, 300, 60), (38, 1500, 80), (55, 700, 70), (45, 3200, 30)]   # (âge moyen, dépense moyenne, nombre)
ages, spending = [], []
for mean_age, mean_spending, count in profiles:
    ages.extend(rng.normal(mean_age, 5, count))
    spending.extend(rng.normal(mean_spending, mean_spending * 0.2, count))

customers = pd.DataFrame({"age": np.round(ages), "annual_spending": np.round(spending)})
print(customers.describe().round(0))

# --- 2. Mettre les mesures à la même échelle ------------------------------------------------------------------------------
# Sans ça, les dépenses (en milliers) écraseraient l'âge (en dizaines) dans le calcul des distances.
scaler = StandardScaler()
X = scaler.fit_transform(customers)

# --- 3. Combien de groupes ? La méthode du "coude" -------------------------------------------------------------------------------
inertias = []
for k in range(1, 9):
    inertias.append(KMeans(n_clusters=k, n_init=10, random_state=0).fit(X).inertia_)

plt.figure(figsize=(7, 4))
plt.plot(range(1, 9), inertias, marker="o")
plt.title("Méthode du coude : on choisit K là où la courbe se plie")
plt.xlabel("Nombre de groupes K")
plt.ylabel("Dispersion dans les groupes")
plt.grid(alpha=0.3)
plt.savefig(output_dir / "07_coude.png", dpi=120)
plt.close()

# --- 4. Regrouper en 4 groupes ------------------------------------------------------------------------------------------------------------
kmeans = KMeans(n_clusters=4, n_init=10, random_state=0)
customers["group"] = kmeans.fit_predict(X)

summary = customers.groupby("group").agg(
    clients=("age", "count"),
    average_age=("age", "mean"),
    average_spending=("annual_spending", "mean"),
).round(0)
print("\nProfil de chaque groupe :")
print(summary)

# C'est à l'humain de donner un sens aux groupes trouvés
print("\nInterprétation possible :")
for group, row in summary.iterrows():
    age_label = "jeunes" if row["average_age"] < 30 else "seniors" if row["average_age"] > 50 else "actifs"
    spending_label = "gros acheteurs" if row["average_spending"] > 2000 else "petits acheteurs" if row["average_spending"] < 500 else "acheteurs réguliers"
    print(f"  groupe {group} : {age_label}, {spending_label} ({int(row['clients'])} clients)")

# --- 5. Visualiser --------------------------------------------------------------------------------------------------------------------------------
plt.figure(figsize=(8, 6))
for group in sorted(customers["group"].unique()):
    members = customers[customers["group"] == group]
    plt.scatter(members["age"], members["annual_spending"], label=f"Groupe {group}", alpha=0.7)
centers = scaler.inverse_transform(kmeans.cluster_centers_)
plt.scatter(centers[:, 0], centers[:, 1], color="black", marker="X", s=200, label="Centres")
plt.title("Segmentation des clients avec K-means")
plt.xlabel("Âge")
plt.ylabel("Dépenses annuelles (€)")
plt.legend()
plt.savefig(output_dir / "07_groupes.png", dpi=120)
plt.close()

print("\nGraphiques : sorties/07_coude.png et sorties/07_groupes.png")
