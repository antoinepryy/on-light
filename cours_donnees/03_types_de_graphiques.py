"""
Leçon 3 : choisir le bon type de graphique
==========================================

- courbe (plot)         : une évolution dans le temps
- barres (bar / barh)   : comparer des catégories
- camembert (pie)       : des parts d'un total (peu de catégories !)
- nuage de points       : la relation entre deux mesures
- histogramme (hist)    : la répartition des valeurs
"""

import random
from pathlib import Path

import matplotlib.pyplot as plt

output_dir = Path(__file__).parent / "sorties"
output_dir.mkdir(exist_ok=True)

random.seed(1)

# --- 1. Barres verticales : comparer ----------------------------------------------------------------------
cities = ["Metz", "Nancy", "Strasbourg", "Épinal"]
revenue = [7200, 6100, 5300, 1900]

plt.figure(figsize=(8, 5))
bars = plt.bar(cities, revenue, color="steelblue")
plt.bar_label(bars, fmt="%d €")                   # valeur au-dessus de chaque barre
plt.title("Chiffre d'affaires par ville")
plt.ylabel("€")
plt.savefig(output_dir / "03_barres.png", dpi=120)
plt.close()

# --- 2. Barres horizontales : pratique pour les noms longs, et pour un classement ----------------------------------
products = ["Jeu de société", "Casque", "Clavier", "Dictionnaire", "BD"]
sold = [48, 41, 37, 30, 22]

plt.figure(figsize=(8, 5))
plt.barh(products[::-1], sold[::-1], color="darkorange")    # inversé pour avoir le 1er en haut
plt.title("Top 5 des produits")
plt.xlabel("Quantité vendue")
plt.tight_layout()                                # évite que les noms soient coupés
plt.savefig(output_dir / "03_barres_horizontales.png", dpi=120)
plt.close()

# --- 3. Barres groupées : deux séries côte à côte ----------------------------------------------------------------
revenue_2024 = [6500, 6300, 4200, 2100]
positions = range(len(cities))
width = 0.4

plt.figure(figsize=(8, 5))
plt.bar([p - width / 2 for p in positions], revenue_2024, width, label="2024", color="lightgray")
plt.bar([p + width / 2 for p in positions], revenue, width, label="2025", color="steelblue")
plt.xticks(list(positions), cities)
plt.legend()
plt.title("Chiffre d'affaires : 2024 et 2025")
plt.savefig(output_dir / "03_barres_groupees.png", dpi=120)
plt.close()

# --- 4. Camembert : parts d'un total --------------------------------------------------------------------------------
plt.figure(figsize=(6, 6))
plt.pie(revenue, labels=cities, autopct="%1.0f %%", startangle=90)
plt.title("Répartition du chiffre d'affaires")
plt.savefig(output_dir / "03_camembert.png", dpi=120)
plt.close()
# Conseil : au-delà de 4 ou 5 parts, préférer des barres (plus facile à comparer).

# --- 5. Nuage de points : y a-t-il un lien entre deux mesures ? ----------------------------------------------------------
hours_studied = [random.uniform(0, 10) for _ in range(60)]
grades = [min(20, max(0, 6 + 1.2 * h + random.gauss(0, 2))) for h in hours_studied]

plt.figure(figsize=(8, 5))
plt.scatter(hours_studied, grades, color="purple", alpha=0.6)
plt.title("Note obtenue selon les heures de révision")
plt.xlabel("Heures de révision")
plt.ylabel("Note /20")
plt.grid(alpha=0.3)
plt.savefig(output_dir / "03_nuage_de_points.png", dpi=120)
plt.close()

# --- 6. Histogramme : comment les valeurs sont-elles réparties ? -------------------------------------------------------------
heights = [random.gauss(170, 9) for _ in range(500)]

plt.figure(figsize=(8, 5))
plt.hist(heights, bins=20, color="teal", edgecolor="white")
plt.axvline(sum(heights) / len(heights), color="red", linestyle="--", label="Moyenne")
plt.title("Taille de 500 personnes")
plt.xlabel("Taille (cm)")
plt.ylabel("Nombre de personnes")
plt.legend()
plt.savefig(output_dir / "03_histogramme.png", dpi=120)
plt.close()

# --- 7. Plusieurs graphiques dans une seule image (subplots) ----------------------------------------------------------------------
# fig = l'image entière, axes = la grille de graphiques
fig, axes = plt.subplots(2, 2, figsize=(11, 8))

axes[0, 0].bar(cities, revenue, color="steelblue")
axes[0, 0].set_title("Barres")

axes[0, 1].pie(revenue, labels=cities, autopct="%1.0f %%")
axes[0, 1].set_title("Camembert")

axes[1, 0].scatter(hours_studied, grades, color="purple", alpha=0.6)
axes[1, 0].set_title("Nuage de points")

axes[1, 1].hist(heights, bins=20, color="teal", edgecolor="white")
axes[1, 1].set_title("Histogramme")

fig.suptitle("Quatre types de graphiques", fontsize=16)
fig.tight_layout()
fig.savefig(output_dir / "03_quatre_graphiques.png", dpi=120)
plt.close(fig)

print("Graphiques créés dans sorties/ (fichiers 03_*)")
