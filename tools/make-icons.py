"""Draws the app icons into ../icons. Run: python3 tools/make-icons.py (needs Pillow).
A flat, emoji-style thought bubble with a microphone in it: 'say what's on your mind'."""
from pathlib import Path
from PIL import Image, ImageDraw

OUT = Path(__file__).resolve().parent.parent / "icons"
BG = (21, 19, 16)          # dark brown page background
ACCENT = (255, 148, 51)    # the apps' orange (dark-mode shade)
CREAM = (240, 235, 227)
INK = (30, 27, 24)


def draw(size: int) -> Image.Image:
    s = 1024  # draw large, then shrink for smooth edges
    img = Image.new("RGB", (s, s), BG)
    d = ImageDraw.Draw(img)

    def circle(cx, cy, r, fill):
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=fill)

    # The thought cloud: overlapping circles, kept inside the safe zone iOS/Android won't crop
    for cx, cy, r in [(370, 470, 150), (520, 380, 175), (670, 460, 150), (440, 590, 135), (610, 590, 140), (520, 520, 170)]:
        circle(cx, cy, r, CREAM)
    # Little trailing bubbles
    circle(330, 770, 48, CREAM)
    circle(255, 845, 28, CREAM)
    # A microphone in the middle
    cx = 520
    d.rounded_rectangle([cx - 62, 330, cx + 62, 560], radius=62, fill=ACCENT)
    d.arc([cx - 112, 400, cx + 112, 630], start=0, end=180, fill=INK, width=24)
    for x in (cx - 112 + 12, cx + 112 - 12):  # round the ends of the cradle
        circle(x, 515, 12, INK)
    d.line([cx, 628, cx, 685], fill=INK, width=24)
    d.rounded_rectangle([cx - 70, 675, cx + 70, 699], radius=12, fill=INK)
    return img.resize((size, size), Image.LANCZOS)


OUT.mkdir(exist_ok=True)
for name, size in [("icon-192.png", 192), ("icon-512.png", 512), ("apple-touch-icon.png", 180)]:
    draw(size).save(OUT / name, optimize=True)
    print("wrote", OUT / name)
