"""Renders the 1200x630 social-share (Open Graph) cards into assets/.

Brand: deep-green gradient, the lime ring mark, wordmark + headline. Produces
one card per language:
    assets/og-image.png       (English)
    assets/og-image-de.png    (German)
Run with:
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

ASSETS = Path(__file__).resolve().parent.parent / "assets"

BOLD = ["C:/Windows/Fonts/segoeuib.ttf", "C:/Windows/Fonts/arialbd.ttf"]
SEMI = ["C:/Windows/Fonts/seguisb.ttf", "C:/Windows/Fonts/segoeui.ttf",
        "C:/Windows/Fonts/arial.ttf"]

# Per-language copy. `line2` is split so the tail renders in lime.
CARDS = {
    "og-image.png": {
        "line1": "Count calories,",
        "line2_head": "not your ",
        "line2_tail": "worries.",
        "sub": "The private calorie tracker  ·  iOS & Android",
    },
    "og-image-de.png": {
        "line1": "Kalorien zählen,",
        "line2_head": "keine ",
        "line2_tail": "Sorgen.",
        "sub": "Der private Kalorienzähler  ·  iOS & Android",
    },
}


def font(paths, size):
    for p in paths:
        try:
            return ImageFont.truetype(p, size)
        except OSError:
            continue
    return ImageFont.load_default()


def render(cfg):
    # Vertical gradient GREEN2 -> GREEN.
    col = Image.new("RGB", (1, H))
    for y in range(H):
        t = y / (H - 1)
        col.putpixel((0, y), tuple(round(a + (b - a) * t) for a, b in zip(GREEN2, GREEN)))
    img = col.resize((W, H))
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
    d.text((pad, 300), cfg["line1"], font=hl, fill=ON_DARK, anchor="lm")
    d.text((pad, 405), cfg["line2_head"], font=hl, fill=ON_DARK, anchor="lm")
    w_head = d.textlength(cfg["line2_head"], font=hl)
    d.text((pad + w_head, 405), cfg["line2_tail"], font=hl, fill=LIME, anchor="lm")

    # --- Sub line ---
    d.text((pad, 510), cfg["sub"], font=font(SEMI, 32), fill=MUTED, anchor="lm")
    return img


ASSETS.mkdir(parents=True, exist_ok=True)
for name, cfg in CARDS.items():
    out = ASSETS / name
    render(cfg).save(out, "PNG")
    print("wrote", out)
