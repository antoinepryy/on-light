"""
Exercices - partie 2 : utiliser un LLM
======================================

Complète chaque fonction à la place de `pass`, puis lance :
    python3 exercices_llm.py

ATTENTION : la vérification appelle réellement l'API (clé nécessaire, quelques centimes).
Les réponses d'un LLM varient : la vérification contrôle surtout la forme du résultat.
Solutions dans solutions_llm.py.
"""

import sys
from pathlib import Path
from typing import Literal

from anthropic import beta_tool
from pydantic import BaseModel

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "partie2_llm"))
from llm_config import MODEL, get_client, get_text  # noqa: E402

client = get_client()


def translate_to_english(text):
    """Demande au modèle de traduire `text` en anglais.
    Renvoie UNIQUEMENT la traduction (une chaîne), sans phrase d'introduction.
    Indice : le dire clairement dans le prompt, puis utiliser get_text(response)."""
    pass


def summarize(text, max_words):
    """Renvoie un résumé de `text` en `max_words` mots maximum (une chaîne)."""
    pass


class Ticket(BaseModel):
    category: Literal["facturation", "livraison", "technique", "autre"]
    urgent: bool
    customer_email: str | None


def analyze_ticket(message):
    """Utilise client.messages.parse avec output_format=Ticket pour analyser un message
    de support client. Renvoie l'objet Ticket (response.parsed_output)."""
    pass


@beta_tool
def convert_eur_to_usd(amount: float) -> str:
    """Convertit un montant en euros vers des dollars américains.

    Args:
        amount: Montant en euros.
    """
    return f"{amount} € = {amount * 1.10:.2f} $ (taux fixe de l'exercice : 1,10)"


def ask_with_converter(question):
    """Utilise client.beta.messages.tool_runner avec l'outil convert_eur_to_usd
    pour répondre à `question`. Renvoie le texte de la réponse finale."""
    pass


# ------------------------------------------------------------------------------------------------
# Vérification (ne pas modifier)
# ------------------------------------------------------------------------------------------------

def run_checks(module):
    def check_translate():
        result = module.translate_to_english("Le chat dort sur le canapé.")
        assert isinstance(result, str) and result.strip(), "il faut renvoyer une chaîne non vide"
        assert "cat" in result.lower(), f"traduction inattendue : {result!r}"
        assert len(result) < 80, f"la réponse contient plus que la traduction : {result!r}"

    def check_summarize():
        text = ("Le conseil municipal a voté mardi la rénovation de la piscine du quartier nord. "
                "Les travaux commenceront en janvier et dureront huit mois. Pendant cette période, "
                "les nageurs pourront utiliser gratuitement la piscine du centre-ville.")
        result = module.summarize(text, 15)
        assert isinstance(result, str) and result.strip(), "il faut renvoyer une chaîne non vide"
        assert len(result.split()) <= 20, f"trop long ({len(result.split())} mots) : {result!r}"

    def check_ticket():
        result = module.analyze_ticket(
            "Bonjour, j'ai été prélevé deux fois pour ma commande 4521 ! "
            "Merci de me rembourser au plus vite. paul.martin@mail.fr"
        )
        assert isinstance(result, Ticket), "il faut renvoyer un objet Ticket"
        assert result.category == "facturation", f"catégorie {result.category!r}"
        assert result.customer_email == "paul.martin@mail.fr", f"email {result.customer_email!r}"

    def check_tool():
        result = module.ask_with_converter("Combien font 250 euros en dollars ?")
        assert isinstance(result, str) and result.strip(), "il faut renvoyer une chaîne non vide"
        assert "275" in result, f"le résultat de l'outil (275 $) n'apparaît pas : {result!r}"

    checks = [
        ("translate_to_english", check_translate),
        ("summarize", check_summarize),
        ("analyze_ticket", check_ticket),
        ("ask_with_converter", check_tool),
    ]
    passed = 0
    for name, check in checks:
        try:
            check()
            print(f"  [OK]     {name}")
            passed += 1
        except AssertionError as error:
            print(f"  [FAUX]   {name} : {error}")
        except Exception as error:
            print(f"  [ERREUR] {name} -> {type(error).__name__}: {error}")
    print(f"\nScore : {passed}/{len(checks)}")


if __name__ == "__main__":
    run_checks(sys.modules[__name__])
