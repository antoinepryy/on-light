"""
Leçon 6 : analyser du texte (avis clients positifs ou négatifs)
===============================================================

Un modèle ne comprend que des nombres. Pour traiter du texte, il faut le transformer.
Méthode classique : le "sac de mots" (bag of words).
On compte combien de fois chaque mot apparaît, sans tenir compte de l'ordre.

    "très bon produit"   ->  {très: 1, bon: 1, produit: 1}

Fichier utilisé : donnees/avis_clients.csv (60 avis étiquetés positif / negatif)
"""

from pathlib import Path

import pandas as pd
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.metrics import accuracy_score
from sklearn.model_selection import train_test_split
from sklearn.naive_bayes import MultinomialNB

data_file = Path(__file__).resolve().parent.parent / "donnees" / "avis_clients.csv"
reviews = pd.read_csv(data_file)
print(reviews.head())
print(reviews["sentiment"].value_counts())

# --- 1. Transformer le texte en nombres ---------------------------------------------------------------------------
vectorizer = CountVectorizer(lowercase=True)
example = vectorizer.fit_transform(["très bon produit", "produit très très mauvais"])
print("\nVocabulaire :", list(vectorizer.get_feature_names_out()))
print("Comptage des mots :")
print(example.toarray())

# --- 2. Entraîner sur les avis ------------------------------------------------------------------------------------------
X_train_text, X_test_text, y_train, y_test = train_test_split(
    reviews["text"], reviews["sentiment"], test_size=0.25, random_state=0, stratify=reviews["sentiment"]
)

vectorizer = CountVectorizer(lowercase=True)
X_train = vectorizer.fit_transform(X_train_text)     # apprend le vocabulaire sur l'entraînement seulement
X_test = vectorizer.transform(X_test_text)           # réutilise ce vocabulaire pour le test

model = MultinomialNB()      # "Naive Bayes" : un modèle simple et efficace pour le texte
model.fit(X_train, y_train)

predictions = model.predict(X_test)
print(f"\nExactitude sur {len(y_test)} avis de test : {accuracy_score(y_test, predictions):.0%}")

# --- 3. Quels mots le modèle associe-t-il à chaque sentiment ? --------------------------------------------------------------
words = vectorizer.get_feature_names_out()
log_ratio = model.feature_log_prob_[1] - model.feature_log_prob_[0]     # positif par rapport à négatif
word_scores = pd.Series(log_ratio, index=words).sort_values()
print("\nMots les plus négatifs :", list(word_scores.head(8).index))
print("Mots les plus positifs :", list(word_scores.tail(8).index))

# --- 4. Tester sur de nouvelles phrases ---------------------------------------------------------------------------------------------
new_reviews = [
    "Produit de très bonne qualité, livraison rapide",
    "Cassé à la réception, remboursement refusé",
    "Pas mauvais du tout, je suis agréablement surpris",       # négation
    "Génial, encore un colis perdu, merci pour rien",           # ironie
    "Le produit fait le travail",                               # mots jamais vus
]
X_new = vectorizer.transform(new_reviews)
for text, label, probabilities in zip(new_reviews, model.predict(X_new), model.predict_proba(X_new)):
    print(f"  {label:<8} ({max(probabilities):.0%})  {text}")

# --- Limites du sac de mots ---------------------------------------------------------------------------------------------------------------
# - l'ordre des mots est perdu : "pas mauvais" contient "mauvais"
# - l'ironie et le contexte sont invisibles
# - un mot jamais vu à l'entraînement est ignoré
# - il faut des exemples étiquetés à la main, et beaucoup
#
# Les grands modèles de langage (partie 2) lisent le texte en entier, dans l'ordre,
# et ont appris la langue sur d'énormes quantités de texte : ils gèrent ces cas sans exemples.
