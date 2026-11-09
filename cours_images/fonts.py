"""
Petit outil partagé par les leçons : trouver une police qui gère les accents.

La police intégrée à Pillow (ImageFont.load_default) n'affiche pas é, è, ô...
On essaie donc des polices courantes de Windows, macOS et Linux.
Utilisation :  from fonts import get_font  puis  font = get_font(40)
"""

from PIL import ImageFont

REGULAR_FONTS = ["arial.ttf", "Arial.ttf", "DejaVuSans.ttf", "LiberationSans-Regular.ttf", "Helvetica.ttc"]
BOLD_FONTS = ["arialbd.ttf", "Arial Bold.ttf", "DejaVuSans-Bold.ttf", "LiberationSans-Bold.ttf"]


def get_font(size, bold=False):
    candidates = (BOLD_FONTS if bold else []) + REGULAR_FONTS
    for name in candidates:
        try:
            return ImageFont.truetype(name, size)
        except OSError:
            continue        # police absente sur cet ordinateur : on essaie la suivante
    return ImageFont.load_default(size=size)
