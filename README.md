# pixel2svg

**Turn PNG, JPEG and WebP images into SVG made of cubic Bézier curves, keeping
transparency.** Use it as a web page, an HTTP API, a command line tool or a Python
function.

**[Try it online](https://pixel2svg-app.vercel.app)** ·
**[API documentation](https://pixel2svg-app.vercel.app/docs)** ·
**[API guide](API.md)** ·
**[Architecture](ARCHITECTURE.md)** ·
**[Known limits and fixed bugs](KNOWN-ISSUES.md)**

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
- [Documentation](#documentation)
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

The online version has [size limits](KNOWN-ISSUES.md#limits).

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

svg = convert(Path("logo.png").read_bytes(), colors=24, cut_background=False, preset="flat")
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

After that, every push to `main` updates your site. To update it only when the tests pass,
enable **Actions** on your fork, then in Vercel open your project's **Settings → Build and
Deployment → Deployment Checks**, add a **GitHub** check and choose **Unit tests**.

To skip the fork step, this button copies the project into your GitHub account and
deploys it:

[![Deploy with Vercel](https://vercel.com/button)](https://vercel.com/new/clone?repository-url=https%3A%2F%2Fgithub.com%2Fmoldovancsaba%2Fpixel2svg)

### 3. Protect it

A new site is open to anyone who knows its address, and their use counts against your
account.

- **Limit how often one visitor can convert.** On Vercel, open your project, then
  **Firewall → Configure → + New Rule**. Set the condition to method equals `POST`, the action to
  **Rate Limit**, for example 10 requests in 60 seconds per IP address, then save the rule,
  choose **Review Changes** and **Publish**. Vercel may charge for this.
- **Or require a key:** set `API_KEYS` (see [Configuration](#configuration)).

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

Put it behind HTTPS and set `API_KEYS`. Check the
[memory needed for large images](KNOWN-ISSUES.md#speed-and-memory).

## Configuration

Set these as environment variables. The app does not read `.env` files;
[.env.example](.env.example) only lists the names.

| Variable | Default | What it does |
|---|---|---|
| `PORT` | `8000` | Port used by `run.sh`. |
| `API_KEYS` | empty | Secret keys, separated by commas. When set, converting needs one of them, and the web page asks for it. `openssl rand -hex 32` makes a good key. |
| `VERCEL` | set by Vercel | Lowers the [upload limit](KNOWN-ISSUES.md#input). You don't need to set it. |

On Vercel, add `API_KEYS` under **Settings → Environment Variables**, then redeploy.

## How it works

pixel2svg reduces the image to a few flat colour layers, then traces each layer into cubic
Bézier curves with [VTracer](https://github.com/visioncortex/vtracer).
[ARCHITECTURE.md](ARCHITECTURE.md) explains the steps, the files and how it is deployed.

## What to expect

It suits logos, icons and flat illustrations. Gradients and photos come out as bands of
flat colour, in large files. Read [Known limits and fixed bugs](KNOWN-ISSUES.md) before you
rely on it.

## Privacy

The app does not keep your images or the results. A large upload is held in a temporary
file only while it is being converted. Whoever hosts a copy may log requests, as web hosts
usually do. If you run it yourself, your images stay on your computer.

## Troubleshooting

| You see | What to do |
|---|---|
| `Not a readable PNG, JPEG or WebP image.` | The file is another format, such as HEIC, GIF or AVIF, or is damaged. Save it as PNG or JPEG first. |
| `File is larger than 4 MB.` | Shrink the image, or run the app yourself, which [accepts larger files](KNOWN-ISSUES.md#input). |
| `Image is too large (limit is 4096 x 4096).` | Scale the image down. |
| `Nothing to trace: the image is fully transparent.` | Check the file. If you ticked **Remove plain background**, untick it: the image may be one plain colour. |
| Flat bands where you expected smooth shading | That is how tracing works. Raise **Max colours**. |
| A small detail has the wrong colour | Raise **Max colours**. |
| The background is still there | Only a plain background that touches the edges is removed. |
| `./run.sh` fails while installing | Install [uv](https://docs.astral.sh/uv/), or make sure `python3` is 3.12 or newer. |
| `Address already in use` | Choose another port: `PORT=8001 ./run.sh`. |

## Documentation

| Document | What is in it |
|---|---|
| [API.md](API.md) | How other programs use the API |
| [ARCHITECTURE.md](ARCHITECTURE.md) | The files, the conversion steps, deployment and design rules |
| [KNOWN-ISSUES.md](KNOWN-ISSUES.md) | Limits, and bugs that were fixed |
| [CHANGELOG.md](CHANGELOG.md) | What changed |
| [HANDOVER.md](HANDOVER.md) | The current state of the live site |
| [narimato/](narimato/README.md) | The iPhone app, narimato.com: plan, design, website. [Handover for developers](narimato/docs/delivery.md) |

## Contributing

Bug reports and improvements are welcome. Open an
[issue](https://github.com/moldovancsaba/pixel2svg/issues), or fork the project, make your
change on a branch and open a pull request. The open issues are the list of work to do.

GitHub runs the tests on every push and pull request. Run them yourself first:

```bash
uv pip install --python .venv/bin/python -r requirements-dev.txt
.venv/bin/python -m unittest
```

Without uv, install with `.venv/bin/python -m pip install -r requirements-dev.txt`. If you
change `converter.py`, also convert an image or two and look at the result.

## Licence

[MIT](LICENSE): you may use, copy, change and share it, including commercially, as long as
you keep the copyright notice. The libraries it uses have their own licences.
