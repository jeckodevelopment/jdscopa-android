from pathlib import Path
import subprocess
import shutil
import os

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[1]
OUT = Path(__file__).resolve().parent
GREEN = (28, 80, 64)
GOLD = (223, 197, 140)
PAPER = (243, 240, 231)


def font(name: str, size: int) -> ImageFont.FreeTypeFont:
    paths = [
        f"/usr/share/fonts/truetype/liberation2/{name}.ttf",
        f"/usr/share/fonts/truetype/dejavu/{name}.ttf",
    ]
    for path in paths:
        if Path(path).exists():
            return ImageFont.truetype(path, size)
    return ImageFont.load_default(size=size)


def make_icon() -> None:
    image = Image.new("RGBA", (512, 512), GREEN)
    draw = ImageDraw.Draw(image)
    draw.ellipse((54, 54, 458, 458), outline=GOLD, width=8)
    typeface = font("LiberationSerif-Italic", 216)
    bounds = draw.textbbox((0, 0), "JD", font=typeface)
    draw.text(((512 - (bounds[2] - bounds[0])) / 2, 119 - bounds[1]), "JD", fill=PAPER, font=typeface)
    image.save(OUT / "icon-512.png")


def make_feature() -> None:
    width, height = 1024, 500
    image = Image.new("RGB", (width, height))
    pixels = image.load()
    for y in range(height):
        for x in range(width):
            t = (x / width * 0.53 + y / height * 0.47)
            pixels[x, y] = tuple(round(GREEN[c] * (1 - 0.2 * t) + (14, 56, 45)[c] * 0.2 * t) for c in range(3))

    cards = ["denari-7", "coppe-1", "spade-10", "bastoni-7"]
    angles = [-15, -5, 6, 16]
    positions = [(66, 122), (132, 104), (204, 104), (274, 122)]
    for card_id, angle, (x, y) in zip(cards, angles, positions):
        card = Image.open(ROOT / "app/src/main/assets/cards" / f"{card_id}.png").convert("RGBA")
        card.thumbnail((150, 236), Image.Resampling.LANCZOS)
        card = card.rotate(angle, resample=Image.Resampling.BICUBIC, expand=True)
        image.paste(card, (x, y), card)

    draw = ImageDraw.Draw(image)
    draw.rounded_rectangle((514, 85, 516, 415), radius=1, fill=GOLD)
    heading = font("LiberationSerif-Regular", 78)
    italic = font("LiberationSerif-Italic", 35)
    small = font("DejaVuSans-Bold", 15)
    draw.text((560, 128), "JD SCOPA", fill=PAPER, font=heading)
    draw.text((563, 239), "Una bella mano", fill=GOLD, font=italic)
    draw.text((565, 318), "SCOPA CLASSICA · 1 CONTRO 1", fill=(209, 219, 196), font=small)
    draw.text((565, 358), "Quaranta carte. Una bella partita.", fill=(209, 219, 196), font=small)
    image.save(OUT / "feature-graphic-1024x500.jpg", quality=90, optimize=True, progressive=True)


def make_screenshots() -> None:
    screenshots = OUT / "screenshots"
    screenshots.mkdir(parents=True, exist_ok=True)
    chromium = os.environ.get("CHROME_BIN") or next((shutil.which(name) for name in ("chromium", "chromium-browser", "google-chrome", "google-chrome-stable", "chrome") if shutil.which(name)), None)
    if not chromium:
        raise RuntimeError("Chrome or Chromium is required to capture the Play listing screens.")
    html = (ROOT / "app/src/main/assets/index.html").resolve().as_uri()
    for name, query in [("01-home", ""), ("02-gameplay", "?preview=game")]:
        destination = screenshots / f"{name}-1080x1920.png"
        try:
            subprocess.run([
                chromium,
                "--headless=new",
                "--disable-dev-shm-usage",
                "--no-sandbox",
                "--disable-gpu",
                "--hide-scrollbars",
                "--force-device-scale-factor=1",
                "--window-size=1080,1920",
                f"--screenshot={destination}",
                f"{html}{query}",
            ], check=True)
        except (OSError, subprocess.CalledProcessError):
            print("A Chromium browser is required to capture the Play listing screens.")
            return


if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    make_icon()
    make_feature()
    icon = Image.open(OUT / "icon-512.png").convert("RGBA")
    for density, size in [("mdpi", 48), ("hdpi", 72), ("xhdpi", 96), ("xxhdpi", 144), ("xxxhdpi", 192)]:
        destination = ROOT / "app/src/main/res" / f"mipmap-{density}" / "ic_launcher.png"
        destination.parent.mkdir(parents=True, exist_ok=True)
        icon.resize((size, size), Image.Resampling.LANCZOS).save(destination)
    make_screenshots()
