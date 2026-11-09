"""
Leçon 1 : créer sa première image
=================================

On utilise la bibliothèque Pillow (nom d'import : PIL).
Installation (une seule fois) :  pip install pillow

Une image est une grille de pixels. Chaque pixel a une couleur.
Les images créées sont enregistrées dans le dossier "sorties".
"""

from pathlib import Path

from PIL import Image

output_dir = Path(__file__).parent / "sorties"
output_dir.mkdir(exist_ok=True)

# --- 1. Créer une image unie ---------------------------------------------------------------
# Image.new(mode, (largeur, hauteur), couleur)
# mode "RGB" = couleurs en Rouge, Vert, Bleu
img = Image.new("RGB", (400, 300), "skyblue")
img.save(output_dir / "01_bleu.png")
print("Image créée : sorties/01_bleu.png")

# --- 2. Les couleurs ------------------------------------------------------------------------
# Une couleur RGB = 3 nombres entre 0 et 255 : (rouge, vert, bleu)
#   (0, 0, 0)       noir
#   (255, 255, 255) blanc
#   (255, 0, 0)     rouge
#   (0, 255, 0)     vert
#   (0, 0, 255)     bleu
#   (255, 255, 0)   jaune = rouge + vert
#   (128, 128, 128) gris

red = Image.new("RGB", (200, 200), (255, 0, 0))
red.save(output_dir / "01_rouge.png")

# On peut aussi utiliser un nom anglais ou un code hexadécimal (comme en CSS)
orange = Image.new("RGB", (200, 200), "orange")
purple = Image.new("RGB", (200, 200), "#8e44ad")
orange.save(output_dir / "01_orange.png")
purple.save(output_dir / "01_violet.png")

# --- 3. Informations sur une image -------------------------------------------------------------
print(f"Taille : {img.size}")          # (400, 300)
print(f"Largeur : {img.width}, hauteur : {img.height}")
print(f"Mode : {img.mode}")            # RGB
print(f"Nombre de pixels : {img.width * img.height}")

# --- 4. Formats de fichier ---------------------------------------------------------------------
# L'extension choisit le format : .png (sans perte), .jpg (plus léger, avec perte)
img.save(output_dir / "01_bleu.jpg", quality=90)

# --- 5. Transparence : le mode RGBA -------------------------------------------------------------
# 4e nombre = opacité (alpha) : 0 = invisible, 255 = opaque
transparent = Image.new("RGBA", (200, 200), (255, 0, 0, 100))
transparent.save(output_dir / "01_rouge_transparent.png")   # PNG obligatoire (le JPG ne gère pas la transparence)

# --- 6. Afficher l'image directement -------------------------------------------------------------
# img.show()     # ouvre l'image dans la visionneuse du système (décommenter pour tester)

# --- À essayer -------------------------------------------------------------------------------------
# - changer la taille et la couleur de la première image
# - créer une image carrée de 500 x 500 couleur "gold"
