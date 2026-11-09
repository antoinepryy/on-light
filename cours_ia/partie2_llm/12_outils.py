"""
Leçon 12 : donner des outils au modèle
======================================

Un LLM seul ne connaît pas vos données (votre stock, votre agenda, la météo du jour)
et fait parfois des erreurs de calcul. Solution : lui donner des OUTILS,
c'est-à-dire des fonctions Python qu'il peut demander à utiliser.

Déroulement :
  1. on envoie la question + la liste des outils disponibles
  2. le modèle répond : "appelle l'outil check_stock avec product='Cahier'"
  3. NOTRE programme exécute la fonction et renvoie le résultat au modèle
  4. le modèle utilise ce résultat pour répondre (ou demande un autre outil)

Le modèle n'exécute jamais rien lui-même : c'est notre code qui décide et exécute.
Le "tool runner" du SDK Anthropic gère cette boucle pour nous.
"""

from datetime import date

from anthropic import beta_tool

from llm_config import MODEL, get_client, get_text

client = get_client()

# --- 1. Les données de notre boutique (le modèle ne les connaît pas) ------------------------------------------------
STOCK = {"Cahier": 120, "Stylo": 0, "Classeur": 35, "Agenda": 8}
PRICES = {"Cahier": 3.50, "Stylo": 1.20, "Classeur": 4.90, "Agenda": 12.00}


# --- 2. Les outils : des fonctions normales avec @beta_tool ---------------------------------------------------------------
# La docstring est TRÈS importante : c'est elle que le modèle lit pour savoir à quoi sert l'outil.
@beta_tool
def check_stock(product: str) -> str:
    """Donne la quantité en stock et le prix unitaire d'un produit de la boutique.

    Args:
        product: Nom du produit, par exemple "Cahier".
    """
    print(f"   [outil] check_stock({product!r})")
    if product not in STOCK:
        return f"Produit inconnu. Produits disponibles : {', '.join(STOCK)}"
    return f"{product} : {STOCK[product]} en stock, {PRICES[product]:.2f} € l'unité"


@beta_tool
def compute_quote(product: str, quantity: int) -> str:
    """Calcule le prix total d'une commande, remise incluse (-10 % à partir de 50 articles).

    Args:
        product: Nom du produit.
        quantity: Nombre d'articles commandés.
    """
    print(f"   [outil] compute_quote({product!r}, {quantity})")
    if product not in PRICES:
        return "Produit inconnu"
    total = PRICES[product] * quantity
    if quantity >= 50:
        total *= 0.9
    return f"Total pour {quantity} x {product} : {total:.2f} €"


@beta_tool
def today() -> str:
    """Donne la date du jour."""
    print("   [outil] today()")
    return date.today().isoformat()


tools = [check_stock, compute_quote, today]


def ask_with_tools(question):
    print(f"\nQuestion : {question}")
    runner = client.beta.messages.tool_runner(
        model=MODEL,
        max_tokens=16000,
        system="Tu es l'assistant de la papeterie. Utilise les outils pour toute information sur le stock ou les prix.",
        tools=tools,
        messages=[{"role": "user", "content": question}],
    )
    # Chaque tour de la boucle est une réponse du modèle ; la dernière contient la réponse finale
    final_message = None
    for message in runner:
        final_message = message
    print(f"Réponse : {get_text(final_message)}")


# --- 3. Essayer ----------------------------------------------------------------------------------------------------------------
ask_with_tools("Avez-vous des stylos ?")                                  # un outil
ask_with_tools("Combien coûtent 60 cahiers, et en avez-vous assez ?")     # plusieurs outils
ask_with_tools("Quelle est la capitale de l'Italie ?")                    # aucun outil nécessaire

# Observer les lignes [outil] : le modèle choisit seul quels outils appeler et avec quels arguments.

# --- Sécurité ----------------------------------------------------------------------------------------------------------------------------
# Les outils donnent un vrai pouvoir d'action. Ne jamais exposer un outil dangereux
# (supprimer des fichiers, envoyer de l'argent...) sans demander une confirmation à un humain.
