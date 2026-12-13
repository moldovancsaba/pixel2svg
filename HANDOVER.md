# Handover

Date: 2026-12-13

## State

- Live at <https://pixel2svg-app.vercel.app>: web page and API (`/api/v1`, see
  [API.md](API.md)). The command line tool works from a copy of the repository.
- Version 1.2.0. Conversions use up to 24 colours unless asked otherwise. `preset` picks
  settings for paintings or object photos.
- The repository is public, under the MIT licence.
- Hosted on Vercel, team `narimato`, project `pixel2svg`. A push to `main` goes live only
  after the GitHub check "Unit tests" passes. The setting is in Vercel: project → Settings →
  Build and Deployment → Deployment Checks.
- Rate limit: 10 conversions a minute per IP address. It is the Vercel Firewall rule
  "Limit conversions" (project → Firewall → Configure), which counts every `POST`. Change or
  switch it off there. Vercel bills it per allowed request (under $1 per million).
- No API key is set on the live site.
- Called png2svg until 2026-12-12. The old address <https://png2svg-psi.vercel.app> and the
  old `/convert` path still work.
- The owner's test artwork, `samples/reference.png`, is only on the owner's computer.

## Where to look

- How it works: [ARCHITECTURE.md](ARCHITECTURE.md)
- Limits and fixed bugs: [KNOWN-ISSUES.md](KNOWN-ISSUES.md)
- Open work: [issues](https://github.com/moldovancsaba/pixel2svg/issues) and the owner's
  project board
