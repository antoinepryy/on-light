"""
Leçon 6 : regrouper et résumer (groupby)
========================================

groupby répond aux questions du type "... PAR ville", "... PAR mois", "... PAR catégorie".
Principe : 1. découper le tableau en groupes
           2. calculer quelque chose sur chaque groupe (somme, moyenne...)
           3. rassembler les résultats
"""

from pathlib import Path

import pandas as pd

pd.set_option("display.width", 120)
data_dir = Path(__file__).parent / "donnees"

sales = pd.read_csv(data_dir / "ventes.csv", parse_dates=["date"])
sales["total"] = sales["quantity"] * sales["unit_price"]
sales["month"] = sales["date"].dt.month

# --- 1. Un calcul par groupe --------------------------------------------------------------------------------
print("--- Chiffre d'affaires par ville ---")
print(sales.groupby("city")["total"].sum())

print("\n--- Panier moyen par catégorie ---")
print(sales.groupby("category")["total"].mean().round(2))

print("\n--- Trié du plus grand au plus petit ---")
print(sales.groupby("product")["quantity"].sum().sort_values(ascending=False))

# --- 2. Plusieurs calculs d'un coup : agg ----------------------------------------------------------------------------
print("\n--- Résumé par ville ---")
summary = sales.groupby("city").agg(
    orders=("order_id", "count"),
    revenue=("total", "sum"),
    average_basket=("total", "mean"),
    items=("quantity", "sum"),
)
print(summary.round(2).sort_values("revenue", ascending=False))

# --- 3. Grouper sur deux colonnes ----------------------------------------------------------------------------------------
print("\n--- Chiffre d'affaires par ville et catégorie ---")
by_city_category = sales.groupby(["city", "category"])["total"].sum().round(2)
print(by_city_category)

# --- 4. Tableau croisé (comme un tableau croisé dynamique Excel) ----------------------------------------------------------------
print("\n--- Tableau croisé : villes en lignes, catégories en colonnes ---")
pivot = sales.pivot_table(
    index="city",
    columns="category",
    values="total",
    aggfunc="sum",
    margins=True,              # ajoute les totaux
    margins_name="Total",
)
print(pivot.round(0))

# --- 5. Évolution dans le temps -------------------------------------------------------------------------------------------------------
print("\n--- Chiffre d'affaires par mois ---")
monthly = sales.groupby("month")["total"].sum()
print(monthly.round(2))

best = monthly.idxmax()                    # l'étiquette de la plus grande valeur
print(f"Meilleur mois : {best} ({monthly.max():.2f} €)")

# Évolution en % par rapport au mois précédent
print("\n--- Évolution d'un mois sur l'autre (%) ---")
print((monthly.pct_change() * 100).round(1))

# Cumul sur l'année
print("\n--- Chiffre d'affaires cumulé ---")
print(monthly.cumsum().round(0))

# --- 6. Part de chaque catégorie dans le total -------------------------------------------------------------------------------------------
by_category = sales.groupby("category")["total"].sum()
shares = (by_category / by_category.sum() * 100).round(1)
print("\n--- Part de chaque catégorie (%) ---")
print(shares.sort_values(ascending=False))

# --- 7. Transformer le résultat en tableau "normal" --------------------------------------------------------------------------------------------
# reset_index remet la colonne de regroupement comme une colonne classique
table = sales.groupby("city")["total"].sum().reset_index()
table.columns = ["ville", "chiffre_affaires"]
print("\n--- Résultat prêt à être exporté ---")
print(table)
