"""Cut the Nikhil & Byte render sheets into transparent WebP sprites.

Usage: python3 scripts/slice_sprites.py  (needs Pillow)
  docs/assets/duo-sheet.png  4x3 grid -> docs/assets/sprites/duo_01..duo_12.webp
  docs/assets/byte-sheet.png 4x2 grid -> docs/assets/sprites/byte_01..byte_08.webp
The flat #121826 background is removed by flood-filling from each crop's edges
(after closing small gaps so dark navy clothing is kept), the alpha edge is
feathered, and the generator's grey corner sparkle is painted out first.
"""
from pathlib import Path
from PIL import Image, ImageChops, ImageDraw, ImageFilter

ROOT = Path(__file__).resolve().parents[1]
ASSETS = ROOT / "docs/assets"
OUT = ASSETS / "sprites"
# Boxes in a 2000-px-wide reference frame (scaled to the real sheet size), row by row.
DUO = [(40, 20, 560, 500), (560, 20, 1060, 500), (1060, 20, 1500, 500), (1500, 20, 1995, 500),
       (40, 510, 560, 1000), (560, 510, 1060, 1000), (1060, 510, 1530, 1000), (1530, 510, 1995, 1000),
       (40, 1010, 570, 1490), (570, 1010, 1095, 1490), (1095, 1010, 1520, 1490), (1520, 1010, 1995, 1490)]
BYTE = [(10, 10, 505, 555), (505, 10, 1010, 555), (1010, 10, 1505, 555), (1505, 10, 1995, 555),
        (10, 560, 505, 1110), (505, 560, 1010, 1110), (1010, 560, 1505, 1110), (1505, 560, 1995, 1110)]
HOLE_TOL, HOLE_MIN = 2, 200  # enclosed-hole tolerance and minimum size in px
TOL = 10  # how far a pixel may differ from the background colour and still count as background


def cut(img, box):
    crop = img.crop(box)
    bg = crop.getpixel((2, 2))
    r, g, b = ImageChops.difference(crop, Image.new("RGB", crop.size, bg)).split()
    diff = ImageChops.lighter(ImageChops.lighter(r, g), b)  # max channel difference (navy hoodie vs navy bg)
    # close small gaps so the fill can't leak through dark shadows into the hoodie
    mask = diff.point(lambda v: 255 if v > TOL else 0).filter(ImageFilter.MaxFilter(9)).filter(ImageFilter.MinFilter(9))
    w, h = mask.size
    for x in range(0, w, 4):
        for y in (0, h - 1):
            if mask.getpixel((x, y)) == 0:
                ImageDraw.floodfill(mask, (x, y), 128)
    for y in range(0, h, 4):
        for x in (0, w - 1):
            if mask.getpixel((x, y)) == 0:
                ImageDraw.floodfill(mask, (x, y), 128)
    solid = mask.point(lambda v: 0 if v == 128 else 255)
    # enclosed background holes (e.g. between an arm and a tail): flat regions matching the
    # background almost exactly, too big to be shading, are cut out as well
    strict = diff.point(lambda v: 0 if v <= HOLE_TOL else 255)
    sp, mp = strict.load(), solid.load()
    for y in range(0, h, 3):
        for x in range(0, w, 3):
            if mp[x, y] == 255 and sp[x, y] == 0:
                ImageDraw.floodfill(strict, (x, y), 100)
                n = strict.histogram()[100]
                strict = strict.point(lambda v, k=(50 if n >= HOLE_MIN else 200): k if v == 100 else v)
                sp = strict.load()
    holes = strict.point(lambda v: 255 if v == 50 else 0)
    solid = ImageChops.subtract(solid, holes)
    alpha = solid.filter(ImageFilter.MinFilter(3)).filter(ImageFilter.GaussianBlur(1.5))
    out = crop.convert("RGBA")
    out.putalpha(alpha)
    return out.crop(alpha.getbbox())




def unsparkle(img, x0, y0):
    """Paint the light-grey corner sparkle (low saturation, bright) with the background colour."""
    bg, px = img.getpixel((5, 5)), img.load()
    for y in range(y0, img.height):
        for x in range(x0, img.width):
            r, g, b = px[x, y]
            if max(r, g, b) > 48 and max(r, g, b) - min(r, g, b) < 30:
                px[x, y] = bg


def sheet(name, boxes, prefix, size):
    img = Image.open(ASSETS / name).convert("RGB")
    s = img.width / 2000
    unsparkle(img, int(1860 * s), img.height - int(150 * s))
    for n, box in enumerate(boxes, 1):
        sprite = cut(img, tuple(int(v * s) for v in box))
        sprite.thumbnail(size)
        sprite.save(OUT / f"{prefix}_{n:02d}.webp", quality=82, method=6)
        print(f"{prefix}_{n:02d} {sprite.size}")


if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    sheet("duo-sheet.png", DUO, "duo", (600, 640))
    sheet("byte-sheet.png", BYTE, "byte", (300, 340))
