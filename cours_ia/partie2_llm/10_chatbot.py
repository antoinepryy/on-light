"""
Leçon 10 : créer un chatbot dans le terminal
============================================

Le modèle n'a pas de mémoire : pour tenir une conversation, le programme garde
l'historique dans une liste et le renvoie ENTIER à chaque question.

    messages = [
        {"role": "user", "content": "Bonjour, je m'appelle Léa"},
        {"role": "assistant", "content": "Bonjour Léa !"},
        {"role": "user", "content": "Comment je m'appelle ?"},    <- le modèle voit tout l'historique
    ]

On affiche aussi la réponse au fur et à mesure (streaming), comme sur les sites de chat.
Taper "quitter" pour arrêter.
"""

from llm_config import MODEL, get_client

client = get_client()

SYSTEM_PROMPT = (
    "Tu es l'assistant d'une médiathèque. Tu aides à trouver des idées de lecture. "
    "Réponds en français, en 3 phrases maximum, et pose une question pour mieux connaître les goûts de la personne."
)

messages = []            # l'historique de la conversation
total_input_tokens = 0
total_output_tokens = 0

print("Assistant de la médiathèque (taper 'quitter' pour arrêter)\n")

while True:
    question = input("Vous : ").strip()
    if question.lower() in ("quitter", "exit", "quit"):
        break
    if not question:
        continue

    messages.append({"role": "user", "content": question})

    print("Assistant : ", end="", flush=True)
    # stream : on reçoit le texte morceau par morceau au lieu d'attendre la fin
    with client.messages.stream(
        model=MODEL,
        max_tokens=64000,
        system=SYSTEM_PROMPT,
        messages=messages,
    ) as stream:
        for text in stream.text_stream:
            print(text, end="", flush=True)
        response = stream.get_final_message()
    print("\n")

    # On ajoute la réponse complète à l'historique pour le tour suivant
    messages.append({"role": "assistant", "content": response.content})

    total_input_tokens += response.usage.input_tokens
    total_output_tokens += response.usage.output_tokens

print(f"\nConversation de {len(messages) // 2} échanges.")
print(f"Tokens envoyés : {total_input_tokens}, reçus : {total_output_tokens}")
# On remarque que les tokens envoyés augmentent à chaque tour : l'historique est renvoyé à chaque fois.
# C'est pour ça que les très longues conversations coûtent plus cher.

# --- À essayer ------------------------------------------------------------------------------------------------------------
# - changer SYSTEM_PROMPT pour créer un autre personnage (coach sportif, guide touristique...)
# - afficher le nombre de tokens après chaque réponse
# - enregistrer la conversation dans un fichier texte à la fin
