"""
Leçon 7 : modifier un fichier Excel existant
============================================

Cas courant : ajouter des lignes à un classeur, mettre à jour des valeurs, ajouter une feuille,
sans casser ce qui existe (formules, mises en forme).

Règles de prudence :
  1. ne jamais écraser l'original : enregistrer sous un nouveau nom
  2. repérer les cellules de saisie et ne pas toucher aux formules
  3. vérifier ce qu'openpyxl ne conserve pas (graphiques, images)
"""

import re
import shutil
from copy import copy
from datetime import date
from pathlib import Path

from openpyxl import load_workbook

BASE_DIR = Path(__file__).parent
SOURCE = BASE_DIR / "donnees" / "boutique_test.xlsx"
output_dir = BASE_DIR / "sorties"
output_dir.mkdir(exist_ok=True)

# --- 1. Travailler sur une copie ------------------------------------------------------------------------------------------
target = output_dir / "07_boutique_modifiee.xlsx"
shutil.copy(SOURCE, target)
wb = load_workbook(target)

# --- 2. Modifier une valeur de saisie ------------------------------------------------------------------------------------------
parameters = wb["Paramètres"]
print(f"Ancien taux de TVA : {parameters['B2'].value}")
parameters["B2"] = 0.21            # toutes les formules qui utilisent B2 changeront à l'ouverture dans Excel
print(f"Nouveau taux de TVA : {parameters['B2'].value}")

# --- 3. Mettre à jour le stock d'un produit en le cherchant par sa référence --------------------------------------------------------------
products = wb["Produits"]
deliveries = {"JEU-002": 20, "INF-003": 10}          # réception de marchandise

for row in products.iter_rows(min_row=2):
    reference, stock_cell = row[0].value, row[4]
    if reference in deliveries:
        old = stock_cell.value
        stock_cell.value = old + deliveries[reference]
        print(f"Stock {reference} : {old} -> {stock_cell.value}")

# --- 4. Insérer une nouvelle ligne de commande AVANT la ligne TOTAL -----------------------------------------------------------------------------
orders = wb["Commandes"]
total_row = next(cell.row for cell in orders["A"] if cell.value == "TOTAL")
last_data_row = total_row - 1
print(f"\nLigne TOTAL en {total_row}, dernière commande en ligne {last_data_row}")

orders.insert_rows(total_row)          # décale la ligne TOTAL d'un cran vers le bas
new_row = total_row
total_row += 1

# Valeurs saisies (colonnes A à E)
new_values = [2025999, date(2025, 6, 30), "C101", "INF-004", 2]
for col, value in enumerate(new_values, start=1):
    orders.cell(row=new_row, column=col, value=value)

# Formules (colonnes F à K) : on reprend celles de la ligne du dessus en changeant le numéro de ligne
for col in range(1, 12):
    above = orders.cell(row=last_data_row, column=col)
    cell = orders.cell(row=new_row, column=col)
    if isinstance(above.value, str) and above.value.startswith("="):
        # remplace les numéros de ligne des références relatives (D141 -> D142), pas les $C$15
        cell.value = re.sub(rf"(?<=[A-Z]){last_data_row}(?!\d)", str(new_row), above.value)
    # recopier le style de la ligne du dessus
    cell.font = copy(above.font)
    cell.border = copy(above.border)
    cell.number_format = above.number_format
print(f"Formule copiée en K{new_row} : {orders.cell(row=new_row, column=11).value}")

# ATTENTION : insert_rows ne met PAS à jour les formules existantes.
# Les SUM de la ligne TOTAL s'arrêtent toujours à l'ancienne dernière ligne : il faut les corriger.
for col in range(5, 12):
    cell = orders.cell(row=total_row, column=col)
    if isinstance(cell.value, str) and cell.value.startswith("=SUM("):
        cell.value = cell.value.replace(f"{last_data_row})", f"{new_row})")
print(f"Total corrigé en K{total_row} : {orders.cell(row=total_row, column=11).value}")
orders.auto_filter.ref = f"A1:K{new_row}"

# Les formules de la feuille Synthèse pointent aussi vers Commandes!$A$2:$A$141 : même problème.
summary = wb["Synthèse"]
replaced = 0
for row in summary.iter_rows():
    for cell in row:
        if isinstance(cell.value, str) and f"${last_data_row}" in cell.value:
            cell.value = cell.value.replace(f"${last_data_row}", f"${new_row}")
            replaced += 1
print(f"Formules de Synthèse mises à jour : {replaced}")

# --- 5. Ajouter une feuille ------------------------------------------------------------------------------------------------------------------------
log = wb.create_sheet("Journal")
log.append(["Date", "Modification"])
log.append([date.today(), "TVA passée à 21 %"])
log.append([date.today(), f"Réception : {deliveries}"])
log.append([date.today(), "Ajout de la commande 2025999"])
log.column_dimensions["A"].width = 12
log.column_dimensions["B"].width = 50
log["A2"].number_format = log["A3"].number_format = log["A4"].number_format = "DD/MM/YYYY"

# --- 6. Vérifier ce qui a été conservé -----------------------------------------------------------------------------------------------------------------
charts_before = len(summary._charts)
wb.save(target)
check = load_workbook(target)
print(f"\nGraphiques dans Synthèse : {charts_before} avant, {len(check['Synthèse']._charts)} après enregistrement")
print(f"Commentaire de Clients!E8 : {check['Clients']['E8'].comment.text!r}")
print(f"Listes déroulantes de Clients : {len(check['Clients'].data_validations.dataValidation)}")

print(f"\nFichier modifié : sorties/{target.name} (l'original est intact)")

# --- Ce qu'openpyxl peut perdre ----------------------------------------------------------------------------------------------------------------------------
# - les RÉSULTATS des formules : le fichier doit être rouvert dans Excel pour être recalculé
# - les macros d'un fichier .xlsm, sauf avec load_workbook(fichier, keep_vba=True)
# - les formes dessinées, zones de texte, boutons et certains objets avancés
# Graphiques, images, commentaires, listes déroulantes et mises en forme conditionnelles sont conservés.
# Réflexe : toujours ouvrir le fichier produit dans Excel pour vérifier avant de le diffuser.
