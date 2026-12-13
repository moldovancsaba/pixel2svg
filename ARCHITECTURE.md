# Architecture

One small web service around one conversion function. There is no database, no queue and
no stored state.

```mermaid
flowchart LR
    page[Web page] --> app
    other[Other services] --> app
    app["app.py<br>key, size, parameters"] --> converter["converter.py<br>image to SVG"]
```

## Parts

| File | Role |
|---|---|
| `converter.py` | All the image work, with no web code: `convert(data, colors, cut_background, preset)` returns SVG text. Also the command line tool. |
| `app.py` | The FastAPI service: serves the page and the API, checks keys and sizes, reports errors. No image work. |
| `static/index.html` | The web page, in plain HTML and JavaScript. It calls the API like any other client. |
| `API.md` | The API guide. `app.py` reads it at start-up and shows it at `/docs`. |
| `test_converter.py`, `test_app.py` | Tests of the conversion and of the API. |
| `requirements.txt`, `requirements-dev.txt` | Pinned libraries to run, and to test. |
| `run.sh` | Starts the service locally, installing it on first use. |
| `.python-version` | Python 3.12, for Vercel and uv. |
| `docs/` | Images used in the README. |
| `samples/` | The owner's test artwork. Never committed. |

## A request

1. `app.py` receives the file and the parameters, and checks the key if keys are on.
2. It refuses files over the upload limit.
3. `convert` runs in a worker thread, so a slow conversion does not block other requests.
4. A `ConversionError` becomes a `422` with its message.
5. The SVG is streamed back in pieces, because Vercel limits the size of a response that is
   not streamed.

## The conversion

The tracing library, [VTracer](https://github.com/visioncortex/vtracer), handles partial
transparency poorly. So pixel2svg first reduces the image to a few flat layers, each with
one colour and opacity, and VTracer only traces the shape of each layer.

| Step | Function | What happens |
|---|---|---|
| 1 | `_load` | Read the file, turn it upright, and make it RGBA. |
| 2 | `_cut_background` | Optional. Make the plain area touching the edges transparent. |
| 3 | `_palette` | Pick the main colours. |
| 4 | `convert` | Enlarge a small image, up to 8 times, towards 2048 pixels, so curves come out smooth. Images longer than about 1365 pixels are not enlarged. |
| 5 | `_classify` | Give each pixel to a colour, or leave it transparent. |
| 6 | `_remove_fringes` | Move blended edge pixels from a wrong third colour to a neighbour. |
| 7 | `convert` | Smooth away slivers, only in enlarged images. |
| 8 | `_layers` | Order the layers from the largest area up. |
| 9 | `_trace`, `_paint` | Trace each layer into cubic Béziers and write it as one SVG group. |

The SVG keeps the image's own width and height. Its `viewBox` is in enlarged pixels.

## Presets

The steps above are the `flat` preset, made for flat artwork. Two more were tuned on nine
paintings and eight product photos:

| Preset | What changes | Why |
|---|---|---|
| `painting` | Longest side 1600, 3 pixel median, then VTracer groups the colours itself (`_cluster`: speckle 10, colour precision 6, layer difference 32). Steps 3 to 9 are not used. | A painting has hundreds of shades. A palette of 24 turned them into tens of thousands of crumbs, and 8 lost whole colours. |
| `photo` | Longest side 2048, 3 pixel median, the edge of a cut-out trimmed by 2 pixels, labels smoothed with a 5 pixel window, speckle 6. | Grain makes crumbs; the mask of a cut-out carries a rim of the old background. |

Paintings still need their sheet cropped out of the photo first, and product photos their
background removed. This service only removes a plain background (`cut_background`).

## Picking the colours

`_palette` is the step that most decides how a result looks, so change it with care.

1. Pixels fainter than about 3% opacity are ignored. A pixel unlike its neighbours is
   mostly edge blending, so it counts a tenth.
2. Pixels are grouped, 32 levels per channel. Each group's average colour is a candidate.
3. The most common candidate is taken first. Then, one at a time, the most common
   *popular* candidate that is not within `MERGE_DISTANCE` of a colour already taken.
   Popular means 0.2% of the weighted pixels, or a small solid patch: 40 pixels (0.01% in
   large images) that stay flat over a wider reach and are not faint.
4. When no popular candidate is left but over 5% of the picture still matches badly, as in
   photos and gradients, it goes on with candidates that are both common and far off.
5. A few rounds of k-means refine the colours. Where one shade holds over half of a group,
   that exact shade is kept.

It stops at the colour limit. The default limit is `DEFAULT_COLORS` in `converter.py`. The
page's slider repeats that number, and a test keeps the two equal.

### Tried and rejected: forcing small details into 16 colours

At 16 colours, a detailed cartoon used several on near-identical shades and none on a small
green figure. We tried giving up one of two close shades for a clearly different colour,
judging "different" with colour weighted above brightness, or in the Oklab colour space.
Some variants kept the green, but they left blotches and speckles elsewhere, and the
refinement in step 5 could drag the new colour back. Raising the default to 24 was cleaner
and closer to the original, at the cost of larger files.

## Rules a change must not break

- **Compare colours premultiplied by opacity.** Otherwise the hidden colour of invisible
  pixels counts.
- **Translucent layers never overlap.** Stacked opacity would add up and darken them.
- **Opaque layers reach under the layers above them,** so that no hairline gaps show. Stray
  pixels join only the bottom layer, where they cannot bump an outline.
- **Do not smooth images at original size.** It erases thin lines.
- **`ConversionError` messages are shown to users.** Keep them plain, with no internals.
- **`app.py` needs `API.md` and `static/index.html` when it runs.** Without `API.md` it does
  not start.
- **`/api/v1` keeps its parameters and response formats,** and `/convert` keeps answering
  for older callers. When a default changes, raise the version in `app.py` and say so in
  `CHANGELOG.md`.
- **The upload limit stays below the host's own,** so users get a readable message.

## Deployment

- Vercel finds the FastAPI app in `app.py`. There is no `vercel.json`.
- A push to `main` is built at once but goes live only when the GitHub check **Unit tests**
  passes (a Vercel Deployment Check). A version that fails stays staged and the live site
  keeps the previous one. **Force Promote** on the deployment's page releases it anyway.
  To undo a release, revert the commit and push.
- Vercel sets `VERCEL`, which lowers the upload limit. `API_KEYS` is the only setting an
  operator adds: see [Configuration](README.md#configuration).
- The rate limit is a Vercel Firewall rule on the project, not in the repository. It counts
  every `POST`, so do not add a `POST` route that is not a conversion without changing it.
- The project's assigned addresses are public. The separate address of each deployment
  asks for a Vercel sign-in.

The current live site is described in [HANDOVER.md](HANDOVER.md).

## Checking a change

Run the tests as described in [Contributing](README.md#contributing). The tests do not
judge how a result looks, so after changing `converter.py`, convert a few images and look.
