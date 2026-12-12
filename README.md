# pixel2svg

**Turn PNG, JPEG and WebP images into SVG made of cubic Bézier curves, keeping
transparency.** Use it as a web page, an HTTP API, a command line tool or a Python
function.

**[Try it online](https://pixel2svg-app.vercel.app)** ·
**[API documentation](https://pixel2svg-app.vercel.app/docs)** ·
**[API guide](API.md)**

![The pixel2svg web page, showing a rocket sticker and its SVG side by side](docs/screenshot.jpg)

## Contents

- [What it does](#what-it-does)
- [Use it online](#use-it-online)
- [Run it on your computer](#run-it-on-your-computer)
- [Command line and Python](#command-line-and-python)
- [API](#api)
- [Fork it and put your own copy online](#fork-it-and-put-your-own-copy-online)
- [Configuration](#configuration)
- [How it works](#how-it-works)
- [What to expect](#what-to-expect)
- [Privacy](#privacy)
- [Troubleshooting](#troubleshooting)
- [Project layout](#project-layout)
- [Contributing](#contributing)
- [Licence](#licence)

## What it does

A PNG is a grid of pixels, so it turns blurry or blocky when you enlarge it. An SVG is
made of shapes, so it stays sharp at any size. pixel2svg traces your image into flat,
coloured shapes.

| Original PNG, 63 KB | SVG result, 16 KB |
|---|---|
| <img src="docs/example.png" width="300" alt="Rocket sticker, original PNG"> | <img src="docs/example.svg" width="300" alt="Rocket sticker, traced SVG"> |

- Keeps transparency, including half-transparent areas.
- Can remove a plain background, and leaves enclosed details of the same colour alone.
- Draws every curve as a cubic Bézier and groups the shapes by colour, so the result is
  easy to edit in a design tool.
- Reads PNG, JPEG and WebP, and turns sideways phone photos the right way up.

It works best on logos, icons, stickers, lettering and flat illustrations.

## Use it online

1. Open <https://pixel2svg-app.vercel.app>.
2. Drop an image on the box, or click it to choose one. On a phone, tap the box.
3. Adjust if you like:
   - **Max colours** (1–64): fewer gives a simpler, smaller SVG; more keeps more shades.
   - **Remove plain background**: for images on a solid backdrop, such as product photos.
4. Press **Download SVG**.

Uploads to the online version are limited to 4 MB.

## Run it on your computer

You need [Git](https://git-scm.com/) and either [uv](https://docs.astral.sh/uv/) or
Python 3.12 or newer.

**macOS and Linux**

```bash
git clone https://github.com/moldovancsaba/pixel2svg.git
cd pixel2svg
./run.sh
```

The first start installs what it needs into a `.venv` folder. Then open
<http://127.0.0.1:8000>. To use another port:

```bash
PORT=8001 ./run.sh
```

**Windows** (PowerShell, not tested)

```powershell
git clone https://github.com/moldovancsaba/pixel2svg.git
cd pixel2svg
py -3.12 -m venv .venv
.venv\Scripts\python -m pip install -r requirements.txt
.venv\Scripts\python -m uvicorn app:app
```

Run locally, the upload limit is 20 MB.

## Command line and Python

Both work without the server, once `.venv` exists (`./run.sh` creates it).

```bash
.venv/bin/python converter.py logo.png logo.svg
```

The full form is `converter.py INPUT OUTPUT [COLOURS] [--cut-background]`:

```bash
.venv/bin/python converter.py photo.jpg photo.svg 32 --cut-background
```

In Python:

```python
from pathlib import Path

from converter import convert

svg = convert(Path("logo.png").read_bytes(), colors=16, cut_background=False)
Path("logo.svg").write_text(svg, encoding="utf-8")
```

`convert` raises `converter.ConversionError`, with a readable message, when it cannot
convert an image.

## API

Other programs can send an image and get the SVG back:

```bash
curl -f -F file=@logo.png "https://pixel2svg-app.vercel.app/api/v1/convert" -o logo.svg
```

**[API.md](API.md)** has the options, errors, limits, API keys and examples in Python and
JavaScript. A running copy shows the same guide with an interactive reference at `/docs`,
and an OpenAPI specification at `/openapi.json` for generating client code.

## Fork it and put your own copy online

### 1. Fork

Press **Fork** at the top of this page. Then clone your fork and run it:

```bash
git clone https://github.com/YOUR-USERNAME/pixel2svg.git
cd pixel2svg
./run.sh
```

### 2. Deploy to Vercel

1. Sign in to [Vercel](https://vercel.com).
2. Choose **Add New → Project** and import your fork.
3. Press **Deploy**. No settings need changing.

After that, every push to `main` updates your site.

To skip the fork step, this button copies the project into your GitHub account and
deploys it:

[![Deploy with Vercel](https://vercel.com/button)](https://vercel.com/new/clone?repository-url=https%3A%2F%2Fgithub.com%2Fmoldovancsaba%2Fpixel2svg)

### 3. Protect it

A new site is open to anyone who knows its address, and their use counts against your
account. To require a key, set `API_KEYS` (see [Configuration](#configuration)).

### 4. Make it yours

- Replace `pixel2svg-app.vercel.app` in [API.md](API.md), which your site shows at
  `/docs`, and in this README with your own address.
- `AGENTS.md`, `CLAUDE.md` and `HANDOVER.md` are the original author's working notes.
  Delete or rewrite them.

### Other hosts

Any host that runs Python 3.12 can serve it:

```bash
pip install -r requirements.txt
uvicorn app:app --host 0.0.0.0 --port 8000
```

Put it behind HTTPS and set `API_KEYS`. The largest images can use close to 2 GB of
memory.

## Configuration

Set these as environment variables. The app does not read `.env` files;
[.env.example](.env.example) only lists the names.

| Variable | Default | What it does |
|---|---|---|
| `PORT` | `8000` | Port used by `run.sh`. |
| `API_KEYS` | empty | Secret keys, separated by commas. When set, converting needs one of them, and the web page asks for it. `openssl rand -hex 32` makes a good key. |
| `VERCEL` | set by Vercel | Lowers the upload limit to 4 MB. You don't need to set it. |

On Vercel, add `API_KEYS` under **Settings → Environment Variables**, then redeploy.

## How it works

1. Reads the image and turns it upright.
2. If asked, removes the plain background that reaches the edges.
3. Picks the main colours, together with how transparent they are.
4. Enlarges small images first, so that the curves come out smooth.
5. Assigns every pixel to a colour and cleans up the blended pixels along edges.
6. Traces each colour layer into cubic Bézier curves with
   [VTracer](https://github.com/visioncortex/vtracer).
7. Writes one SVG group per colour, with its opacity.

## What to expect

- Gradients, soft shadows and textures become bands of flat colour.
- Photos convert, but give SVG files of a megabyte or more.
- Lines 1 pixel wide with soft edges can be lost.
- Background that is fully enclosed by the artwork, and shadows, are not removed.
- Images are limited to 4096 × 4096 pixels.
- Large or detailed images can take 15 seconds or more.
- There is no rate limit.

## Privacy

The app does not keep your images or the results. A large upload is held in a temporary
file only while it is being converted. Whoever hosts a copy may log requests, as web hosts
usually do. If you run it yourself, your images stay on your computer.

## Troubleshooting

| You see | What to do |
|---|---|
| `Not a readable PNG, JPEG or WebP image.` | The file is another format, such as HEIC, GIF or AVIF, or is damaged. Save it as PNG or JPEG first. |
| `File is larger than 4 MB.` | Shrink the image, or run the app locally, where the limit is 20 MB. |
| `Image is too large (limit is 4096 x 4096).` | Scale the image down. |
| `Nothing to trace: the image is fully transparent.` | Check the file. If you ticked **Remove plain background**, untick it: the image may be one plain colour. |
| Flat bands where you expected smooth shading | That is how tracing works. Raise **Max colours**. |
| The background is still there | Only a plain background that touches the edges is removed. |
| `./run.sh` fails while installing | Install [uv](https://docs.astral.sh/uv/), or make sure `python3` is 3.12 or newer. |
| `Address already in use` | Choose another port: `PORT=8001 ./run.sh`. |

## Project layout

| File | Purpose |
|---|---|
| `converter.py` | The conversion, also the command line tool |
| `app.py` | The web service and API |
| `static/index.html` | The web page |
| `API.md` | API documentation |
| `test_converter.py`, `test_app.py` | Tests |
| `docs/` | Images used in this README |
| `samples/` | Artwork the author tests with. Not covered by the licence |

## Contributing

Bug reports and improvements are welcome. Open an
[issue](https://github.com/moldovancsaba/pixel2svg/issues), or fork the project, make your
change on a branch and open a pull request.

Run the tests first:

```bash
uv pip install --python .venv/bin/python -r requirements-dev.txt
.venv/bin/python -m unittest
```

Without uv, install with `.venv/bin/python -m pip install -r requirements-dev.txt`. If you
change `converter.py`, also convert an image or two and look at the result.

## Licence

[MIT](LICENSE): you may use, copy, change and share it, including commercially, as long as
you keep the copyright notice. The libraries it uses have their own licences. The files in
`samples/` are not covered.
