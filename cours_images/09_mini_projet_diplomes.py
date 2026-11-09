"""
Leçon 9 : mini-projet - générer des diplômes automatiquement
============================================================

À partir d'une liste d'élèves (liste de dictionnaires), le programme crée
un diplôme par élève, puis une planche qui les regroupe tous.

Réunit : listes, dictionnaires, boucles, conditions, fonctions, dessin, texte.
"""

from datetime import date
from pathlib import Path

from PIL import Image, ImageDraw

from fonts import get_font

output_dir = Path(__file__).parent / "sorties" / "diplomes"
output_dir.mkdir(parents=True, exist_ok=True)

WIDTH, HEIGHT = 1200, 850

students = [
    {"name": "Alice Martin", "grade": 17.5},
    {"name": "Bob Durand", "grade": 11},
    {"name": "Chloé Bernard", "grade": 14.25},
    {"name": "David Petit", "grade": 8},
]


def get_mention(grade):
    if grade >= 16:
        return "Très bien", "#c9a227"      # or
    if grade >= 14:
        return "Bien", "#8e9aa6"           # argent
    if grade >= 10:
        return "Passable", "#b87333"       # bronze
    return None, None


def draw_seal(draw, center_x, center_y, color):
    """Dessine un sceau : cercle entouré de petits pics."""
    draw.regular_polygon((center_x, center_y, 85), n_sides=24, rotation=7.5, fill=color)
    draw.ellipse([center_x - 70, center_y - 70, center_x + 70, center_y + 70], fill=color, outline="white", width=4)


def make_diploma(student):
    mention, color = get_mention(student["grade"])

    img = Image.new("RGB", (WIDTH, HEIGHT), "#fdf8ec")
    draw = ImageDraw.Draw(img)

    # Double bordure
    draw.rectangle([25, 25, WIDTH - 25, HEIGHT - 25], outline="#2c3e50", width=8)
    draw.rectangle([45, 45, WIDTH - 45, HEIGHT - 45], outline=color, width=3)

    center_x = WIDTH // 2
    draw.text((center_x, 150), "DIPLÔME", fill="#2c3e50", font=get_font(90, bold=True), anchor="mm")
    draw.text((center_x, 230), "Cours de Python pour débutants", fill="gray", font=get_font(34), anchor="mm")

    draw.text((center_x, 330), "décerné à", fill="#2c3e50", font=get_font(32), anchor="mm")
    draw.text((center_x, 410), student["name"], fill="black", font=get_font(72, bold=True), anchor="mm")
    draw.line([(center_x - 350, 460), (center_x + 350, 460)], fill=color, width=3)

    details = f"avec la note de {student['grade']:g}/20 - mention {mention}"
    draw.text((center_x, 530), details, fill="#2c3e50", font=get_font(36), anchor="mm")

    today = date.today().strftime("%d/%m/%Y")
    draw.text((150, 720), f"Le {today}", fill="gray", font=get_font(28), anchor="lm")

    draw_seal(draw, WIDTH - 220, 690, color)
    draw.text((WIDTH - 220, 690), mention, fill="white", font=get_font(26), anchor="mm")

    return img


def make_contact_sheet(images, columns=2, scale=0.3):
    """Assemble des miniatures en grille."""
    thumb_w, thumb_h = int(WIDTH * scale), int(HEIGHT * scale)
    margin = 20
    rows = (len(images) + columns - 1) // columns       # division arrondie au supérieur
    sheet = Image.new("RGB", (columns * (thumb_w + margin) + margin, rows * (thumb_h + margin) + margin), "#34495e")

    for i, img in enumerate(images):
        row, col = divmod(i, columns)
        thumb = img.resize((thumb_w, thumb_h))
        sheet.paste(thumb, (margin + col * (thumb_w + margin), margin + row * (thumb_h + margin)))
    return sheet


def main():
    diplomas = []
    for student in students:
        mention, _ = get_mention(student["grade"])
        if mention is None:
            print(f"{student['name']} : note {student['grade']}/20, pas de diplôme")
            continue

        diploma = make_diploma(student)
        filename = student["name"].lower().replace(" ", "_") + ".png"
        diploma.save(output_dir / filename)
        diplomas.append(diploma)
        print(f"{student['name']} : diplôme créé ({filename})")

    if diplomas:
        make_contact_sheet(diplomas).save(output_dir / "planche.png")
        print(f"Planche de {len(diplomas)} diplômes : sorties/diplomes/planche.png")


main()
