"""
Leçon 2 : premier graphique avec matplotlib
===========================================

matplotlib dessine des graphiques à partir de listes de nombres.
Installation : pip install matplotlib

Les graphiques sont enregistrés dans le dossier "sorties".
"""

from pathlib import Path

import matplotlib.pyplot as plt

output_dir = Path(__file__).parent / "sorties"
output_dir.mkdir(exist_ok=True)

# --- 1. Une courbe en 4 lignes -------------------------------------------------------------------------
months = ["Jan", "Fév", "Mar", "Avr", "Mai", "Juin"]
visitors = [120, 135, 160, 158, 190, 240]

plt.plot(months, visitors)                        # x, puis y
plt.savefig(output_dir / "02_courbe_simple.png")
plt.close()                                       # on "range" le graphique avant d'en commencer un autre

# --- 2. Le même graphique, lisible ------------------------------------------------------------------------
# Un bon graphique a TOUJOURS : un titre, des noms d'axes, et si besoin une légende.
plt.figure(figsize=(8, 5))                        # taille en pouces (largeur, hauteur)
plt.plot(months, visitors, marker="o", color="steelblue", linewidth=2)
plt.title("Visiteurs du site par mois")
plt.xlabel("Mois")
plt.ylabel("Nombre de visiteurs")
plt.grid(alpha=0.3)                               # grille légère
plt.savefig(output_dir / "02_courbe_propre.png", dpi=120)
plt.close()

# --- 3. Plusieurs courbes + légende ---------------------------------------------------------------------------
visitors_2024 = [100, 110, 115, 140, 150, 170]

plt.figure(figsize=(8, 5))
plt.plot(months, visitors_2024, marker="o", label="2024", color="lightgray")
plt.plot(months, visitors, marker="o", label="2025", color="steelblue", linewidth=2)
plt.title("Visiteurs : 2025 comparé à 2024")
plt.xlabel("Mois")
plt.ylabel("Visiteurs")
plt.legend()                                      # utilise les "label" de chaque courbe
plt.grid(alpha=0.3)
plt.savefig(output_dir / "02_deux_courbes.png", dpi=120)
plt.close()

# --- 4. Afficher une valeur sur le graphique ------------------------------------------------------------------------
best_index = visitors.index(max(visitors))

plt.figure(figsize=(8, 5))
plt.plot(months, visitors, marker="o", color="steelblue", linewidth=2)
plt.annotate(
    f"Record : {visitors[best_index]}",
    xy=(best_index, visitors[best_index]),             # point visé
    xytext=(best_index - 2, visitors[best_index] - 10),  # position du texte
    arrowprops={"arrowstyle": "->"},
)
plt.ylim(0, 280)                                   # l'axe des y commence à 0 : évite d'exagérer les écarts
plt.title("Visiteurs du site par mois")
plt.ylabel("Visiteurs")
plt.savefig(output_dir / "02_annotation.png", dpi=120)
plt.close()

# --- 5. Une courbe calculée ---------------------------------------------------------------------------------------------
# Évolution d'une épargne de 1000 € placée à 5 % par an
years = list(range(0, 21))
savings = [1000 * 1.05 ** year for year in years]

plt.figure(figsize=(8, 5))
plt.plot(years, savings, color="seagreen", linewidth=2)
plt.fill_between(years, savings, alpha=0.2, color="seagreen")
plt.title("1000 € placés à 5 % par an")
plt.xlabel("Années")
plt.ylabel("Montant (€)")
plt.grid(alpha=0.3)
plt.savefig(output_dir / "02_epargne.png", dpi=120)
plt.close()

print("Graphiques créés dans sorties/ (fichiers 02_*)")

# --- Pour ouvrir le graphique dans une fenêtre ----------------------------------------------------------------------------
# Remplacer plt.savefig(...) et plt.close() par :
# plt.show()
