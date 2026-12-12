# pixel2svg API

Turns a PNG, JPEG or WebP image into an SVG made of cubic Bézier paths and keeps
transparency.

| | |
|---|---|
| Base URL | `https://pixel2svg-app.vercel.app`, or your own address if you host a copy |
| Interactive reference | [`/docs`](https://pixel2svg-app.vercel.app/docs) or [`/redoc`](https://pixel2svg-app.vercel.app/redoc) |
| OpenAPI specification (for client generators) | [`/openapi.json`](https://pixel2svg-app.vercel.app/openapi.json) |

## Quick start

```sh
curl -f -F file=@logo.png "https://pixel2svg-app.vercel.app/api/v1/convert" -o logo.svg
```

## Convert: `POST /api/v1/convert`

Send the image as `multipart/form-data` in a field named `file`. Options go in the query
string.

| Query parameter | Type | Default | Meaning |
|---|---|---|---|
| `colors` | integer, 1–64 | `16` | Most colour layers to produce. Fewer gives a smaller, flatter SVG. |
| `cut_background` | `true` or `false` | `false` | Remove a plain background that touches the image edges. Enclosed areas of the same colour stay. |

On success the response is `200` with `Content-Type: image/svg+xml`. The SVG's width and
height match the image in pixels. Photos stored sideways are turned the right way up.

## Health: `GET /api/v1/health`

Returns `{"status": "ok"}`. It never needs a key.

## Examples

### Python

```python
import requests

with open("photo.jpg", "rb") as image:
    response = requests.post(
        "https://pixel2svg-app.vercel.app/api/v1/convert",
        params={"colors": 16, "cut_background": "true"},
        files={"file": image},
        timeout=120,
    )
if not response.ok:
    raise RuntimeError(f"{response.status_code}: {response.text}")
with open("photo.svg", "wb") as svg:
    svg.write(response.content)
```

### JavaScript (Node 18 or newer)

```js
import { readFile, writeFile } from "node:fs/promises";

const body = new FormData();
body.append("file", new Blob([await readFile("logo.png")]), "logo.png");

const response = await fetch("https://pixel2svg-app.vercel.app/api/v1/convert?colors=16", {
  method: "POST",
  body,
  signal: AbortSignal.timeout(120_000),
});
if (!response.ok) throw new Error(`${response.status}: ${await response.text()}`);
await writeFile("logo.svg", await response.text());
```

In a browser, append the chosen file instead: `body.append("file", input.files[0])`. Calls
from any website are allowed (CORS).

## Authentication

No key is needed unless the operator has turned keys on. When they are on, send your key in
one of these headers:

```
X-API-Key: YOUR_KEY
Authorization: Bearer YOUR_KEY
```

A missing or wrong key gets `401`. A key used in browser code is visible to anyone using
that page, so call the API from your server if the key must stay secret.

### Turning keys on (operator)

Set the environment variable `API_KEYS` to one or more secret keys, separated by commas.
On Vercel: project `pixel2svg` → Settings → Environment Variables, add `API_KEYS` for
Production, then redeploy. `openssl rand -hex 32` makes a good key. The web page asks for a
key the first time it needs one.

## Errors

Errors are JSON: `{"detail": "what went wrong"}`.

| Status | Meaning |
|---|---|
| `401` | Keys are on and yours is missing or wrong. |
| `413` | The file is larger than 4 MB. Above 4.5 MB the host refuses the upload itself, and the body is plain text, not JSON. |
| `422` | Not a readable PNG, JPEG or WebP image; larger than 4096 × 4096 pixels; fully transparent; or a missing or invalid parameter. |
| `5xx` | Unexpected failure or time-out. |

## Limits and behaviour

- Uploads: 4 MB on the live service (20 MB when you host it yourself), 4096 × 4096 pixels.
- A large or detailed image can take 15 seconds or more. Allow a client time-out of 120 seconds.
- Photos give SVG files of several megabytes. Logos, icons and flat illustrations work best.
- There is no rate limit.
- `/api/v1` stays backwards compatible. A breaking change would get a new version number.

## Hosting it yourself

`./run.sh` starts the same API at `http://127.0.0.1:8000`.
