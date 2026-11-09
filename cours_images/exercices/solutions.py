"""
Solutions des exercices - images
================================

Lancer : python3 solutions.py
"""

import sys

from PIL import Image, ImageDraw, ImageOps

from exercices import run_checks


def french_flag():
    img = Image.new("RGB", (300, 200))
    draw = ImageDraw.Draw(img)
    draw.rectangle([0, 0, 99, 199], fill=(0, 85, 164))
    draw.rectangle([100, 0, 199, 199], fill=(255, 255, 255))
    draw.rectangle([200, 0, 299, 199], fill=(239, 65, 53))
    return img


def centered_square():
    img = Image.new("RGB", (200, 200), "white")
    draw = ImageDraw.Draw(img)
    draw.rectangle([50, 50, 149, 149], fill="black")
    return img


def horizontal_stripes(count):
    img = Image.new("RGB", (200, 200), "white")
    draw = ImageDraw.Draw(img)
    stripe_height = 200 // count
    for i in range(count):
        if i % 2 == 0:
            y = i * stripe_height
            draw.rectangle([0, y, 199, y + stripe_height - 1], fill="black")
    return img


def vertical_gradient():
    img = Image.new("RGB", (100, 256))
    draw = ImageDraw.Draw(img)
    for y in range(256):
        draw.line([(0, y), (99, y)], fill=(y, y, y))
    return img


def to_black_and_white(img, threshold=128):
    result = img.copy()
    for x in range(img.width):
        for y in range(img.height):
            r, g, b = img.getpixel((x, y))
            if (r + g + b) / 3 < threshold:
                result.putpixel((x, y), (0, 0, 0))
            else:
                result.putpixel((x, y), (255, 255, 255))
    return result


def add_border(img, thickness, color):
    return ImageOps.expand(img, border=thickness, fill=color)


if __name__ == "__main__":
    run_checks(sys.modules[__name__])
