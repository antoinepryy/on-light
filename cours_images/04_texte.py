"""
Leçon 4 : écrire du texte sur une image
=======================================
"""

from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

from fonts import get_font

output_dir = Path(__file__).parent / "sorties"
output_dir.mkdir(exist_ok=True)

# --- 1. Texte simple ----------------------------------------------------------------------------
img = Image.new("RGB", (600, 300), "white")
draw = ImageDraw.Draw(img)

# Une police = un fichier .ttf + une taille.
# get_font (fichier fonts.py) cherche une police installée qui gère les accents.
font = get_font(40)
small_font = get_font(20)

draw.text((20, 20), "Bonjour Python !", fill="black", font=font)
draw.text((20, 90), "Texte en couleur", fill="crimson", font=font)
draw.text((20, 160), "Petit texte\nsur deux lignes", fill="gray", font=small_font)

img.save(output_dir / "04_texte.png")

# Pour choisir soi-même une police installée sur l'ordinateur :
# font = ImageFont.truetype("Arial.ttf", 40)
# La police intégrée à Pillow, elle, n'affiche pas les accents :
# font = ImageFont.load_default(size=40)

# --- 2. Centrer un texte -------------------------------------------------------------------------
# anchor="mm" : le point donné est le Milieu du texte (horizontal et vertical)
banner = Image.new("RGB", (600, 200), "#2c3e50")
draw = ImageDraw.Draw(banner)
big_font = get_font(60, bold=True)

draw.text((banner.width // 2, banner.height // 2), "CENTRÉ", fill="white", font=big_font, anchor="mm")
banner.save(output_dir / "04_centre.png")

# --- 3. Mesurer un texte : textbbox ---------------------------------------------------------------------
# Renvoie le rectangle occupé par le texte : (gauche, haut, droite, bas)
label = "Étiquette"
left, top, right, bottom = draw.textbbox((0, 0), label, font=font)
text_width = right - left
text_height = bottom - top
print(f"Le texte '{label}' mesure {text_width} x {text_height} pixels")

# Utile pour dessiner un fond exactement à la taille du texte
tag = Image.new("RGB", (400, 150), "white")
draw = ImageDraw.Draw(tag)
padding = 15
x, y = 40, 40
box = draw.textbbox((x, y), label, font=font)
draw.rounded_rectangle(
    [box[0] - padding, box[1] - padding, box[2] + padding, box[3] + padding],
    radius=15,
    fill="gold",
)
draw.text((x, y), label, fill="black", font=font)
tag.save(output_dir / "04_etiquette.png")

# --- 4. Texte avec ombre --------------------------------------------------------------------------------------
title = Image.new("RGB", (600, 200), "lightyellow")
draw = ImageDraw.Draw(title)
center = (title.width // 2, title.height // 2)

draw.text((center[0] + 4, center[1] + 4), "Ombre portée", fill="darkgray", font=big_font, anchor="mm")
draw.text(center, "Ombre portée", fill="darkorange", font=big_font, anchor="mm")
title.save(output_dir / "04_ombre.png")

# --- 5. Texte contour (stroke) ----------------------------------------------------------------------------------
outlined = Image.new("RGB", (600, 200), "royalblue")
draw = ImageDraw.Draw(outlined)
draw.text(center, "CONTOUR", fill="white", font=big_font, anchor="mm", stroke_width=4, stroke_fill="black")
outlined.save(output_dir / "04_contour.png")

# --- 6. Générer plusieurs images avec une boucle -----------------------------------------------------------------
for number in range(1, 4):
    card = Image.new("RGB", (300, 300), "white")
    draw = ImageDraw.Draw(card)
    draw.ellipse([30, 30, 270, 270], fill="teal")
    draw.text((150, 150), str(number), fill="white", font=get_font(120, bold=True), anchor="mm")
    card.save(output_dir / f"04_numero_{number}.png")

print("Images créées dans sorties/ (fichiers 04_*)")
