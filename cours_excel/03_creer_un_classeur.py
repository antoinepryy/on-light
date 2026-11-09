"""
Leçon 3 : créer un fichier Excel
================================

Deux façons :
- openpyxl : on contrôle chaque cellule
- pandas   : on enregistre un tableau entier en une ligne
"""

from datetime import date
from pathlib import Path

import pandas as pd
from openpyxl import Workbook

output_dir = Path(__file__).parent / "sorties"
output_dir.mkdir(exist_ok=True)

# --- 1. Le minimum ---------------------------------------------------------------------------------------------
wb = Workbook()               # un classeur neuf contient déjà une feuille
ws = wb.active                # la feuille active
ws.title = "Bonjour"

ws["A1"] = "Bonjour Excel !"
ws["A2"] = 42
ws["A3"] = 3.14
ws["A4"] = date(2026, 9, 17)          # une vraie date Excel
ws["A5"] = True

wb.save(output_dir / "03_minimum.xlsx")
print("Créé : sorties/03_minimum.xlsx")

# --- 2. Écrire un tableau ligne par ligne avec append -----------------------------------------------------------------
wb = Workbook()
ws = wb.active
ws.title = "Élèves"

ws.append(["Nom", "Prénom", "Classe", "Moyenne"])      # append ajoute une ligne à la suite
students = [
    ("Martin", "Alice", "3e A", 15.5),
    ("Durand", "Bob", "3e B", 11.25),
    ("Bernard", "Chloé", "3e A", 17.0),
    ("Petit", "David", "3e B", 9.75),
]
for student in students:
    ws.append(student)

# --- 3. Écrire avec des coordonnées calculées ----------------------------------------------------------------------------------
# Une table de multiplication : ligne et colonne calculées dans une boucle
table = wb.create_sheet("Multiplications")
for i in range(1, 11):
    table.cell(row=1, column=i + 1, value=i)       # en-tête horizontal
    table.cell(row=i + 1, column=1, value=i)       # en-tête vertical
    for j in range(1, 11):
        table.cell(row=i + 1, column=j + 1, value=i * j)

# --- 4. Gérer les feuilles ---------------------------------------------------------------------------------------------------------------
notes = wb.create_sheet("Notes", 0)        # 0 : en première position
notes["A1"] = "Classeur créé avec Python"
copy = wb.copy_worksheet(wb["Élèves"])     # dupliquer une feuille
copy.title = "Élèves (copie)"
print(f"Feuilles : {wb.sheetnames}")

del wb["Élèves (copie)"]                   # supprimer une feuille
print(f"Après suppression : {wb.sheetnames}")

wb.save(output_dir / "03_eleves.xlsx")
print("Créé : sorties/03_eleves.xlsx")

# --- 5. Avec pandas : un tableau en une ligne ------------------------------------------------------------------------------------------------
df = pd.DataFrame(students, columns=["Nom", "Prénom", "Classe", "Moyenne"])
df.to_excel(output_dir / "03_pandas.xlsx", index=False, sheet_name="Élèves")
print("Créé : sorties/03_pandas.xlsx")

# Plusieurs feuilles avec ExcelWriter
with pd.ExcelWriter(output_dir / "03_pandas_plusieurs_feuilles.xlsx") as writer:
    for class_name, group in df.groupby("Classe"):
        group.to_excel(writer, sheet_name=class_name, index=False)
print("Créé : sorties/03_pandas_plusieurs_feuilles.xlsx (une feuille par classe)")

# --- 6. Vérifier en relisant --------------------------------------------------------------------------------------------------------------------------
check = pd.read_excel(output_dir / "03_eleves.xlsx", sheet_name="Élèves")
print("\nRelecture :")
print(check)

# --- Pièges ----------------------------------------------------------------------------------------------------------------------------------------------
# - enregistrer écrase le fichier sans prévenir : choisir un nouveau nom pour ne pas perdre l'original
# - si le fichier est ouvert dans Excel, l'enregistrement échoue sous Windows (PermissionError) : fermer Excel
# - nom de feuille : 31 caractères maximum, sans : \ / ? * [ ]
