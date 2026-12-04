"""Compose the 1280x420 GitHub profile banner (assets/readme-banner.webp).

Usage: python3 scripts/make_readme_banner.py  (needs Pillow; run slice_sprites.py first)
Dark navy gradient, faint architecture grid, blue/violet rim light, Nikhil & Byte
waving (duo_01) on the right, name and tagline on the left.
"""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFilter, ImageFont

ROOT = Path(__file__).resolve().parents[1]
W, H = 1280, 420
FONTS = Path("/usr/share/fonts/opentype/inter")  # Inter; falls back to Pillow's default font


def font(name, size):
    try:
        return ImageFont.truetype(str(FONTS / name), size)
    except OSError:
        return ImageFont.load_default(size)


def main():
    img = Image.new("RGB", (W, H))
    px = img.load()
    for y in range(H):  # vertical gradient #0d1117 -> #121826
        t = y / H
        c = tuple(int(a + (b - a) * t) for a, b in zip((13, 17, 23), (18, 24, 38)))
        for x in range(W):
            px[x, y] = c
    grid = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    g = ImageDraw.Draw(grid)
    for x in range(0, W, 40):
        g.line([(x, 0), (x, H)], fill=(88, 166, 255, 14))
    for y in range(0, H, 40):
        g.line([(0, y), (W, y)], fill=(88, 166, 255, 14))
    for (x, y) in [(520, 40), (360, 380), (600, 120), (760, 320)]:  # a few "nodes"
        g.ellipse([x - 3, y - 3, x + 3, y + 3], fill=(163, 113, 247, 90))
    img.paste(grid, (0, 0), grid)
    glow = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(glow)
    d.ellipse([820, -60, 1240, 360], fill=(31, 111, 235, 95))
    d.ellipse([980, 140, 1360, 520], fill=(163, 113, 247, 90))
    d.ellipse([-200, 240, 420, 640], fill=(163, 113, 247, 40))
    glow = glow.filter(ImageFilter.GaussianBlur(90))
    img.paste(glow, (0, 0), glow)
    duo = Image.open(ROOT / "docs/assets/sprites/duo_01.webp").convert("RGBA")
    duo.thumbnail((440, 390))
    shadow = Image.new("RGBA", duo.size, (0, 0, 0, 0))
    shadow.putalpha(duo.getchannel("A").point(lambda a: a * 0.55))
    shadow = shadow.filter(ImageFilter.GaussianBlur(14))
    x0 = W - duo.width - 70
    img.paste(shadow, (x0 + 10, H - duo.height + 6), shadow)
    img.paste(duo, (x0, H - duo.height), duo)
    t = ImageDraw.Draw(img)
    t.text((72, 96), "PORTFOLIO  ·  THE PRODUCTION CUT", font=font("Inter-Medium.otf", 15), fill=(255, 122, 61))
    t.text((68, 124), "Nikhil Srikar", font=font("Inter-ExtraBold.otf", 92), fill=(230, 237, 243))
    t.text((72, 238), "I turn AI ideas into production backends", font=font("Inter-Medium.otf", 30), fill=(201, 209, 217))
    t.text((72, 300), "FastAPI  ·  RAG  ·  Human-in-the-loop AI agents", font=font("Inter-Regular.otf", 19), fill=(139, 148, 158))
    t.rounded_rectangle([72, 70, 72 + 60, 74], radius=2, fill=(31, 111, 235))
    out = ROOT / "assets/readme-banner.webp"
    img.save(out, quality=86, method=6)
    print(out, out.stat().st_size // 1024, "KB")


if __name__ == "__main__":
    main()
