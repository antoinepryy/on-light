"""
Exercices - partie 1 : machine learning
=======================================

Complète chaque fonction à la place de `pass`, puis lance :
    python3 exercices_ml.py

Tout fonctionne hors ligne. Solutions dans solutions_ml.py.
"""

from sklearn.feature_extraction.text import CountVectorizer
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split
from sklearn.naive_bayes import MultinomialNB
from sklearn.neighbors import KNeighborsClassifier
from sklearn.pipeline import make_pipeline


def split_data(X, y):
    """Sépare X et y : 20 % pour le test, random_state=0.
    Renvoie X_train, X_test, y_train, y_test (dans cet ordre)."""
    pass


def train_knn(X_train, y_train, k):
    """Crée un KNeighborsClassifier avec k voisins, l'entraîne, et le renvoie."""
    pass


def test_accuracy(model, X_test, y_test):
    """Renvoie l'exactitude du modèle sur les données de test (un nombre entre 0 et 1).
    Indice : model.score(...)"""
    pass


def best_k(X_train, y_train, X_test, y_test, candidates):
    """Pour chaque k de la liste candidates, entraîne un k-NN et mesure son exactitude sur le test.
    Renvoie le k qui donne la meilleure exactitude (le premier en cas d'égalité)."""
    pass


def train_price_model(flats):
    """flats est un DataFrame avec les colonnes "surface" et "price".
    Entraîne une LinearRegression qui prédit price à partir de surface, et la renvoie.
    Attention : X doit être un tableau à 2 dimensions -> flats[["surface"]]"""
    pass


def train_sentiment_model(texts, labels):
    """Entraîne un modèle de sentiment : CountVectorizer puis MultinomialNB.
    Indice : make_pipeline(CountVectorizer(), MultinomialNB()) enchaîne les deux,
    puis .fit(texts, labels). Renvoie le pipeline entraîné."""
    pass


# ------------------------------------------------------------------------------------------------
# Vérification automatique (ne pas modifier)
# ------------------------------------------------------------------------------------------------

def run_checks(module):
    from pathlib import Path

    import numpy as np
    import pandas as pd
    from sklearn.datasets import load_iris

    iris = load_iris()
    X, y = iris.data, iris.target
    reviews = pd.read_csv(Path(__file__).resolve().parent.parent / "donnees" / "avis_clients.csv")
    rng = np.random.default_rng(0)
    surface = rng.uniform(20, 120, 200)
    flats = pd.DataFrame({"surface": surface, "price": 3000 * surface + 20000 + rng.normal(0, 5000, 200)})

    def check_split():
        X_train, X_test, y_train, y_test = module.split_data(X, y)
        assert (len(X_train), len(X_test), len(y_train), len(y_test)) == (120, 30, 120, 30), "tailles attendues : 120 / 30"
        assert (X_test[0] == train_test_split(X, y, test_size=0.2, random_state=0)[1][0]).all(), "random_state=0 attendu"

    def check_knn():
        model = module.train_knn(X, y, 3)
        assert isinstance(model, KNeighborsClassifier), "il faut renvoyer un KNeighborsClassifier"
        assert model.n_neighbors == 3, "k=3 attendu"
        model.predict(X[:1])

    def check_accuracy():
        X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=0)
        model = KNeighborsClassifier(5).fit(X_train, y_train)
        value = module.test_accuracy(model, X_test, y_test)
        assert abs(value - model.score(X_test, y_test)) < 1e-9, f"obtenu {value}"

    def check_best_k():
        X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.3, random_state=1, stratify=y)
        value = module.best_k(X_train, y_train, X_test, y_test, [1, 60, 100])
        assert value == 1, f"obtenu {value}, attendu 1"

    def check_price():
        model = module.train_price_model(flats)
        assert isinstance(model, LinearRegression), "il faut renvoyer une LinearRegression"
        assert 2800 < model.coef_[0] < 3200, f"coefficient {model.coef_[0]:.0f}, attendu environ 3000"

    def check_sentiment():
        model = module.train_sentiment_model(reviews["text"], reviews["sentiment"])
        predictions = model.predict(["très bon produit, parfait", "produit cassé, très déçu"])
        assert list(predictions) == ["positif", "negatif"], f"obtenu {list(predictions)}"

    checks = [
        ("split_data", check_split),
        ("train_knn", check_knn),
        ("test_accuracy", check_accuracy),
        ("best_k", check_best_k),
        ("train_price_model", check_price),
        ("train_sentiment_model", check_sentiment),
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
    import sys
    run_checks(sys.modules[__name__])
