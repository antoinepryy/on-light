"""
Leçon 1 : lire un fichier Excel avec pandas
===========================================

pandas est le moyen le plus rapide de récupérer un TABLEAU depuis Excel.
Installation : pip install pandas openpyxl   (openpyxl est utilisé par pandas pour lire les .xlsx)

Fichier utilisé : donnees/boutique_test.xlsx  -> ouvrez-le dans Excel pour voir à quoi il ressemble !
"""

from pathlib import Path

import pandas as pd

pd.set_option("display.width", 140)
pd.set_option("display.max_columns", 12)
EXCEL_FILE = Path(__file__).parent / "donnees" / "boutique_test.xlsx"

# --- 1. Lire la première feuille -----------------------------------------------------------------------------
first_sheet = pd.read_excel(EXCEL_FILE)
print("--- Première feuille, sans rien préciser ---")
print(first_sheet.head())

# --- 2. Lister les feuilles et en choisir une --------------------------------------------------------------------
sheet_names = pd.ExcelFile(EXCEL_FILE).sheet_names
print(f"\nFeuilles du classeur : {sheet_names}")

products = pd.read_excel(EXCEL_FILE, sheet_name="Produits")
print("\n--- Feuille Produits ---")
print(products)
print(products.dtypes)

# --- 3. Tableau qui ne commence pas à la ligne 1 --------------------------------------------------------------------
# Dans la feuille Clients, il y a un titre en ligne 1, une ligne vide, et les en-têtes en ligne 3.
wrong = pd.read_excel(EXCEL_FILE, sheet_name="Clients")
print("\n--- Clients lus sans précaution (en-têtes faux) ---")
print(wrong.head(3))

# header=2 : les en-têtes sont sur la 3e ligne (on compte à partir de 0)
clients = pd.read_excel(EXCEL_FILE, sheet_name="Clients", header=2)
print("\n--- Clients avec header=2 ---")
print(clients.head())

# --- 4. Choisir les colonnes et le type des données ------------------------------------------------------------------------
# usecols : seulement certaines colonnes (par nom, ou par lettres "A:D")
# dtype   : forcer un type (utile pour des codes qui ressemblent à des nombres : codes postaux, n° de téléphone)
contacts = pd.read_excel(
    EXCEL_FILE,
    sheet_name="Clients",
    header=2,
    usecols=["ID client", "Nom", "Prénom", "Email"],
    dtype={"ID client": str},
)
print("\n--- Quelques colonnes seulement ---")
print(contacts.head())

# Les cases vides deviennent NaN
missing = contacts[contacts["Email"].isna()]
print(f"\nClients sans email : {list(missing['Prénom'] + ' ' + missing['Nom'])}")

# --- 5. Les dates sont reconnues automatiquement ----------------------------------------------------------------------------------
signup_dates = clients["Date d'inscription"]
print(f"\nType de la colonne date : {signup_dates.dtype}")
print(f"Inscription la plus ancienne : {signup_dates.min():%d/%m/%Y}")

# --- 6. Les formules : pandas lit le RÉSULTAT enregistré, pas la formule -------------------------------------------------------------
orders = pd.read_excel(EXCEL_FILE, sheet_name="Commandes")
print("\n--- Commandes (les colonnes F à K sont des formules dans Excel) ---")
print(orders.head())

# --- 7. Piège : la ligne TOTAL en bas du tableau --------------------------------------------------------------------------------------
print("\n--- Dernières lignes ---")
print(orders.tail(3))
# La dernière ligne n'est pas une commande ! Si on l'oublie, tous les totaux sont doublés.
print(f"Total HT en gardant la ligne TOTAL : {orders['Total HT'].sum():.2f} €  (FAUX)")

orders = orders[orders["N° commande"] != "TOTAL"]
print(f"Total HT sans la ligne TOTAL      : {orders['Total HT'].sum():.2f} €")

# --- 8. Lire toutes les feuilles d'un coup --------------------------------------------------------------------------------------------------
all_sheets = pd.read_excel(EXCEL_FILE, sheet_name=None)       # dictionnaire {nom de feuille: tableau}
print("\n--- Toutes les feuilles ---")
for name, table in all_sheets.items():
    print(f"  {name:<11} {table.shape[0]:>4} lignes x {table.shape[1]} colonnes")

# --- 9. Utiliser les données ------------------------------------------------------------------------------------------------------------------
print("\n--- Chiffre d'affaires HT par catégorie (recalculé avec pandas) ---")
orders["CA HT"] = orders["Total HT"] + orders["Remise"]
print(orders.groupby("Catégorie")["CA HT"].sum().round(2).sort_values(ascending=False))

# --- Limites de pandas ---------------------------------------------------------------------------------------------------------------------------
# pandas ne voit que les valeurs : pas les formules, les couleurs, les commentaires, les cellules fusionnées.
# Pour ça, on utilise openpyxl (leçon 2).
