"""Paints the site's backgrounds and button faces, then traces them with our own converter.

    python3 design.py --engine ../..     # needs what the converter needs

The colours are sampled from the logo. A smooth painting goes in and flat colour shapes come
out, which is the look of the app's own results. Writes public/design/*.svg. Deterministic.
"""

import argparse
import io
import pathlib
import re
import sys

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

OUT = pathlib.Path(__file__).parent / "public" / "design"
INK = "#0f1526"
SOFT = "#c3c9dc"  # the theme's softest text colour (src/theme/narimato.ts)
# Every button colour keeps white text at 4.5:1 or more (checked below).
BUTTON = ("#c0306c", "#92236d", "#5b2a7a", "#2b5384")
STRIPE = ("#e93c80", "#f5bb8a", "#8dd8e7", "#3d97bf", "#2b5384")


def rgb(colour):
    return np.array([int(colour[i : i + 2], 16) for i in (1, 3, 5)], np.float32)


def ramp(stops, t):
    """The colour at each t (0 to 1) of a gradient through evenly spaced stops."""
    t = np.clip(t, 0, 1) * (len(stops) - 1)
    low = np.minimum(t.astype(int), len(stops) - 2)
    part = (t - low)[..., None]
    colours = np.stack([rgb(c) for c in stops])
    return colours[low] * (1 - part) + colours[low + 1] * part


def waves(x, y, size, seed):
    """A smooth wobble, so that colour bands run like brush strokes and not like rulers."""
    phase = np.random.default_rng(seed).uniform(0, 6.283, 4)
    return (
        np.sin(x / size * 1.0 + phase[0]) * 0.45
        + np.sin((x + y) / size * 1.9 + phase[1]) * 0.30
        + np.sin((x - 2 * y) / size * 3.1 + phase[2]) * 0.17
        + np.sin(y / size * 4.3 + phase[3]) * 0.08
    )


def grid(width, height):
    y, x = np.mgrid[0:height, 0:width].astype(np.float32)
    return x, y


def picture(array):
    return Image.fromarray(np.clip(array, 0, 255).astype(np.uint8), "RGB")


def glow(array, x, y, centre, radius, colour, strength, seed):
    distance = np.hypot(x - centre[0], y - centre[1]) / radius + 0.14 * waves(x, y, radius / 3, seed)
    mix = np.clip(1 - distance, 0, 1)[..., None] * strength
    return array * (1 - mix) + rgb(colour) * mix


def luminance(array):
    c = np.asarray(array, np.float32) / 255
    linear = np.where(c <= 0.04045, c / 12.92, ((c + 0.055) / 1.055) ** 2.4)
    return linear @ np.array([0.2126, 0.7152, 0.0722], np.float32)


def contrast(text, background):
    return (luminance(rgb(text)) + 0.05) / (luminance(background) + 0.05)


def readable(background):
    """The softest text colour of the theme must keep 4.5:1 on every part of a background."""
    worst = (luminance(rgb(SOFT)) + 0.05) / (luminance(background).max() + 0.05)
    assert worst >= 4.5, f"text on the background: {worst:.2f}:1"


def anchors(draw, points, line, fill):
    """The logo's right half: a path with its nodes and handles."""
    draw.line(points, fill=line, width=4, joint="curve")
    for x, y in points[::6]:
        draw.line((x - 46, y - 16, x + 46, y + 16), fill=line, width=3)
        draw.rectangle((x - 9, y - 9, x + 9, y + 9), fill=fill, outline=line, width=4)
        for dx, dy in ((-46, -16), (46, 16)):
            draw.ellipse((x + dx - 6, y + dy - 6, x + dx + 6, y + dy + 6), fill=line)


def curve(start, bend, end, steps=25):
    return [
        tuple((1 - t) ** 2 * np.array(start) + 2 * (1 - t) * t * np.array(bend) + t**2 * np.array(end))
        for t in np.linspace(0, 1, steps)
    ]


