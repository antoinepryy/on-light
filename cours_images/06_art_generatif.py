"""
Leçon 6 : art génératif avec le hasard
======================================

Le module random permet de tirer des nombres au hasard.
Combiné avec des boucles, on obtient une image différente à chaque exécution.
"""

import random
from pathlib import Path

from PIL import Image, ImageDraw

output_dir = Path(__file__).parent / "sorties"
output_dir.mkdir(exist_ok=True)

# --- 1. Le hasard en Python ---------------------------------------------------------------------------
print(random.randint(1, 6))                        # entier entre 1 et 6 (inclus)
print(random.random())                             # nombre à virgule entre 0 et 1
print(random.choice(["rouge", "vert", "bleu"]))    # un élément au hasard

# random.seed(42)   # décommenter : le "hasard" devient identique à chaque exécution


def random_color():
    return (random.randint(0, 255), random.randint(0, 255), random.randint(0, 255))


# --- 2. Bulles aléatoires ------------------------------------------------------------------------------------
width, height = 800, 600
bubbles = Image.new("RGB", (width, height), "black")
draw = ImageDraw.Draw(bubbles)

for _ in range(150):
    x = random.randint(0, width)
    y = random.randint(0, height)
    radius = random.randint(5, 60)
    draw.ellipse([x - radius, y - radius, x + radius, y + radius], outline=random_color(), width=3)

bubbles.save(output_dir / "06_bulles.png")

# --- 3. Palette imposée : plus harmonieux ----------------------------------------------------------------------
palette = ["#264653", "#2a9d8f", "#e9c46a", "#f4a261", "#e76f51"]
tile = 50
mosaic = Image.new("RGB", (800, 600), "white")
draw = ImageDraw.Draw(mosaic)

for x in range(0, 800, tile):
    for y in range(0, 600, tile):
        color = random.choice(palette)
        shape = random.choice(["square", "circle", "triangle"])
        if shape == "square":
            draw.rectangle([x, y, x + tile, y + tile], fill=color)
        elif shape == "circle":
            draw.ellipse([x, y, x + tile, y + tile], fill=color)
        else:
            draw.polygon([(x, y + tile), (x + tile // 2, y), (x + tile, y + tile)], fill=color)

mosaic.save(output_dir / "06_mosaique.png")

# --- 4. Labyrinthe "10 PRINT" : une diagonale au hasard par case ----------------------------------------------------
cell = 25
maze = Image.new("RGB", (800, 600), "navy")
draw = ImageDraw.Draw(maze)

for x in range(0, 800, cell):
    for y in range(0, 600, cell):
        if random.random() < 0.5:
            draw.line([(x, y), (x + cell, y + cell)], fill="white", width=3)
        else:
            draw.line([(x + cell, y), (x, y + cell)], fill="white", width=3)

maze.save(output_dir / "06_labyrinthe.png")

# --- 5. Ciel étoilé -----------------------------------------------------------------------------------------------------------
sky = Image.new("RGB", (800, 500))
draw = ImageDraw.Draw(sky)

# Dégradé du haut (nuit) vers le bas (bleu) : une ligne horizontale par y
for y in range(500):
    ratio = y / 500
    color = (int(10 + 30 * ratio), int(10 + 40 * ratio), int(40 + 100 * ratio))
    draw.line([(0, y), (800, y)], fill=color)

for _ in range(300):
    x = random.randint(0, 800)
    y = random.randint(0, 400)
    size = random.choice([1, 1, 1, 2, 3])          # plus de petites étoiles que de grosses
    brightness = random.randint(150, 255)
    draw.ellipse([x, y, x + size, y + size], fill=(brightness, brightness, brightness))

draw.ellipse([620, 60, 700, 140], fill="lightyellow")          # lune
draw.ellipse([645, 50, 725, 130], fill=sky.getpixel((690, 45)))  # croissant

sky.save(output_dir / "06_ciel_etoile.png")

print("Images créées dans sorties/ (fichiers 06_*) - relancer pour obtenir d'autres images")
