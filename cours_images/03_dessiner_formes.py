"""
Leçon 3 : dessiner des formes avec ImageDraw
============================================

ImageDraw fournit un "crayon" pour dessiner sur une image.
La plupart des formes se décrivent par un rectangle englobant :
    [x1, y1, x2, y2]  = coin en haut à gauche, coin en bas à droite
"""

from pathlib import Path

from PIL import Image, ImageDraw

output_dir = Path(__file__).parent / "sorties"
output_dir.mkdir(exist_ok=True)

# --- 1. Les formes de base ----------------------------------------------------------------------
img = Image.new("RGB", (600, 400), "white")
draw = ImageDraw.Draw(img)          # le crayon, lié à l'image

# Ligne : de (x1, y1) à (x2, y2)
draw.line([(20, 20), (580, 20)], fill="black", width=3)

# Rectangle plein
draw.rectangle([40, 60, 180, 160], fill="tomato")

# Rectangle vide (seulement le contour)
draw.rectangle([220, 60, 360, 160], outline="navy", width=5)

# Rectangle aux coins arrondis
draw.rounded_rectangle([400, 60, 560, 160], radius=25, fill="gold", outline="orange", width=4)

# Ellipse (cercle si le rectangle englobant est un carré)
draw.ellipse([40, 200, 180, 340], fill="mediumseagreen")
draw.ellipse([220, 220, 400, 320], outline="purple", width=4)

# Polygone : liste de points (ici un triangle)
draw.polygon([(480, 200), (420, 340), (540, 340)], fill="deepskyblue", outline="black")

img.save(output_dir / "03_formes.png")

# --- 2. Une fonction pour dessiner un cercle depuis son centre -----------------------------------------
def draw_circle(draw, center_x, center_y, radius, color):
    draw.ellipse(
        [center_x - radius, center_y - radius, center_x + radius, center_y + radius],
        fill=color,
    )


# --- 3. Dessiner une scène : une maison ---------------------------------------------------------------------
scene = Image.new("RGB", (500, 400), "lightskyblue")
draw = ImageDraw.Draw(scene)

draw.rectangle([0, 300, 500, 400], fill="forestgreen")             # herbe
draw_circle(draw, 420, 70, 40, "yellow")                            # soleil

draw.rectangle([120, 180, 320, 320], fill="beige", outline="black", width=2)       # murs
draw.polygon([(100, 180), (220, 90), (340, 180)], fill="firebrick")                # toit
draw.rectangle([195, 240, 245, 320], fill="saddlebrown")                             # porte
draw_circle(draw, 237, 282, 4, "gold")                                               # poignée
draw.rectangle([140, 200, 180, 240], fill="lightcyan", outline="black", width=2)     # fenêtre gauche
draw.rectangle([260, 200, 300, 240], fill="lightcyan", outline="black", width=2)     # fenêtre droite

scene.save(output_dir / "03_maison.png")

# --- 4. Répéter une forme avec une boucle ----------------------------------------------------------------------
target = Image.new("RGB", (400, 400), "white")
draw = ImageDraw.Draw(target)

colors = ["red", "white"]
for i, radius in enumerate(range(180, 0, -30)):
    draw_circle(draw, 200, 200, radius, colors[i % 2])

target.save(output_dir / "03_cible.png")

# --- 5. Une grille de carrés de couleurs ------------------------------------------------------------------------------
palette = ["#e74c3c", "#e67e22", "#f1c40f", "#2ecc71", "#3498db", "#9b59b6"]
tile = 80
grid = Image.new("RGB", (tile * len(palette), tile * len(palette)), "white")
draw = ImageDraw.Draw(grid)

for row in range(len(palette)):
    for col in range(len(palette)):
        color = palette[(row + col) % len(palette)]
        x = col * tile
        y = row * tile
        draw.rounded_rectangle([x + 5, y + 5, x + tile - 5, y + tile - 5], radius=12, fill=color)

grid.save(output_dir / "03_grille.png")

print("Images créées dans sorties/ (fichiers 03_*)")

# --- À essayer ----------------------------------------------------------------------------------------------------------
# - ajouter une cheminée et des nuages à la maison
# - dessiner un bonhomme (tête, corps, bras, jambes)
