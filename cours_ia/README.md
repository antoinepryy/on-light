# Formation IA en Python

Quatrième cours, après `../cours` (bases) et `../cours_donnees` (pandas, graphiques).

- **Partie 1 - machine learning** : comprendre comment une machine apprend. Gratuit et hors ligne (scikit-learn).
- **Partie 2 - grands modèles de langage (LLM)** : utiliser Claude dans ses programmes. Nécessite une clé API payante.

## Installation

```bash
pip install -r requirements.txt
```

Pour la partie 2, créer une clé sur https://console.anthropic.com puis la donner à Python par une variable d'environnement (jamais dans le code) :

```bash
export ANTHROPIC_API_KEY="sk-ant-..."        # macOS / Linux
setx ANTHROPIC_API_KEY "sk-ant-..."          # Windows, puis rouvrir le terminal
```

## Partie 1 : machine learning (`partie1_machine_learning/`)

| # | Fichier | Contenu |
|---|---------|---------|
| 1 | `01_apprendre_a_partir_d_exemples.py` | le principe, à la main : modèle, erreur, descente de gradient |
| 2 | `02_regression_prix_immobilier.py` | prédire un prix : `fit` / `predict`, jeu de test, erreur moyenne |
| 3 | `03_classification_fleurs.py` | prédire une catégorie (k plus proches voisins), matrice de confusion |
| 4 | `04_arbre_de_decision_surapprentissage.py` | arbre lisible, importance des variables, surapprentissage, validation croisée |
| 5 | `05_reseau_de_neurones_chiffres.py` | réseau de neurones qui reconnaît des chiffres manuscrits |
| 6 | `06_analyse_de_sentiments.py` | texte en nombres (sac de mots), avis positifs / négatifs, limites |
| 7 | `07_regrouper_clients.py` | apprentissage non supervisé : segmentation de clients (K-means) |

Les graphiques sont enregistrés dans `partie1_machine_learning/sorties/`.

## Partie 2 : utiliser un LLM (`partie2_llm/`)

| # | Fichier | Contenu |
|---|---------|---------|
| 8 | `08_premier_appel.py` | premier appel, structure de la réponse, tokens et coût, absence de mémoire |
| 9 | `09_bien_ecrire_un_prompt.py` | prompt précis, prompt système, exemples, documents balisés |
| 10 | `10_chatbot.py` | chatbot dans le terminal : historique, affichage progressif (streaming) |
| 11 | `11_extraction_structuree.py` | extraire des données d'un email ou d'avis dans un format imposé (Pydantic) |
| 12 | `12_outils.py` | donner des outils (fonctions Python) au modèle |
| 13 | `13_bonnes_pratiques.py` | erreurs, réponses coupées, refus, coût, hallucinations, règles de conduite |
| 14 | `14_mini_projet_assistant_donnees.py` | projet : assistant qui répond aux questions sur un fichier de ventes (`--demo` pour une démonstration) |

`llm_config.py` regroupe le modèle utilisé (`claude-opus-5`), la vérification de la clé et le calcul du coût.
Chaque leçon coûte de l'ordre de quelques centimes ; le mode démo de la leçon 14 un peu plus.

## Données (`donnees/`)

- `avis_clients.csv` : 60 avis clients étiquetés positif / négatif (leçons 6 et 11)
- `ventes.csv` : ventes d'une papeterie en 2025, reprises du cours données (leçon 14)

## Exercices (`exercices/`)

- `exercices_ml.py` : 6 fonctions (séparer les données, entraîner, évaluer, choisir k, régression, sentiment), correction automatique hors ligne
- `exercices_llm.py` : 4 fonctions (traduire, résumer, extraction structurée, outil), vérification par appel réel à l'API
- `solutions_ml.py`, `solutions_llm.py` : les corrigés
