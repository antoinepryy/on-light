# Cours Python : lire et générer des fichiers Excel

Cinquième cours. Prérequis : `../cours` (bases) ; `../cours_donnees` (pandas) aide pour les leçons 1 et 8.

## Installation

```bash
pip install -r requirements.txt
```

## Le classeur de test : `donnees/boutique_test.xlsx`

À ouvrir dans Excel avant de commencer. Il imite un vrai fichier de gestion d'une boutique (données fictives) :

| Feuille | Contenu | Ce qu'elle permet d'apprendre |
|---------|---------|-------------------------------|
| Lisez-moi | description et légende des couleurs | lire des cellules isolées |
| Clients | 25 clients, titre fusionné au-dessus du tableau, emails manquants, liste déroulante, commentaire | `header=`, cases vides, dates |
| Produits | 14 produits, stock en rouge sous le seuil (mise en forme conditionnelle) | filtrer, styles |
| Paramètres | TVA et remise en cellules jaunes | valeurs de saisie utilisées par les formules |
| Commandes | 140 lignes, colonnes F à K en formules (INDEX/MATCH, IF), ligne TOTAL en bas | formule ou résultat, piège de la ligne de total |
| Synthèse | indicateurs (SUMIFS, COUNTIFS, SUMPRODUCT) et graphique | formules entre feuilles |

Les formules ont été calculées (fichier enregistré par LibreOffice) : pandas et `data_only=True` lisent donc leurs résultats.
`python3 donnees/generer_classeur_test.py` le recrée ; il faut alors l'ouvrir et l'enregistrer dans Excel ou LibreOffice pour que les résultats des formules soient de nouveau lisibles.

## Progression

| # | Fichier | Contenu |
|---|---------|---------|
| 1 | `01_lire_avec_pandas.py` | `read_excel` : feuilles, en-têtes décalés, colonnes, types, dates, ligne TOTAL, toutes les feuilles |
| 2 | `02_lire_avec_openpyxl.py` | cellules, parcours de lignes, formule ou résultat (`data_only`), recherche, styles, commentaires, fusions |
| 3 | `03_creer_un_classeur.py` | créer un fichier, `append`, feuilles, export pandas avec plusieurs feuilles |
| 4 | `04_mise_en_forme.py` | polices, couleurs, bordures, formats € / dates / %, largeurs, volets figés, filtres, mise en forme conditionnelle |
| 5 | `05_formules.py` | références relatives et absolues, SUM, IF, INDEX/MATCH, VLOOKUP, SUMIF ; pourquoi le résultat n'est pas lisible tout de suite |
| 6 | `06_graphiques_tableaux_listes.py` | graphiques Excel (barres, courbe, camembert), tableau structuré, listes déroulantes, image |
| 7 | `07_modifier_un_fichier_existant.py` | modifier une copie : paramètres, stock, insertion de ligne avant le total, correction des formules, ce qu'openpyxl peut perdre |
| 8 | `08_rapport_pandas_et_openpyxl.py` | calculer avec pandas, écrire, mettre en forme et ajouter un graphique avec openpyxl |
| 9 | `09_mini_projet_factures.py` | projet : une facture Excel par commande (formules, mise en page) et un récapitulatif avec liens |

Tous les fichiers produits vont dans `sorties/` ; le classeur de test n'est jamais modifié.

## Exercices

`exercices/exercices.py` : 7 fonctions (4 lectures du classeur de test, 3 créations ou modifications de fichiers), correction automatique.
`exercices/solutions.py` : les corrigés.
