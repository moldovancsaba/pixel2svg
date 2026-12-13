# Name, character and icon

Task [#43](https://github.com/moldovancsaba/pixel2svg/issues/43).

## Name: narimato.com

Decided by the owner on 2026-12-13, with the `.com`. The owner owns
[narimato.com](https://www.narimato.com/). App Store names may contain a domain, as
*Booking.com* does.

| Check, 2026-12-13 | Result |
|---|---|
| US App Store search | No app named "narimato" |
| US trademark register (USPTO) | No mark "narimato" |
| EU trademark register (EUIPO) | **Not checked**: the search could not be reached |

Apple confirms a name only when it is reserved in App Store Connect.

- Under a home screen icon, 12 characters is at the edge of what fits. Check on a phone; if
  it is cut off, show *narimato* there.
- The repository, the engine and the web converter keep the name `pixel2svg`. File names start
  with `narimato-`.

narimato.com is the app's site since 2026-12-13; see [website.md](website.md).

## Character: Narimato

Decided by the owner on 2026-12-13: **he is Narimato**, an anime character in the owner's own artwork. The face
is split down the middle: full colour on the left, vector paths and anchor points on the
right. It shows what the app does without words.

The owner supplied three pieces:

| Artwork | Use (proposed, except the icon) |
|---|---|
| Split emblem | The logo; its face is the icon |
| Full-colour emblem | Small sizes, print, the logo as SVG |
| City scene | The website and launch posts |

The city scene cannot be an App Store screenshot: those must show the app in use
([guideline 2.3.3](https://developer.apple.com/app-store/review/guidelines/)). Apart from the
large sign, its Japanese lettering is not real words; fix or blur it before publishing.

The artwork is kept on the owner's computer, not in this repository; how the development
team gets it is in [delivery.md](delivery.md#before-the-team-starts). **To confirm:** where it
comes from. If an AI tool made it, check that the tool's terms allow use as a logo, and note
that such art may get no copyright protection.

**Where he appears (proposed):** he greets people on the first screen and sits in About. He
stays off the working screens, so the user's own picture has the room.

## Icon

Decided by the owner on 2026-12-13: **the face only**. The whole artwork is unreadable at
60 pixels; the face crop is still recognisable. It is also the website's header mark and tab icon. The whole artwork suits the website and the
store pictures.

## Look

Decided by the owner on 2026-12-13: the logo's look, not a white and blue template. It
should feel painted and then turned into SVG by our own app.

- One dark look: the rainy neon night of the logo's left half. Colours are sampled from it.
- Square corners everywhere. Buttons are plain rectangles.
- No smooth gradients: bands of flat colour, painted and then traced by our converter.
- Where a shadow would be, flat steps of colour.
- Text on any background keeps at least 4.5:1.

On the website this is one file, [web/src/theme/narimato.ts](../web/src/theme/narimato.ts),
in the design system's brand theme lane, plus the art made by
[web/design.py](../web/design.py). The iPhone app takes the same colours, square buttons
and art on Apple's system components: a tint, a button shape and a background.

The colour values are the constants at the top of that file. The art drawn by the script is in
[web/public/design/](../web/public/design/).

## Examples anyone may use

The owner holds the rights to nine paintings and eight product photos and shares the
examples under [CC0 1.0](https://creativecommons.org/publicdomain/zero/1.0/) (2026-12-13).
Once others have copies, that cannot be taken back. Published: three paintings and three
objects. The sneaker was left out: it is another company's brand. The Narimato character
and the site art are not under CC0.

The originals are on the owner's computer, not in this repository.

## Registration

A trademark is not needed to publish. Decide after the first month of real use.
