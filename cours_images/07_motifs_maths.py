"""
Leçon 7 : motifs mathématiques
==============================

Avec un peu de trigonométrie (cos, sin), on place des points sur un cercle
et on obtient des rosaces, spirales et fractales.

    x = centre_x + rayon * cos(angle)
    y = centre_y + rayon * sin(angle)
"""

import math
from pathlib import Path

from PIL import Image, ImageDraw

output_dir = Path(__file__).parent / "sorties"
output_dir.mkdir(exist_ok=True)

size = 600
center = size // 2

# --- 1. Points sur un cercle : une étoile ---------------------------------------------------------------
star = Image.new("RGB", (size, size), "white")
draw = ImageDraw.Draw(star)

points = []
branches = 12
for i in range(branches):
    angle = 2 * math.pi * i / branches
    points.append((center + 250 * math.cos(angle), center + 250 * math.sin(angle)))

for p in points:
    draw.line([(center, center), p], fill="steelblue", width=2)     # rayons
for i in range(branches):
    draw.line([points[i], points[(i + 5) % branches]], fill="crimson", width=2)   # relier en sautant des points

star.save(output_dir / "07_etoile.png")

# --- 2. Rosace de cercles --------------------------------------------------------------------------------------
rosette = Image.new("RGB", (size, size), "#1b1b2f")
draw = ImageDraw.Draw(rosette)

count = 18
for i in range(count):
    angle = 2 * math.pi * i / count
    cx = center + 120 * math.cos(angle)
    cy = center + 120 * math.sin(angle)
    color = (int(127 + 127 * math.cos(angle)), 100, int(127 + 127 * math.sin(angle)))
    draw.ellipse([cx - 120, cy - 120, cx + 120, cy + 120], outline=color, width=2)

rosette.save(output_dir / "07_rosace.png")

# --- 3. Spirale ---------------------------------------------------------------------------------------------------------
spiral = Image.new("RGB", (size, size), "black")
draw = ImageDraw.Draw(spiral)

previous = (center, center)
for step in range(1, 1500):
    angle = step * 0.05
    radius = step * 0.18
    point = (center + radius * math.cos(angle), center + radius * math.sin(angle))
    hue = step % 255
    draw.line([previous, point], fill=(255, hue, 255 - hue), width=2)
    previous = point

spiral.save(output_dir / "07_spirale.png")

# --- 4. Fractale : l'arbre (fonction récursive = qui s'appelle elle-même) ---------------------------------------------------
tree = Image.new("RGB", (size, size), "white")
draw = ImageDraw.Draw(tree)


def draw_branch(x, y, length, angle, depth):
    if depth == 0:
        return
    end_x = x + length * math.cos(angle)
    end_y = y - length * math.sin(angle)
    color = "saddlebrown" if depth > 3 else "forestgreen"
    draw.line([(x, y), (end_x, end_y)], fill=color, width=depth)
    draw_branch(end_x, end_y, length * 0.72, angle + 0.45, depth - 1)    # branche gauche
    draw_branch(end_x, end_y, length * 0.72, angle - 0.45, depth - 1)    # branche droite


draw_branch(center, size - 20, 150, math.pi / 2, 10)
tree.save(output_dir / "07_arbre.png")

# --- 5. Ensemble de Mandelbrot (quelques secondes de calcul) -----------------------------------------------------------------
width, height = 450, 300
max_iterations = 60
mandelbrot = Image.new("RGB", (width, height))

for px in range(width):
    for py in range(height):
        # convertir la position du pixel en nombre complexe
        c = complex(-2.2 + 3.2 * px / width, -1.1 + 2.2 * py / height)
        z = 0
        n = 0
        while abs(z) <= 2 and n < max_iterations:
            z = z * z + c
            n += 1
        if n == max_iterations:
            color = (0, 0, 0)                    # le point appartient à l'ensemble
        else:
            level = int(255 * n / max_iterations)    # plus n est grand, plus on est proche du bord
            color = (min(255, level * 3), level, 80)
        mandelbrot.putpixel((px, py), color)

mandelbrot.save(output_dir / "07_mandelbrot.png")

print("Images créées dans sorties/ (fichiers 07_*)")
