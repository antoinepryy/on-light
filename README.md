# Projet Formation Python

Formation Python pour débutants, en cinq cours progressifs. Chaque leçon est un fichier autonome et numéroté : lire les commentaires, lancer le fichier, comparer la sortie avec le code, puis modifier des valeurs pour expérimenter.

## Prérequis

- Python 3.10 minimum (`python3 --version`)
- Pour les cours 2 à 5 : installer les bibliothèques du cours avec `pip install -r requirements.txt` depuis son dossier

## Les cours

| Ordre | Dossier | Contenu | Bibliothèques |
|-------|---------|---------|---------------|
| 1 | `cours/` | les bases : variables, types, conditions, boucles, listes, dictionnaires, fonctions, erreurs, fichiers | aucune |
| 2 | `cours_images/` | générer et modifier des images, art génératif, GIF animés | Pillow |
| 3 | `cours_donnees/` | lire, nettoyer, résumer des données et tracer des graphiques | pandas, matplotlib, openpyxl |
| 4 | `cours_ia/` | partie 1 : machine learning (hors ligne) ; partie 2 : utiliser Claude dans ses programmes (clé API payante) | scikit-learn, pandas, matplotlib, anthropic, pydantic |
| 5 | `cours_excel/` | lire et générer des classeurs Excel : formules, mise en forme, graphiques, factures | openpyxl, pandas, Pillow |

Le détail des leçons de chaque cours est dans son propre `README.md`.

## Lancer une leçon

Toujours se placer dans le dossier du cours, car les scripts y cherchent leurs données :

```bash
cd cours_donnees
pip install -r requirements.txt
python3 01_statistiques_sans_pandas.py
```

Les images, graphiques et fichiers produits sont enregistrés dans le dossier `sorties/` du cours.

Chaque cours se termine par un mini-projet qui réunit les notions vues. Ceux qui demandent une saisie au clavier acceptent l'option `--demo` pour une démonstration automatique.

## Exercices

Chaque cours contient un dossier `exercices/` :

- `exercices.py` : des fonctions à compléter à la place de `pass`. Lancer `python3 exercices.py` pour obtenir la correction automatique et le score.
- `solutions.py` : les corrigés, à ne regarder qu'après avoir essayé.

Dans `cours_ia/exercices/`, les fichiers sont séparés en `exercices_ml.py` (hors ligne) et `exercices_llm.py` (appels réels et payants à l'API), avec leurs `solutions_*.py`.

```bash
cd cours/exercices
python3 exercices.py
```

## Partie LLM du cours IA

Les leçons de `cours_ia/partie2_llm/` appellent l'API d'Anthropic, ce qui est payant (quelques centimes par leçon). Créer une clé sur https://console.anthropic.com puis la donner à Python par une variable d'environnement, jamais dans le code :

```bash
export ANTHROPIC_API_KEY="sk-ant-..."        # macOS / Linux
setx ANTHROPIC_API_KEY "sk-ant-..."          # Windows, puis rouvrir le terminal
```

La partie 1 (machine learning) fonctionne sans clé et hors ligne.
