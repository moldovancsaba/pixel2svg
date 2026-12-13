"""Makes the web copies of the character artwork in public/art/.

    python3 art.py <folder holding narimato-icon-1024.png and narimato-scene.jpg> ../..

The second folder is the converter: the scene is shown as the SVG it makes of it, with the
painting preset. The originals stay outside the repository.
"""

import pathlib
import sys

from PIL import Image

source = pathlib.Path(sys.argv[1])
sys.path.insert(0, str(pathlib.Path(sys.argv[2]).resolve()))
from converter import convert  # noqa: E402

target = pathlib.Path(__file__).parent / "public" / "art"
target.mkdir(parents=True, exist_ok=True)

scene = (source / "narimato-scene.jpg").read_bytes()
(target / "narimato.svg").write_text(convert(scene, preset="painting"), encoding="utf-8")

# The app icon itself (the face only), so the site and the app never show two different crops.
icon = Image.open(source / "narimato-icon-1024.png").convert("RGB")
for size in (180, 96, 32):
    icon.resize((size, size), Image.LANCZOS).save(target / f"icon-{size}.png", optimize=True)
