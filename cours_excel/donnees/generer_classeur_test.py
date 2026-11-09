"""
Génère le classeur de test du cours : donnees/boutique_test.xlsx

Le fichier imite un vrai classeur de gestion : plusieurs feuilles, un titre au-dessus
du tableau, des formules, une ligne de total, des cases vides, des mises en forme conditionnelles
et un graphique. Données fictives.

    python3 generer_classeur_test.py

Remarque : openpyxl écrit les formules sans calculer leur résultat. Pour que le fichier
se lise comme un fichier enregistré par Excel (leçon 1), l'ouvrir puis l'enregistrer
dans Excel ou LibreOffice après l'avoir régénéré.
"""

import random
from datetime import date, timedelta
from pathlib import Path

from openpyxl import Workbook
from openpyxl.chart import BarChart, Reference
from openpyxl.comments import Comment
from openpyxl.formatting.rule import CellIsRule, FormulaRule
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.utils import get_column_letter
from openpyxl.worksheet.datavalidation import DataValidation

random.seed(2025)
OUTPUT = Path(__file__).parent / "boutique_test.xlsx"

FONT = "Arial"
HEADER_FILL = PatternFill("solid", fgColor="2C3E50")
INPUT_FILL = PatternFill("solid", fgColor="FFFF00")
TOTAL_FILL = PatternFill("solid", fgColor="D9E1F2")
THIN = Side(style="thin", color="BFBFBF")
BORDER = Border(left=THIN, right=THIN, top=THIN, bottom=THIN)
EURO = '#,##0.00\\ "€"'

FIRST_NAMES = ["Alice", "Bruno", "Chloé", "David", "Emma", "Farid", "Gaëlle", "Hugo", "Inès", "Jules",
               "Karim", "Léa", "Mathis", "Nora", "Oscar", "Pauline", "Quentin", "Rose", "Samir", "Théo",
               "Ulysse", "Valérie", "William", "Yasmine", "Zoé"]
LAST_NAMES = ["Martin", "Bernard", "Dubois", "Thomas", "Robert", "Richard", "Petit", "Durand", "Leroy", "Moreau",
              "Simon", "Laurent", "Lefebvre", "Michel", "Garcia", "David", "Bertrand", "Roux", "Vincent", "Fournier",
              "Morel", "Girard", "André", "Mercier", "Dupont"]
CITIES = ["Metz", "Nancy", "Strasbourg", "Épinal", "Thionville"]

PRODUCTS = [
    ("PAP-001", "Cahier A4 96 pages", "Papeterie", 3.50, 240, 50),
    ("PAP-002", "Stylo bille bleu", "Papeterie", 1.20, 35, 100),
    ("PAP-003", "Classeur à levier", "Papeterie", 4.90, 80, 30),
    ("PAP-004", "Agenda 2026", "Papeterie", 12.00, 12, 15),
    ("INF-001", "Clé USB 64 Go", "Informatique", 9.90, 60, 20),
    ("INF-002", "Souris sans fil", "Informatique", 19.90, 25, 10),
    ("INF-003", "Clavier AZERTY", "Informatique", 34.90, 8, 10),
    ("INF-004", "Casque audio", "Informatique", 49.00, 14, 5),
    ("LIV-001", "Roman poche", "Livres", 8.50, 90, 20),
    ("LIV-002", "Bande dessinée", "Livres", 14.50, 40, 15),
    ("LIV-003", "Dictionnaire", "Livres", 24.00, 6, 5),
    ("JEU-001", "Puzzle 1000 pièces", "Jeux", 16.00, 22, 10),
    ("JEU-002", "Jeu de cartes", "Jeux", 9.00, 3, 10),
    ("JEU-003", "Jeu de société", "Jeux", 32.00, 18, 8),
]
CATEGORIES = ["Papeterie", "Informatique", "Livres", "Jeux"]
MONTHS = ["Janvier", "Février", "Mars", "Avril", "Mai", "Juin"]


def style_header(ws, row, columns):
    for col in range(1, columns + 1):
        cell = ws.cell(row=row, column=col)
        cell.font = Font(name=FONT, bold=True, color="FFFFFF")
        cell.fill = HEADER_FILL
        cell.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)
        cell.border = BORDER


def style_body(ws, first_row, last_row, columns):
    for row in ws.iter_rows(min_row=first_row, max_row=last_row, max_col=columns):
        for cell in row:
            cell.font = Font(name=FONT)
            cell.border = BORDER


