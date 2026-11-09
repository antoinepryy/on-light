"""
Leçon 5 : écrire des formules Excel
===================================

Une formule s'écrit comme dans Excel, dans une chaîne qui commence par "=".
Avantage : si on change une valeur dans Excel, les résultats se mettent à jour.
Toujours préférer une formule à un résultat calculé en Python et écrit "en dur".

IMPORTANT : openpyxl écrit la formule mais ne la CALCULE PAS.
C'est Excel (ou LibreOffice) qui calcule à l'ouverture du fichier.
Les noms de fonctions s'écrivent en ANGLAIS (SUM et non SOMME), avec des virgules comme séparateurs.
"""

from pathlib import Path

from openpyxl import Workbook, load_workbook
from openpyxl.styles import Font, PatternFill

output_dir = Path(__file__).parent / "sorties"
output_dir.mkdir(exist_ok=True)

wb = Workbook()

# --- 1. Paramètres dans des cellules dédiées ---------------------------------------------------------------------------
# Un bon classeur ne cache pas de nombres dans les formules : le taux de TVA a sa propre cellule.
settings = wb.active
settings.title = "Paramètres"
settings["A1"], settings["B1"] = "Taux de TVA", 0.20
settings["A2"], settings["B2"] = "Seuil livraison gratuite (€ TTC)", 50
settings["A3"], settings["B3"] = "Frais de livraison (€)", 4.90
for cell in ("B1", "B2", "B3"):
    settings[cell].font = Font(color="0000FF")                      # bleu = valeur à saisir
    settings[cell].fill = PatternFill("solid", fgColor="FFFF00")
settings["B1"].number_format = "0%"
settings.column_dimensions["A"].width = 34

# --- 2. Formules sur une ligne : références relatives --------------------------------------------------------------------------
ws = wb.create_sheet("Panier")
ws.append(["Produit", "Quantité", "Prix unitaire HT", "Total HT", "TVA", "Total TTC"])
items = [("Cahier", 10, 3.5), ("Stylo", 25, 1.2), ("Agenda", 1, 12.0), ("Casque", 1, 49.0)]

for i, (product, quantity, price) in enumerate(items, start=2):
    ws[f"A{i}"] = product
    ws[f"B{i}"] = quantity
    ws[f"C{i}"] = price
    ws[f"D{i}"] = f"=B{i}*C{i}"                              # la formule change à chaque ligne
    ws[f"E{i}"] = f"=D{i}*Paramètres!$B$1"                   # $B$1 : référence ABSOLUE, identique sur toutes les lignes
    ws[f"F{i}"] = f"=D{i}+E{i}"

last = 1 + len(items)

# --- 3. Fonctions courantes --------------------------------------------------------------------------------------------------------------
total_row = last + 2
ws[f"A{total_row}"] = "Total articles"
ws[f"B{total_row}"] = f"=SUM(B2:B{last})"
ws[f"A{total_row + 1}"] = "Total TTC"
ws[f"F{total_row + 1}"] = f"=SUM(F2:F{last})"
ws[f"A{total_row + 2}"] = "Livraison"
ws[f"F{total_row + 2}"] = f"=IF(F{total_row + 1}>=Paramètres!$B$2,0,Paramètres!$B$3)"     # SI(condition; si vrai; si faux)
ws[f"A{total_row + 3}"] = "À payer"
ws[f"F{total_row + 3}"] = f"=F{total_row + 1}+F{total_row + 2}"
ws[f"A{total_row + 5}"] = "Prix moyen"
ws[f"C{total_row + 5}"] = f"=AVERAGE(C2:C{last})"
ws[f"A{total_row + 6}"] = "Article le plus cher"
ws[f"C{total_row + 6}"] = f"=INDEX(A2:A{last},MATCH(MAX(C2:C{last}),C2:C{last},0))"         # recherche : INDEX + MATCH
ws[f"A{total_row + 7}"] = "Lignes à plus de 20 € HT"
ws[f"C{total_row + 7}"] = f'=COUNTIF(D2:D{last},">20")'

for row in ws.iter_rows(min_row=2, min_col=3, max_col=6):
    for cell in row:
        cell.number_format = '#,##0.00\\ "€"'
for row in range(total_row, total_row + 8):
    ws[f"A{row}"].font = Font(bold=True)
ws.column_dimensions["A"].width = 24
for letter in "BCDEF":
    ws.column_dimensions[letter].width = 16

# --- 4. Rechercher dans une autre feuille (équivalent de RECHERCHEV) --------------------------------------------------------------------------------
catalog = wb.create_sheet("Catalogue")
catalog.append(["Référence", "Désignation", "Prix"])
for row in [("PAP-001", "Cahier", 3.5), ("PAP-002", "Stylo", 1.2), ("INF-004", "Casque", 49.0)]:
    catalog.append(row)

lookup = wb.create_sheet("Recherche")
lookup["A1"], lookup["B1"], lookup["C1"] = "Référence saisie", "Désignation", "Prix"
lookup["A2"] = "INF-004"
lookup["B2"] = "=IFERROR(VLOOKUP(A2,Catalogue!$A$2:$C$4,2,FALSE),\"introuvable\")"
lookup["C2"] = "=IFERROR(INDEX(Catalogue!$C$2:$C$4,MATCH(A2,Catalogue!$A$2:$A$4,0)),\"\")"
lookup.column_dimensions["A"].width = 18

# --- 5. Formules conditionnelles sur des catégories ---------------------------------------------------------------------------------------------------------
sales = wb.create_sheet("Ventes")
sales.append(["Ville", "Montant"])
for city, amount in [("Metz", 120), ("Nancy", 80), ("Metz", 45), ("Épinal", 60), ("Nancy", 30)]:
    sales.append([city, amount])
sales["D1"], sales["E1"], sales["F1"] = "Ville", "Total", "Nombre"
for i, city in enumerate(["Metz", "Nancy", "Épinal"], start=2):
    sales[f"D{i}"] = city
    sales[f"E{i}"] = f"=SUMIF($A$2:$A$6,D{i},$B$2:$B$6)"
    sales[f"F{i}"] = f"=COUNTIF($A$2:$A$6,D{i})"

path = output_dir / "05_formules.xlsx"
wb.save(path)
print(f"Créé : {path.name} - l'ouvrir dans Excel pour voir les résultats")

# --- 6. Relire : la formule est là, mais pas le résultat ---------------------------------------------------------------------------------------------------------
formulas = load_workbook(path)["Panier"]
values = load_workbook(path, data_only=True)["Panier"]
print(f"\nD2 formule  : {formulas['D2'].value}")
print(f"D2 résultat : {values['D2'].value}   <- None : le fichier n'a jamais été calculé par Excel")
# Une fois le fichier ouvert et enregistré dans Excel, data_only=True renverra 35.

# --- Correspondance français / anglais ------------------------------------------------------------------------------------------------------------------------------
# SOMME=SUM  MOYENNE=AVERAGE  SI=IF  NB.SI=COUNTIF  SOMME.SI=SUMIF  SOMME.SI.ENS=SUMIFS
# RECHERCHEV=VLOOKUP  INDEX=INDEX  EQUIV=MATCH  SIERREUR=IFERROR  ARRONDI=ROUND  AUJOURDHUI=TODAY
# Séparateur des arguments : virgule en Python (Excel l'affichera avec ; en français).
