# pixel2svg

Converts PNG, JPEG and WebP images to SVG made of cubic Bézier paths. It keeps
transparency, including half-transparent areas, and groups shapes by colour.

Live at <https://pixel2svg-app.vercel.app>. Uploads there are limited to 4 MB.

## Run

Needs [uv](https://docs.astral.sh/uv/), or Python 3.12 or newer.

```sh
./run.sh
```

Open <http://127.0.0.1:8000>, drop in an image and download the SVG.

If your image has a solid background instead of transparency, tick **Remove
plain background**. It removes only the area that touches the image edges, so
white details inside the artwork stay.

## HTTP API

```sh
curl -F file=@logo.png "http://127.0.0.1:8000/convert?colors=16" -o logo.svg
```

`colors` (1–64, default 16) is the most colour layers to produce. Add
`&cut_background=true` to remove a plain background. Errors come
back as JSON with a `detail` message: 413 for files over 20 MB (4 MB on the live
site), 422 for files that cannot be converted.

## Without the server

```sh
.venv/bin/python converter.py logo.png logo.svg
.venv/bin/python converter.py art.png art.svg --cut-background
```

## What to expect

- Best for logos, icons, stickers, lettering and flat illustrations.
- Gradients and soft shadows become stepped bands of flat colour.
- Photos convert, but give very large files.
- Inputs are limited to 4096 × 4096 pixels.
- `./run.sh` listens on this computer only. The live site is public, with no login or
  rate limit.

## Deploy

Every push to `main` deploys to production on Vercel (team `narimato`, project
`pixel2svg`).

## Tests

```sh
uv pip install --python .venv/bin/python -r requirements-dev.txt
.venv/bin/python -m unittest
```
