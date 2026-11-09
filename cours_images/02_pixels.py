"""
Leçon 2 : travailler pixel par pixel
====================================

Chaque pixel a une position (x, y) :
- x va de 0 (gauche) à largeur - 1 (droite)
- y va de 0 (haut) à hauteur - 1 (bas)   <- attention, y descend !

    (0,0) ------> x
      |
      |
      v y

On utilise les boucles for pour parcourir tous les pixels.
"""

from pathlib import Path

from PIL import Image

output_dir = Path(__file__).parent / "sorties"
output_dir.mkdir(exist_ok=True)

# --- 1. Lire et modifier un pixel -------------------------------------------------------------
img = Image.new("RGB", (5, 5), "white")
img.putpixel((2, 2), (255, 0, 0))          # pixel du centre en rouge
print(img.getpixel((2, 2)))                # (255, 0, 0)
print(img.getpixel((0, 0)))                # (255, 255, 255)

# Agrandir pour bien voir les pixels (NEAREST = sans lissage)
big = img.resize((250, 250), Image.Resampling.NEAREST)
big.save(output_dir / "02_pixel_central.png")

# --- 2. Dégradé horizontal ------------------------------------------------------------------------
width, height = 256, 100
gradient = Image.new("RGB", (width, height))

for x in range(width):
    for y in range(height):
        gradient.putpixel((x, y), (x, 0, 255 - x))   # le rouge augmente, le bleu diminue

gradient.save(output_dir / "02_degrade.png")

# --- 3. Damier : utiliser le modulo % ----------------------------------------------------------------
size = 400
square = 50
board = Image.new("RGB", (size, size))

for x in range(size):
    for y in range(size):
        column = x // square          # numéro de la case (0, 1, 2, ...)
        row = y // square
        if (column + row) % 2 == 0:
            board.putpixel((x, y), (240, 217, 181))
        else:
            board.putpixel((x, y), (181, 136, 99))

board.save(output_dir / "02_damier.png")

# --- 4. Dessiner une forme avec une formule : un disque -----------------------------------------------
size = 300
center = size // 2
radius = 100
disc = Image.new("RGB", (size, size), "white")

for x in range(size):
    for y in range(size):
        distance_squared = (x - center) ** 2 + (y - center) ** 2    # Pythagore
        if distance_squared <= radius ** 2:
            disc.putpixel((x, y), (46, 204, 113))

disc.save(output_dir / "02_disque.png")

# --- 5. Dégradé en 2 dimensions --------------------------------------------------------------------------
size = 256
colors = Image.new("RGB", (size, size))

for x in range(size):
    for y in range(size):
        colors.putpixel((x, y), (x, y, 150))

colors.save(output_dir / "02_degrade_2d.png")

print("Images créées dans sorties/ (fichiers 02_*)")

# --- Remarque ----------------------------------------------------------------------------------------------
# putpixel est parfait pour comprendre, mais lent sur de grandes images.
# Pour des formes simples, on utilise ImageDraw (leçon suivante).
