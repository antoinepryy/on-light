"""
Exercices - images
==================

Complète chaque fonction à la place de `pass`. Chaque fonction doit RENVOYER une image (return).
Puis lance :
    python3 exercices.py

Le programme vérifie tes images et les enregistre dans exercices/resultats/ pour que tu puisses les regarder.
Les solutions sont dans solutions.py.
"""

from PIL import Image, ImageDraw, ImageOps


def french_flag():
    """
    Drapeau français de 300 x 200 pixels :
    3 bandes verticales de même largeur, bleu (0, 85, 164), blanc (255, 255, 255), rouge (239, 65, 53).
    """
    pass


def centered_square():
    """
    Image blanche de 200 x 200 avec un carré noir de 100 x 100 au centre.
    """
    pass


def horizontal_stripes(count):
    """
    Image de 200 x 200, avec `count` bandes horizontales de même hauteur,
    alternant noir (en haut) et blanc.
    Indice : hauteur d'une bande = 200 // count
    """
    pass


def vertical_gradient():
    """
    Image de 100 x 256 : chaque ligne y a la couleur (y, y, y).
    Noir en haut, blanc en bas.
    """
    pass


def to_black_and_white(img, threshold=128):
    """
    Renvoie une copie de img (RGB) où chaque pixel devient
    noir (0, 0, 0) si la moyenne de ses 3 composantes est < threshold, sinon blanc.
    """
    pass


def add_border(img, thickness, color):
    """Renvoie l'image entourée d'un cadre de `thickness` pixels de la couleur `color`."""
    pass


# ------------------------------------------------------------------------------------------------
# Vérification automatique (ne pas modifier)
# ------------------------------------------------------------------------------------------------

def run_checks(module):
    from pathlib import Path

    results_dir = Path(__file__).parent / "resultats"
    results_dir.mkdir(exist_ok=True)

    sample = Image.new("RGB", (4, 1))
    for i, color in enumerate([(10, 10, 10), (200, 200, 200), (100, 150, 140), (130, 120, 110)]):
        sample.putpixel((i, 0), color)

    tests = [
        ("french_flag", (), (300, 200), [((10, 100), (0, 85, 164)), ((150, 100), (255, 255, 255)), ((290, 100), (239, 65, 53))]),
        ("centered_square", (), (200, 200), [((100, 100), (0, 0, 0)), ((51, 51), (0, 0, 0)), ((45, 100), (255, 255, 255)), ((155, 100), (255, 255, 255))]),
        ("horizontal_stripes", (4,), (200, 200), [((10, 10), (0, 0, 0)), ((10, 60), (255, 255, 255)), ((10, 110), (0, 0, 0)), ((10, 190), (255, 255, 255))]),
        ("vertical_gradient", (), (100, 256), [((50, 0), (0, 0, 0)), ((50, 128), (128, 128, 128)), ((50, 255), (255, 255, 255))]),
        ("to_black_and_white", (sample,), (4, 1), [((0, 0), (0, 0, 0)), ((1, 0), (255, 255, 255)), ((2, 0), (255, 255, 255)), ((3, 0), (0, 0, 0))]),
        ("add_border", (Image.new("RGB", (50, 30), "white"), 5, (255, 0, 0)), (60, 40), [((0, 0), (255, 0, 0)), ((4, 20), (255, 0, 0)), ((30, 20), (255, 255, 255))]),
    ]

    passed = 0
    for name, args, expected_size, expected_pixels in tests:
        label = f"{name}{args if args and not isinstance(args[0], Image.Image) else '()'}"
        try:
            img = getattr(module, name)(*args)
        except Exception as error:
            print(f"  [ERREUR] {label} -> {type(error).__name__}: {error}")
            continue
        if not isinstance(img, Image.Image):
            print(f"  [FAUX]   {label} doit renvoyer une image (as-tu oublié return ?)")
            continue

        img = img.convert("RGB")
        img.save(results_dir / f"{name}.png")
        errors = []
        if img.size != expected_size:
            errors.append(f"taille {img.size}, attendu {expected_size}")
        else:
            for position, color in expected_pixels:
                actual = img.getpixel(position)
                if actual != color:
                    errors.append(f"pixel {position} = {actual}, attendu {color}")
        if errors:
            print(f"  [FAUX]   {label} : {errors[0]}")
        else:
            print(f"  [OK]     {label}")
            passed += 1

    print(f"\nScore : {passed}/{len(tests)}  (images dans exercices/resultats/)")


if __name__ == "__main__":
    import sys
    run_checks(sys.modules[__name__])
