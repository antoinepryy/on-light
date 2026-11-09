"""
Leçon 4 : mettre en forme un classeur
=====================================

Police, couleurs, bordures, alignement, formats de nombres, largeur des colonnes,
volets figés, filtres et mise en forme conditionnelle.
Ouvrir sorties/04_mise_en_forme.xlsx dans Excel pour voir le résultat.
"""

from datetime import date, timedelta
from pathlib import Path

from openpyxl import Workbook
from openpyxl.formatting.rule import CellIsRule, ColorScaleRule, DataBarRule
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.utils import get_column_letter

output_dir = Path(__file__).parent / "sorties"
output_dir.mkdir(exist_ok=True)

wb = Workbook()
ws = wb.active
ws.title = "Ventes"

# --- 1. Un titre fusionné sur plusieurs colonnes ---------------------------------------------------------------------
ws["A1"] = "Ventes de la semaine"
ws.merge_cells("A1:F1")                   # on n'écrit que dans la première cellule de la fusion
ws["A1"].font = Font(name="Arial", size=16, bold=True, color="2C3E50")
ws["A1"].alignment = Alignment(horizontal="center")
ws.row_dimensions[1].height = 30

# --- 2. En-têtes stylés ---------------------------------------------------------------------------------------------------------
headers = ["Date", "Vendeur", "Produit", "Quantité", "Prix unitaire", "Évolution"]
header_font = Font(name="Arial", bold=True, color="FFFFFF")     # couleurs en hexadécimal, sans #
header_fill = PatternFill("solid", fgColor="2C3E50")
thin = Side(style="thin", color="BFBFBF")
border = Border(left=thin, right=thin, top=thin, bottom=thin)

for col, header in enumerate(headers, start=1):
    cell = ws.cell(row=3, column=col, value=header)
    cell.font = header_font
    cell.fill = header_fill
    cell.border = border
    cell.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)

# --- 3. Données avec formats de nombres ------------------------------------------------------------------------------------------------
rows = [
    ("Léa", "Cahier", 40, 3.5, 0.12),
    ("Karim", "Casque", 3, 49.0, -0.25),
    ("Léa", "Agenda", 12, 12.0, 0.05),
    ("Nora", "Clé USB", 25, 9.9, 0.4),
    ("Karim", "Stylo", 150, 1.2, -0.08),
    ("Nora", "Puzzle", 6, 16.0, 0.0),
]
start = date(2026, 9, 14)
for i, (seller, product, quantity, price, change) in enumerate(rows):
    r = 4 + i
    values = [start + timedelta(days=i), seller, product, quantity, price, change]
    for col, value in enumerate(values, start=1):
        cell = ws.cell(row=r, column=col, value=value)
        cell.font = Font(name="Arial")
        cell.border = border
    ws.cell(row=r, column=1).number_format = "DD/MM/YYYY"          # date à la française
    ws.cell(row=r, column=4).number_format = "#,##0"                # séparateur de milliers
    ws.cell(row=r, column=5).number_format = '#,##0.00\\ "€"'      # montant en euros
    ws.cell(row=r, column=6).number_format = "+0%;-0%;0%"          # pourcentage avec signe
    ws.cell(row=r, column=4).alignment = Alignment(horizontal="center")

    if i % 2 == 1:                                                   # une ligne sur deux grisée
        for col in range(1, 7):
            ws.cell(row=r, column=col).fill = PatternFill("solid", fgColor="F2F2F2")

last_row = 3 + len(rows)

# Les pourcentages sont stockés en fraction : 0.12 s'affiche 12 %. Écrire 12 afficherait 1200 %.

# --- 4. Largeur des colonnes, volets figés, filtre -----------------------------------------------------------------------------------------
widths = {"A": 13, "B": 12, "C": 14, "D": 10, "E": 14, "F": 11}
for letter, width in widths.items():
    ws.column_dimensions[letter].width = width

ws.freeze_panes = "A4"                              # les lignes 1 à 3 restent visibles en défilant
ws.auto_filter.ref = f"A3:F{last_row}"             # flèches de filtre sur les en-têtes

# --- 5. Mise en forme conditionnelle (elle s'adapte si les valeurs changent dans Excel) ------------------------------------------------------------
# Évolution négative en rouge, positive en vert
ws.conditional_formatting.add(
    f"F4:F{last_row}",
    CellIsRule(operator="lessThan", formula=["0"], font=Font(color="C00000"), fill=PatternFill("solid", fgColor="FCE4E4")),
)
ws.conditional_formatting.add(
    f"F4:F{last_row}",
    CellIsRule(operator="greaterThan", formula=["0"], font=Font(color="00703C"), fill=PatternFill("solid", fgColor="E2F0D9")),
)
# Barres de données dans les quantités
ws.conditional_formatting.add(f"D4:D{last_row}", DataBarRule(start_type="min", end_type="max", color="5B9BD5"))

# --- 6. Échelle de couleurs : une "carte de chaleur" -------------------------------------------------------------------------------------------------------
heat = wb.create_sheet("Fréquentation")
hours = [f"{h}h" for h in range(9, 19)]
days = ["Lun", "Mar", "Mer", "Jeu", "Ven", "Sam"]
heat.append(["Heure"] + days)
for h_index, hour in enumerate(hours):
    heat.append([hour] + [(h_index * 7 + d * 13) % 40 + (15 if 3 <= h_index <= 6 else 0) + (20 if d == 5 else 0) for d in range(6)])

heat.conditional_formatting.add(
    f"B2:G{len(hours) + 1}",
    ColorScaleRule(start_type="min", start_color="FFFFFF", mid_type="percentile", mid_value=50, mid_color="FFE699", end_type="max", end_color="F8696B"),
)
for col in range(1, 8):
    heat.column_dimensions[get_column_letter(col)].width = 8
    heat.cell(row=1, column=col).font = Font(bold=True)

wb.save(output_dir / "04_mise_en_forme.xlsx")
print("Créé : sorties/04_mise_en_forme.xlsx")

# --- Astuce : définir un style une fois et le réutiliser -----------------------------------------------------------------------------------------------------
# from openpyxl.styles import NamedStyle
# header_style = NamedStyle(name="entete", font=header_font, fill=header_fill, border=border)
# cell.style = "entete"
