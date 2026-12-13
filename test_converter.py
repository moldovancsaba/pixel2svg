"""Run: .venv/bin/python -m unittest (needs requirements-dev.txt)."""

import io
import struct
import unittest
import zlib

import numpy as np
import resvg_py
from PIL import Image, ImageDraw, ImageFilter

from converter import ConversionError, convert


def png(image):
    buffer = io.BytesIO()
    image.save(buffer, "PNG")
    return buffer.getvalue()


def render(svg):
    data = bytes(resvg_py.svg_to_bytes(svg_string=svg))
    return np.array(Image.open(io.BytesIO(data)).convert("RGBA"), dtype=float)


def ring(color):
    big = Image.new("RGBA", (800, 800))
    draw = ImageDraw.Draw(big)
    draw.ellipse((80, 80, 720, 720), fill=color)
    draw.ellipse((240, 240, 560, 560), fill=(0, 0, 0, 0))
    return big.resize((200, 200), Image.LANCZOS)


class ConvertTest(unittest.TestCase):
    def test_keeps_shape_colour_and_hole(self):
        source = ring((20, 60, 200, 255))
        svg = convert(png(source))
        out = render(svg)
        self.assertLess(np.abs(out[..., 3] - np.array(source)[..., 3]).mean(), 2)
        self.assertIn('fill="#143cc8"', svg)
        self.assertEqual(out[100, 100, 3], 0)  # the hole stays transparent
        self.assertRegex(svg, r'd="M[^"]*[Cc]')  # cubic Bezier segments

    def test_keeps_translucency(self):
        out = render(convert(png(ring((0, 180, 90, 128)))))
        self.assertAlmostEqual(out[100, 30, 3], 128, delta=3)

    def test_gradient_noise_keeps_several_colours(self):
        noise = np.random.default_rng(0).integers(-14, 15, (200, 200, 3))
        ramp = np.linspace(20, 235, 200)[None, :, None]
        rgb = np.clip(ramp + noise, 0, 255).astype(np.uint8)
        svg = convert(png(Image.fromarray(rgb, "RGB")), colors=6)
        self.assertEqual(svg.count("<g "), 6)

    def test_reads_16_bit_grey(self):
        grey = np.full((64, 64), 8000, np.uint16)
        grey[:, 32:] = 40000
        svg = convert(png(Image.fromarray(grey)))
        self.assertIn('fill="#1f1f1f"', svg)
        self.assertIn('fill="#9c9c9c"', svg)

    def test_cuts_background_but_not_enclosed_white(self):
        image = Image.new("RGB", (200, 200), "white")
        draw = ImageDraw.Draw(image)
        draw.ellipse((40, 40, 160, 160), fill=(20, 40, 90))
        draw.ellipse((80, 80, 120, 120), fill="white")  # like the white of an eye
        out = render(convert(png(image), cut_background=True))
        self.assertEqual(out[5, 5, 3], 0)
        self.assertEqual(out[100, 100, 3], 255)
        self.assertEqual(out[100, 60, 3], 255)

    def test_keeps_the_colour_of_a_small_detail(self):
        image = Image.new("RGBA", (1600, 1600))
        draw = ImageDraw.Draw(image)
        draw.rectangle((100, 100, 1500, 1500), fill=(255, 185, 126, 255))
        draw.ellipse((780, 780, 820, 820), fill=(240, 115, 100, 255))  # 0.07%
        self.assertIn('fill="#f07364"', convert(png(image)))

    def test_default_keeps_a_small_area_among_many_colours(self):
        image = Image.new("RGB", (900, 600))
        draw = ImageDraw.Draw(image)
        large = [(r, g, b) for r in (0, 120, 240) for g in (0, 120, 240) for b in (0, 120)]
        for i, colour in enumerate(large):  # 18 large areas, more than 16 can hold
            x, y = i % 6 * 150, i // 6 * 200
            draw.rectangle((x, y, x + 149, y + 199), fill=colour)
        draw.rectangle((420, 270, 449, 299), fill=(60, 200, 160))
        self.assertIn('fill="#3cc8a0"', convert(png(image)))

    def test_keeps_hairlines_in_large_images(self):
        image = Image.new("RGBA", (2000, 2000))
        draw = ImageDraw.Draw(image)
        draw.line((200, 500, 1800, 500), fill=(0, 0, 0, 255), width=1)
        draw.line((200, 900, 1800, 1200), fill=(0, 0, 0, 255), width=2)
        out = render(convert(png(image)))
        self.assertGreater(out[500, 200:1800, 3].mean(), 250)
        self.assertGreater(out[1050, 996:1005, 3].max(), 250)

    def test_blurred_edges_do_not_pick_up_a_third_colour(self):
        image = Image.new("RGB", (1600, 1600), "white")  # too large to be enlarged and smoothed
        ImageDraw.Draw(image).polygon([(0, 0), (700, 0), (900, 1600), (0, 1600)], fill="black")
        image = image.filter(ImageFilter.GaussianBlur(1.5))
        ImageDraw.Draw(image).rectangle((1200, 100, 1500, 400), fill=(128, 128, 128))  # grey elsewhere
        along_edge = render(convert(png(image)))[500:, :1100, 0]
        self.assertLess((np.abs(along_edge - 128) < 40).sum(), 1000)  # over 3000 without the fix

    def test_the_faint_tail_of_a_soft_edge_is_not_a_colour(self):
        image = Image.new("RGBA", (1600, 1600))
        ImageDraw.Draw(image).rectangle((20, 20, 1220, 1220), fill=(20, 40, 90, 255))
        spot = Image.new("RGBA", image.size)
        ImageDraw.Draw(spot).ellipse((1380, 1380, 1460, 1460), fill=(230, 60, 60, 255))
        image = Image.alpha_composite(image, spot.filter(ImageFilter.GaussianBlur(10)))
        self.assertEqual(convert(png(image)).count("<g "), 2)  # a third, faint one without the fix

    def test_refuses_a_text_block_too_large_to_unpack(self):
        data = png(Image.new("RGBA", (8, 8), "red"))
        body = b"zTXt" + b"note\x00\x00" + zlib.compress(b"a" * 2_000_000)
        chunk = struct.pack(">I", len(body) - 4) + body + struct.pack(">I", zlib.crc32(body))
        with self.assertRaises(ConversionError):
            convert(data[:33] + chunk + data[33:])  # after the header block

    def test_reads_jpeg_the_way_up_it_was_taken(self):
        image = Image.new("RGB", (200, 100), "white")
        ImageDraw.Draw(image).rectangle((20, 20, 80, 80), fill=(20, 40, 90))
        turned = Image.Exif()
        turned[274] = 6  # show rotated a quarter turn clockwise
        buffer = io.BytesIO()
        image.save(buffer, "JPEG", quality=85, exif=turned)
        out = render(convert(buffer.getvalue(), cut_background=True))
        self.assertEqual(out.shape[:2], (200, 100))
        self.assertEqual(out[50, 50, 3], 255)  # the square moved to the top
        self.assertEqual(out[150, 50, 3], 0)

    def test_painting_preset_keeps_many_shades_at_the_original_size(self):
        image = Image.new("RGB", (400, 240), (238, 232, 214))
        draw = ImageDraw.Draw(image)
        colours = [(200, 40, 40), (30, 110, 190), (60, 150, 70), (240, 190, 20), (120, 60, 150)]
        for number, colour in enumerate(colours):
            draw.ellipse((20 + number * 75, 80, 80 + number * 75, 160), fill=colour)
        svg = convert(png(image), colors=2, preset="painting")  # colors is ignored
        self.assertIn('width="400" height="240"', svg)
        out = render(svg)
        for number, colour in enumerate(colours):
            self.assertLess(np.abs(out[120, 50 + number * 75, :3] - colour).max(), 12)

    def test_painting_preset_keeps_transparency(self):
        out = render(convert(png(ring((20, 60, 200, 255))), preset="painting"))
        self.assertEqual(out[100, 100, 3], 0)
        self.assertEqual(out[100, 30, 3], 255)

    def test_photo_preset_trims_the_rim_of_a_cut_out(self):
        image = Image.new("RGBA", (200, 200))
        draw = ImageDraw.Draw(image)
        draw.rectangle((40, 40, 159, 159), fill=(250, 250, 250, 255))  # old background
        draw.rectangle((42, 42, 157, 157), fill=(20, 60, 200, 255))
        self.assertIn('fill="#fafafa"', convert(png(image), colors=16))
        self.assertNotIn('fill="#fafafa"', convert(png(image), colors=16, preset="photo"))

    def test_rejects_an_unknown_preset(self):
        with self.assertRaises(ConversionError):
            convert(png(ring((0, 0, 0, 255))), preset="oil")

    def test_rejects_bad_input(self):
        for data in (b"junk", png(Image.new("RGBA", (10, 10)))):
            with self.assertRaises(ConversionError):
                convert(data)


if __name__ == "__main__":
    unittest.main()