def set_widths(ws, widths):
    for col, width in enumerate(widths, start=1):
        ws.column_dimensions[get_column_letter(col)].width = width


def build_readme(wb):
    ws = wb.active
    ws.title = "Lisez-moi"
    ws["A1"] = "Classeur de test - Boutique Papeterie & Co (données fictives)"
    ws["A1"].font = Font(name=FONT, bold=True, size=16)
    lines = [
        ("Clients", "liste des clients (le tableau commence à la ligne 3, sous un titre)"),
        ("Produits", "catalogue avec prix et stock ; stock en rouge sous le seuil d'alerte"),
        ("Paramètres", "taux de TVA et remise : cellules jaunes modifiables"),
        ("Commandes", "lignes de commande ; colonnes F à K calculées par formules ; ligne TOTAL en bas"),
        ("Synthèse", "indicateurs et chiffre d'affaires par catégorie et par mois (formules + graphique)"),
    ]
    ws["A3"] = "Feuille"
    ws["B3"] = "Contenu"
    style_header(ws, 3, 2)
    for i, (sheet, text) in enumerate(lines, start=4):
        ws.cell(row=i, column=1, value=sheet).font = Font(name=FONT, bold=True)
        ws.cell(row=i, column=2, value=text).font = Font(name=FONT)
    ws["A10"] = "Légende"
    ws["A10"].font = Font(name=FONT, bold=True)
    ws["A11"] = "Texte bleu sur fond jaune"
    ws["A11"].font = Font(name=FONT, color="0000FF")
    ws["A11"].fill = INPUT_FILL
    ws["B11"] = "valeur saisie à la main, modifiable (les formules se mettent à jour)"
    ws["B11"].font = Font(name=FONT)
    ws["A12"] = "Texte noir"
    ws["A12"].font = Font(name=FONT)
    ws["B12"] = "valeur calculée par une formule : ne pas modifier"
    ws["B12"].font = Font(name=FONT)
    set_widths(ws, [26, 90])


def build_clients(wb):
    ws = wb.create_sheet("Clients")
    ws["A1"] = "Liste des clients"
    ws["A1"].font = Font(name=FONT, bold=True, size=14)
    ws.merge_cells("A1:G1")
    headers = ["ID client", "Nom", "Prénom", "Ville", "Email", "Date d'inscription", "Actif"]
    for col, header in enumerate(headers, start=1):
        ws.cell(row=3, column=col, value=header)
    style_header(ws, 3, len(headers))

    clients = []
    for i in range(25):
        client_id = f"C{101 + i}"
        first, last = FIRST_NAMES[i], LAST_NAMES[i]
        email = f"{first.lower()}.{last.lower()}@mail.fr".replace("é", "e").replace("ë", "e").replace("è", "e")
        if i in (4, 13, 21):
            email = None                                    # cases vides volontaires
        signup = date(2024, 1, 1) + timedelta(days=random.randint(0, 540))
        active = "Non" if i in (7, 18) else "Oui"
        row = [client_id, last.upper(), first, random.choice(CITIES), email, signup, active]
        for col, value in enumerate(row, start=1):
            ws.cell(row=4 + i, column=col, value=value)
        ws.cell(row=4 + i, column=6).number_format = "DD/MM/YYYY"
        clients.append(client_id)

    last_row = 3 + len(clients)
    style_body(ws, 4, last_row, len(headers))

    validation = DataValidation(type="list", formula1='"Oui,Non"', allow_blank=False)
    ws.add_data_validation(validation)
    validation.add(f"G4:G{last_row}")

    ws["E8"].comment = Comment("Email à demander au client", "Service commercial")
    ws.freeze_panes = "A4"
    ws.auto_filter.ref = f"A3:G{last_row}"
    set_widths(ws, [11, 14, 12, 13, 30, 18, 8])
    return clients


