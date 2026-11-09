"""
Solutions des exercices - données et graphiques
===============================================

Lancer : python3 solutions.py
"""

import sys

import matplotlib.pyplot as plt

from exercices import run_checks


def count_sales(sales):
    return len(sales)


def total_quantity(sales):
    return sales["quantity"].sum()


def most_expensive_product(sales):
    row_index = sales["unit_price"].idxmax()
    return sales.loc[row_index, "product"]


def sales_in_city(sales, city):
    return sales[sales["city"] == city]


def stationery_quantity(sales):
    return sales[sales["category"] == "Papeterie"]["quantity"].sum()


def rainy_days(weather, city):
    return len(weather[(weather["city"] == city) & (weather["rain_mm"] > 0)])


def revenue(sales):
    return round((sales["quantity"] * sales["unit_price"]).sum(), 2)


def revenue_by_category(sales):
    sales["total"] = sales["quantity"] * sales["unit_price"]
    return sales.groupby("category")["total"].sum().round(2).to_dict()


def best_month(sales):
    sales["total"] = sales["quantity"] * sales["unit_price"]
    return sales.groupby(sales["date"].dt.month)["total"].sum().idxmax()


def hottest_city(weather):
    return weather.groupby("city")["temp_max"].mean().idxmax()


def plot_sales_by_city(sales, path):
    counts = sales["city"].value_counts()
    plt.figure(figsize=(8, 5))
    plt.bar(counts.index, counts.values, color="steelblue")
    plt.title("Nombre de ventes par ville")
    plt.ylabel("Ventes")
    plt.savefig(path, dpi=120)
    plt.close()


if __name__ == "__main__":
    run_checks(sys.modules[__name__])
