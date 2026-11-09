"""
Leçon 8 : créer une animation GIF
=================================

Une animation = une liste d'images (frames) affichées l'une après l'autre.
On crée chaque frame dans une boucle, on les range dans une liste, puis on enregistre.
Ouvrir le GIF dans un navigateur pour voir l'animation.
"""

import math
from pathlib import Path

from PIL import Image, ImageDraw

from fonts import get_font

output_dir = Path(__file__).parent / "sorties"
output_dir.mkdir(exist_ok=True)


def save_gif(frames, filename, duration=50):
    """duration = temps d'affichage de chaque image en millisecondes. loop=0 : boucle infinie."""
    frames[0].save(
        output_dir / filename,
        save_all=True,
        append_images=frames[1:],
        duration=duration,
        loop=0,
    )
    print(f"Animation créée : sorties/{filename} ({len(frames)} images)")


# --- 1. Une balle qui traverse l'écran ------------------------------------------------------------------
frames = []
for step in range(40):
    frame = Image.new("RGB", (400, 150), "white")
    draw = ImageDraw.Draw(frame)
    x = 20 + step * 9
    draw.ellipse([x - 20, 55, x + 20, 95], fill="tomato")
    frames.append(frame)

save_gif(frames, "08_balle.gif")

# --- 2. Une balle qui rebondit (sinus) ---------------------------------------------------------------------------
frames = []
steps = 30
for step in range(steps):
    frame = Image.new("RGB", (300, 300), "lightskyblue")
    draw = ImageDraw.Draw(frame)
    draw.rectangle([0, 270, 300, 300], fill="sienna")
    height = abs(math.sin(math.pi * step / steps))        # entre 0 et 1
    y = 250 - height * 200
    draw.ellipse([130, y - 20, 170, y + 20], fill="gold", outline="orange", width=3)
    frames.append(frame)

save_gif(frames, "08_rebond.gif", duration=40)

# --- 3. Compte à rebours ------------------------------------------------------------------------------------------------
frames = []
font = get_font(150, bold=True)
for number in range(5, 0, -1):
    frame = Image.new("RGB", (300, 300), "#2c3e50")
    draw = ImageDraw.Draw(frame)
    draw.text((150, 150), str(number), fill="white", font=font, anchor="mm")
    frames.append(frame)

frame = Image.new("RGB", (300, 300), "#27ae60")
ImageDraw.Draw(frame).text((150, 150), "GO", fill="white", font=font, anchor="mm")
frames.append(frame)

save_gif(frames, "08_compte_a_rebours.gif", duration=700)

# --- 4. Un carré qui tourne en changeant de couleur ----------------------------------------------------------------------------
frames = []
for step in range(36):
    frame = Image.new("RGB", (300, 300), "white")
    draw = ImageDraw.Draw(frame)
    color = (int(127 + 127 * math.sin(step / 6)), 80, int(127 + 127 * math.cos(step / 6)))
    draw.regular_polygon((150, 150, 100), n_sides=4, rotation=step * 5, fill=color)
    frames.append(frame)

save_gif(frames, "08_carre_tournant.gif", duration=40)