def build_products(wb):
    ws = wb.create_sheet("Produits")
    headers = ["Référence", "Désignation", "Catégorie", "Prix HT (€)", "Stock", "Seuil d'alerte"]
    ws.append(headers)
    style_header(ws, 1, len(headers))
    for product in PRODUCTS:
        ws.append(list(product))
    last_row = 1 + len(PRODUCTS)
    style_body(ws, 2, last_row, len(headers))
    for row in range(2, last_row + 1):
        ws.cell(row=row, column=4).number_format = EURO
        ws.cell(row=row, column=4).font = Font(name=FONT, color="0000FF")

    ws.conditional_formatting.add(
        f"E2:E{last_row}",
        FormulaRule(formula=[f"E2<F2"], font=Font(color="C00000", bold=True), fill=PatternFill("solid", fgColor="FCE4E4")),
    )
    ws.freeze_panes = "A2"
    set_widths(ws, [12, 24, 14, 13, 9, 14])


def build_parameters(wb):
    ws = wb.create_sheet("Paramètres")
    rows = [
        ("Paramètre", "Valeur", "Explication"),
        ("Taux de TVA", 0.20, "Appliqué à toutes les lignes de commande"),
        ("Remise à partir de (€ HT)", 200, "Montant HT d'une ligne à partir duquel la remise s'applique"),
        ("Taux de remise", 0.05, "Remise sur la ligne"),
    ]
    for row in rows:
        ws.append(row)
    style_header(ws, 1, 3)
    style_body(ws, 2, 4, 3)
    for row in range(2, 5):
        ws.cell(row=row, column=2).font = Font(name=FONT, color="0000FF")
        ws.cell(row=row, column=2).fill = INPUT_FILL
    ws["B2"].number_format = "0%"
    ws["B3"].number_format = EURO
    ws["B4"].number_format = "0%"
    set_widths(ws, [28, 12, 60])


def build_orders(wb, clients):
    ws = wb.create_sheet("Commandes")
    headers = ["N° commande", "Date", "ID client", "Référence", "Quantité", "Catégorie",
               "Prix unitaire HT", "Total HT", "Remise", "TVA", "Total TTC"]
    ws.append(headers)
    style_header(ws, 1, len(headers))

    row = 2
    order_number = 2025001
    day = date(2025, 1, 2)
    while day < date(2025, 7, 1):
        if day.weekday() < 6 and random.random() < 0.45:
            client = random.choice(clients)
            for _ in range(random.choice([1, 1, 2, 2, 3])):
                reference = random.choice(PRODUCTS)[0]
                quantity = random.choices([1, 2, 3, 5, 10, 25], weights=[40, 25, 12, 10, 8, 5])[0]
                ws.cell(row=row, column=1, value=order_number)
                ws.cell(row=row, column=2, value=day).number_format = "DD/MM/YYYY"
                ws.cell(row=row, column=3, value=client)
                ws.cell(row=row, column=4, value=reference)
                ws.cell(row=row, column=5, value=quantity)
                ws.cell(row=row, column=6, value=f"=INDEX(Produits!$C$2:$C$15,MATCH(D{row},Produits!$A$2:$A$15,0))")
                ws.cell(row=row, column=7, value=f"=INDEX(Produits!$D$2:$D$15,MATCH(D{row},Produits!$A$2:$A$15,0))")
                ws.cell(row=row, column=8, value=f"=E{row}*G{row}")
                ws.cell(row=row, column=9, value=f"=IF(H{row}>='Paramètres'!$B$3,-H{row}*'Paramètres'!$B$4,0)")
                ws.cell(row=row, column=10, value=f"=(H{row}+I{row})*'Paramètres'!$B$2")
                ws.cell(row=row, column=11, value=f"=H{row}+I{row}+J{row}")
                row += 1
            order_number += 1
        day += timedelta(days=1)

    last_data_row = row - 1
    style_body(ws, 2, last_data_row, len(headers))
    for r in range(2, last_data_row + 1):
        ws.cell(row=r, column=2).number_format = "DD/MM/YYYY"
        for col in (7, 8, 9, 10, 11):
            ws.cell(row=r, column=col).number_format = EURO

    total_row = last_data_row + 1
    ws.cell(row=total_row, column=1, value="TOTAL")
    ws.cell(row=total_row, column=5, value=f"=SUM(E2:E{last_data_row})")
    for col in (8, 9, 10, 11):
        letter = get_column_letter(col)
        ws.cell(row=total_row, column=col, value=f"=SUM({letter}2:{letter}{last_data_row})").number_format = EURO
    for col in range(1, len(headers) + 1):
        cell = ws.cell(row=total_row, column=col)
        cell.font = Font(name=FONT, bold=True)
        cell.fill = TOTAL_FILL
        cell.border = BORDER

    ws.conditional_formatting.add(
        f"K2:K{last_data_row}",
        CellIsRule(operator="greaterThanOrEqual", formula=["300"], fill=PatternFill("solid", fgColor="E2F0D9")),
    )
    ws.freeze_panes = "A2"
    ws.auto_filter.ref = f"A1:K{last_data_row}"
    set_widths(ws, [13, 12, 10, 11, 10, 14, 16, 13, 12, 12, 13])
    return last_data_row


