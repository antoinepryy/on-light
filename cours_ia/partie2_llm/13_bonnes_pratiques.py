"""
Leçon 13 : utiliser un LLM de façon fiable et responsable
=========================================================

Dans un vrai programme, il faut prévoir : les erreurs réseau, les réponses coupées,
les refus, le coût, et les limites du modèle lui-même.
"""

import anthropic

from llm_config import MODEL, estimate_cost, get_client, get_text

client = get_client()

# --- 1. Gérer les erreurs de l'API ---------------------------------------------------------------------------------
# Le SDK réessaie déjà automatiquement les erreurs temporaires (réseau, surcharge).
# On attrape les erreurs de la plus précise à la plus générale.
try:
    response = client.messages.create(
        model=MODEL,
        max_tokens=16000,
        messages=[{"role": "user", "content": "Donne un proverbe sur la patience."}],
    )
    print(get_text(response))
except anthropic.AuthenticationError:
    print("Clé API invalide")
except anthropic.RateLimitError:
    print("Trop de requêtes : attendre un peu avant de réessayer")
except anthropic.APIStatusError as error:
    print(f"Erreur de l'API ({error.status_code}) : {error.message}")
except anthropic.APIConnectionError:
    print("Pas de connexion Internet")

# --- 2. Vérifier pourquoi la réponse s'est arrêtée -------------------------------------------------------------------------
# stop_reason :
#   end_turn   -> réponse complète
#   max_tokens -> réponse COUPÉE, car max_tokens était trop petit
#   refusal    -> le modèle a refusé la demande
short = client.messages.create(
    model=MODEL,
    max_tokens=30,             # volontairement trop petit
    messages=[{"role": "user", "content": "Raconte l'histoire de Metz en détail."}],
)
if short.stop_reason == "max_tokens":
    print("\nAttention : réponse coupée, il faut augmenter max_tokens")

# --- 3. Refus : prévoir un modèle de secours ---------------------------------------------------------------------------------
# Les filtres de sécurité peuvent refuser une demande (stop_reason == "refusal").
# L'option "fallbacks" demande à l'API de relancer automatiquement la requête sur un
# autre modèle adapté en cas de refus, au lieu de renvoyer une réponse vide.
response = client.beta.messages.create(
    model=MODEL,
    max_tokens=16000,
    betas=["server-side-fallback-2026-07-01"],
    fallbacks="default",
    messages=[{"role": "user", "content": "Quels conseils pour sécuriser le mot de passe de sa box Internet ?"}],
)
if response.stop_reason == "refusal":
    print("\nLa demande a été refusée")
else:
    print(f"\nRéponse fournie par : {response.model}")
    print(get_text(response))

# --- 4. Maîtriser le coût -----------------------------------------------------------------------------------------------------------
# Le paramètre "effort" règle la profondeur de réflexion du modèle.
# "low" : plus rapide et moins cher, suffisant pour les tâches simples.
question = [{"role": "user", "content": "Classe ce mot : 'pomme'. Réponds seulement fruit ou légume."}]
for effort in ["low", "high"]:
    result = client.messages.create(
        model=MODEL,
        max_tokens=16000,
        output_config={"effort": effort},
        messages=question,
    )
    print(f"\neffort={effort:<5} -> {get_text(result).strip():<8} "
          f"{result.usage.output_tokens} tokens en sortie, {estimate_cost(result):.4f} $")

# Compter les tokens AVANT d'envoyer (gratuit) : utile pour les longs documents
count = client.messages.count_tokens(model=MODEL, messages=question)
print(f"\nCette question fait {count.input_tokens} tokens en entrée")

# --- 5. Les limites du modèle : les "hallucinations" --------------------------------------------------------------------------------------------
# Un LLM produit du texte PLAUSIBLE, pas forcément VRAI. Il peut inventer avec assurance
# une référence, un chiffre, une citation. On le voit mieux sur des sujets très précis ou peu connus.
response = client.messages.create(
    model=MODEL,
    max_tokens=16000,
    messages=[{"role": "user", "content": "Quel est le numéro de téléphone de la boulangerie de la rue des Jardins à Metz ?"}],
)
print("\n--- Question impossible à connaître ---")
print(get_text(response))
# Ici le modèle devrait dire qu'il ne sait pas. Mais il faut toujours vérifier les faits importants.

# --- Règles de conduite ---------------------------------------------------------------------------------------------------------------------------------
# - la clé API ne doit jamais apparaître dans le code ni être partagée (variable d'environnement)
# - ne pas envoyer de données personnelles ou confidentielles sans autorisation
# - vérifier les faits, les calculs et le code produits par le modèle
# - pour les calculs et les données réelles, donner des outils au modèle (leçon 12)
# - un humain reste responsable des décisions importantes
# - surveiller le coût : afficher usage.input_tokens / output_tokens
