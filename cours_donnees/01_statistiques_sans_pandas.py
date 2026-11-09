"""
Leçon 1 : analyser des données avec Python "pur"
================================================

Avant d'utiliser des bibliothèques spécialisées, on analyse un fichier CSV
avec ce qu'on connaît déjà : listes, dictionnaires, boucles.
Cela permet de comprendre ce que pandas fera ensuite automatiquement.

Fichier utilisé : donnees/ventes.csv (les ventes d'une papeterie pendant un an)
"""

import csv
import statistics
from pathlib import Path

data_file = Path(__file__).parent / "donnees" / "ventes.csv"

# --- 1. Lire le CSV dans une liste de dictionnaires ---------------------------------------------
sales = []
with open(data_file, encoding="utf-8", newline="") as f:
    for row in csv.DictReader(f):
        # tout est lu comme du texte : on convertit les nombres
        row["quantity"] = int(row["quantity"])
        row["unit_price"] = float(row["unit_price"])
        row["total"] = row["quantity"] * row["unit_price"]
        sales.append(row)

print(f"{len(sales)} ventes chargées")
print("Première vente :", sales[0])

# --- 2. Statistiques simples --------------------------------------------------------------------------
totals = [sale["total"] for sale in sales]

print(f"\nChiffre d'affaires : {sum(totals):.2f} €")
print(f"Panier moyen      : {statistics.mean(totals):.2f} €")
print(f"Panier médian     : {statistics.median(totals):.2f} €")
print(f"Plus petite vente : {min(totals):.2f} €")
print(f"Plus grosse vente : {max(totals):.2f} €")

# Moyenne ou médiane ?
# La moyenne est tirée vers le haut par quelques très grosses ventes.
# La médiane est la valeur du milieu : la moitié des ventes est en dessous, l'autre au-dessus.

# --- 3. Compter par catégorie ----------------------------------------------------------------------------
count_by_category = {}
for sale in sales:
    category = sale["category"]
    count_by_category[category] = count_by_category.get(category, 0) + 1

print("\nNombre de ventes par catégorie :")
for category, count in count_by_category.items():
    print(f"  {category:<13} {count}")

# --- 4. Additionner par ville ---------------------------------------------------------------------------------
revenue_by_city = {}
for sale in sales:
    city = sale["city"]
    revenue_by_city[city] = revenue_by_city.get(city, 0) + sale["total"]

print("\nChiffre d'affaires par ville (du plus grand au plus petit) :")
for city, revenue in sorted(revenue_by_city.items(), key=lambda item: item[1], reverse=True):
    share = revenue / sum(totals) * 100
    print(f"  {city:<11} {revenue:>9.2f} €  ({share:.1f} %)")

# --- 5. Par mois : extraire le mois de la date "2025-03-14" -------------------------------------------------------
revenue_by_month = {}
for sale in sales:
    month = sale["date"][5:7]           # découpage du texte : "03"
    revenue_by_month[month] = revenue_by_month.get(month, 0) + sale["total"]

print("\nChiffre d'affaires par mois :")
best_month = max(revenue_by_month, key=revenue_by_month.get)
for month in sorted(revenue_by_month):
    bar = "#" * int(revenue_by_month[month] / 100)      # petit graphique en texte
    print(f"  {month}  {revenue_by_month[month]:>8.2f} €  {bar}")
print(f"Meilleur mois : {best_month}")

# --- 6. Produit le plus vendu (en quantité) ------------------------------------------------------------------------
quantity_by_product = {}
for sale in sales:
    product = sale["product"]
    quantity_by_product[product] = quantity_by_product.get(product, 0) + sale["quantity"]

top_3 = sorted(quantity_by_product.items(), key=lambda item: item[1], reverse=True)[:3]
print("\nTop 3 des produits (quantités) :")
for rank, (product, quantity) in enumerate(top_3, start=1):
    print(f"  {rank}. {product} : {quantity}")

# --- Bilan -------------------------------------------------------------------------------------------------------------
# Ça marche, mais il faut beaucoup de code pour chaque question.
# Avec pandas (leçon 4), chacun de ces calculs tiendra en UNE ligne.
