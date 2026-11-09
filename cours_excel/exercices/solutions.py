"""
Solutions - Excel
=================

Lancer : python3 solutions.py
"""

import sys

import pandas as pd
from openpyxl import Workbook, load_workbook
from openpyxl.styles import Font
from openpyxl.utils import get_column_letter

from exercices import run_checks


def list_sheets(path):
    return load_workbook(path).sheetnames


def count_clients(path):
    return len(pd.read_excel(path, sheet_name="Clients", header=2))


def products_below_threshold(path):
    products = pd.read_excel(path, sheet_name="Produits")
    below = products[products["Stock"] < products["Seuil d'alerte"]]
    return list(below["Référence"])


def read_total_ttc(path):
    ws = load_workbook(path, data_only=True)["Commandes"]
    for row in ws.iter_rows(min_row=2):
        if row[0].value == "TOTAL":
            return round(row[10].value, 2)       # colonne K = 11e colonne = index 10
    return None


def create_price_list(path, products):
    wb = Workbook()
    ws = wb.active
    ws.title = "Tarifs"
    ws.append(["Produit", "Prix HT", "Prix TTC"])
    for cell in ws[1]:
        cell.font = Font(bold=True)
    for row, (name, price) in enumerate(products, start=2):
        ws.cell(row=row, column=1, value=name)
        ws.cell(row=row, column=2, value=price)
        ws.cell(row=row, column=3, value=f"=B{row}*1.2")
    wb.save(path)


def export_dataframe(df, path):
    df.to_excel(path, sheet_name="Export", index=False)
    wb = load_workbook(path)
    ws = wb["Export"]
    ws.freeze_panes = "A2"
    for col in range(1, ws.max_column + 1):
        ws.column_dimensions[get_column_letter(col)].width = 15
    wb.save(path)


def add_total_row(path):
    wb = load_workbook(path)
    ws = wb["Ventes"]
    last = ws.max_row
    ws.cell(row=last + 1, column=1, value=f"=SUM(A2:A{last})")
    ws.cell(row=last + 1, column=2, value="Total")
    wb.save(path)


if __name__ == "__main__":
    run_checks(sys.modules[__name__])
