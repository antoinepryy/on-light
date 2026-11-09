"""
Exercices - données et graphiques
=================================

Complète chaque fonction à la place de `pass`, puis lance :
    python3 exercices.py

`sales` est le tableau de donnees/ventes.csv (colonne date déjà convertie en date).
`weather` est le tableau de donnees/meteo.csv.
Les solutions sont dans solutions.py.
"""


# --- Découverte (leçon 4) -------------------------------------------------------------------------

def count_sales(sales):
    """Renvoie le nombre de lignes du tableau."""
    pass


def total_quantity(sales):
    """Renvoie la quantité totale d'articles vendus."""
    pass


def most_expensive_product(sales):
    """Renvoie le nom du produit qui a le prix unitaire le plus élevé."""
    pass


# --- Filtrer (leçon 5) ------------------------------------------------------------------------------

def sales_in_city(sales, city):
    """Renvoie un tableau avec seulement les ventes de la ville `city`."""
    pass


def stationery_quantity(sales):
    """Renvoie la quantité totale vendue dans la catégorie "Papeterie"."""
    pass


def rainy_days(weather, city):
    """Renvoie le nombre de jours où il a plu (rain_mm > 0) dans la ville `city`."""
    pass


# --- Grouper (leçon 6) ---------------------------------------------------------------------------------

def revenue(sales):
    """Renvoie le chiffre d'affaires total (quantité x prix unitaire), arrondi à 2 décimales."""
    pass


def revenue_by_category(sales):
    """Renvoie un dictionnaire {catégorie: chiffre d'affaires arrondi à 2 décimales}.
    Indice : .round(2).to_dict()"""
    pass


def best_month(sales):
    """Renvoie le numéro du mois (1 à 12) avec le plus gros chiffre d'affaires."""
    pass


def hottest_city(weather):
    """Renvoie la ville dont la moyenne des températures maximales est la plus élevée."""
    pass


# --- Graphique (leçons 2, 3, 8) ----------------------------------------------------------------------------

def plot_sales_by_city(sales, path):
    """Enregistre dans `path` un graphique en barres du nombre de ventes par ville,
    avec un titre. Ne renvoie rien."""
    pass


# ------------------------------------------------------------------------------------------------
# Vérification automatique (ne pas modifier)
# ------------------------------------------------------------------------------------------------

def run_checks(module):
    from pathlib import Path

    import matplotlib
    matplotlib.use("Agg")
    import pandas as pd

    data_dir = Path(__file__).parent.parent / "donnees"
    results_dir = Path(__file__).parent / "resultats"
    results_dir.mkdir(exist_ok=True)

    def load():
        return (
            pd.read_csv(data_dir / "ventes.csv", parse_dates=["date"]),
            pd.read_csv(data_dir / "meteo.csv", parse_dates=["date"]),
        )

    def city_count(result):
        return len(result) if isinstance(result, pd.DataFrame) else result

    chart_path = results_dir / "ventes_par_ville.png"
    chart_path.unlink(missing_ok=True)

    tests = [
        ("count_sales", lambda s, w: module.count_sales(s), 660),
        ("total_quantity", lambda s, w: module.total_quantity(s), 1432),
        ("most_expensive_product", lambda s, w: module.most_expensive_product(s), "Casque"),
        ("sales_in_city (nombre de lignes pour Nancy)", lambda s, w: city_count(module.sales_in_city(s, "Nancy")), 207),
        ("stationery_quantity", lambda s, w: module.stationery_quantity(s), 471),
        ("rainy_days (Brest)", lambda s, w: module.rainy_days(w, "Brest"), 198),
        ("revenue", lambda s, w: module.revenue(s), 21513.1),
        ("revenue_by_category", lambda s, w: module.revenue_by_category(s),
         {"Informatique": 7102.0, "Jeux": 7804.0, "Livres": 4191.7, "Papeterie": 2415.4}),
        ("best_month", lambda s, w: module.best_month(s), 12),
        ("hottest_city", lambda s, w: module.hottest_city(w), "Nice"),
        ("plot_sales_by_city (fichier créé)", lambda s, w: (module.plot_sales_by_city(s, chart_path), chart_path.exists())[1], True),
    ]

    passed = 0
    for label, run, expected in tests:
        sales, weather = load()          # données fraîches : un exercice ne peut pas gêner le suivant
        try:
            result = run(sales, weather)
        except Exception as error:
            print(f"  [ERREUR] {label} -> {type(error).__name__}: {error}")
            continue
        if hasattr(result, "item"):      # nombre numpy -> nombre Python
            result = result.item()
        if result == expected:
            print(f"  [OK]     {label}")
            passed += 1
        else:
            print(f"  [FAUX]   {label} = {result!r}, attendu {expected!r}")

    print(f"\nScore : {passed}/{len(tests)}  (graphique dans exercices/resultats/)")


if __name__ == "__main__":
    import sys
    run_checks(sys.modules[__name__])
