"""
Solutions - partie 1 : machine learning
=======================================

Lancer : python3 solutions_ml.py
"""

import sys

from sklearn.feature_extraction.text import CountVectorizer
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split
from sklearn.naive_bayes import MultinomialNB
from sklearn.neighbors import KNeighborsClassifier
from sklearn.pipeline import make_pipeline

from exercices_ml import run_checks


def split_data(X, y):
    return train_test_split(X, y, test_size=0.2, random_state=0)


def train_knn(X_train, y_train, k):
    model = KNeighborsClassifier(n_neighbors=k)
    model.fit(X_train, y_train)
    return model


def test_accuracy(model, X_test, y_test):
    return model.score(X_test, y_test)


def best_k(X_train, y_train, X_test, y_test, candidates):
    best = None
    best_score = -1
    for k in candidates:
        score = train_knn(X_train, y_train, k).score(X_test, y_test)
        if score > best_score:
            best = k
            best_score = score
    return best


def train_price_model(flats):
    model = LinearRegression()
    model.fit(flats[["surface"]], flats["price"])
    return model


def train_sentiment_model(texts, labels):
    model = make_pipeline(CountVectorizer(), MultinomialNB())
    model.fit(texts, labels)
    return model


if __name__ == "__main__":
    run_checks(sys.modules[__name__])
