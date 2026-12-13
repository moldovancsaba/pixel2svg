# pixel2svg

A web service that converts PNG, JPEG and WebP images to SVG made of cubic Bézier paths and
keeps transparency. Live at <https://pixel2svg-app.vercel.app>; also runs locally.

## Tracking

One board is the single source of truth:
[{pixel2svg} - From IDEA to LIVE](https://github.com/users/moldovancsaba/projects/81).
Track work as items on it. Never create a second board. Open work on the code is also a
GitHub issue added to the board. The repository is public, so private matters stay draft
items on the board.

## Documents

One place for each thing. Link to it; do not repeat it.

- The files, the conversion and design rules: `ARCHITECTURE.md`. Read it before changing code.
- The API: `API.md`, also shown at `/docs`
- Limits and fixed bugs: `KNOWN-ISSUES.md`. Add every fixed bug there.
- Current state of the live site: `HANDOVER.md`

Start the service with `./run.sh`.

## Gate, before every commit

```sh
uv pip install --python .venv/bin/python -r requirements-dev.txt
.venv/bin/python -m unittest
```

GitHub runs the same tests on every push, and the live site takes a new version only when
they pass.

After changing `converter.py`, also convert an image and look at the result:

```sh
.venv/bin/python converter.py docs/example.png /tmp/example.svg
```

If `samples/reference.png` exists, convert it too, with `--cut-background`.

## Rules

- Done is better than perfect.
- Never commit the owner's images, keys or private details.
- Commits are authored as the repository owner and carry no AI attribution.
- `AGENTS.md` is canonical. `CLAUDE.md` is a byte-identical copy (`cp AGENTS.md CLAUDE.md`).
