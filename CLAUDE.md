# pixel2svg

A local web service that converts PNG, JPEG and WebP images to SVG made of cubic Bézier paths and
keeps transparency.

## Tracking

One board is the single source of truth:
[{pixel2svg} - From IDEA to LIVE](https://github.com/users/moldovancsaba/projects/81).
Track work as items on it. Never create a second board.

## Code

- `converter.py`: the conversion, also a command line tool
- `app.py`: the web service and API (`POST /api/v1/convert`)
- `API.md`: the API documentation, also shown at `/docs`. Document the API only here
- `static/index.html`: the page
- `test_converter.py`, `test_app.py`: tests
- `docs/`: images used in the README
- `samples/`: the owner's test artwork, kept on their computer and never committed

Start the service with `./run.sh`.

## Gate, before every commit

```sh
uv pip install --python .venv/bin/python -r requirements-dev.txt
.venv/bin/python -m unittest
```

After changing `converter.py`, also convert an image and look at the result:

```sh
.venv/bin/python converter.py docs/example.png /tmp/example.svg
```

If `samples/reference.png` exists, convert it too, with `--cut-background`.

## Rules

- Done is better than perfect.
- Commits are authored as the repository owner and carry no AI attribution.
- `AGENTS.md` is canonical. `CLAUDE.md` is a byte-identical copy (`cp AGENTS.md CLAUDE.md`).
