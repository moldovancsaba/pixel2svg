# pixel2svg

A web service that converts PNG, JPEG and WebP images to SVG made of cubic Bézier paths and
keeps transparency. Live at <https://pixel2svg-app.vercel.app>; also runs locally.

The `narimato/` folder holds narimato.com, a native iOS app that does this on the phone, and
its website. Both use the one board below.

## Tracking

One board is the single source of truth:
[{pixel2svg} - From IDEA to LIVE](https://github.com/users/moldovancsaba/projects/81).
Track work as items on it. Never create a second board. Open work on the code is also a
GitHub issue added to the board. The repository is public, so private matters stay draft
items on the board.

For the app:

- New issues follow the format of
  [general-design-system#81](https://github.com/sovereignsquad/general-design-system/issues/81):
  all sections, with a reason where one does not apply.
- `HVB:` is the execution order. `Depends on:` lists what must be finished first.
- Move an issue to In Progress when starting it; closing it moves it to Done.

## Documents

One place for each thing. Link to it; do not repeat it.

- The files, the conversion and design rules: `ARCHITECTURE.md`. Read it before changing code.
- The API: `API.md`, also shown at `/docs`
- Limits and fixed bugs: `KNOWN-ISSUES.md`. Add every fixed bug there.
- Current state of the live site: `HANDOVER.md`
- The app: `narimato/PLAN.md` for the product, `narimato/ARCHITECTURE.md` for technical
  decisions and contracts, read before writing app code; `narimato/docs/delivery.md` for what can
  be coded

Start the service with `./run.sh`.

## Backlog rules, app

**Definition of Ready.** Work may start when its issue has a clear outcome, testable
acceptance criteria, its dependencies closed, any decision it needs from the owner made, and
for screens an approved layout and wording.

**Priority**, in this order: how many jobs in `PLAN.md` it serves; the evidence that people
need it; its cost; its risk to privacy, simplicity or the release.

**Review** the backlog after each release. An idea without evidence stays in IDEABANK. A
cut idea moves to Declined with the reason.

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
- Never commit the owner's images, keys, certificates or private details.
- iOS UI follows Apple's Human Interface Guidelines with system components only.
- Web pages of the app use only the General Design System.
- The app has no third-party analytics, ads or tracking, and makes no network requests.
- Commits are authored as the repository owner and carry no AI attribution.
- `AGENTS.md` is canonical. `CLAUDE.md` is a byte-identical copy (`cp AGENTS.md CLAUDE.md`).
