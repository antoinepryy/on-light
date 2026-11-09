"""
Leçon 5 : filtrer, trier, travailler avec les dates
===================================================
"""

from pathlib import Path

import pandas as pd

pd.set_option("display.width", 120)
data_dir = Path(__file__).parent / "donnees"

# parse_dates : la colonne "date" devient une vraie date (et plus du texte)
sales = pd.read_csv(data_dir / "ventes.csv", parse_dates=["date"])
sales["total"] = sales["quantity"] * sales["unit_price"]

# --- 1. Filtrer avec une condition --------------------------------------------------------------------------
# sales["city"] == "Metz" donne une colonne de True/False ; on garde les lignes True
metz = sales[sales["city"] == "Metz"]
print(f"Ventes à Metz : {len(metz)}")
print(metz.head())

big_orders = sales[sales["total"] >= 100]
print(f"\nVentes de 100 € ou plus : {len(big_orders)}")

# --- 2. Combiner des conditions : & (et), | (ou), ~ (non) -----------------------------------------------------------
# Chaque condition DOIT être entre parenthèses
games_in_nancy = sales[(sales["category"] == "Jeux") & (sales["city"] == "Nancy")]
print(f"\nJeux vendus à Nancy : {len(games_in_nancy)}")

metz_or_nancy = sales[(sales["city"] == "Metz") | (sales["city"] == "Nancy")]
print(f"Ventes à Metz ou Nancy : {len(metz_or_nancy)}")

# Plus simple pour une liste de valeurs : isin
lorraine = sales[sales["city"].isin(["Metz", "Nancy", "Épinal"])]
print(f"Ventes en Lorraine : {len(lorraine)}")

not_books = sales[~(sales["category"] == "Livres")]
print(f"Ventes hors livres : {len(not_books)}")

# --- 3. Filtrer sur du texte -------------------------------------------------------------------------------------------
keyboards_and_usb = sales[sales["product"].str.contains("Clavier|Clé")]
print(f"\nProduits contenant 'Clavier' ou 'Clé' : {sorted(keyboards_and_usb['product'].unique())}")

# --- 4. Trier ---------------------------------------------------------------------------------------------------------------
print("\n--- Les 5 plus grosses ventes ---")
print(sales.sort_values("total", ascending=False).head(5))

print("\n--- Tri sur deux colonnes : ville (A-Z) puis total (décroissant) ---")
print(sales.sort_values(["city", "total"], ascending=[True, False]).head(8))

# Raccourci pour le top N
print("\n--- nlargest ---")
print(sales.nlargest(3, "quantity")[["date", "product", "quantity"]])

# --- 5. Travailler avec les dates -----------------------------------------------------------------------------------------------
sales["month"] = sales["date"].dt.month              # 1 à 12
sales["weekday"] = sales["date"].dt.day_name()       # nom du jour en anglais
print("\n--- Colonnes ajoutées ---")
print(sales[["date", "month", "weekday"]].head())

december = sales[sales["date"].dt.month == 12]
print(f"\nChiffre d'affaires de décembre : {december['total'].sum():.2f} €")

first_quarter = sales[(sales["date"] >= "2025-01-01") & (sales["date"] < "2025-04-01")]
print(f"Chiffre d'affaires du 1er trimestre : {first_quarter['total'].sum():.2f} €")

# --- 6. Condition pour créer une colonne ----------------------------------------------------------------------------------------------
# Classer chaque vente en "petite", "moyenne", "grosse"
sales["size"] = pd.cut(
    sales["total"],
    bins=[0, 20, 80, float("inf")],
    labels=["petite", "moyenne", "grosse"],
)
print("\n--- Répartition des ventes par taille ---")
print(sales["size"].value_counts())

# Pour deux cas seulement, on peut utiliser une fonction avec apply
sales["weekend"] = sales["date"].dt.dayofweek.apply(lambda day: "oui" if day >= 5 else "non")
print(sales["weekend"].value_counts())

# --- 7. Garder certaines colonnes et enregistrer ------------------------------------------------------------------------------------------
output_dir = Path(__file__).parent / "sorties"
output_dir.mkdir(exist_ok=True)

big_orders[["date", "city", "product", "total"]].to_csv(output_dir / "05_grosses_ventes.csv", index=False)
print("\nFichier créé : sorties/05_grosses_ventes.csv")
