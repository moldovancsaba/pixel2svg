"""PNG, JPEG or WebP -> cubic Bezier SVG, keeping transparency.

The tracer (vtracer) is poor with partial alpha: soft edges turn ragged and
translucent areas turn solid. So the image is first reduced here to a few flat
layers, each with a colour and an opacity, and vtracer only traces 1-bit masks.

Paintings are the exception: they have hundreds of shades, so the "painting" preset lets
vtracer group the colours itself.
"""

import argparse
import io
import itertools
import re
import sys

import numpy as np
import vtracer
from PIL import Image, ImageFilter, ImageOps

# The numbers here and below were tuned by hand, mostly on flat artwork. The tests do not
# judge looks, so after changing one, convert some images and look.
MAX_PIXELS = 4096 * 4096
MAX_COLORS = 64
# Simple pictures use fewer. At 16, rich artwork ran out of colours before its small details.
DEFAULT_COLORS = 24
TRACE_SIDE = 2048  # small images are upscaled towards this, for smoother curves
MAX_SCALE = 8
MERGE_DISTANCE = 32  # colours closer than this (RGBA, 0-255) become one
FLAT_STEP = 8  # neighbours differing by no more than this are the same area
BACKGROUND_TOLERANCE = 12  # how far a background pixel may be from its colour
# Flat artwork; paintings and drawings on paper; a photo of an object. The last two were
# tuned on nine paintings and eight product photos (ARCHITECTURE.md, "Presets").
PRESETS = ("flat", "painting", "photo")
PAINTING_SIDE = 1600  # longest side traced: brush strokes stay, paper grain does not
PHOTO_SIDE = 2048


class ConversionError(ValueError):
    """The input cannot be converted; the message is safe to show to a user."""


def convert(
    data: bytes, colors: int = DEFAULT_COLORS, cut_background: bool = False, preset: str = "flat"
) -> str:
    """Return an SVG for the image, using at most `colors` colour layers.

    With `cut_background`, a plain background around the artwork is removed first.
    `preset` is one of PRESETS. "painting" keeps as many shades as it needs and ignores
    `colors`.
    """
    if preset not in PRESETS:
        raise ConversionError("Unknown preset: use flat, painting or photo.")
    image = _load(data)
    if cut_background:
        image = _cut_background(image)
    width, height = image.size
    if preset == "painting":
        return _cluster(image, width, height)
    photo = preset == "photo"
    if photo:
        image = _prepare_photo(image)
    traced_width, traced_height = image.size
    palette = _palette(_premultiply(np.asarray(image)), min(max(colors, 1), MAX_COLORS))

    scale = max(1, min(MAX_SCALE, round(TRACE_SIDE / max(traced_width, traced_height))))
    if scale > 1:
        image = image.resize((traced_width * scale, traced_height * scale), Image.BICUBIC)
    pixels = _premultiply(np.asarray(image))
    labels = _classify(pixels, palette)
    reach = max(scale + 3, max(traced_width, traced_height) // 400)  # about one blurred edge
    supported = _remove_fringes(pixels, palette, labels, reach)
    # An odd window about one original pixel wide. It removes slivers of a wrong colour,
    # but at original size it would erase hairlines. A photo has grain instead of
    # hairlines, so it is always smoothed.
    if scale > 1 or photo:
        smoothed = Image.fromarray(labels).filter(ImageFilter.ModeFilter(max(scale | 1, 5 if photo else 1)))
        labels = np.asarray(smoothed)

    groups = []
    for mask, color in _layers(labels, palette, supported):
        # Drops patches under speckle x speckle pixels. Keep it low: thin slanted lines
        # are chains of tiny patches.
        paths = _trace(mask, speckle=max(6 if photo else 2, scale))
        if paths:
            groups.append(f"<g {_paint(color)}>\n" + "\n".join(paths) + "\n</g>")
    if not groups:
        raise ConversionError("Nothing to trace: the image is fully transparent.")

    return _document(width, height, traced_width * scale, traced_height * scale, groups)


def _document(width: int, height: int, view_width: int, view_height: int, parts: list[str]) -> str:
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" '
        f'viewBox="0 0 {view_width} {view_height}">\n' + "\n".join(parts) + "\n</svg>\n"
    )


def _median(image: Image.Image, size: int) -> Image.Image:
    """Smooth grain out of the colours; the alpha channel stays as it is."""
    red, green, blue, alpha = image.split()
    smooth = [c.filter(ImageFilter.MedianFilter(size)) for c in (red, green, blue)]
    return Image.merge("RGBA", [*smooth, alpha])


def _shrink(image: Image.Image, side: int) -> Image.Image:
    """A copy no longer than `side`."""
    small = image.copy()
    small.thumbnail((side, side), Image.LANCZOS)
    return small


