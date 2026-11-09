"""
Leçon 10 : mini-projet - rapport annuel des ventes
==================================================

Objectif : à partir de donnees/ventes.csv, produire automatiquement
- un résumé dans le terminal (chiffres clés)
- un tableau de bord graphique (une image avec 4 graphiques)
- un fichier Excel avec les tableaux détaillés

Réunit : fonctions, pandas (filtrer, grouper), matplotlib, Excel.
"""

from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd

BASE_DIR = Path(__file__).parent
DATA_FILE = BASE_DIR / "donnees" / "ventes.csv"
OUTPUT_DIR = BASE_DIR / "sorties" / "rapport"
MONTH_NAMES = ["Jan", "Fév", "Mar", "Avr", "Mai", "Juin", "Juil", "Août", "Sep", "Oct", "Nov", "Déc"]
COLORS = ["#264653", "#2a9d8f", "#e9c46a", "#f4a261", "#e76f51"]


def load_sales(path):
    sales = pd.read_csv(path, parse_dates=["date"])
    sales["total"] = sales["quantity"] * sales["unit_price"]
    sales["month"] = sales["date"].dt.month
    return sales


def compute_key_figures(sales):
    monthly = sales.groupby("month")["total"].sum()
    return {
        "Chiffre d'affaires": f"{sales['total'].sum():,.0f} €".replace(",", " "),
        "Nombre de commandes": len(sales),
        "Panier moyen": f"{sales['total'].mean():.2f} €",
        "Articles vendus": int(sales["quantity"].sum()),
        "Meilleur mois": MONTH_NAMES[monthly.idxmax() - 1],
        "Meilleure ville": sales.groupby("city")["total"].sum().idxmax(),
        "Produit n°1": sales.groupby("product")["total"].sum().idxmax(),
    }


def print_key_figures(figures):
    print("=" * 40)
    print("RAPPORT DES VENTES 2025".center(40))
    print("=" * 40)
    for label, value in figures.items():
        print(f"{label:<22} {value:>17}")
    print("=" * 40)


def make_dashboard(sales, path):
    fig, axes = plt.subplots(2, 2, figsize=(14, 9))

    # 1. Évolution mensuelle
    monthly = sales.groupby("month")["total"].sum()
    ax = axes[0, 0]
    ax.bar(monthly.index, monthly.values, color=COLORS[1])
    ax.axhline(monthly.mean(), color=COLORS[4], linestyle="--", label=f"Moyenne : {monthly.mean():.0f} €")
    ax.set_xticks(range(1, 13))
    ax.set_xticklabels(MONTH_NAMES)
    ax.set_title("Chiffre d'affaires par mois")
    ax.legend()

    # 2. Répartition par catégorie
    by_category = sales.groupby("category")["total"].sum().sort_values(ascending=False)
    ax = axes[0, 1]
    ax.pie(by_category, labels=by_category.index, autopct="%1.0f %%", colors=COLORS, startangle=90, pctdistance=0.78,
           wedgeprops={"width": 0.45})                                  # anneau (donut)
    ax.set_title("Répartition par catégorie")

    # 3. Top 8 des produits
    top_products = sales.groupby("product")["total"].sum().nlargest(8).sort_values()
    ax = axes[1, 0]
    bars = ax.barh(top_products.index, top_products.values, color=COLORS[0])
    ax.bar_label(bars, fmt="%.0f €", padding=3)
    ax.set_title("Top 8 des produits")
    ax.set_xlim(0, top_products.max() * 1.2)

    # 4. Villes : chiffre d'affaires cumulé au fil de l'année
    cumulative = sales.pivot_table(index="month", columns="city", values="total", aggfunc="sum").fillna(0).cumsum()
    ax = axes[1, 1]
    for i, city in enumerate(cumulative.columns):
        ax.plot(cumulative.index, cumulative[city], marker="o", label=city, color=COLORS[i])
    ax.set_xticks(range(1, 13))
    ax.set_xticklabels(MONTH_NAMES)
    ax.set_title("Chiffre d'affaires cumulé par ville")
    ax.legend()
    ax.grid(alpha=0.3)

    fig.suptitle("Tableau de bord des ventes 2025", fontsize=18, fontweight="bold")
    fig.tight_layout()
    fig.savefig(path, dpi=120)
    plt.close(fig)


def export_excel(sales, figures, path):
    key_figures = pd.DataFrame(list(figures.items()), columns=["Indicateur", "Valeur"])

    monthly = sales.groupby("month").agg(commandes=("order_id", "count"), chiffre_affaires=("total", "sum"))
    monthly.index = MONTH_NAMES[: len(monthly)]

    pivot = sales.pivot_table(index="city", columns="category", values="total", aggfunc="sum",
                              margins=True, margins_name="Total").round(2)

    with pd.ExcelWriter(path) as writer:
        key_figures.to_excel(writer, sheet_name="Chiffres clés", index=False)
        monthly.round(2).to_excel(writer, sheet_name="Par mois")
        pivot.to_excel(writer, sheet_name="Villes x catégories")
        sales.to_excel(writer, sheet_name="Détail", index=False)


def main():
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    sales = load_sales(DATA_FILE)
    figures = compute_key_figures(sales)
    print_key_figures(figures)

    make_dashboard(sales, OUTPUT_DIR / "tableau_de_bord.png")
    export_excel(sales, figures, OUTPUT_DIR / "rapport_ventes.xlsx")
    print("\nFichiers créés dans sorties/rapport/ : tableau_de_bord.png, rapport_ventes.xlsx")


main()

# --- Pour aller plus loin -----------------------------------------------------------------------------------------
# - ajouter une option pour ne faire le rapport que d'une ville
# - comparer le 1er et le 2e semestre
# - faire le même rapport pour la météo (donnees/meteo.csv)
