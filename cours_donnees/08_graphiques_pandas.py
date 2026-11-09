"""
Leçon 8 : graphiques à partir de pandas
=======================================

On combine les deux : pandas prépare les données, matplotlib les dessine.
Fichier utilisé : donnees/meteo.csv (météo quotidienne 2025 à Metz, Nice et Brest)
"""

from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd

data_dir = Path(__file__).parent / "donnees"
output_dir = Path(__file__).parent / "sorties"
output_dir.mkdir(exist_ok=True)

MONTH_NAMES = ["Jan", "Fév", "Mar", "Avr", "Mai", "Juin", "Juil", "Août", "Sep", "Oct", "Nov", "Déc"]

weather = pd.read_csv(data_dir / "meteo.csv", parse_dates=["date"])
weather["month"] = weather["date"].dt.month
print(weather.head())

# --- 1. Le plus rapide : .plot() directement sur les données pandas --------------------------------------------
monthly_max = weather.groupby("month")["temp_max"].mean()
monthly_max.plot(kind="bar", title="Température maximale moyenne (toutes villes)")
plt.savefig(output_dir / "08_plot_rapide.png", dpi=120)
plt.close()

# --- 2. Une courbe par ville -----------------------------------------------------------------------------------------
plt.figure(figsize=(10, 5))
for city in ["Metz", "Nice", "Brest"]:
    city_data = weather[weather["city"] == city]
    plt.plot(city_data["date"], city_data["temp_max"], label=city, linewidth=0.8)
plt.title("Température maximale quotidienne en 2025")
plt.ylabel("°C")
plt.legend()
plt.grid(alpha=0.3)
plt.savefig(output_dir / "08_temperatures_quotidiennes.png", dpi=120)
plt.close()

# --- 3. Lisser une courbe : moyenne glissante sur 7 jours ---------------------------------------------------------------------
plt.figure(figsize=(10, 5))
metz = weather[weather["city"] == "Metz"].set_index("date")
plt.plot(metz.index, metz["temp_max"], color="lightgray", label="Chaque jour")
plt.plot(metz.index, metz["temp_max"].rolling(7).mean(), color="crimson", linewidth=2, label="Moyenne sur 7 jours")
plt.title("Metz : température maximale")
plt.ylabel("°C")
plt.legend()
plt.savefig(output_dir / "08_moyenne_glissante.png", dpi=120)
plt.close()

# --- 4. pivot_table + plot : une colonne par ville = une courbe par ville -------------------------------------------------------------
monthly = weather.pivot_table(index="month", columns="city", values="temp_max", aggfunc="mean")
print("\n--- Température max moyenne par mois ---")
print(monthly.round(1))

ax = monthly.plot(figsize=(10, 5), marker="o")
ax.set_xticks(range(1, 13))
ax.set_xticklabels(MONTH_NAMES)
ax.set_title("Température maximale moyenne par mois")
ax.legend(title="Ville")                   # sinon le titre de légende est le nom de colonne "city"
ax.set_xlabel("")
ax.set_ylabel("°C")
ax.grid(alpha=0.3)
plt.savefig(output_dir / "08_temperatures_mensuelles.png", dpi=120)
plt.close()

# --- 5. Barres groupées en une ligne ---------------------------------------------------------------------------------------------------------------
rain = weather.pivot_table(index="month", columns="city", values="rain_mm", aggfunc="sum")

ax = rain.plot(kind="bar", figsize=(11, 5), width=0.8)
ax.set_xticklabels(MONTH_NAMES, rotation=0)
ax.set_title("Pluie totale par mois")
ax.legend(title="Ville")
ax.set_xlabel("")
ax.set_ylabel("mm")
plt.savefig(output_dir / "08_pluie_mensuelle.png", dpi=120)
plt.close()

# --- 6. Zone entre deux courbes : min et max ------------------------------------------------------------------------------------------------------------
nice = weather[weather["city"] == "Nice"].groupby("month")[["temp_min", "temp_max"]].mean()

plt.figure(figsize=(10, 5))
plt.fill_between(nice.index, nice["temp_min"], nice["temp_max"], color="orange", alpha=0.3, label="Entre min et max")
plt.plot(nice.index, nice["temp_max"], color="red", label="Max")
plt.plot(nice.index, nice["temp_min"], color="blue", label="Min")
plt.xticks(range(1, 13), MONTH_NAMES)
plt.title("Nice : températures moyennes par mois")
plt.ylabel("°C")
plt.legend()
plt.savefig(output_dir / "08_min_max.png", dpi=120)
plt.close()

# --- 7. Boîte à moustaches : comparer des répartitions ------------------------------------------------------------------------------------------------------------
# La boîte contient la moitié des valeurs, le trait du milieu est la médiane
plt.figure(figsize=(8, 5))
cities = ["Metz", "Nice", "Brest"]
plt.boxplot([weather[weather["city"] == c]["temp_max"] for c in cities], tick_labels=cities)
plt.title("Répartition des températures maximales sur l'année")
plt.ylabel("°C")
plt.savefig(output_dir / "08_boite_moustaches.png", dpi=120)
plt.close()

# --- 8. Répondre à une question avec les données ---------------------------------------------------------------------------------------------------------------------
rainy_days = weather[weather["rain_mm"] > 0].groupby("city").size()
hot_days = weather[weather["temp_max"] >= 25].groupby("city").size()
print("\n--- Jours de pluie ---")
print(rainy_days)
print("\n--- Jours à 25 °C ou plus ---")
print(hot_days)

print("\nGraphiques créés dans sorties/ (fichiers 08_*)")
