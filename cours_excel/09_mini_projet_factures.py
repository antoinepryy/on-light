"""
Leçon 9 : mini-projet - générer une facture Excel par commande
==============================================================

À partir de donnees/boutique_test.xlsx :
  1. lire les commandes, clients, produits et paramètres
  2. créer un fichier de facture par commande, avec des formules (modifiable dans Excel)
  3. créer un récapitulatif de toutes les factures

Réunit : lecture pandas, création openpyxl, mise en forme, formules, fonctions.
"""

from pathlib import Path

import pandas as pd
from openpyxl import Workbook
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side

BASE_DIR = Path(__file__).parent
SOURCE = BASE_DIR / "donnees" / "boutique_test.xlsx"
OUTPUT_DIR = BASE_DIR / "sorties" / "factures"
MAX_INVOICES = 10              # limiter le nombre de fichiers pour la démonstration

EURO = '#,##0.00\\ "€"'
DARK = "2C3E50"
THIN = Side(style="thin", color="BFBFBF")
BORDER = Border(left=THIN, right=THIN, top=THIN, bottom=THIN)


def load_data():
    orders = pd.read_excel(SOURCE, sheet_name="Commandes")
    orders = orders[orders["N° commande"] != "TOTAL"]
    clients = pd.read_excel(SOURCE, sheet_name="Clients", header=2).set_index("ID client")
    products = pd.read_excel(SOURCE, sheet_name="Produits").set_index("Référence")
    parameters = pd.read_excel(SOURCE, sheet_name="Paramètres").set_index("Paramètre")["Valeur"]
    return orders, clients, products, parameters


def write_invoice(order_number, lines, client, products, parameters):
    wb = Workbook()
    ws = wb.active
    ws.title = "Facture"

    for letter, width in zip("ABCDE", [16, 32, 10, 22, 16]):
        ws.column_dimensions[letter].width = width

    # En-tête vendeur
    ws["A1"] = "Papeterie & Co"
    ws["A1"].font = Font(size=18, bold=True, color=DARK)
    ws["A2"] = "12 rue des Jardins, 57000 Metz"
    ws["A3"] = "SIRET 000 000 000 00000 (fictif)"

    # Bloc facture
    ws["D1"] = "FACTURE"
    ws["D1"].font = Font(size=18, bold=True, color=DARK)
    ws["D2"], ws["E2"] = "N°", f"F-{order_number}"
    ws["D3"], ws["E3"] = "Date", lines["Date"].iloc[0].to_pydatetime()
    ws["E3"].number_format = "DD/MM/YYYY"

    # Client
    ws["A6"] = "Facturé à"
    ws["A6"].font = Font(bold=True)
    ws["A7"] = f"{client['Prénom']} {client['Nom']}"
    ws["A8"] = client["Ville"]
    ws["A9"] = client["Email"] if pd.notna(client["Email"]) else "email non renseigné"

    # Paramètres utilisés par les formules (visibles et modifiables)
    ws["D6"], ws["E6"] = "Taux de TVA", float(parameters["Taux de TVA"])
    ws["E6"].number_format = "0%"
    ws["E6"].font = Font(color="0000FF")

    # Lignes
    header_row = 11
    for col, title in enumerate(["Référence", "Désignation", "Quantité", "Prix unitaire HT", "Total HT"], start=1):
        cell = ws.cell(row=header_row, column=col, value=title)
        cell.font = Font(bold=True, color="FFFFFF")
        cell.fill = PatternFill("solid", fgColor=DARK)
        cell.alignment = Alignment(horizontal="center")
        cell.border = BORDER

    row = header_row + 1
    for _, line in lines.iterrows():
        reference = line["Référence"]
        ws.cell(row=row, column=1, value=reference)
        ws.cell(row=row, column=2, value=products.loc[reference, "Désignation"])
        ws.cell(row=row, column=3, value=int(line["Quantité"]))
        ws.cell(row=row, column=4, value=float(products.loc[reference, "Prix HT (€)"])).number_format = EURO
        ws.cell(row=row, column=5, value=f"=C{row}*D{row}").number_format = EURO
        for col in range(1, 6):
            ws.cell(row=row, column=col).border = BORDER
        row += 1
    first_line, last_line = header_row + 1, row - 1

    # Totaux en formules
    discount = float(lines["Remise"].sum())
    totals = [
        ("Total HT", f"=SUM(E{first_line}:E{last_line})"),
        ("Remise", discount),
        ("Total HT après remise", f"=E{row + 1}+E{row + 2}"),
        ("TVA", f"=E{row + 3}*$E$6"),
        ("Total TTC", f"=E{row + 3}+E{row + 4}"),
    ]
    for i, (label, value) in enumerate(totals, start=1):
        ws.cell(row=row + i, column=4, value=label).font = Font(bold=True)
        cell = ws.cell(row=row + i, column=5, value=value)
        cell.number_format = EURO
        cell.border = BORDER
    ttc = ws.cell(row=row + 5, column=5)
    ttc.font = Font(bold=True, color="FFFFFF")
    ttc.fill = PatternFill("solid", fgColor=DARK)

    ws.cell(row=row + 8, column=1, value="Paiement à 30 jours. Merci de votre confiance.").font = Font(italic=True, color="808080")

    # Mise en page pour l'impression
    ws.page_setup.orientation = "portrait"
    ws.page_setup.fitToWidth = 1
    ws.print_area = f"A1:E{row + 8}"

    path = OUTPUT_DIR / f"facture_{order_number}.xlsx"
    wb.save(path)
    return path


