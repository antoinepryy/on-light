"""
Génère les fichiers de données utilisés par le cours (données fictives mais réalistes).

Les CSV sont déjà fournis : ce script ne sert qu'à les recréer.
    python3 generer_donnees.py
"""

import csv
import math
import random
from datetime import date, timedelta
from pathlib import Path

random.seed(2025)
data_dir = Path(__file__).parent

CATALOG = {
    "Papeterie": [("Cahier", 3.5), ("Stylo", 1.2), ("Classeur", 4.9), ("Agenda", 12.0)],
    "Informatique": [("Clé USB", 9.9), ("Souris", 19.9), ("Clavier", 34.9), ("Casque", 49.0)],
    "Livres": [("Roman", 8.5), ("BD", 14.5), ("Manga", 7.2), ("Dictionnaire", 24.0)],
    "Jeux": [("Puzzle", 16.0), ("Jeu de cartes", 9.0), ("Jeu de société", 32.0)],
}
CITIES = {"Metz": 0.35, "Nancy": 0.30, "Strasbourg": 0.25, "Épinal": 0.10}
MONTH_WEIGHT = [0.8, 0.7, 0.8, 0.9, 0.9, 0.8, 0.7, 1.4, 1.6, 1.0, 1.3, 2.0]   # rentrée et Noël


def generate_sales():
    rows = []
    order_id = 1000
    day = date(2025, 1, 1)
    while day.year == 2025:
        orders_today = round(random.uniform(0, 4) * MONTH_WEIGHT[day.month - 1])
        if day.weekday() == 6:
            orders_today = 0                                # fermé le dimanche
        for _ in range(orders_today):
            order_id += 1
            category = random.choice(list(CATALOG))
            if day.month in (8, 9) and random.random() < 0.5:
                category = "Papeterie"
            if day.month == 12 and random.random() < 0.4:
                category = "Jeux"
            product, price = random.choice(CATALOG[category])
            city = random.choices(list(CITIES), weights=list(CITIES.values()))[0]
            quantity = random.choices([1, 2, 3, 4, 5, 10], weights=[50, 25, 10, 6, 5, 4])[0]
            rows.append([day.isoformat(), order_id, city, category, product, quantity, price])
        day += timedelta(days=1)

    with open(data_dir / "ventes.csv", "w", encoding="utf-8", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["date", "order_id", "city", "category", "product", "quantity", "unit_price"])
        writer.writerows(rows)
    print(f"ventes.csv : {len(rows)} lignes")


def generate_weather():
    # ville : (température moyenne annuelle, amplitude été/hiver, probabilité de pluie)
    climates = {"Metz": (11, 9, 0.45), "Nice": (16, 7, 0.22), "Brest": (12, 5, 0.55)}
    rows = []
    day = date(2025, 1, 1)
    while day.year == 2025:
        day_of_year = day.timetuple().tm_yday
        season = -math.cos(2 * math.pi * (day_of_year - 20) / 365)      # -1 en janvier, +1 en juillet
        for city, (mean, amplitude, rain_chance) in climates.items():
            average = mean + amplitude * season + random.gauss(0, 2.5)
            spread = random.uniform(5, 11)
            rain = round(random.expovariate(1 / 6), 1) if random.random() < rain_chance else 0.0
            rows.append([day.isoformat(), city, round(average - spread / 2, 1), round(average + spread / 2, 1), rain])
        day += timedelta(days=1)

    with open(data_dir / "meteo.csv", "w", encoding="utf-8", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["date", "city", "temp_min", "temp_max", "rain_mm"])
        writer.writerows(rows)
    print(f"meteo.csv : {len(rows)} lignes")


def generate_messy_signups():
    """Fichier volontairement mal rempli, pour la leçon sur le nettoyage."""
    rows = [
        ["name", "email", "age", "city", "signup_date", "fee"],
        ["Alice Martin", "alice.martin@mail.fr", "34", "Metz", "2025-01-12", "25"],
        ["bob durand", "bob.durand@mail.fr", "27", "metz", "2025-01-15", "25"],
        ["  Chloé Bernard ", "chloe.b@mail.fr", "41", " Nancy", "2025-02-03", "25,5"],
        ["David Petit", "", "19", "Strasbourg", "2025-02-10", "15"],
        ["Emma Leroy", "emma.leroy@mail.fr", "", "NANCY", "2025-02-11", "25"],
        ["Farid Haddad", "farid.h@mail.fr", "trente", "Metz", "2025-02-20", "25"],
        ["Bob Durand", "bob.durand@mail.fr", "27", "Metz", "2025-01-15", "25"],
        ["Gaëlle Morel", "gaelle.morel@mail.fr", "52", "Épinal", "", "25"],
        ["Hugo Lambert", "hugo.lambert@mail.fr", "-3", "Nancy", "2025-03-01", "15"],
        ["Inès Garcia", "INES.GARCIA@MAIL.FR", "23", "strasbourg ", "2025-03-04", "15"],
        ["Jules Roux", "jules.roux@mail.fr", "38", "Metz", "2025-03-09", ""],
        ["alice martin", "alice.martin@mail.fr", "34", "Metz", "2025-01-12", "25"],
        ["Karim Benali", "karim.benali@mail.fr", "45", "Nancy", "2025-03-15", "25"],
        ["Léa Fontaine", "lea.fontaine@mail.fr", "31", "", "2025-03-18", "25"],
        ["Mathis Girard", "mathis.girard@mail.fr", "16", "Épinal", "2025-03-22", "15"],
        ["Nora Vidal", "nora.vidal@mail.fr", "29", "Strasbourg", "2025-04-02", "25"],
        ["Oscar Blanc", "oscar.blanc@mail.fr", "210", "Metz", "2025-04-05", "25"],
        ["Pauline Faure", "pauline.faure@mail.fr", "36", "Nancy", "2025-04-11", "25.0"],
    ]
    with open(data_dir / "inscriptions_brutes.csv", "w", encoding="utf-8", newline="") as f:
        csv.writer(f).writerows(rows)
    print(f"inscriptions_brutes.csv : {len(rows) - 1} lignes")


if __name__ == "__main__":
    generate_sales()
    generate_weather()
    generate_messy_signups()
