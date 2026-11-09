# Cours Python : données et graphiques

Troisième cours, après `../cours` (bases) : lire des données, les nettoyer, les résumer et les représenter en graphiques.

## Installation

```bash
pip install -r requirements.txt
```

## Utilisation

```bash
cd cours_donnees
python3 01_statistiques_sans_pandas.py
```

Les graphiques et fichiers produits sont enregistrés dans `sorties/`.

## Données fournies (`donnees/`)

| Fichier | Contenu |
|---------|---------|
| `ventes.csv` | 660 ventes d'une papeterie en 2025 (date, ville, catégorie, produit, quantité, prix) |
| `meteo.csv` | météo quotidienne 2025 à Metz, Nice et Brest (températures min/max, pluie) |
| `inscriptions_brutes.csv` | fichier volontairement mal rempli (doublons, cases vides, fautes) pour la leçon 7 |

Données fictives, recréables à l'identique avec `python3 donnees/generer_donnees.py`.

## Progression

| # | Fichier | Contenu |
|---|---------|---------|
| 1 | `01_statistiques_sans_pandas.py` | moyenne, médiane, totaux par groupe avec listes et dictionnaires |
| 2 | `02_premier_graphique.py` | matplotlib : courbe, titre, axes, légende, annotation |
| 3 | `03_types_de_graphiques.py` | barres, camembert, nuage de points, histogramme, plusieurs graphiques |
| 4 | `04_pandas_decouverte.py` | DataFrame, `read_csv`, `head`, `describe`, colonnes, nouvelle colonne |
| 5 | `05_filtrer_trier.py` | filtres, `&` / `\|`, `isin`, tri, dates, export CSV |
| 6 | `06_grouper_agreger.py` | `groupby`, `agg`, tableau croisé, évolution mensuelle, parts en % |
| 7 | `07_nettoyer_donnees.py` | espaces, majuscules, doublons, conversions, valeurs manquantes ou impossibles |
| 8 | `08_graphiques_pandas.py` | graphiques depuis pandas, moyenne glissante, min/max, boîte à moustaches |
| 9 | `09_excel.py` | lire / écrire Excel, plusieurs feuilles, mise en forme |
| 10 | `10_mini_projet_rapport_ventes.py` | projet : chiffres clés, tableau de bord 4 graphiques, rapport Excel |

## Exercices

`exercices/exercices.py` : 11 fonctions sur les ventes et la météo (compter, filtrer, grouper, tracer), avec correction automatique.
`exercices/solutions.py` : les corrigés.
