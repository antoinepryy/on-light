"""
Leçon 9 : bien écrire un prompt
===============================

Le "prompt" est le texte qu'on envoie au modèle. Sa qualité change tout.
Un bon prompt ressemble à une consigne donnée à un collègue compétent qui ne connaît
rien du contexte : clair, précis, avec le but, le format attendu et des exemples.
"""

from llm_config import MODEL, get_client, get_text

client = get_client()


def ask(prompt, system=None):
    """Envoie un prompt et renvoie le texte de la réponse."""
    params = {
        "model": MODEL,
        "max_tokens": 16000,
        "messages": [{"role": "user", "content": prompt}],
    }
    if system:
        params["system"] = system
    return get_text(client.messages.create(**params))


def show(title, text):
    print(f"\n=== {title} ===")
    print(text)


# --- 1. Prompt vague ou prompt précis ------------------------------------------------------------------------
show("Prompt vague", ask("Écris une description pour un produit."))

show("Prompt précis", ask(
    "Écris la description d'un produit pour une boutique en ligne de papeterie.\n"
    "Produit : agenda 2026, couverture en liège, format A5, 1 page par jour.\n"
    "Public : étudiants et jeunes actifs.\n"
    "Contraintes : 40 mots maximum, ton chaleureux, pas de point d'exclamation."
))

# --- 2. Le prompt système : donner un rôle et des règles durables ----------------------------------------------------
# Le "system" s'applique à toute la conversation : rôle, ton, règles.
system = (
    "Tu es un professeur de Python patient qui s'adresse à des débutants complets. "
    "Tu réponds en français, avec des phrases courtes, et tu donnes toujours un exemple de code de 5 lignes maximum."
)
show("Avec un prompt système", ask("C'est quoi une boucle for ?", system=system))

# --- 3. Donner des exemples (few-shot) ----------------------------------------------------------------------------------------
# Montrer 2 ou 3 exemples du résultat attendu est souvent plus efficace qu'une longue explication.
show("Avec des exemples", ask(
    "Transforme chaque avis client en une étiquette courte.\n\n"
    "Exemples :\n"
    "Avis : Livraison en 48 h, parfait -> livraison rapide\n"
    "Avis : Le carton était écrasé et le vase cassé -> produit endommagé\n\n"
    "À faire :\n"
    "Avis : J'attends ma commande depuis trois semaines ->\n"
    "Avis : Le pull a rétréci au premier lavage ->\n"
    "Réponds uniquement avec les deux étiquettes, une par ligne."
))

# --- 4. Structurer un long prompt avec des balises ------------------------------------------------------------------------------
# Quand le prompt contient un document, on le sépare clairement des consignes.
article = (
    "La médiathèque de Metz ouvrira ses portes le dimanche à partir du 1er octobre, de 14 h à 18 h. "
    "Cette ouverture, testée pendant six mois, répond à une demande des familles et des étudiants. "
    "Un bilan sera présenté au conseil municipal en avril pour décider de sa prolongation."
)
show("Résumé d'un document", ask(
    f"<article>\n{article}\n</article>\n\n"
    "Résume l'article ci-dessus en une seule phrase de 20 mots maximum, pour un panneau d'affichage."
))

# --- 5. Demander au modèle d'expliquer son raisonnement ------------------------------------------------------------------------------
show("Problème à étapes", ask(
    "Un magasin vend un cahier 3,50 €. Il propose -20 % dès 3 cahiers achetés, "
    "et la livraison coûte 4,90 € sauf au-delà de 15 € d'achat. "
    "Combien paie un client qui achète 5 cahiers livrés ? "
    "Détaille le calcul étape par étape, puis donne le total sur la dernière ligne."
))

# --- Checklist d'un bon prompt ----------------------------------------------------------------------------------------------------------
# - le contexte : pour qui, pour quoi faire
# - la tâche, formulée clairement
# - le format attendu (longueur, liste, JSON...)
# - des exemples si le résultat doit suivre un modèle
# - les documents séparés des consignes (balises <article>...</article>)
# - tester, lire les réponses, améliorer le prompt : c'est un travail itératif
