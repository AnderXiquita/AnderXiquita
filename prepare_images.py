from pathlib import Path
from PIL import Image, ImageDraw, ImageChops

ASSETS = Path("assets")
SCALE = 4  # se dibuja 4x más grande y se reduce, para que la curva no salga dentada


def round_corners(img, radius):
    img = img.convert("RGBA")
    w, h = img.size
    mask = Image.new("L", (w * SCALE, h * SCALE), 0)
    ImageDraw.Draw(mask).rounded_rectangle(
        [0, 0, w * SCALE - 1, h * SCALE - 1], radius=radius * SCALE, fill=255
    )
    mask = mask.resize((w, h), Image.LANCZOS)
    img.putalpha(ImageChops.multiply(img.getchannel("A"), mask))
    return img


banner = Image.open(ASSETS / "banner.jpg")
cat = Image.open(ASSETS / "cat.jpg")

round_corners(banner, int(banner.width * 0.012)).save(ASSETS / "banner-rounded.png")
round_corners(cat, int(cat.width * 0.04)).save(ASSETS / "cat-rounded.png")

# Franja de cierre. BAND_Y elige qué parte del banner usar: 0 = arriba, 1 = abajo
BAND_Y = 0.5
strip_h = max(banner.width // 70, 8)
top = int((banner.height - strip_h) * BAND_Y)
strip = banner.crop((0, top, banner.width, top + strip_h))
round_corners(strip, strip_h // 3).save(ASSETS / "divider.png")

print("Listo: banner-rounded.png, cat-rounded.png, divider.png")