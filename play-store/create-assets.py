from pathlib import Path
import subprocess
import shutil
import os

from PIL import Image, ImageDraw, ImageFont, ImageFilter

ROOT = Path(__file__).resolve().parents[1]
OUT = Path(__file__).resolve().parent
CARD_DIR = ROOT / "app/src/main/assets/cards"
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


def cover(path: Path, size: tuple[int, int]) -> Image.Image:
    image = Image.open(path).convert("RGB")
    width, height = size
    scale = max(width / image.width, height / image.height)
    image = image.resize((round(image.width * scale), round(image.height * scale)), Image.Resampling.LANCZOS)
    left = (image.width - width) // 2
    top = (image.height - height) // 2
    return image.crop((left, top, left + width, top + height)).convert("RGBA")


def paste_card(canvas: Image.Image, card_id: str, center: tuple[int, int], width: int, angle: float,
               shadow_alpha: int = 120, blur: int = 20, shadow_y: int = 12) -> None:
    card = Image.open(CARD_DIR / f"{card_id}.png").convert("RGBA")
    height = round(width * card.height / card.width)
    card = card.resize((width, height), Image.Resampling.LANCZOS)
    card = card.rotate(angle, resample=Image.Resampling.BICUBIC, expand=True)
    x = round(center[0] - card.width / 2)
    y = round(center[1] - card.height / 2)
    shadow = Image.new("RGBA", card.size, (0, 0, 0, 0))
    shadow.putalpha(card.getchannel("A").point(lambda alpha: round(alpha * shadow_alpha / 255)))
    shadow = shadow.filter(ImageFilter.GaussianBlur(blur))
    canvas.alpha_composite(shadow, (x, y + shadow_y))
    canvas.alpha_composite(card, (x, y))


def make_icon() -> None:
    image = cover(OUT / "assets/icon-felt.jpg", (1024, 1024))
    draw = ImageDraw.Draw(image, "RGBA")
    draw.ellipse((70, 70, 954, 954), outline=(216, 184, 111, 170), width=7)
    paste_card(image, "coppe-1", (338, 537), 350, 15)
    paste_card(image, "spade-1", (686, 537), 350, -15)
    paste_card(image, "denari-7", (512, 519), 390, 0, shadow_alpha=135, blur=22, shadow_y=12)
    image.convert("RGB").resize((512, 512), Image.Resampling.LANCZOS).save(OUT / "icon-512.png", optimize=True)


def make_feature() -> None:
    image = cover(OUT / "assets/feature-felt.jpg", (2048, 1000))
    paste_card(image, "coppe-1", (329, 512), 425, 14, shadow_alpha=125, blur=24, shadow_y=14)
    paste_card(image, "spade-1", (801, 512), 425, -14, shadow_alpha=125, blur=24, shadow_y=14)
    paste_card(image, "denari-7", (563, 496), 455, 0, shadow_alpha=155, blur=28, shadow_y=16)
    veil = Image.new("RGBA", image.size, (0, 0, 0, 0))
    veil_draw = ImageDraw.Draw(veil)
    for x in range(500):
        alpha = round(8 + 30 * x / 499)
        veil_draw.line((1110 + x, 0, 1110 + x, 1000), fill=(5, 25, 18, alpha), width=1)
    image = Image.alpha_composite(image, veil)
    draw = ImageDraw.Draw(image, "RGBA")
    draw.line((1165, 146, 1165, 846), fill=(220, 187, 115, 225), width=4)
    draw.text((1230, 190), "JD", font=font("DejaVuSans-Bold", 46), fill=(*PAPER, 255))
    draw.text((1225, 235), "Scopa", font=font("LiberationSerif-Italic", 145), fill=(*PAPER, 255))
    draw.line((1232, 420, 1870, 420), fill=(220, 187, 115, 210), width=3)
    draw.text((1232, 471), "LA SCOPA CLASSICA", font=font("DejaVuSans-Bold", 34), fill=(229, 196, 122, 255))
    draw.text((1232, 570), "Sfida il computer.", font=font("DejaVuSans", 53), fill=(*PAPER, 255))
    draw.text((1232, 690), "40 CARTE  ·  PARTITE IMMEDIATE", font=font("DejaVuSans-Bold", 25), fill=(223, 226, 210, 245))
    image = image.convert("RGB").resize((1024, 500), Image.Resampling.LANCZOS)
    image.save(OUT / "feature-graphic-1024x500.png", optimize=True)
    image.save(OUT / "feature-graphic-1024x500.jpg", quality=94, optimize=True, progressive=True)


def make_screenshots() -> None:
    screenshots = OUT / "screenshots"
    screenshots.mkdir(parents=True, exist_ok=True)
    chromium = os.environ.get("CHROME_BIN") or next((shutil.which(name) for name in ("chromium", "chromium-browser", "google-chrome", "google-chrome-stable", "chrome") if shutil.which(name)), None)
    if not chromium:
        raise RuntimeError("Chrome or Chromium is required to capture the Play listing screens.")
    html = (ROOT / "app/src/main/assets/index.html").resolve().as_uri()
    for name, query in [("01-home", ""), ("02-gameplay", "?preview=game"), ("03-rules", "?preview=rules"), ("04-new-game", "?preview=setup")]:
        destination = screenshots / f"{name}-1080x1920.png"
        try:
            subprocess.run([
                chromium, "--headless=new", "--disable-dev-shm-usage", "--no-sandbox", "--disable-gpu",
                "--hide-scrollbars", "--incognito", "--force-device-scale-factor=3", "--window-size=360,640",
                f"--screenshot={destination}", f"{html}{query}",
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
        icon.resize((size, size), Image.Resampling.LANCZOS).save(destination, optimize=True)
    make_screenshots()
