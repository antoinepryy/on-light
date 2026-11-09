"""
Leçon 12 : lire et écrire des fichiers
======================================

Pour garder des données après la fin du programme, on les écrit dans un fichier.
Ce script crée des fichiers dans un dossier "donnees" à côté de lui.
"""

import csv
from pathlib import Path

data_dir = Path(__file__).parent / "donnees"
data_dir.mkdir(exist_ok=True)

# --- 1. Écrire un fichier texte ----------------------------------------------------------------
notes_file = data_dir / "notes.txt"

# with ... as ... : le fichier est fermé automatiquement à la fin du bloc
# "w" = write (écrase le contenu), encoding="utf-8" pour les accents
with open(notes_file, "w", encoding="utf-8") as f:
    f.write("Première ligne\n")
    f.write("Deuxième ligne avec des accents : é à ç\n")

# "a" = append (ajoute à la fin sans effacer)
with open(notes_file, "a", encoding="utf-8") as f:
    f.write("Ligne ajoutée\n")

# --- 2. Lire un fichier texte -------------------------------------------------------------------
# "r" = read (lecture)
with open(notes_file, "r", encoding="utf-8") as f:
    content = f.read()
print(content)

# Lire ligne par ligne
with open(notes_file, "r", encoding="utf-8") as f:
    for number, line in enumerate(f, start=1):
        print(f"{number}: {line.strip()}")

# --- 3. Fichier CSV : un tableau lisible par Excel ------------------------------------------------
students_file = data_dir / "eleves.csv"

students = [
    {"name": "Alice", "grade": 15},
    {"name": "Bob", "grade": 9},
    {"name": "Chloé", "grade": 18},
]

with open(students_file, "w", encoding="utf-8", newline="") as f:
    writer = csv.DictWriter(f, fieldnames=["name", "grade"], delimiter=";")
    writer.writeheader()
    writer.writerows(students)

print(f"Fichier créé : {students_file}")

# Relire le CSV
with open(students_file, "r", encoding="utf-8", newline="") as f:
    reader = csv.DictReader(f, delimiter=";")
    for row in reader:
        grade = int(row["grade"])       # tout est lu comme du texte : on convertit
        status = "admis" if grade >= 10 else "non admis"
        print(f"{row['name']} : {grade} ({status})")

# --- 4. Fichier qui n'existe pas -------------------------------------------------------------------
try:
    with open(data_dir / "introuvable.txt", "r", encoding="utf-8") as f:
        print(f.read())
except FileNotFoundError:
    print("Le fichier n'existe pas")
