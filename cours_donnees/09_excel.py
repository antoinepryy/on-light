"""
Leçon 9 : lire et écrire des fichiers Excel
===========================================

pandas lit et écrit les fichiers .xlsx grâce à la bibliothèque openpyxl.
Installation : pip install openpyxl
"""

from pathlib import Path

import pandas as pd

pd.set_option("display.width", 120)
data_dir = Path(__file__).parent / "donnees"
output_dir = Path(__file__).parent / "sorties"
output_dir.mkdir(exist_ok=True)

sales = pd.read_csv(data_dir / "ventes.csv", parse_dates=["date"])
sales["total"] = sales["quantity"] * sales["unit_price"]

# --- 1. Écrire un tableau dans un fichier Excel ----------------------------------------------------------------
excel_file = output_dir / "09_ventes.xlsx"
sales.to_excel(excel_file, index=False, sheet_name="Ventes")
print(f"Fichier créé : {excel_file.name}")

# --- 2. Plusieurs feuilles dans le même fichier -----------------------------------------------------------------------
by_city = sales.groupby("city")["total"].sum().reset_index()
by_category = sales.groupby("category")["total"].sum().reset_index()

report_file = output_dir / "09_rapport.xlsx"
with pd.ExcelWriter(report_file) as writer:
    sales.to_excel(writer, sheet_name="Détail", index=False)
    by_city.to_excel(writer, sheet_name="Par ville", index=False)
    by_category.to_excel(writer, sheet_name="Par catégorie", index=False)
    for city in sorted(sales["city"].unique()):
        sales[sales["city"] == city].to_excel(writer, sheet_name=city, index=False)   # une feuille par ville
print(f"Fichier créé : {report_file.name}")

# --- 3. Lire un fichier Excel ------------------------------------------------------------------------------------------------
cities = pd.read_excel(report_file, sheet_name="Par ville")
print("\n--- Feuille 'Par ville' relue ---")
print(cities)

# Lire toutes les feuilles : on obtient un dictionnaire {nom de feuille: DataFrame}
all_sheets = pd.read_excel(report_file, sheet_name=None)
print(f"\nFeuilles du fichier : {list(all_sheets)}")
for name, sheet in all_sheets.items():
    print(f"  {name:<14} {len(sheet)} lignes")

# --- 4. Mettre en forme avec openpyxl (largeur des colonnes, en-tête en gras) -------------------------------------------------------------
from openpyxl import load_workbook
from openpyxl.styles import Font, PatternFill

workbook = load_workbook(report_file)
for sheet in workbook.worksheets:
    for cell in sheet[1]:                                         # 1re ligne = en-têtes
        cell.font = Font(bold=True, color="FFFFFF")
        cell.fill = PatternFill("solid", fgColor="2C3E50")
    for column in sheet.columns:
        longest = max(len(str(cell.value)) for cell in column if cell.value is not None)
        sheet.column_dimensions[column[0].column_letter].width = longest + 3
    sheet.freeze_panes = "A2"                                     # en-tête toujours visible

workbook.save(report_file)
print(f"\nMise en forme appliquée à {report_file.name} (ouvrez-le dans Excel ou LibreOffice)")
