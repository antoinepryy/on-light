"""
Leçon 8 : combiner pandas et openpyxl pour produire un rapport
==============================================================

La méthode la plus efficace en pratique :
  1. lire et calculer avec pandas
  2. écrire les tableaux avec pandas (to_excel)
  3. améliorer la présentation avec openpyxl (styles, largeurs, graphique)
"""

from pathlib import Path

import pandas as pd
from openpyxl.chart import BarChart, Reference
from openpyxl.styles import Alignment, Font, PatternFill
from openpyxl.utils import get_column_letter

BASE_DIR = Path(__file__).parent
SOURCE = BASE_DIR / "donnees" / "boutique_test.xlsx"
output_dir = BASE_DIR / "sorties"
output_dir.mkdir(exist_ok=True)

# --- 1. Lire et préparer avec pandas ----------------------------------------------------------------------------------
orders = pd.read_excel(SOURCE, sheet_name="Commandes")
orders = orders[orders["N° commande"] != "TOTAL"]
clients = pd.read_excel(SOURCE, sheet_name="Clients", header=2)

orders["CA HT"] = orders["Total HT"] + orders["Remise"]
orders["Mois"] = orders["Date"].dt.month
orders = orders.merge(clients[["ID client", "Nom", "Prénom", "Ville"]], on="ID client", how="left")   # comme une RECHERCHEV

by_city = orders.groupby("Ville").agg(Commandes=("N° commande", "nunique"), CA_HT=("CA HT", "sum")).reset_index()
by_city = by_city.sort_values("CA_HT", ascending=False)

top_clients = (
    orders.groupby(["ID client", "Prénom", "Nom"])["CA HT"].sum()
    .nlargest(5).reset_index()
)

pivot = orders.pivot_table(index="Catégorie", columns="Mois", values="CA HT", aggfunc="sum", fill_value=0)
pivot.columns = ["Janv", "Févr", "Mars", "Avr", "Mai", "Juin"]
pivot["Total"] = pivot.sum(axis=1)

# --- 2. Écrire avec pandas -----------------------------------------------------------------------------------------------------
report = output_dir / "08_rapport.xlsx"
with pd.ExcelWriter(report, engine="openpyxl") as writer:
    by_city.to_excel(writer, sheet_name="Par ville", index=False)
    top_clients.to_excel(writer, sheet_name="Meilleurs clients", index=False)
    pivot.round(2).to_excel(writer, sheet_name="Catégories x mois")
    orders.to_excel(writer, sheet_name="Détail", index=False)

    # --- 3. Mettre en forme avec openpyxl, avant la fermeture du fichier ---------------------------------------------------------
    header_font = Font(bold=True, color="FFFFFF")
    header_fill = PatternFill("solid", fgColor="2C3E50")

    for ws in writer.book.worksheets:             # writer.book = le classeur openpyxl
        for cell in ws[1]:
            cell.font = header_font
            cell.fill = header_fill
            cell.alignment = Alignment(horizontal="center")
        for column_cells in ws.columns:           # largeur automatique selon le contenu
            longest = max(len(str(cell.value)) if cell.value is not None else 0 for cell in column_cells)
            ws.column_dimensions[get_column_letter(column_cells[0].column)].width = min(longest + 3, 40)
        ws.freeze_panes = "A2"

    # Format monétaire sur les colonnes de montants
    city_sheet = writer.sheets["Par ville"]
    for cell in city_sheet["C"][1:]:
        cell.number_format = '#,##0.00\\ "€"'

    detail = writer.sheets["Détail"]
    for col in range(1, detail.max_column + 1):
        if detail.cell(row=1, column=col).value == "Date":
            for row in range(2, detail.max_row + 1):
                detail.cell(row=row, column=col).number_format = "DD/MM/YYYY"

    # Graphique Excel à partir du tableau écrit par pandas
    chart = BarChart()
    chart.title = "Chiffre d'affaires HT par ville"
    chart.add_data(Reference(city_sheet, min_col=3, min_row=1, max_row=len(by_city) + 1), titles_from_data=True)
    chart.set_categories(Reference(city_sheet, min_col=1, min_row=2, max_row=len(by_city) + 1))
    chart.legend = None
    city_sheet.add_chart(chart, "E2")

print(f"Rapport créé : sorties/{report.name}")

# --- 4. Ajouter une feuille à un fichier existant sans effacer les autres -----------------------------------------------------------------
monthly = orders.groupby("Mois")["CA HT"].sum().round(2).reset_index()
with pd.ExcelWriter(report, engine="openpyxl", mode="a", if_sheet_exists="replace") as writer:
    monthly.to_excel(writer, sheet_name="Par mois", index=False)

print(f"Feuilles du rapport : {pd.ExcelFile(report).sheet_names}")
# Mode "a" (append) : le fichier est rouvert puis réenregistré en entier par openpyxl.
# if_sheet_exists="replace" remplace la feuille si elle existe déjà ("new" en crée une autre, "error" arrête).
