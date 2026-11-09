"""
Leçon 5 : ouvrir et modifier une photo
======================================

Mettre une photo nommée "photo.jpg" dans le dossier cours_images.
Si elle n'existe pas, le script génère une image d'exemple à la place.
"""

from pathlib import Path

from PIL import Image, ImageDraw, ImageEnhance, ImageFilter, ImageOps

base_dir = Path(__file__).parent
output_dir = base_dir / "sorties"
output_dir.mkdir(exist_ok=True)


def make_sample_image():
    """Crée un paysage simple pour remplacer une vraie photo."""
    sample = Image.new("RGB", (800, 600), "lightskyblue")
    draw = ImageDraw.Draw(sample)
    draw.ellipse([580, 60, 700, 180], fill="gold")
    draw.polygon([(0, 450), (250, 200), (500, 450)], fill="slategray")
    draw.polygon([(300, 450), (550, 240), (800, 450)], fill="dimgray")
    draw.polygon([(190, 260), (250, 200), (310, 260)], fill="white")
    draw.rectangle([0, 450, 800, 600], fill="seagreen")
    return sample


# --- 1. Ouvrir une image ----------------------------------------------------------------------------
photo_path = base_dir / "photo.jpg"
if photo_path.exists():
    photo = Image.open(photo_path).convert("RGB")
    print(f"Photo ouverte : {photo.size}")
else:
    photo = make_sample_image()
    print("Pas de photo.jpg : utilisation d'une image d'exemple")

photo.save(output_dir / "05_original.png")

# --- 2. Redimensionner ----------------------------------------------------------------------------------
small = photo.resize((400, 300))                  # taille exacte (peut déformer)
small.save(output_dir / "05_petite.png")

thumb = photo.copy()
thumb.thumbnail((200, 200))                       # garde les proportions, modifie l'image elle-même
thumb.save(output_dir / "05_miniature.png")
print(f"Miniature : {thumb.size}")

# --- 3. Rogner (crop) : garder une zone [gauche, haut, droite, bas] ------------------------------------------
w, h = photo.size
center_crop = photo.crop((w // 4, h // 4, 3 * w // 4, 3 * h // 4))
center_crop.save(output_dir / "05_rognee.png")

# --- 4. Tourner et retourner ---------------------------------------------------------------------------------------
photo.rotate(45, expand=True, fillcolor="white").save(output_dir / "05_rotation.png")
ImageOps.mirror(photo).save(output_dir / "05_miroir.png")        # gauche <-> droite
ImageOps.flip(photo).save(output_dir / "05_retournee.png")       # haut <-> bas

# --- 5. Couleurs ----------------------------------------------------------------------------------------------------
ImageOps.grayscale(photo).save(output_dir / "05_noir_et_blanc.png")
ImageOps.invert(photo).save(output_dir / "05_negatif.png")
ImageOps.posterize(photo, 2).save(output_dir / "05_posterisee.png")

# Luminosité, contraste, saturation : 1.0 = inchangé
ImageEnhance.Brightness(photo).enhance(1.5).save(output_dir / "05_plus_lumineuse.png")
ImageEnhance.Contrast(photo).enhance(2.0).save(output_dir / "05_plus_contrastee.png")
ImageEnhance.Color(photo).enhance(0.0).save(output_dir / "05_desaturee.png")

# --- 6. Filtres ----------------------------------------------------------------------------------------------------------
photo.filter(ImageFilter.GaussianBlur(8)).save(output_dir / "05_flou.png")
photo.filter(ImageFilter.CONTOUR).save(output_dir / "05_contours.png")
photo.filter(ImageFilter.EMBOSS).save(output_dir / "05_relief.png")

# --- 7. Ajouter un cadre --------------------------------------------------------------------------------------------------
framed = ImageOps.expand(photo, border=30, fill="white")
framed = ImageOps.expand(framed, border=3, fill="black")
framed.save(output_dir / "05_cadre.png")

# --- 8. Coller une image dans une autre (paste) --------------------------------------------------------------------------------
# Planche avec 3 versions côte à côte
versions = [
    thumb,
    ImageOps.grayscale(thumb).convert("RGB"),
    ImageOps.invert(thumb),
]
margin = 10
sheet = Image.new(
    "RGB",
    (len(versions) * (thumb.width + margin) + margin, thumb.height + 2 * margin),
    "white",
)
for i, version in enumerate(versions):
    sheet.paste(version, (margin + i * (thumb.width + margin), margin))
sheet.save(output_dir / "05_planche.png")

print("Images créées dans sorties/ (fichiers 05_*)")