def _prepare_photo(image: Image.Image) -> Image.Image:
    """Ready an object photo: bounded size, clean cut-out edge, less grain."""
    image = _shrink(image, PHOTO_SIDE)
    alpha = image.getchannel("A")
    if alpha.getextrema()[0] < 255:  # a cut-out: pull its edge in past the old background
        hard = alpha.point(lambda a: 255 if a > 127 else 0)
        image.putalpha(hard.filter(ImageFilter.MinFilter(5)))
    return _median(image, 3)


def _cluster(image: Image.Image, width: int, height: int) -> str:
    """Trace a painting: vtracer groups the shades and stacks them."""
    image = _shrink(image, PAINTING_SIDE)
    alpha = image.getchannel("A").point(lambda a: 255 if a > 127 else 0)
    if not alpha.getbbox():
        raise ConversionError("Nothing to trace: the image is fully transparent.")
    image.putalpha(alpha)
    image = _median(image, 3)
    config = vtracer.Config(
        clustering="color-cluster",
        hierarchical="stacked",
        mode="spline",
        filter_speckle=10,  # drops dabs under 10 x 10 pixels
        color_precision=6,
        layer_difference=32,  # shades closer than this share a shape
        path_precision=1,
        simplify=1.0,
    )
    svg = vtracer.convert_pixels(image.tobytes(), image.width, image.height, config)
    return _document(width, height, image.width, image.height, re.findall(r"<path [^>]*/>", svg))


def _load(data: bytes) -> Image.Image:
    try:
        image = Image.open(io.BytesIO(data), formats=["PNG", "JPEG", "WEBP"])
        too_large = image.width * image.height > MAX_PIXELS
        if not too_large:
            image.load()
            image = ImageOps.exif_transpose(image)  # phone photos are often stored turned
            if image.mode.startswith("I"):  # 16-bit grey: convert() would clip it
                grey = np.asarray(image)
                clear = grey == image.info.get("transparency", -1)
                pair = np.dstack([grey >> 8, np.where(clear, 0, 255)])
                image = Image.fromarray(pair.astype(np.uint8))
            image = image.convert("RGBA")
    except (OSError, SyntaxError, ValueError, Image.DecompressionBombError) as error:
        raise ConversionError("Not a readable PNG, JPEG or WebP image.") from error
    if too_large:
        raise ConversionError("Image is too large (limit is 4096 x 4096).")
    return image


def _cut_background(image: Image.Image) -> Image.Image:
    """Make the plain background that reaches the image border transparent."""
    pixels = np.array(image, np.float32)
    rgb = pixels[..., :3]
    border = np.concatenate([rgb[0], rgb[-1], rgb[:, 0], rgb[:, -1]])
    background = np.median(border, axis=0)
    distance = np.abs(rgb - background).max(axis=2)
    near = (distance <= BACKGROUND_TOLERANCE) & (pixels[..., 3] == 255)
    outside = _connected_to_border(near)
    if not outside.any():
        return image

    # Edge pixels are a blend of artwork and background: turn the blend into alpha,
    # judging full coverage by the strongest contrast close by.
    def widest(values):  # the largest value within 2 pixels
        return np.asarray(Image.fromarray(values).filter(ImageFilter.MaxFilter(5)))

    edge = (widest(outside.astype(np.uint8)) > 0) & ~outside
    strongest = widest(distance.astype(np.uint8))
    # The lower bound limits how far the division below can push a colour.
    cover = np.clip(distance[edge] / np.maximum(strongest[edge], 1), 0.05, 1)
    rgb[edge] = background + (rgb[edge] - background) / cover[:, None]
    pixels[..., 3][edge] *= cover
    pixels[..., 3][outside] = 0
    return Image.fromarray(np.clip(pixels, 0, 255).round().astype(np.uint8))


def _connected_to_border(mask: np.ndarray) -> np.ndarray:
    """The part of `mask` that can be reached from the image border."""
    reached = np.zeros_like(mask)
    reached[[0, -1]] = mask[[0, -1]]
    reached[:, [0, -1]] = mask[:, [0, -1]]
    count = -1
    while reached.sum() > count:
        count = reached.sum()
        for _ in range(2):  # spread along rows, then (transposed) along columns
            starts = mask.copy()
            starts[:, 1:] &= ~mask[:, :-1]
            run = np.cumsum(starts).reshape(mask.shape)
            hit = np.zeros(int(run.max()) + 1, bool)
            hit[run[reached]] = True
            mask, reached = mask.T, (mask & hit[run]).T
    return reached


def _premultiply(rgba: np.ndarray) -> np.ndarray:
    pixels = rgba.astype(np.float32)
    pixels[..., :3] *= pixels[..., 3:] / 255
    return pixels