def sky():
    """The logo's left half: a rainy night. Fades into the page colour at the bottom."""
    width, height = 1600, 1100
    x, y = grid(width, height)
    base = ramp((INK, "#1b2752", "#2b2a62", "#1c2a4d", INK, INK), y / height + 0.09 * waves(x, y, 210, 1))
    base = glow(base, x, y, (1180, 420), 520, "#c0306c", 0.62, 2)
    base = glow(base, x, y, (420, 520), 470, "#3d97bf", 0.36, 3)
    base = glow(base, x, y, (1500, 90), 520, "#5b2a7a", 0.8, 4)
    readable(base)
    image = picture(base)
    draw = ImageDraw.Draw(image)
    random = np.random.default_rng(7)
    for _ in range(90):  # rain
        rx, ry, length = random.integers(0, width), random.integers(0, height - 380), random.integers(26, 70)
        draw.line((int(rx), int(ry), int(rx - length * 0.22), int(ry + length)), fill="#31456f", width=3)
    anchors(draw, curve((1180, 250), (1380, 40), (1540, 340)), "#8dd8e7", INK)
    return image


def city():
    """The foot of every page: a neon horizon behind the roofs."""
    width, height = 1600, 420
    x, y = grid(width, height)
    base = ramp((INK, INK, "#1c2a4d", "#33224f", "#5a2150"), y / height + 0.06 * waves(x, y, 150, 5))
    base = glow(base, x, y, (130, 430), 420, "#3d97bf", 0.24, 6)
    base = glow(base, x, y, (1450, 430), 460, "#c0306c", 0.28, 7)
    base[:8] = rgb(INK)
    readable(base)
    image = picture(base)
    draw = ImageDraw.Draw(image)
    random = np.random.default_rng(11)
    left = 0
    while left < width:
        wide, tall = int(random.integers(70, 150)), int(random.integers(80, 230))
        draw.rectangle((left, height - tall, left + wide - 8, height), fill="#0a0f1d")
        for wx in range(left + 14, left + wide - 26, 30):
            for wy in range(height - tall + 20, height - 20, 38):
                if random.random() < 0.18:
                    lit = ("#e93c80", "#49accd", "#f5bb8a")[int(random.integers(0, 3))]
                    draw.rectangle((wx, wy, wx + 11, wy + 17), fill=lit)
        left += wide
    return image


def bands(stops, width, height, seed):
    """A gradient from left to right, with slanted, wavy band edges."""
    x, y = grid(width, height)
    return picture(ramp(stops, (x + (height - y) * 0.9) / (width + height * 0.9) + 0.035 * waves(x, y, height, seed)))


def trace(convert, image, colours):
    data = io.BytesIO()
    image.save(data, "PNG")
    return convert(data.getvalue(), colors=colours)




def main():
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    parser.add_argument("--engine", required=True, help="folder of the pixel2svg converter (holds converter.py)")
    args = parser.parse_args()
    sys.path.insert(0, str(pathlib.Path(args.engine).resolve()))
    from converter import convert

    OUT.mkdir(parents=True, exist_ok=True)
    stretch = lambda svg: svg.replace("<svg ", '<svg preserveAspectRatio="none" ', 1)
    made = {
        "sky": trace(convert, sky().filter(ImageFilter.GaussianBlur(0.6)), 24),
        "city": trace(convert, city().filter(ImageFilter.GaussianBlur(0.6)), 18),
        "button": stretch(trace(convert, bands(BUTTON, 720, 112, 8), 9)),
        "stripe": stretch(trace(convert, bands(STRIPE, 1600, 40, 9), 12)),
    }
    for colour in re.findall(r'fill="(#[0-9a-f]{6})"', made["button"]):
        assert contrast("#ffffff", rgb(colour)) >= 4.5, f"white text on {colour}"
    for name, svg in made.items():
        (OUT / f"{name}.svg").write_text(svg, encoding="utf-8")
        print(f"{name}: {svg.count('<path ')} shapes, {svg.count('<g ')} colours, {len(svg) // 1000} KB")


if __name__ == "__main__":
    main()