def write_summary(summary_rows):
    wb = Workbook()
    ws = wb.active
    ws.title = "Récapitulatif"
    ws.append(["Facture", "Date", "Client", "Ville", "Nb lignes", "Total TTC", "Fichier"])
    for cell in ws[1]:
        cell.font = Font(bold=True, color="FFFFFF")
        cell.fill = PatternFill("solid", fgColor=DARK)
    for item in summary_rows:
        ws.append([item["invoice"], item["date"], item["client"], item["city"], item["lines"], item["ttc"], item["file"]])
        ws.cell(row=ws.max_row, column=2).number_format = "DD/MM/YYYY"
        ws.cell(row=ws.max_row, column=6).number_format = EURO
        link = ws.cell(row=ws.max_row, column=7)
        link.hyperlink = item["file"]                 # lien cliquable vers le fichier de la facture
        link.font = Font(color="0563C1", underline="single")
    total_row = ws.max_row + 1
    ws.cell(row=total_row, column=5, value="Total").font = Font(bold=True)
    ws.cell(row=total_row, column=6, value=f"=SUM(F2:F{total_row - 1})").number_format = EURO
    for letter, width in zip("ABCDEFG", [14, 12, 22, 12, 10, 14, 26]):
        ws.column_dimensions[letter].width = width
    path = OUTPUT_DIR / "recapitulatif.xlsx"
    wb.save(path)
    return path


def main():
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    orders, clients, products, parameters = load_data()

    summary_rows = []
    for order_number, lines in list(orders.groupby("N° commande"))[:MAX_INVOICES]:
        client_id = lines["ID client"].iloc[0]
        client = clients.loc[client_id]
        path = write_invoice(order_number, lines, client, products, parameters)
        summary_rows.append({
            "invoice": f"F-{order_number}",
            "date": lines["Date"].iloc[0].to_pydatetime(),
            "client": f"{client['Prénom']} {client['Nom']}",
            "city": client["Ville"],
            "lines": len(lines),
            "ttc": round(float(lines["Total TTC"].sum()), 2),      # valeur lue dans le classeur source
            "file": path.name,
        })
        print(f"Facture F-{order_number} : {len(lines)} ligne(s), {summary_rows[-1]['ttc']:.2f} € TTC -> {path.name}")

    summary = write_summary(summary_rows)
    print(f"\n{len(summary_rows)} factures créées dans sorties/factures/, récapitulatif : {summary.name}")


main()

# --- Pour aller plus loin -----------------------------------------------------------------------------------------------------------
# - générer toutes les factures (supprimer la limite MAX_INVOICES)
# - partir d'un modèle de facture conçu dans Excel (load_workbook du modèle, puis remplir les cellules)
# - convertir les factures en PDF avec LibreOffice :  soffice --headless --convert-to pdf facture.xlsx
