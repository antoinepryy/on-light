"""
Leçon 4 : arbre de décision et surapprentissage
===============================================

Un arbre de décision apprend une suite de questions "si ... alors ...".
Avantage : on peut LIRE ce qu'il a appris.

Danger principal en machine learning : le SURAPPRENTISSAGE (overfitting).
Le modèle apprend les exemples par cœur, y compris leurs bizarreries,
et devient mauvais sur des cas nouveaux. Comme un élève qui apprend
les corrigés par cœur sans comprendre.

Jeu de données : 178 vins italiens, 13 mesures chimiques, 3 producteurs (fourni avec scikit-learn).
"""

from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd
from sklearn.datasets import load_wine
from sklearn.model_selection import cross_val_score, train_test_split
from sklearn.tree import DecisionTreeClassifier, export_text, plot_tree

output_dir = Path(__file__).parent / "sorties"
output_dir.mkdir(exist_ok=True)

wine = load_wine(as_frame=True)
X, y = wine.data, wine.target
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.3, random_state=3, stratify=y)

# --- 1. Un petit arbre lisible ----------------------------------------------------------------------------------
small_tree = DecisionTreeClassifier(max_depth=2, random_state=0)
small_tree.fit(X_train, y_train)

print("Règles apprises par l'arbre (profondeur 2) :\n")
print(export_text(small_tree, feature_names=list(X.columns)))
print(f"Exactitude sur le test : {small_tree.score(X_test, y_test):.1%}")

plt.figure(figsize=(12, 6))
plot_tree(small_tree, feature_names=X.columns, class_names=["producteur 0", "producteur 1", "producteur 2"], filled=True)
plt.savefig(output_dir / "04_arbre.png", dpi=120)
plt.close()

# --- 2. Quelles mesures comptent le plus ? --------------------------------------------------------------------------------
importances = pd.Series(small_tree.feature_importances_, index=X.columns).sort_values(ascending=False)
print("\nImportance des mesures :")
print(importances[importances > 0].round(2))

# --- 3. Le surapprentissage en action ----------------------------------------------------------------------------------------------
# On augmente la profondeur : l'arbre peut poser de plus en plus de questions.
depths = range(1, 11)
train_scores = []
test_scores = []
for depth in depths:
    tree = DecisionTreeClassifier(max_depth=depth, random_state=0).fit(X_train, y_train)
    train_scores.append(tree.score(X_train, y_train))
    test_scores.append(tree.score(X_test, y_test))

print("\nProfondeur | entraînement | test")
for depth, train, test in zip(depths, train_scores, test_scores):
    print(f"{depth:>10} | {train:>12.1%} | {test:.1%}")

plt.figure(figsize=(8, 5))
plt.plot(depths, train_scores, marker="o", label="Données d'entraînement")
plt.plot(depths, test_scores, marker="o", label="Données de test")
plt.xlabel("Profondeur maximale de l'arbre")
plt.ylabel("Exactitude")
plt.title("Surapprentissage : 100 % à l'entraînement ne veut pas dire 100 % en vrai")
plt.legend()
plt.grid(alpha=0.3)
plt.savefig(output_dir / "04_surapprentissage.png", dpi=120)
plt.close()

# Lecture : le score d'entraînement monte jusqu'à 100 % (l'arbre connaît les exemples par cœur),
# mais le score de test, lui, stagne ou baisse. Seul le score de test compte.

# --- 4. Validation croisée : une évaluation plus fiable -----------------------------------------------------------------------------------
# Avec peu de données, le score dépend beaucoup de la façon dont on a coupé entraînement/test.
# La validation croisée coupe 5 fois différemment et fait la moyenne.
print("\nValidation croisée (5 découpages) :")
for depth in [2, 4, None]:
    scores = cross_val_score(DecisionTreeClassifier(max_depth=depth, random_state=0), X, y, cv=5)
    label = depth if depth else "illimitée"
    print(f"  profondeur {label!s:<9} : {scores.mean():.1%} (de {scores.min():.0%} à {scores.max():.0%})")

print("\nGraphiques : sorties/04_arbre.png et sorties/04_surapprentissage.png")

# --- Pour éviter le surapprentissage ---------------------------------------------------------------------------------------------------------------
# - évaluer uniquement sur des données jamais vues
# - limiter la complexité du modèle (ex : max_depth)
# - avoir plus de données
