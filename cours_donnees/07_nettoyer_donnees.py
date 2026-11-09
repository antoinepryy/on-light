"""
Leçon 7 : nettoyer des données
==============================

Dans la vraie vie, les fichiers sont mal remplis : cases vides, doublons,
majuscules incohérentes, nombres écrits en texte, valeurs impossibles...
Il faut les nettoyer AVANT de calculer, sinon les résultats sont faux.

Fichier utilisé : donnees/inscriptions_brutes.csv (ouvrez-le pour voir les problèmes !)
"""

from pathlib import Path

import pandas as pd

pd.set_option("display.width", 120)
data_dir = Path(__file__).parent / "donnees"

# dtype=str : tout lire comme du texte, pour tout contrôler soi-même
raw = pd.read_csv(data_dir / "inscriptions_brutes.csv", dtype=str)
print("--- Données brutes ---")
print(raw)

df = raw.copy()        # on garde l'original intact

# --- 1. Repérer les valeurs manquantes ------------------------------------------------------------------------
print("\n--- Nombre de cases vides par colonne ---")
print(df.isna().sum())

# --- 2. Nettoyer le texte : espaces et majuscules -----------------------------------------------------------------
df["name"] = df["name"].str.strip().str.title()        # "  chloé bernard " -> "Chloé Bernard"
df["email"] = df["email"].str.strip().str.lower()
df["city"] = df["city"].str.strip().str.title()

print("\n--- Villes après nettoyage ---")
print(df["city"].value_counts(dropna=False))

# --- 3. Supprimer les doublons ---------------------------------------------------------------------------------------
# Maintenant que "alice martin" est devenu "Alice Martin", les doublons sont détectables
print(f"\nLignes en double : {df.duplicated().sum()}")
df = df.drop_duplicates()
print(f"Lignes restantes : {len(df)}")

# --- 4. Convertir les nombres --------------------------------------------------------------------------------------------
# errors="coerce" : ce qui ne peut pas être converti ("trente") devient NaN (valeur manquante)
df["age"] = pd.to_numeric(df["age"], errors="coerce")

# "25,5" : virgule française -> remplacer par un point avant de convertir
df["fee"] = pd.to_numeric(df["fee"].str.replace(",", "."), errors="coerce")

df["signup_date"] = pd.to_datetime(df["signup_date"], errors="coerce")

print("\n--- Types après conversion ---")
print(df.dtypes)

# --- 5. Détecter les valeurs impossibles ---------------------------------------------------------------------------------------
invalid_age = df[(df["age"] < 0) | (df["age"] > 120)]
print("\n--- Âges impossibles ---")
print(invalid_age[["name", "age"]])

# On les remplace par "manquant" plutôt que de garder une valeur fausse
df.loc[(df["age"] < 0) | (df["age"] > 120), "age"] = None

# --- 6. Que faire des valeurs manquantes ? ------------------------------------------------------------------------------------------
# Option A : supprimer les lignes incomplètes (on perd des données)
complete = df.dropna()
print(f"\nLignes complètes : {len(complete)} sur {len(df)}")

# Option B : remplir avec une valeur raisonnable
df["city"] = df["city"].fillna("Inconnue")
df["fee"] = df["fee"].fillna(df["fee"].median())      # la médiane des autres

# Option C : laisser vide, pandas ignore les cases vides dans les calculs
print(f"Âge moyen (sur les âges connus) : {df['age'].mean():.1f} ans")

# Signaler ce qui manque encore
missing_email = df[df["email"].isna()]
print(f"Inscrits sans email : {list(missing_email['name'])}")

# --- 7. Résultat final ----------------------------------------------------------------------------------------------------------------
print("\n--- Données propres ---")
print(df)

output_dir = Path(__file__).parent / "sorties"
output_dir.mkdir(exist_ok=True)
df.to_csv(output_dir / "07_inscriptions_propres.csv", index=False)
print("\nFichier créé : sorties/07_inscriptions_propres.csv")

# --- Checklist de nettoyage -----------------------------------------------------------------------------------------------------------------
# 1. Regarder les données (head, info, value_counts)
# 2. Uniformiser le texte (strip, lower/title)
# 3. Supprimer les doublons
# 4. Convertir les types (nombres, dates)
# 5. Traiter les valeurs impossibles
# 6. Décider quoi faire des valeurs manquantes
