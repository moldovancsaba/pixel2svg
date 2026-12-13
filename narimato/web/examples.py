"""Makes the example results on the home page from the owner's photos.

    python3 examples.py <folder of photos> --engine ../..     # macOS, needs Xcode's swiftc

Cuts the sheet or the object out as the app will (vision.swift), converts it with the converter's
presets, and writes public/examples/ (the owner's pictures: not committed) and src/examples.json.
"""

import argparse
import json
import pathlib
import re
import subprocess
import sys
import tempfile

from PIL import Image, ImageOps

HERE = pathlib.Path(__file__).parent
OUT = HERE / "public" / "examples"
# file name in the photo folder: (preset, cut-out step, colours)
EXAMPLES = {
    "family": ("painting", "sheet", 24),
    "rocket": ("painting", "sheet", 24),
    "monster": ("painting", "sheet", 24),
    "orange": ("photo", "subject", 16),
    "padlock": ("photo", "subject", 16),
    "mug": ("photo", "subject", 16),
}


def trim(svg, box, size):
    """The same shapes on a canvas cut down to `box` (pixels of the converted picture)."""
    margin = max(box[2] - box[0], box[3] - box[1]) // 25
    left, top = max(box[0] - margin, 0), max(box[1] - margin, 0)
    width, height = min(box[2] + margin, size[0]) - left, min(box[3] + margin, size[1]) - top
    view_width, view_height = map(float, re.search(r'viewBox="0 0 (\S+) (\S+)"', svg).groups())
    across, down = view_width / size[0], view_height / size[1]
    header = (
        f'width="{width}" height="{height}" '
        f'viewBox="{left * across:g} {top * down:g} {width * across:g} {height * down:g}"'
    )
    return re.sub(r'width="\d+" height="\d+" viewBox="[^"]+"', header, svg, count=1), width, height


def main():
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    parser.add_argument("photos", type=pathlib.Path)
    parser.add_argument("--engine", required=True, help="folder of the pixel2svg converter (holds converter.py)")
    args = parser.parse_args()
    sys.path.insert(0, str(pathlib.Path(args.engine).resolve()))
    from converter import convert

    OUT.mkdir(parents=True, exist_ok=True)
    facts = {}
    with tempfile.TemporaryDirectory() as work:
        vision = pathlib.Path(work, "vision")
        subprocess.run(["swiftc", "-O", str(HERE / "vision.swift"), "-o", str(vision)], check=True)
        for name, (preset, step, colours) in EXAMPLES.items():
            photo = args.photos / f"{name}.png"
            cut = pathlib.Path(work, f"{name}.png")
            code = subprocess.run([str(vision), step, str(photo), str(cut)]).returncode
            if code == 2 and step == "sheet":  # no sheet to crop: the painting fills the photo
                cut = photo
            elif code:
                sys.exit(f"{name}: the {step} step failed ({code})")
            svg = convert(cut.read_bytes(), colors=colours, preset=preset)
            with Image.open(cut) as traced:
                width, height = traced.size
                if step == "subject":  # show the object, not the empty canvas round it
                    box = traced.getchannel("A").point(lambda a: 255 if a > 127 else 0).getbbox()
                    svg, width, height = trim(svg, box, (width, height))
            (OUT / f"{name}.svg").write_text(svg, encoding="utf-8")
            # A small copy of the photo for comparison. A new image carries no camera or place data.
            original = ImageOps.exif_transpose(Image.open(photo)).convert("RGB")
            original.thumbnail((900, 900))
            original.save(OUT / f"{name}.jpg", quality=82)
            facts[name] = {"shapes": svg.count("<path "), "kilobytes": round(len(svg) / 1000), "ratio": round(width / height, 3)}
            facts[name]["photoRatio"] = round(original.width / original.height, 3)
            print(name, facts[name])
    (HERE / "src" / "examples.json").write_text(json.dumps(facts, indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
