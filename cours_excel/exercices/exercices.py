"""
Exercices - Excel
=================

Complète chaque fonction à la place de `pass`, puis lance :
    python3 exercices.py

Les fonctions de lecture utilisent le classeur de test (donnees/boutique_test.xlsx).
Les fichiers créés par tes fonctions vont dans exercices/resultats/ : ouvre-les dans Excel pour vérifier.
Solutions dans solutions.py.
"""

import pandas as pd
from openpyxl import Workbook, load_workbook
from openpyxl.styles import Font


# --- Lire ----------------------------------------------------------------------------------------------------

def list_sheets(path):
    """Renvoie la liste des noms de feuilles du classeur."""
    pass


def count_clients(path):
    """Renvoie le nombre de clients de la feuille "Clients".
    Attention : le tableau commence à la ligne 3."""
    pass


def products_below_threshold(path):
    """Renvoie la liste des références (feuille "Produits") dont le Stock est
    strictement inférieur au Seuil d'alerte, dans l'ordre du fichier."""
    pass


def read_total_ttc(path):
    """Renvoie le montant "Total TTC" de la ligne TOTAL de la feuille "Commandes"
    (le résultat de la formule, pas la formule), arrondi à 2 décimales."""
    pass


# --- Écrire ---------------------------------------------------------------------------------------------------

def create_price_list(path, products):
    """products est une liste de tuples (nom, prix HT), par exemple [("Cahier", 3.5), ("Stylo", 1.2)].
    Crée un classeur avec une feuille "Tarifs" :
      - ligne 1 : en-têtes "Produit", "Prix HT", "Prix TTC" en gras
      - une ligne par produit, à partir de la ligne 2
      - colonne C : une FORMULE qui multiplie le prix HT par 1.2 (ex : =B2*1.2)
    Enregistre le fichier à `path`."""
    pass


def export_dataframe(df, path):
    """Enregistre le DataFrame dans la feuille "Export" (sans la colonne d'index),
    puis avec openpyxl : volets figés sous la ligne d'en-têtes (freeze_panes = "A2")
    et largeur 15 pour toutes les colonnes utilisées."""
    pass


def add_total_row(path):
    """Le fichier `path` contient une feuille "Ventes" : en-tête en A1, des nombres en dessous.
    Sur la ligne qui suit la dernière valeur, écris :
      - en colonne A : la formule =SUM(A2:A<dernière ligne>)
      - en colonne B : le texte "Total"
    Indice : ws.max_row donne le numéro de la dernière ligne remplie.
    Enregistre au même endroit."""
    pass


# ------------------------------------------------------------------------------------------------
# Vérification automatique (ne pas modifier)
# ------------------------------------------------------------------------------------------------

def run_checks(module):
    from pathlib import Path

    base = Path(__file__).resolve().parent
    test_file = base.parent / "donnees" / "boutique_test.xlsx"
    results = base / "resultats"
    results.mkdir(exist_ok=True)

    def check_sheets():
        value = module.list_sheets(test_file)
        assert value == ["Lisez-moi", "Clients", "Produits", "Paramètres", "Commandes", "Synthèse"], f"obtenu {value}"

    def check_clients():
        value = module.count_clients(test_file)
        assert value == 25, f"obtenu {value}, attendu 25"

    def check_threshold():
        value = module.products_below_threshold(test_file)
        assert list(value) == ["PAP-002", "PAP-004", "INF-003", "JEU-002"], f"obtenu {value}"

    def check_total():
        value = module.read_total_ttc(test_file)
        assert value == 9023.73, f"obtenu {value!r}, attendu 9023.73"

    def check_price_list():
        path = results / "tarifs.xlsx"
        module.create_price_list(path, [("Cahier", 3.5), ("Stylo", 1.2), ("Agenda", 12.0)])
        ws = load_workbook(path)["Tarifs"]
        assert [c.value for c in ws[1]][:3] == ["Produit", "Prix HT", "Prix TTC"], "en-têtes incorrects"
        assert ws["A1"].font.bold, "en-têtes non gras"
        assert ws["A4"].value == "Agenda" and ws["B4"].value == 12.0, "données incorrectes"
        formula = str(ws["C3"].value).replace(" ", "").upper()
        assert formula in ("=B3*1.2", "=1.2*B3"), f"C3 contient {ws['C3'].value!r}, une formule =B3*1.2 était attendue"

    def check_export():
        path = results / "export.xlsx"
        df = pd.DataFrame({"Ville": ["Metz", "Nancy"], "Ventes": [120, 80]})
        module.export_dataframe(df, path)
        ws = load_workbook(path)["Export"]
        assert ws["A1"].value == "Ville", f"A1 contient {ws['A1'].value!r} (index exporté ?)"
        assert ws.freeze_panes == "A2", f"freeze_panes = {ws.freeze_panes}"
        assert ws.column_dimensions["B"].width == 15, f"largeur de B = {ws.column_dimensions['B'].width}"

    def check_total_row():
        path = results / "ventes.xlsx"
        wb = Workbook()
        ws = wb.active
        ws.title = "Ventes"
        ws.append(["Montant"])
        for amount in [120, 45, 80, 60]:
            ws.append([amount])
        wb.save(path)
        module.add_total_row(path)
        ws = load_workbook(path)["Ventes"]
        assert str(ws["A6"].value).replace(" ", "").upper() == "=SUM(A2:A5)", f"A6 contient {ws['A6'].value!r}"
        assert ws["B6"].value == "Total", f"B6 contient {ws['B6'].value!r}"

    checks = [
        ("list_sheets", check_sheets),
        ("count_clients", check_clients),
        ("products_below_threshold", check_threshold),
        ("read_total_ttc", check_total),
        ("create_price_list", check_price_list),
        ("export_dataframe", check_export),
        ("add_total_row", check_total_row),
    ]
    passed = 0
    for name, check in checks:
        try:
            check()
            print(f"  [OK]     {name}")
            passed += 1
        except AssertionError as error:
            print(f"  [FAUX]   {name} : {error}")
        except Exception as error:
            print(f"  [ERREUR] {name} -> {type(error).__name__}: {error}")
    print(f"\nScore : {passed}/{len(checks)}  (fichiers dans exercices/resultats/)")


if __name__ == "__main__":
    import sys
    run_checks(sys.modules[__name__])
