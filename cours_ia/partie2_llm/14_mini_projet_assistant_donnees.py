"""
Leçon 14 : mini-projet - un assistant qui répond aux questions sur des données
==============================================================================

On pose des questions en français sur le fichier des ventes, par exemple :
  "Quel est le meilleur mois de l'année ?"
  "Compare les ventes de jeux à Metz et à Nancy"

Le modèle ne voit jamais le fichier en entier : il dispose d'outils pandas
(préparés par nous) et choisit lesquels appeler. Réunit tout le cours :
pandas (cours données), outils (leçon 12), bonnes pratiques (leçon 13).

Taper "quitter" pour arrêter. Mode démonstration : python3 14_mini_projet_assistant_donnees.py --demo
"""

import sys

import pandas as pd
from anthropic import beta_tool

from llm_config import DATA_DIR, MODEL, estimate_cost, get_client, get_text

client = get_client()

sales = pd.read_csv(DATA_DIR / "ventes.csv", parse_dates=["date"])
sales["total"] = sales["quantity"] * sales["unit_price"]
sales["month"] = sales["date"].dt.month

COLUMNS_HELP = "Colonnes possibles : city, category, product, month."
VALUES_HELP = (
    f"Villes : {sorted(sales['city'].unique())}. "
    f"Catégories : {sorted(sales['category'].unique())}. "
    f"Produits : {sorted(sales['product'].unique())}."
)


def apply_filters(city, category, month):
    data = sales
    if city:
        data = data[data["city"] == city]
    if category:
        data = data[data["category"] == category]
    if month:
        data = data[data["month"] == month]
    return data


# --- Les outils mis à disposition du modèle -----------------------------------------------------------------------------
@beta_tool
def describe_dataset() -> str:
    """Décrit le fichier des ventes : période couverte, nombre de ventes, colonnes et valeurs possibles."""
    return (
        f"{len(sales)} ventes du {sales['date'].min():%d/%m/%Y} au {sales['date'].max():%d/%m/%Y}. "
        f"Chaque ligne : date, city, category, product, quantity, unit_price, total (en euros). "
        f"{VALUES_HELP}"
    )


@beta_tool
def total_revenue(city: str = "", category: str = "", month: int = 0) -> str:
    """Calcule le chiffre d'affaires, le nombre de ventes et les articles vendus, avec des filtres optionnels.

    Args:
        city: Ville exacte, ou vide pour toutes les villes.
        category: Catégorie exacte, ou vide pour toutes.
        month: Numéro du mois (1 à 12), ou 0 pour toute l'année.
    """
    data = apply_filters(city, category, month)
    return (
        f"Chiffre d'affaires : {data['total'].sum():.2f} €, "
        f"ventes : {len(data)}, articles : {int(data['quantity'].sum())}"
    )


@beta_tool
def revenue_by(column: str, city: str = "", category: str = "", month: int = 0) -> str:
    """Chiffre d'affaires regroupé par une colonne (du plus grand au plus petit), avec des filtres optionnels.

    Args:
        column: Colonne de regroupement : city, category, product ou month.
        city: Filtre sur une ville exacte, ou vide.
        category: Filtre sur une catégorie exacte, ou vide.
        month: Filtre sur un mois (1 à 12), ou 0.
    """
    if column not in ("city", "category", "product", "month"):
        return f"Colonne invalide. {COLUMNS_HELP}"
    data = apply_filters(city, category, month)
    grouped = data.groupby(column)["total"].sum().sort_values(ascending=False).round(2)
    return grouped.to_string()


TOOLS = [describe_dataset, total_revenue, revenue_by]

SYSTEM_PROMPT = (
    "Tu es un analyste qui répond aux questions sur les ventes 2025 d'une papeterie. "
    "Utilise toujours les outils pour obtenir les chiffres : n'invente aucune valeur. "
    "Réponds en français, en 2 à 4 phrases, avec les montants arrondis à l'euro."
)


def answer(question):
    runner = client.beta.messages.tool_runner(
        model=MODEL,
        max_tokens=16000,
        system=SYSTEM_PROMPT,
        tools=TOOLS,
        messages=[{"role": "user", "content": question}],
    )
    cost = 0.0
    tool_calls = []
    final_message = None
    for message in runner:
        cost += estimate_cost(message)
        tool_calls += [f"{block.name}({block.input})" for block in message.content if block.type == "tool_use"]
        final_message = message

    if final_message.stop_reason == "refusal":
        return "Je ne peux pas répondre à cette question.", tool_calls, cost
    return get_text(final_message), tool_calls, cost


def show_answer(question):
    text, tool_calls, cost = answer(question)
    for call in tool_calls:
        print(f"   [outil] {call}")
    print(f"Assistant : {text}")
    print(f"   (coût approximatif : {cost:.3f} $)\n")


if "--demo" in sys.argv:
    for question in [
        "Combien de ventes contient le fichier et sur quelle période ?",
        "Quel a été le meilleur mois de l'année ?",
        "Dans quelle ville vend-on le plus de jeux ?",
        "Compare le chiffre d'affaires de la catégorie Papeterie en septembre et en mars.",
    ]:
        print(f"Vous : {question}")
        show_answer(question)
else:
    print("Posez vos questions sur les ventes 2025 (taper 'quitter' pour arrêter)\n")
    while True:
        question = input("Vous : ").strip()
        if question.lower() in ("quitter", "exit", "quit"):
            break
        if question:
            show_answer(question)

# --- Pour aller plus loin -----------------------------------------------------------------------------------------------------------
# - ajouter un outil qui génère un graphique matplotlib
# - garder l'historique pour pouvoir poser des questions de suivi ("et en décembre ?")
# - ajouter le fichier meteo.csv du cours données avec ses propres outils
