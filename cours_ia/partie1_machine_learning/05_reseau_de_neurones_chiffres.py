"""
Leçon 5 : un réseau de neurones qui reconnaît des chiffres écrits à la main
===========================================================================

Un réseau de neurones est composé de couches de "neurones".
Chaque neurone fait un calcul simple : une somme pondérée de ses entrées, puis une petite fonction.
En empilant beaucoup de neurones, le réseau peut apprendre des formes complexes (images, sons, texte).

Jeu de données : 1797 images de chiffres de 8 x 8 pixels (fourni avec scikit-learn).
Chaque image = 64 nombres (intensité de chaque pixel).

    entrée (64 pixels)  ->  couche cachée (64 neurones)  ->  sortie (10 chiffres : 0 à 9)
"""

from pathlib import Path

import matplotlib.pyplot as plt
from sklearn.datasets import load_digits
from sklearn.metrics import accuracy_score
from sklearn.model_selection import train_test_split
from sklearn.neural_network import MLPClassifier

output_dir = Path(__file__).parent / "sorties"
output_dir.mkdir(exist_ok=True)

# --- 1. Regarder les images -------------------------------------------------------------------------------------
digits = load_digits()
print(f"{len(digits.images)} images de taille {digits.images[0].shape}")
print("Une image vue comme des nombres (0 = blanc, 16 = noir) :")
print(digits.images[0].astype(int))

fig, axes = plt.subplots(2, 10, figsize=(12, 3))
for i, ax in enumerate(axes.flat):
    ax.imshow(digits.images[i], cmap="gray_r")
    ax.set_title(digits.target[i])
    ax.axis("off")
fig.suptitle("Exemples d'images et leur étiquette")
fig.savefig(output_dir / "05_exemples.png", dpi=120)
plt.close(fig)

# --- 2. Préparer ------------------------------------------------------------------------------------------------------------
X = digits.data / 16.0          # ramener les pixels entre 0 et 1 : les réseaux apprennent mieux ainsi
y = digits.target
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.25, random_state=0)

# --- 3. Entraîner le réseau ----------------------------------------------------------------------------------------------------
network = MLPClassifier(
    hidden_layer_sizes=(64,),   # une couche cachée de 64 neurones
    max_iter=1000,              # nombre maximum de passages sur les données (époques)
    random_state=0,
)
network.fit(X_train, y_train)
print(f"\nEntraînement terminé en {network.n_iter_} époques")

# Nombre de paramètres appris (les "poids") : c'est la taille du modèle
parameters = sum(w.size for w in network.coefs_) + sum(b.size for b in network.intercepts_)
print(f"Nombre de paramètres appris : {parameters}")

# --- 4. Évaluer ----------------------------------------------------------------------------------------------------------------------
predictions = network.predict(X_test)
print(f"Exactitude sur {len(X_test)} images jamais vues : {accuracy_score(y_test, predictions):.1%}")

# Courbe d'apprentissage : l'erreur diminue à chaque époque
plt.figure(figsize=(8, 5))
plt.plot(network.loss_curve_)
plt.title("L'erreur diminue pendant l'entraînement")
plt.xlabel("Époque")
plt.ylabel("Erreur (perte)")
plt.grid(alpha=0.3)
plt.savefig(output_dir / "05_courbe_apprentissage.png", dpi=120)
plt.close()

# --- 5. Regarder les erreurs --------------------------------------------------------------------------------------------------------------
errors = [i for i in range(len(y_test)) if predictions[i] != y_test[i]]
print(f"Nombre d'erreurs : {len(errors)}")

shown = errors[:10]
if shown:
    fig, axes = plt.subplots(1, len(shown), figsize=(1.3 * len(shown), 2), squeeze=False)
    for ax, i in zip(axes[0], shown):
        ax.imshow(X_test[i].reshape(8, 8), cmap="gray_r")
        ax.set_title(f"vrai {y_test[i]}\nprédit {predictions[i]}", fontsize=8)
        ax.axis("off")
    fig.suptitle("Erreurs du réseau")
    fig.tight_layout()
    fig.savefig(output_dir / "05_erreurs.png", dpi=120)
    plt.close(fig)
# Souvent, même un humain hésiterait sur ces images !

# --- 6. Probabilités pour une image ----------------------------------------------------------------------------------------------------------
probabilities = network.predict_proba(X_test[:1])[0]
print(f"\nPremière image de test (vraie valeur : {y_test[0]}) :")
for digit, probability in enumerate(probabilities):
    if probability > 0.01:
        print(f"  {digit} : {probability:.1%}")

print("\nGraphiques : sorties/05_*.png")

# --- Pour comparer ---------------------------------------------------------------------------------------------------------------------------------
# Ce réseau : quelques milliers de paramètres, entraîné en quelques secondes.
# Un grand modèle de langage (LLM) comme Claude : des milliards de paramètres,
# entraîné sur d'énormes quantités de texte. Le principe reste le même.
