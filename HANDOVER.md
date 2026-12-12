# Handover

Date: 2026-12-12

## State

First version, live at <https://pixel2svg-app.vercel.app> (Vercel team `narimato`, project
`pixel2svg`). Every push to `main` deploys to production. `./run.sh` runs it locally.

Called png2svg until 2026-12-12. The old address, <https://png2svg-psi.vercel.app>, was
left in place.

## Known limits

- Gradients, shading and textures become flat colour bands.
- Photos give very large files.
- Lines 1 px wide can be lost when their edges are soft.
- Large or noisy images can take tens of seconds and close to 2 GB of memory.
- The live site and API are public, with no rate limit: anyone with the address can use
  them, and the usage counts against the Vercel account. API keys are built in but off
  until `API_KEYS` is set.
- On the live site uploads are limited to 4 MB, because Vercel refuses requests over
  4.5 MB. Locally the limit is 20 MB.

## Next

Nothing is scheduled. New work goes on the board.
