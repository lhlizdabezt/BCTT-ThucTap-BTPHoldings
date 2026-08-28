from __future__ import annotations

import math
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont


ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "assets" / "btp-report-motion.gif"
WIDTH, HEIGHT = 980, 320
FRAMES = 28


def font(size: int, bold: bool = False) -> ImageFont.FreeTypeFont:
    candidates = [
        Path(r"C:\Windows\Fonts\arialbd.ttf" if bold else r"C:\Windows\Fonts\arial.ttf"),
        Path(r"C:\Windows\Fonts\segoeuib.ttf" if bold else r"C:\Windows\Fonts\segoeui.ttf"),
    ]
    for candidate in candidates:
        if candidate.exists():
            return ImageFont.truetype(str(candidate), size)
    return ImageFont.load_default()


TITLE = font(31, True)
SUBTITLE = font(18)
CARD_TITLE = font(21, True)
CARD_BODY = font(15)
FOOTER = font(15, True)


def mix(a: tuple[int, int, int], b: tuple[int, int, int], t: float) -> tuple[int, int, int]:
    return tuple(round(x + (y - x) * t) for x, y in zip(a, b))


def background() -> Image.Image:
    image = Image.new("RGB", (WIDTH, HEIGHT))
    pixels = image.load()
    for y in range(HEIGHT):
        for x in range(WIDTH):
            t = min(1.0, 0.64 * x / WIDTH + 0.46 * y / HEIGHT)
            pixels[x, y] = mix((8, 27, 48), (10, 111, 116), t)
    return image


BASE = background()
CARDS = [
    ("Quality control", "Inspection and verification", (80, 188, 220)),
    ("Warranty service", "Troubleshooting observations", (52, 211, 153)),
    ("Evidence archive", "Typst report and public images", (251, 191, 36)),
]


def centered(draw: ImageDraw.ImageDraw, box: tuple[int, int, int, int], text: str, face: ImageFont.FreeTypeFont, fill: str) -> None:
    left, top, right, bottom = box
    bounds = draw.textbbox((0, 0), text, font=face)
    x = left + (right - left - (bounds[2] - bounds[0])) / 2
    y = top + (bottom - top - (bounds[3] - bounds[1])) / 2 - 2
    draw.text((x, y), text, font=face, fill=fill)


def frame(index: int) -> Image.Image:
    image = BASE.copy()
    draw = ImageDraw.Draw(image)
    draw.text((42, 28), "BTP Holdings Engineering Internship", font=TITLE, fill="#ffffff")
    draw.text((44, 70), "400 hours | Quality control | Warranty service | Typst faculty report", font=SUBTITLE, fill="#dbeafe")

    for card_index, (title, body, accent) in enumerate(CARDS):
        x = 42 + card_index * 306
        pulse = 0.5 + 0.5 * math.sin(2 * math.pi * (index / FRAMES + card_index / 3))
        border = mix(accent, (255, 255, 255), 0.14 + 0.22 * pulse)
        fill = mix((12, 27, 48), accent, 0.10 + 0.05 * pulse)
        draw.rounded_rectangle((x, 118, x + 276, 238), radius=18, fill=fill, outline=border, width=3)
        centered(draw, (x + 10, 132, x + 266, 170), title, CARD_TITLE, "#ffffff")
        centered(draw, (x + 10, 178, x + 266, 214), body, CARD_BODY, "#dbeafe")

    draw.rounded_rectangle((42, 266, 938, 303), radius=13, fill="#081b30", outline="#5eead4", width=2)
    centered(draw, (42, 266, 938, 303), "January-April 2026 | Faculty report | Curated public evidence", FOOTER, "#ecfeff")
    return image.convert("P", palette=Image.Palette.ADAPTIVE, colors=128)


def main() -> None:
    OUT.parent.mkdir(parents=True, exist_ok=True)
    frames = [frame(i) for i in range(FRAMES)]
    frames[0].save(OUT, save_all=True, append_images=frames[1:], duration=90, loop=0, optimize=True, disposal=2)
    print(OUT)


if __name__ == "__main__":
    main()
