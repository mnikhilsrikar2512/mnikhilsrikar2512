"""Slice the Nikhil & fox (Byte) character sheets into WebP sprites.

Usage: python3 scripts/slice_sprites.py  (needs Pillow)
Reads docs/assets/nikhil-fox-sheet.png (4x3 poses) and docs/assets/fox-faces-sheet.png
(4x2 expressions), writes docs/assets/sprites/*.webp. Pose backgrounds are removed by
flood-filling from the crop edges; the alpha edge is feathered.
"""
from pathlib import Path
from PIL import Image, ImageChops, ImageDraw, ImageFilter

ROOT = Path(__file__).resolve().parents[1]
SHEET = ROOT / "docs/assets/nikhil-fox-sheet.png"
OUT = ROOT / "docs/assets/sprites"
# Boxes in a 2000-px-wide reference frame (scaled to the real sheet size).
CELLS = {
    "wave": (40, 20, 560, 500), "think": (560, 20, 1060, 500), "shield": (1060, 20, 1500, 500), "run": (1500, 20, 1995, 500),
    "type": (40, 510, 560, 1000), "plan": (560, 510, 1060, 1000), "thumbs": (1060, 510, 1530, 1000), "clap": (1530, 510, 1995, 1000),
    "point": (40, 1010, 570, 1490), "walk": (570, 1010, 1095, 1490), "front": (1095, 1010, 1520, 1490), "bow": (1520, 1010, 1995, 1490),
}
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
    alpha = mask.point(lambda v: 0 if v == 128 else 255).filter(ImageFilter.MinFilter(3)).filter(ImageFilter.GaussianBlur(1.5))
    out = crop.convert("RGBA")
    out.putalpha(alpha)
    return out.crop(alpha.getbbox())


FACES = ROOT / "docs/assets/fox-faces-sheet.png"
# head-and-shoulders crops (2000-px frame); they keep the navy background (shown in a round badge)
FACE_CELLS = {"happy": (90, 15, 370, 315), "curious": (610, 15, 890, 315), "focused": (1020, 50, 1300, 350), "excited": (1520, 15, 1800, 315),
              "thinking": (100, 570, 380, 870), "surprised": (630, 570, 910, 870), "proud": (1110, 570, 1390, 870), "wink": (1630, 570, 1910, 870)}


def faces():
    img = Image.open(FACES).convert("RGB")
    s = img.width / 2000
    for name, box in FACE_CELLS.items():
        f = img.crop(tuple(int(v * s) for v in box))
        f.thumbnail((240, 260))
        f.save(OUT / f"byte-{name}.webp", quality=80, method=6)
        print(f"byte-{name:16s} {f.size}")


def main():
    img = Image.open(SHEET).convert("RGB")
    s = img.width / 2000
    # paint over the generator's grey sparkle watermark (bottom-right) with background
    bg, px = img.getpixel((5, 5)), img.load()
    for y in range(int(1355 * s), img.height):
        for x in range(int(1865 * s), img.width):
            r, g, b = px[x, y]
            if max(r, g, b) - min(r, g, b) < 30:
                px[x, y] = bg
    OUT.mkdir(parents=True, exist_ok=True)
    for name, box in CELLS.items():
        sprite = cut(img, tuple(int(v * s) for v in box))
        sprite.thumbnail((600, 640))
        sprite.save(OUT / f"{name}.webp", quality=80, method=6)
        print(f"{name:22s} {sprite.size}")
    faces()


if __name__ == "__main__":
    main()
