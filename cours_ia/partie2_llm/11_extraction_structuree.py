"""
Leçon 11 : extraire des données structurées d'un texte
======================================================

Un programme a besoin de données bien rangées (des champs, des nombres, des listes),
pas de phrases. On peut demander au modèle de répondre dans un format imposé,
décrit par une classe Pydantic. L'API garantit que la réponse respecte ce format.

Cas d'usage : lire des emails, des factures, des avis, des CV... et remplir un tableau.
"""

from typing import Literal

import pandas as pd
from pydantic import BaseModel, Field

from llm_config import DATA_DIR, MODEL, get_client

client = get_client()


# --- 1. Décrire le format attendu -------------------------------------------------------------------------------
class Order(BaseModel):
    customer_name: str
    email: str | None = Field(description="None si absent du message")
    products: list[str]
    quantity_total: int
    urgent: bool
    delivery_city: str | None


email = """
Bonjour,
Je suis Marc Lefèvre, du lycée Fabert. Nous aurions besoin de 30 cahiers grand format
et de 12 classeurs pour la rentrée, livrés à Metz. C'est assez pressé, la rentrée est lundi !
Vous pouvez me répondre à m.lefevre@lycee-fabert.fr
Merci
"""

# --- 2. Appeler le modèle avec le format -------------------------------------------------------------------------------
response = client.messages.parse(
    model=MODEL,
    max_tokens=16000,
    messages=[{"role": "user", "content": f"Extrais les informations de commande de cet email :\n{email}"}],
    output_format=Order,
)

order = response.parsed_output          # un objet Order, avec des champs typés
print(order)
print(f"\nClient : {order.customer_name}")
print(f"Nombre d'articles : {order.quantity_total}")
print(f"Urgent : {'oui' if order.urgent else 'non'}")


# --- 3. Traiter beaucoup de textes : analyser des avis clients ---------------------------------------------------------------
class ReviewAnalysis(BaseModel):
    sentiment: Literal["positif", "negatif", "mitige"]      # Literal : seulement ces valeurs sont possibles
    topics: list[Literal["livraison", "qualite", "prix", "service", "autre"]]
    summary: str = Field(description="5 mots maximum")


def analyze_review(text):
    result = client.messages.parse(
        model=MODEL,
        max_tokens=16000,
        messages=[{"role": "user", "content": f"Analyse cet avis client :\n{text}"}],
        output_format=ReviewAnalysis,
    )
    return result.parsed_output


# Les avis difficiles de la leçon 6 (partie 1), où le modèle "sac de mots" se trompait
tricky_reviews = [
    "Pas mauvais du tout, je suis agréablement surpris",
    "Génial, encore un colis perdu, merci pour rien",
    "Le produit fait le travail",
    "Très joli mais arrivé avec deux semaines de retard",
]

rows = []
for text in tricky_reviews:
    analysis = analyze_review(text)
    rows.append({"avis": text, "sentiment": analysis.sentiment, "sujets": ", ".join(analysis.topics), "résumé": analysis.summary})

pd.set_option("display.width", 160)
pd.set_option("display.max_colwidth", 60)
print("\n--- Avis difficiles ---")
print(pd.DataFrame(rows))

# --- 4. Comparer avec les étiquettes du fichier ------------------------------------------------------------------------------------------
reviews = pd.read_csv(DATA_DIR / "avis_clients.csv").sample(8, random_state=1)
correct = 0
for _, row in reviews.iterrows():
    predicted = analyze_review(row["text"]).sentiment
    ok = predicted == row["sentiment"]
    correct += ok
    print(f"  {'OK ' if ok else 'ÉCART'} attendu {row['sentiment']:<8} obtenu {predicted:<8} {row['text']}")
print(f"\nConcordance : {correct}/{len(reviews)}")

# --- Comparaison avec la partie 1 --------------------------------------------------------------------------------------------------------------------
# Modèle "sac de mots" : gratuit, instantané, hors ligne, mais il faut des exemples étiquetés et il comprend mal.
# LLM                  : comprend la négation et l'ironie sans exemples, mais payant, plus lent, et nécessite Internet.
# Bon réflexe : pour des millions de textes simples, un petit modèle ; pour des textes variés ou subtils, un LLM.
