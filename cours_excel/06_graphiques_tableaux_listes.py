"""
Leçon 6 : graphiques Excel, tableaux structurés, listes déroulantes, images
===========================================================================

Ce sont de vrais objets Excel : le graphique se met à jour si les données changent dans Excel.
"""

from pathlib import Path

from openpyxl import Workbook
from openpyxl.chart import BarChart, LineChart, PieChart, Reference
from openpyxl.chart.label import DataLabelList
from openpyxl.comments import Comment
from openpyxl.worksheet.datavalidation import DataValidation
from openpyxl.worksheet.table import Table, TableStyleInfo

output_dir = Path(__file__).parent / "sorties"
output_dir.mkdir(exist_ok=True)

wb = Workbook()
ws = wb.active
ws.title = "Ventes"

months = ["Janv", "Févr", "Mars", "Avr", "Mai", "Juin"]
ws.append(["Mois", "Metz", "Nancy", "Strasbourg"])
data = [(1200, 950, 700), (1100, 990, 820), (1500, 1200, 900), (1400, 1350, 1100), (1750, 1300, 1250), (1900, 1600, 1400)]
for month, values in zip(months, data):
    ws.append([month, *values])

# --- 1. Tableau structuré (Insertion > Tableau dans Excel) -----------------------------------------------------------
# Donne des filtres, des lignes alternées, et un nom utilisable dans les formules.
table = Table(displayName="VentesMensuelles", ref="A1:D7")
table.tableStyleInfo = TableStyleInfo(name="TableStyleMedium2", showRowStripes=True)
ws.add_table(table)

# --- 2. Graphique en barres -----------------------------------------------------------------------------------------------------
bar = BarChart()
bar.type = "col"                 # "bar" pour des barres horizontales
bar.title = "Chiffre d'affaires par ville"
bar.y_axis.title = "€"
values = Reference(ws, min_col=2, max_col=4, min_row=1, max_row=7)     # min_row=1 : inclut les noms des séries
categories = Reference(ws, min_col=1, min_row=2, max_row=7)
bar.add_data(values, titles_from_data=True)
bar.set_categories(categories)
bar.height, bar.width = 8, 16
ws.add_chart(bar, "F2")          # coin supérieur gauche du graphique

# --- 3. Courbe ----------------------------------------------------------------------------------------------------------------------------
line = LineChart()
line.title = "Évolution mensuelle"
line.add_data(values, titles_from_data=True)
line.set_categories(categories)
line.height, line.width = 8, 16
ws.add_chart(line, "F19")

# --- 4. Camembert avec pourcentages -----------------------------------------------------------------------------------------------------------
ws["A10"], ws["B10"] = "Ville", "Total semestre"
for i, (letter, city) in enumerate([("B", "Metz"), ("C", "Nancy"), ("D", "Strasbourg")], start=11):
    ws[f"A{i}"] = city
    ws[f"B{i}"] = f"=SUM({letter}2:{letter}7)"

pie = PieChart()
pie.title = "Répartition du semestre"
pie.add_data(Reference(ws, min_col=2, min_row=10, max_row=13), titles_from_data=True)
pie.set_categories(Reference(ws, min_col=1, min_row=11, max_row=13))
pie.dataLabels = DataLabelList()
pie.dataLabels.showPercent = True
ws.add_chart(pie, "A16")

# --- 5. Liste déroulante et validation des saisies ------------------------------------------------------------------------------------------------
form = wb.create_sheet("Saisie")
form.append(["Nom", "Ville", "Quantité (1 à 100)", "Statut"])

city_list = DataValidation(type="list", formula1='"Metz,Nancy,Strasbourg,Épinal"', allow_blank=True)
city_list.error, city_list.errorTitle = "Choisir une ville dans la liste", "Ville inconnue"
form.add_data_validation(city_list)
city_list.add("B2:B50")

quantity_rule = DataValidation(type="whole", operator="between", formula1="1", formula2="100")
quantity_rule.error = "Nombre entier entre 1 et 100"
quantity_rule.prompt, quantity_rule.promptTitle = "Saisir un nombre entre 1 et 100", "Quantité"
form.add_data_validation(quantity_rule)
quantity_rule.add("C2:C50")

# La liste peut aussi venir de cellules d'une autre feuille
lists = wb.create_sheet("Listes")
for status in ["À traiter", "En cours", "Terminé"]:
    lists.append([status])
status_list = DataValidation(type="list", formula1="=Listes!$A$1:$A$3")
form.add_data_validation(status_list)
status_list.add("D2:D50")

form["A2"], form["B2"], form["C2"], form["D2"] = "Exemple", "Metz", 10, "En cours"     # une ligne d'exemple
form["A2"].comment = Comment("Ligne d'exemple : la remplacer par vos données", "Formateur")
for letter, width in zip("ABCD", [16, 14, 20, 12]):
    form.column_dimensions[letter].width = width

# --- 6. Insérer une image (nécessite Pillow : pip install pillow) ----------------------------------------------------------------------------------------------
try:
    from openpyxl.drawing.image import Image as ExcelImage
    from PIL import Image, ImageDraw

    logo_path = output_dir / "06_logo.png"
    logo = Image.new("RGB", (240, 80), "#2C3E50")
    ImageDraw.Draw(logo).text((20, 30), "Papeterie & Co", fill="white")
    logo.save(logo_path)

    cover = wb.create_sheet("Couverture", 0)
    cover.add_image(ExcelImage(logo_path), "B2")
    cover["B8"] = "Rapport des ventes - 1er semestre"
except ImportError:
    print("Pillow non installé : image ignorée")

wb.save(output_dir / "06_graphiques.xlsx")
print("Créé : sorties/06_graphiques.xlsx")

# --- Attention ------------------------------------------------------------------------------------------------------------------------------------------------------------------------
# openpyxl ne connaît pas tous les objets d'Excel : les formes dessinées, boutons, zones de texte
# ou macros d'un fichier existant peuvent disparaître quand il le réenregistre (voir leçon 7).
