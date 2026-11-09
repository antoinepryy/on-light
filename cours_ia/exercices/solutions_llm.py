"""
Solutions - partie 2 : utiliser un LLM
======================================

Lancer : python3 solutions_llm.py   (appelle réellement l'API)
"""

import sys

from exercices_llm import MODEL, Ticket, client, convert_eur_to_usd, get_text, run_checks


def translate_to_english(text):
    response = client.messages.create(
        model=MODEL,
        max_tokens=16000,
        messages=[{
            "role": "user",
            "content": f"Traduis ce texte en anglais. Réponds uniquement avec la traduction, sans rien d'autre.\n\n{text}",
        }],
    )
    return get_text(response).strip()


def summarize(text, max_words):
    response = client.messages.create(
        model=MODEL,
        max_tokens=16000,
        messages=[{
            "role": "user",
            "content": f"<texte>\n{text}\n</texte>\n\n"
                       f"Résume ce texte en {max_words} mots maximum. Réponds uniquement avec le résumé.",
        }],
    )
    return get_text(response).strip()


def analyze_ticket(message):
    response = client.messages.parse(
        model=MODEL,
        max_tokens=16000,
        messages=[{"role": "user", "content": f"Analyse ce message de support client :\n{message}"}],
        output_format=Ticket,
    )
    return response.parsed_output


def ask_with_converter(question):
    runner = client.beta.messages.tool_runner(
        model=MODEL,
        max_tokens=16000,
        tools=[convert_eur_to_usd],
        messages=[{"role": "user", "content": question}],
    )
    final_message = None
    for message in runner:
        final_message = message
    return get_text(final_message)


if __name__ == "__main__":
    run_checks(sys.modules[__name__])
