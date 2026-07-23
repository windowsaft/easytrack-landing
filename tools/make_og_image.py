"""Renders the 1200x630 social-share (Open Graph) card into assets/og-image.png.

Brand: deep-green gradient, the lime ring mark, wordmark + headline. Run with:
    python tools/make_og_image.py
Uses Pillow and Windows system fonts; falls back to the PIL default font.
"""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

W, H = 1200, 630
GREEN = (14, 59, 35)
GREEN2 = (18, 96, 58)
LIME = (182, 232, 79)
ON_DARK = (242, 245, 240)
MUTED = (168, 190, 175)

OUT = Path(__file__).resolve().parent.parent / "assets" / "og-image.png"


def font(paths, size):
    for p in paths:
        try:
            return ImageFont.truetype(p, size)
        except OSError:
            continue
    return ImageFont.load_default()


BOLD = ["C:/Windows/Fonts/segoeuib.ttf", "C:/Windows/Fonts/arialbd.ttf"]
SEMI = ["C:/Windows/Fonts/seguisb.ttf", "C:/Windows/Fonts/segoeui.ttf",
        "C:/Windows/Fonts/arial.ttf"]

img = Image.new("RGB", (W, H), GREEN)

# Vertical gradient GREEN2 -> GREEN.
top = Image.new("RGB", (1, H))
for y in range(H):
    t = y / (H - 1)
    top.putpixel((0, y), tuple(round(a + (b - a) * t) for a, b in zip(GREEN2, GREEN)))
img = top.resize((W, H))

d = ImageDraw.Draw(img)

# --- Logo lockup (top-left) ---
pad = 90
mark = 64
d.rounded_rectangle([pad, pad, pad + mark, pad + mark], radius=18, fill=LIME)
cx, cy, r, sw = pad + mark / 2, pad + mark / 2, 15, 8
d.ellipse([cx - r, cy - r, cx + r, cy + r], outline=GREEN, width=sw)
d.text((pad + mark + 22, pad + mark / 2), "EasyTrack", font=font(BOLD, 40),
       fill=ON_DARK, anchor="lm")

# --- Headline ---
hl = font(BOLD, 92)
d.text((pad, 300), "Count calories,", font=hl, fill=ON_DARK, anchor="lm")
line2_a = "not your "
line2_b = "worries."
d.text((pad, 405), line2_a, font=hl, fill=ON_DARK, anchor="lm")
w_a = d.textlength(line2_a, font=hl)
d.text((pad + w_a, 405), line2_b, font=hl, fill=LIME, anchor="lm")

# --- Sub line ---
d.text((pad, 510), "The private calorie tracker  ·  iOS & Android",
       font=font(SEMI, 32), fill=MUTED, anchor="lm")

OUT.parent.mkdir(parents=True, exist_ok=True)
img.save(OUT, "PNG")
print("wrote", OUT)
