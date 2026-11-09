# Cours Python : générer des images avec Pillow

Suite du cours `../cours` : on réutilise variables, boucles, listes, dictionnaires et fonctions pour créer des images.

## Installation

```bash
pip install -r requirements.txt
```

## Utilisation

```bash
cd cours_images
python3 01_premiere_image.py
```

Chaque script enregistre ses images dans `sorties/`. Ouvrir le dossier pour voir le résultat, modifier le code, relancer.

## Progression

| # | Fichier | Contenu | Prérequis (cours 1) |
|---|---------|---------|---------------------|
| 1 | `01_premiere_image.py` | créer et enregistrer une image, couleurs RGB, transparence | variables, tuples |
| 2 | `02_pixels.py` | coordonnées, `putpixel`, dégradés, damier, disque | boucles imbriquées, modulo |
| 3 | `03_dessiner_formes.py` | lignes, rectangles, ellipses, polygones, scène | fonctions, listes |
| 4 | `04_texte.py` | écrire, centrer, mesurer du texte, ombre, contour | chaînes, f-strings |
| 5 | `05_modifier_photo.py` | ouvrir, redimensionner, rogner, filtres, planche | fichiers |
| 6 | `06_art_generatif.py` | `random`, bulles, mosaïque, labyrinthe, ciel étoilé | conditions, boucles |
| 7 | `07_motifs_maths.py` | cos / sin, rosace, spirale, arbre fractal, Mandelbrot | fonctions récursives |
| 8 | `08_animation_gif.py` | animations GIF image par image | listes |
| 9 | `09_mini_projet_diplomes.py` | projet : un diplôme par élève depuis une liste | tout |

`fonts.py` est un petit outil utilisé par les leçons 4, 8 et 9 : il trouve une police installée qui affiche les accents (la police intégrée à Pillow ne le fait pas).

Pour la leçon 5, déposer une photo `photo.jpg` dans ce dossier (sinon une image d'exemple est générée).

## Exercices

`exercices/exercices.py` : 6 fonctions qui doivent renvoyer une image (drapeau, dégradé, seuil noir et blanc...). La correction automatique vérifie la taille et des pixels précis, et enregistre les images produites dans `exercices/resultats/`.
`exercices/solutions.py` : les corrigés.