def _step(pixels: np.ndarray, span: int = 1) -> np.ndarray:
    """The largest channel difference to the 4 neighbours `span` pixels away."""
    step = np.zeros(pixels.shape[:2], np.float32)
    for axis in (0, 1):
        along = np.moveaxis(pixels, axis, 0)
        diff = np.moveaxis(np.abs(along[span:] - along[:-span]).max(axis=2), 0, axis)
        before, after = [(0, 0), (0, 0)], [(0, 0), (0, 0)]
        before[axis], after[axis] = (span, 0), (0, span)
        step = np.maximum(step, np.maximum(np.pad(diff, before), np.pad(diff, after)))
    return step


def _palette(pixels: np.ndarray, limit: int) -> np.ndarray:
    """Pick the dominant premultiplied RGBA colours of the visible pixels."""
    # Pixels unlike their neighbours are mostly anti-aliasing, so they count less.
    step = _step(pixels)
    visible = pixels[..., 3] >= 8  # fainter than this is treated as invisible
    if not visible.any():
        raise ConversionError("Nothing to trace: the image is fully transparent.")
    colors = pixels[visible]
    flat = step[visible] <= FLAT_STEP
    weights = np.where(flat, 1.0, 0.1)

    # Candidate colours: the weighted mean of each group, at 32 levels per channel.
    bins = (colors.astype(np.uint32) >> 3) @ np.array([1, 32, 1024, 32768], np.uint32)
    _, index = np.unique(bins, return_inverse=True)
    mass = np.bincount(index, weights)
    # Pixels flat over a wider reach prove a real area; blurred edges are not.
    # (Faint ones are left out: the tail of a soft edge always looks flat.)
    proof = (_step(pixels, 3)[visible] <= FLAT_STEP) & (colors[:, 3] >= 64)
    solid = np.bincount(index, proof)
    means = np.stack([np.bincount(index, colors[:, c] * weights) for c in range(4)], 1)
    means /= mass[:, None]

    # Take popular colours first. Photos and gradients have few popular ones, so while
    # much is still unexplained, go on with colours that are both common and far off.
    # A colour is popular with 0.2% of the weighted pixels (at least 6), or as a small but
    # solid feature such as a tongue: 40 solid pixels, or 0.01% in large images. The
    # heaviest is taken first, so a low limit can leave a small area out (KNOWN-ISSUES.md).
    minimum = max(6.0, 0.002 * mass.sum())
    detail = max(40.0, 0.0001 * len(colors))
    chosen = [means[mass.argmax()]]
    distance = np.linalg.norm(means - chosen[0], axis=1)
    error = _match(means, chosen[0])[0]
    while len(chosen) < limit:
        far = distance > MERGE_DISTANCE
        popular = far & ((mass >= minimum) | (solid >= detail))
        unexplained = far & (error > MERGE_DISTANCE)
        if popular.any():
            i = np.where(popular, mass, 0).argmax()
        elif mass[unexplained].sum() > 0.05 * mass.sum():  # over 5% still matches badly
            i = np.where(unexplained, mass * error**2, 0).argmax()
        else:
            break
        chosen.append(means[i])
        distance = np.minimum(distance, np.linalg.norm(means - means[i], axis=1))
        error = np.minimum(error, _match(means, means[i])[0])
    centers = np.array(chosen)

    # Refine with a few rounds of k-means (matters for gradients), but where one shade
    # holds over half of a group, keep that flat colour exact.
    for _ in range(8):
        nearest = np.stack([((means - c) ** 2).sum(1) for c in centers]).argmin(0)
        for k in range(len(centers)):
            members = np.flatnonzero(nearest == k)
            if not len(members):
                continue
            top = members[mass[members].argmax()]
            if mass[top] > 0.5 * mass[members].sum():
                centers[k] = means[top]
            else:
                centers[k] = np.average(means[members], axis=0, weights=mass[members])
    return centers.astype(np.float32)


def _match(pixels: np.ndarray, color: np.ndarray):
    """How badly `color` explains each pixel, and the coverage it would need.

    An anti-aliased edge pixel is a colour times a coverage in 0..1, and the
    coverage follows from the two alphas.
    """
    coverage = np.clip(pixels[..., 3] / color[3], 0, 1)
    residual = pixels - coverage[..., None] * color
    return np.sqrt((residual**2).sum(axis=-1)), coverage


def _classify(pixels: np.ndarray, palette: np.ndarray) -> np.ndarray:
    """Label each pixel: 0 is transparent, n is palette[n - 1].

    Each pixel goes to the colour that explains it best, if it is at least half
    covered by it.
    """
    labels = np.zeros(pixels.shape[:2], np.uint8)
    coverage = np.zeros(pixels.shape[:2], np.float32)
    best = np.full(pixels.shape[:2], np.inf, np.float32)
    for number, color in enumerate(palette, start=1):
        error, t = _match(pixels, color)
        cost = error + 16 * (1 - t)  # on a tie, prefer the colour needing full cover
        better = cost < best
        labels[better], coverage[better], best[better] = number, t[better], cost[better]
    labels[coverage < 0.5] = 0
    return labels


