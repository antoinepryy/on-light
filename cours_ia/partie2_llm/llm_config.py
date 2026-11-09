"""
Réglages communs aux leçons de la partie 2.

Avant de commencer :
  1. pip install anthropic
  2. créer une clé API sur https://console.anthropic.com (l'utilisation est payante, au nombre de tokens)
  3. donner la clé à Python par une variable d'environnement (JAMAIS écrite dans le code) :
       macOS / Linux :  export ANTHROPIC_API_KEY="sk-ant-..."
       Windows       :  setx ANTHROPIC_API_KEY "sk-ant-..."   (puis rouvrir le terminal)
"""

import os
import sys
from pathlib import Path

import anthropic

MODEL = "claude-opus-5"

# Tarifs de claude-opus-5 en dollars par million de tokens (à vérifier sur la page des tarifs d'Anthropic)
INPUT_PRICE_PER_MILLION = 5.00
OUTPUT_PRICE_PER_MILLION = 25.00

DATA_DIR = Path(__file__).resolve().parent.parent / "donnees"


def get_client():
    """Crée le client Anthropic, avec un message clair si la clé API manque."""
    has_credentials = (
        os.environ.get("ANTHROPIC_API_KEY")
        or os.environ.get("ANTHROPIC_AUTH_TOKEN")
        or (Path.home() / ".config" / "anthropic").exists()       # connexion faite avec `ant auth login`
    )
    if not has_credentials:
        print("Clé API introuvable. Définir la variable d'environnement ANTHROPIC_API_KEY :")
        print('  macOS / Linux :  export ANTHROPIC_API_KEY="sk-ant-..."')
        print('  Windows       :  setx ANTHROPIC_API_KEY "sk-ant-..."')
        sys.exit(1)
    return anthropic.Anthropic()


def get_text(response):
    """Récupère le texte d'une réponse (qui peut contenir plusieurs blocs de types différents)."""
    return "".join(block.text for block in response.content if block.type == "text")


def estimate_cost(response):
    """Coût approximatif d'un appel, en dollars."""
    usage = response.usage
    return (
        usage.input_tokens * INPUT_PRICE_PER_MILLION
        + usage.output_tokens * OUTPUT_PRICE_PER_MILLION
    ) / 1_000_000
