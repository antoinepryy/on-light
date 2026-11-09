"""
Leçon 3 : prédire une catégorie (classification)
================================================

Régression : prédire un NOMBRE (un prix).
Classification : prédire une CATÉGORIE (spam / pas spam, chat / chien, espèce de fleur...).

Jeu de données célèbre "Iris" (fourni avec scikit-learn) : 150 fleurs de 3 espèces,
mesurées par la longueur et la largeur de leurs pétales et sépales.

Modèle : les k plus proches voisins (k-NN).
Pour classer une nouvelle fleur, on regarde les k fleurs connues qui lui ressemblent le plus,
et on choisit l'espèce la plus fréquente parmi elles.
"""

from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd
from sklearn.datasets import load_iris
from sklearn.metrics import ConfusionMatrixDisplay, accuracy_score
from sklearn.model_selection import train_test_split
from sklearn.neighbors import KNeighborsClassifier

pd.set_option("display.width", 120)
output_dir = Path(__file__).parent / "sorties"
output_dir.mkdir(exist_ok=True)

# --- 1. Charger et regarder les données ---------------------------------------------------------------------
iris = load_iris(as_frame=True)
flowers = iris.frame
species_names = ["setosa", "versicolor", "virginica"]
flowers["species"] = flowers["target"].map(dict(enumerate(species_names)))

print(flowers.head())
print(flowers["species"].value_counts())

# --- 2. Visualiser : les espèces sont-elles séparables ? --------------------------------------------------------------
plt.figure(figsize=(8, 6))
for name in species_names:
    group = flowers[flowers["species"] == name]
    plt.scatter(group["petal length (cm)"], group["petal width (cm)"], label=name, alpha=0.7)
plt.xlabel("Longueur du pétale (cm)")
plt.ylabel("Largeur du pétale (cm)")
plt.title("Les 3 espèces d'iris")
plt.legend()
plt.savefig(output_dir / "03_iris.png", dpi=120)
plt.close()

# --- 3. Entraîner --------------------------------------------------------------------------------------------------------------
X = iris.data            # les 4 mesures
y = flowers["species"]   # l'espèce

# stratify=y : garder la même proportion de chaque espèce dans l'entraînement et le test
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.3, random_state=1, stratify=y)

model = KNeighborsClassifier(n_neighbors=5)
model.fit(X_train, y_train)

# --- 4. Évaluer ---------------------------------------------------------------------------------------------------------------------
predictions = model.predict(X_test)
accuracy = accuracy_score(y_test, predictions)
print(f"\nExactitude (accuracy) : {accuracy:.1%} des fleurs de test bien classées")

# Matrice de confusion : quelles espèces sont confondues avec lesquelles ?
ConfusionMatrixDisplay.from_predictions(y_test, predictions, cmap="Blues")
plt.title("Matrice de confusion")
plt.savefig(output_dir / "03_matrice_confusion.png", dpi=120)
plt.close()

# --- 5. Classer une nouvelle fleur ----------------------------------------------------------------------------------------------------
new_flower = pd.DataFrame([[5.9, 3.0, 4.8, 1.6]], columns=X.columns)
print(f"\nNouvelle fleur -> espèce prédite : {model.predict(new_flower)[0]}")

# predict_proba : la "confiance" du modèle pour chaque espèce
probabilities = model.predict_proba(new_flower)[0]
for name, probability in zip(model.classes_, probabilities):
    print(f"  {name:<11} {probability:.0%}")

# --- 6. Influence du nombre de voisins k ----------------------------------------------------------------------------------------------------
print("\nExactitude selon k :")
for k in [1, 3, 5, 15, 50, 100]:
    test_model = KNeighborsClassifier(n_neighbors=k).fit(X_train, y_train)
    print(f"  k = {k:>3} : {accuracy_score(y_test, test_model.predict(X_test)):.1%}")
# k trop grand : le modèle regarde des fleurs trop différentes et se trompe davantage.

print("\nGraphiques : sorties/03_iris.png et sorties/03_matrice_confusion.png")