def build_summary(wb, last_row):
    ws = wb.create_sheet("Synthèse")
    ws["A1"] = "Synthèse du 1er semestre 2025"
    ws["A1"].font = Font(name=FONT, bold=True, size=14)

    orders = f"Commandes!$A$2:$A${last_row}"
    dates = f"Commandes!$B$2:$B${last_row}"
    categories = f"Commandes!$F$2:$F${last_row}"
    totals = f"Commandes!$H$2:$H${last_row}"
    discounts = f"Commandes!$I$2:$I${last_row}"

    indicators = [
        ("Nombre de lignes de commande", f"=COUNT({orders})", "0"),
        ("Nombre de commandes", f"=SUMPRODUCT(1/COUNTIF({orders},{orders}))", "0"),
        ("Chiffre d'affaires HT (après remise)", f"=SUM({totals})+SUM({discounts})", EURO),
        ("Chiffre d'affaires TTC", f"=SUM(Commandes!$K$2:$K${last_row})", EURO),
        ("Panier moyen HT (par commande)", "=B6/B5", EURO),
        ("Produits sous le seuil d'alerte", "=SUMPRODUCT(--(Produits!$E$2:$E$15<Produits!$F$2:$F$15))", "0"),
    ]
    ws["A3"], ws["B3"] = "Indicateur", "Valeur"
    style_header(ws, 3, 2)
    for i, (label, formula, number_format) in enumerate(indicators, start=3):
        ws.cell(row=i + 1, column=1, value=label)
        ws.cell(row=i + 1, column=2, value=formula).number_format = number_format
    style_body(ws, 4, 3 + len(indicators), 2)

    ws["A12"], ws["B12"], ws["C12"] = "Catégorie", "CA HT", "Part"
    style_header(ws, 12, 3)
    for i, category in enumerate(CATEGORIES, start=13):
        ws.cell(row=i, column=1, value=category)
        ws.cell(row=i, column=2, value=f"=SUMIFS({totals},{categories},A{i})+SUMIFS({discounts},{categories},A{i})").number_format = EURO
        ws.cell(row=i, column=3, value=f"=B{i}/SUM($B$13:$B$16)").number_format = "0.0%"
    style_body(ws, 13, 16, 3)

    ws["A19"], ws["B19"], ws["C19"] = "Mois", "CA HT", "Lignes"
    style_header(ws, 19, 3)
    for i, month in enumerate(MONTHS, start=20):
        m = i - 19
        start, end = f"DATE(2025,{m},1)", f"DATE(2025,{m + 1},1)"
        ws.cell(row=i, column=1, value=month)
        ws.cell(row=i, column=2, value=f'=SUMIFS({totals},{dates},">="&{start},{dates},"<"&{end})'
                                        f'+SUMIFS({discounts},{dates},">="&{start},{dates},"<"&{end})').number_format = EURO
        ws.cell(row=i, column=3, value=f'=COUNTIFS({dates},">="&{start},{dates},"<"&{end})')
    style_body(ws, 20, 25, 3)

    chart = BarChart()
    chart.title = "Chiffre d'affaires HT par mois"
    chart.y_axis.title = "€"
    chart.add_data(Reference(ws, min_col=2, min_row=19, max_row=25), titles_from_data=True)
    chart.set_categories(Reference(ws, min_col=1, min_row=20, max_row=25))
    chart.legend = None
    chart.height, chart.width = 8, 16
    ws.add_chart(chart, "E3")

    set_widths(ws, [36, 16, 10])


def main():
    wb = Workbook()
    build_readme(wb)
    clients = build_clients(wb)
    build_products(wb)
    build_parameters(wb)
    last_row = build_orders(wb, clients)
    build_summary(wb, last_row)
    wb.save(OUTPUT)
    print(f"Classeur créé : {OUTPUT.name} ({last_row - 1} lignes de commande)")


if __name__ == "__main__":
    main()