def _remove_fringes(pixels, palette, labels, reach: int) -> np.ndarray:
    """Re-label, in place, edge blends that were mistaken for a third colour.

    A real area has flat pixels of its colour. A pixel with none of its own colour
    within `reach`, but lying between two colours that are, is an anti-aliased edge.
    Returns a mask of the pixels that ended up backed by such a real area.
    """
    flat = _step(pixels) <= FLAT_STEP
    nearby = []
    supported = labels == 0
    for number, color in enumerate(palette, start=1):
        core = flat & (labels == number)
        core[core] = np.linalg.norm(pixels[core] - color, axis=1) <= MERGE_DISTANCE
        nearby.append(_grow(core, reach))
        supported |= nearby[-1] & (labels == number)

    # An orphan moves to the nearer end of the closest line between two colours present
    # around it, but only if it lies close to that line.
    orphans = np.nonzero(~supported)
    values = pixels[orphans]
    present = [mask[orphans] for mask in nearby]
    choice = labels[orphans]
    best = np.full(len(values), MERGE_DISTANCE, np.float32)
    for i, j in itertools.combinations(range(len(palette)), 2):
        both = np.flatnonzero(present[i] & present[j])
        if not len(both):
            continue
        line = palette[j] - palette[i]
        offset = values[both] - palette[i]
        t = np.clip(offset @ line / (line @ line), 0, 1)
        error = np.linalg.norm(offset - t[:, None] * line, axis=1)
        better = error < best[both]
        best[both[better]] = error[better]
        choice[both[better]] = np.where(t[better] < 0.5, i + 1, j + 1)
    labels[orphans] = choice
    supported[orphans] = best < MERGE_DISTANCE
    return supported


def _grow(mask: np.ndarray, radius: int) -> np.ndarray:
    """Dilate a mask by a square of the given radius."""
    for _ in range(2):  # along columns, then (transposed) along rows
        total = np.cumsum(np.pad(mask, ((radius + 1, radius), (0, 0))), 0, np.int32)
        mask = (total[2 * radius + 1 :] != total[: -2 * radius - 1]).T
    return mask


def _layers(labels: np.ndarray, palette: np.ndarray, supported: np.ndarray):
    """Yield (mask, colour) from the bottom layer to the top one."""
    area = np.bincount(labels.ravel(), minlength=len(palette) + 1)
    order = [int(n) for n in np.argsort(area)[::-1] if n and area[n]]
    opaque = [n for n in order if palette[n - 1][3] >= 250]  # nearly opaque is opaque
    # Opaque layers also cover what is stacked above them, so no hairline gaps.
    # Stray pixels only go in the bottom one, where they cannot bump an outline.
    for i, number in enumerate(opaque):
        above = np.isin(labels, opaque[i + 1 :])
        if i:
            above &= supported
        yield (labels == number) | above, palette[number - 1]
    for number in order:
        if number not in opaque:  # translucent layers must never overlap
            yield labels == number, palette[number - 1]


def _trace(mask: np.ndarray, speckle: int) -> list[str]:
    rgba = np.full((*mask.shape, 4), 255, np.uint8)
    rgba[mask, :3] = 0
    config = vtracer.Config(
        clustering="bw",
        mode="spline",
        filter_speckle=speckle,
        path_precision=1,  # one decimal place keeps files small
        simplify=1.0,  # far fewer nodes, and easier to edit in a design tool
    )
    svg = vtracer.convert_pixels(rgba.tobytes(), mask.shape[1], mask.shape[0], config)
    return [p.replace(' fill="#000000"', "") for p in re.findall(r"<path [^>]*/>", svg)]


def _paint(color: np.ndarray) -> str:
    alpha = float(color[3])
    red, green, blue = (min(255, round(float(c) * 255 / alpha)) for c in color[:3])
    paint = f'fill="#{red:02x}{green:02x}{blue:02x}"'
    if alpha < 250:
        paint += f' fill-opacity="{alpha / 255:.3f}"'
    return paint


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="PNG, JPEG or WebP image to Bezier SVG.")
    parser.add_argument("input")
    parser.add_argument("output")
    parser.add_argument("colors", nargs="?", type=int, default=DEFAULT_COLORS)
    parser.add_argument("--cut-background", action="store_true")
    parser.add_argument("--preset", choices=PRESETS, default="flat")
    args = parser.parse_args()
    with open(args.input, "rb") as source:
        try:
            result = convert(source.read(), args.colors, args.cut_background, args.preset)
        except ConversionError as error:
            sys.exit(str(error))
    with open(args.output, "w") as target:
        target.write(result)
