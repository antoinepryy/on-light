"""
Leçon 8 : premier appel à un grand modèle de langage (LLM)
==========================================================

Un LLM (Large Language Model) est un réseau de neurones géant entraîné à prédire
la suite d'un texte. Il ne "sait" rien au sens humain : il produit le texte le plus
plausible compte tenu de ce qu'il a appris.

On utilise ici Claude, d'Anthropic, via son API :
notre programme envoie une question par Internet et reçoit la réponse.

Prérequis : voir llm_config.py (installation et clé API).
"""

from llm_config import MODEL, estimate_cost, get_client

client = get_client()

# --- 1. Envoyer un message ----------------------------------------------------------------------------------
response = client.messages.create(
    model=MODEL,
    max_tokens=16000,          # longueur maximale de la réponse, en tokens
    messages=[
        {"role": "user", "content": "Explique en 3 phrases simples ce qu'est l'intelligence artificielle."}
    ],
)

# --- 2. Lire la réponse ---------------------------------------------------------------------------------------
# La réponse contient une liste de "blocs". Le modèle peut réfléchir avant de répondre
# (bloc de type "thinking") : on ne garde que les blocs de texte.
for block in response.content:
    if block.type == "text":
        print(block.text)

# --- 3. Ce que contient aussi la réponse ------------------------------------------------------------------------
print("\n--- Informations ---")
print(f"Modèle utilisé     : {response.model}")
print(f"Raison de l'arrêt  : {response.stop_reason}")      # end_turn = réponse terminée normalement
print(f"Types de blocs     : {[block.type for block in response.content]}")

# --- 4. Les tokens et le coût -------------------------------------------------------------------------------------------
# Un LLM ne lit pas des lettres ni des mots, mais des "tokens" : des morceaux de mots.
# En français, un mot fait en moyenne un à deux tokens.
# L'API est facturée au nombre de tokens envoyés (entrée) et reçus (sortie).
print(f"Tokens en entrée   : {response.usage.input_tokens}")
print(f"Tokens en sortie   : {response.usage.output_tokens}")
print(f"Coût approximatif  : {estimate_cost(response):.4f} $")

# --- 5. Le modèle n'a pas de mémoire -----------------------------------------------------------------------------------------
# Chaque appel est indépendant : ce deuxième appel ne "se souvient" pas du premier.
second = client.messages.create(
    model=MODEL,
    max_tokens=16000,
    messages=[{"role": "user", "content": "Qu'est-ce que je viens de te demander ?"}],
)
print("\n--- Deuxième appel, sans historique ---")
for block in second.content:
    if block.type == "text":
        print(block.text)
# Pour avoir une conversation, il faut renvoyer tout l'historique à chaque fois (leçon 10).
