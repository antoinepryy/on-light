"""
Leçon 2 : lire un fichier Excel cellule par cellule avec openpyxl
=================================================================

openpyxl donne accès à TOUT le classeur : cellules, formules, styles, commentaires, fusions...

Vocabulaire openpyxl :
  Workbook  = le classeur (le fichier)
  Worksheet = une feuille
  Cell      = une cellule, repérée par "B3" ou par (ligne=3, colonne=2)
"""

from pathlib import Path

from openpyxl import load_workbook
from openpyxl.utils import column_index_from_string, get_column_letter

EXCEL_FILE = Path(__file__).parent / "donnees" / "boutique_test.xlsx"

# --- 1. Ouvrir le classeur et parcourir les feuilles ------------------------------------------------------------------
wb = load_workbook(EXCEL_FILE)
print(f"Feuilles : {wb.sheetnames}")

for ws in wb.worksheets:
    print(f"  {ws.title:<11} zone utilisée {ws.dimensions:<8} ({ws.max_row} lignes, {ws.max_column} colonnes)")

# --- 2. Lire une cellule ------------------------------------------------------------------------------------------------------
products = wb["Produits"]
print(f"\nB2 : {products['B2'].value}")
print(f"Ligne 2, colonne 4 : {products.cell(row=2, column=4).value}")

# Conversion entre lettres et numéros de colonnes
print(f"La colonne D a le numéro {column_index_from_string('D')}, la colonne 11 est la lettre {get_column_letter(11)}")

# --- 3. Parcourir un tableau ----------------------------------------------------------------------------------------------------
print("\n--- Produits (values_only=True : on récupère directement les valeurs) ---")
for row in products.iter_rows(min_row=2, values_only=True):
    reference, name, category, price, stock, threshold = row
    alert = "  <- stock bas" if stock < threshold else ""
    print(f"  {reference}  {name:<22} {price:>6.2f} €  stock {stock:>3}{alert}")

# Lire les en-têtes et construire une liste de dictionnaires (comme en leçon 8 du cours 1)
headers = [cell.value for cell in products[1]]
catalog = [dict(zip(headers, row)) for row in products.iter_rows(min_row=2, values_only=True)]
print(f"\nPremier produit sous forme de dictionnaire : {catalog[0]}")

# --- 4. Formule ou résultat ? Il faut ouvrir le fichier deux fois ------------------------------------------------------------------
orders_formulas = wb["Commandes"]
wb_values = load_workbook(EXCEL_FILE, data_only=True)         # data_only=True : les résultats
orders_values = wb_values["Commandes"]

print("\n--- Cellule K2 ---")
print(f"Formule  : {orders_formulas['K2'].value}")
print(f"Résultat : {orders_values['K2'].value}")
print(f"Formule de la remise I2 : {orders_formulas['I2'].value}")

# ATTENTION : ne jamais enregistrer un classeur ouvert avec data_only=True,
# toutes les formules seraient remplacées par des valeurs fixes.

# --- 5. Trouver la ligne TOTAL et la fin du tableau -------------------------------------------------------------------------------------
for row in orders_values.iter_rows(min_col=1, max_col=1):
    cell = row[0]
    if cell.value == "TOTAL":
        print(f"\nLigne TOTAL trouvée en {cell.coordinate}")
        print(f"Total TTC : {orders_values.cell(row=cell.row, column=11).value:.2f} €")
        break

# --- 6. Chercher une valeur dans toute une feuille -----------------------------------------------------------------------------------------
def find(ws, text):
    """Renvoie les coordonnées des cellules qui contiennent text."""
    return [cell.coordinate for row in ws.iter_rows() for cell in row
            if isinstance(cell.value, str) and text.lower() in cell.value.lower()]


print(f"\nCellules contenant 'metz' dans Clients : {find(wb['Clients'], 'metz')}")

# --- 7. Les informations que pandas ne voit pas -----------------------------------------------------------------------------------------------
clients = wb["Clients"]
print("\n--- Mise en forme et métadonnées ---")
print(f"Cellules fusionnées : {clients.merged_cells.ranges}")
print(f"Volets figés à partir de : {clients.freeze_panes}")
print(f"Filtre automatique sur : {clients.auto_filter.ref}")
print(f"Commentaire en E8 : {clients['E8'].comment.text!r} (auteur : {clients['E8'].comment.author})")

header_cell = clients["A3"]
print(f"A3 : gras={header_cell.font.bold}, police={header_cell.font.name}, fond={header_cell.fill.fgColor.rgb}")
print(f"Format de nombre de Commandes!H2 : {orders_formulas['H2'].number_format!r}")
print(f"Format de date de Clients!F4 : {clients['F4'].number_format!r}, valeur Python : {clients['F4'].value!r}")

# Repérer les cellules à saisir (police bleue) dans Paramètres
parameters = wb_values["Paramètres"]
for row in parameters.iter_rows(min_row=2):
    label, value = row[0], row[1]
    if value.font.color is not None and value.font.color.rgb == "FF0000FF":
        print(f"Paramètre modifiable : {label.value} = {value.value}")

# --- pandas ou openpyxl ? --------------------------------------------------------------------------------------------------------------------------
# pandas   : récupérer un tableau pour le calculer ou l'analyser (rapide, simple)
# openpyxl : lire des cellules précises, des formules, des styles, ou modifier le fichier
