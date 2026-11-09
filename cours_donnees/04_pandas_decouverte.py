"""
Leçon 4 : découvrir pandas
==========================

pandas manipule des TABLEAUX de données (comme une feuille Excel) :
- DataFrame : le tableau entier (lignes et colonnes)
- Series    : une seule colonne

Installation : pip install pandas
Par convention, on l'importe sous le nom "pd".
"""

from pathlib import Path

import pandas as pd

pd.set_option("display.width", 120)       # affichage plus large dans le terminal
data_dir = Path(__file__).parent / "donnees"

# --- 1. Créer un DataFrame à partir d'un dictionnaire ----------------------------------------------------
# chaque clé = une colonne, chaque liste = les valeurs de cette colonne
students = pd.DataFrame({
    "name": ["Alice", "Bob", "Chloé", "David"],
    "age": [20, 22, 19, 21],
    "grade": [15.5, 9.0, 17.0, 12.5],
})
print(students)

# --- 2. Charger un fichier CSV -------------------------------------------------------------------------------
sales = pd.read_csv(data_dir / "ventes.csv")

print("\n--- Les 5 premières lignes ---")
print(sales.head())                  # .tail() pour les dernières

print("\n--- Taille du tableau (lignes, colonnes) ---")
print(sales.shape)

print("\n--- Noms des colonnes ---")
print(list(sales.columns))

print("\n--- Types et valeurs manquantes ---")
sales.info()

# --- 3. Statistiques automatiques ----------------------------------------------------------------------------------
print("\n--- describe() : résumé des colonnes numériques ---")
print(sales.describe().round(2))

# --- 4. Sélectionner une colonne (Series) ou plusieurs colonnes (DataFrame) ----------------------------------------------
print("\n--- Une colonne ---")
print(sales["product"].head())

print("\n--- Plusieurs colonnes (attention aux doubles crochets) ---")
print(sales[["date", "product", "quantity"]].head())

# --- 5. Calculs sur une colonne : une seule ligne ! ----------------------------------------------------------------------
print("\n--- Calculs ---")
print(f"Quantité totale vendue : {sales['quantity'].sum()}")
print(f"Prix unitaire moyen    : {sales['unit_price'].mean():.2f} €")
print(f"Prix maximum           : {sales['unit_price'].max()} €")
print(f"Nombre de villes       : {sales['city'].nunique()}")
print(f"Liste des catégories   : {sorted(sales['category'].unique())}")

# --- 6. Créer une nouvelle colonne ------------------------------------------------------------------------------------------
# Le calcul s'applique à TOUTES les lignes d'un coup, sans boucle
sales["total"] = sales["quantity"] * sales["unit_price"]
print("\n--- Avec la colonne total ---")
print(sales.head())
print(f"\nChiffre d'affaires : {sales['total'].sum():.2f} €")

# --- 7. Compter les valeurs ------------------------------------------------------------------------------------------------------
print("\n--- Nombre de ventes par ville ---")
print(sales["city"].value_counts())

# Comparer avec la leçon 1 : 6 lignes de boucle remplacées par une seule !

# --- 8. Accéder à des lignes : iloc (position) et loc (étiquette / condition) -----------------------------------------------------
print("\n--- Ligne n°0 ---")
print(sales.iloc[0])

print("\n--- Lignes 10 à 12 ---")
print(sales.iloc[10:13])

print("\n--- Valeur précise : ligne 0, colonne 'product' ---")
print(sales.loc[0, "product"])
