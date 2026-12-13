# Changelog

## 1.2.0 (2026-12-13)

- New `preset` option, also on the web page: `painting` for paintings and drawings on
  paper, `photo` for photos of objects. The default, `flat`, converts as before.
  Painting and photo results are traced at 1600 and 2048 pixels at most.

## 1.1.0 (2026-12-13)

- The default is 24 colour layers, up from 16, so small details keep their own colour.
  Richer pictures now give larger files and take longer.
- Tests for three earlier fixes that had none.
- GitHub runs the tests on every change, and the live site takes a new version only when
  they pass.

## 1.0.0 (2026-12-12)

- First version: web page, HTTP API and command line tool.
- Keeps transparency, including half-transparent areas.
- Optional removal of a plain background.
- Deployed to Vercel. Uploads there are limited to 4 MB.
- Accepts JPEG and WebP as well as PNG, and turns phone photos the right way up.
- Renamed from png2svg to pixel2svg.
- API for other services at `/api/v1`, documented in `API.md` and at `/docs`, with
  optional API keys. The old `/convert` address still answers.
- Full README with an example and screenshot, and an MIT licence.
- Architecture document, one list of limits and fixed bugs, and explanations of the
  converter's tuned numbers.
- The live site limits each IP address to 10 conversions a minute, and the web page says
  so when the limit is reached.
