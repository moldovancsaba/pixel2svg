# Competing apps and web tools

Checked 2026-12-13, US App Store. For [issue 30](https://github.com/moldovancsaba/pixel2svg/issues/35).

## Answer first

- **The space is crowded.** Nine searches returned 96 different apps, many of them unrelated,
  but with many direct converters, several released in 2026 and still unrated.
- **Our planned selling points are not unique.** On-device tracing, privacy and background
  removal are already offered, together in the case of Cutline.
- **Users of tracing apps complain about three things about equally:** payment, apps that
  fail or crash, and saving the file. Since 2025 payment leads, on a small sample.
- **App Review risk is real but manageable** if the app is clearly different (see below).
- **Recommendation:** do not build "another converter". Aim at one job the others treat as a
  side feature, make it work in one tap, and prove it looks good before designing anything.

## Direct competitors

| App | Price | Runs | In → out | Privacy label | Rating |
|---|---|---|---|---|---|
| [The Vector Converter](https://apps.apple.com/us/app/id973738775) | free; subscription from $1.99 or lifetime $12.99–29.99 | not stated | many formats → SVG, EPS, PDF, DXF and more | data linked to you | 4.6 (4,865) |
| [Vector Q](https://apps.apple.com/us/app/id599309610) | free; upgrade $7.99 | not stated | pictures → editable vectors, SVG, PDF | not collected | 4.2 (1,669) |
| [SvgTrace Classic](https://apps.apple.com/us/app/id6444320997) | $12.99 | not stated | JPEG, PNG, WebP → SVG, PNG | not collected | 4.5 (178) |
| [SvgTrace Pro](https://apps.apple.com/us/app/id6760909927) | free; $17.99 a month or $119.99 a year | mentions cloud sync and sign-in | PNG, JPEG, photos → SVG, PNG, PDF | not collected | 1.0 (1) |
| [PNG to SVG: Vector Converter](https://apps.apple.com/us/app/id6737781372) | free; $1.99–4.99 and yearly $19.99–49.99 options | not stated | JPEG, PNG → SVG | not collected | 4.0 (16) |
| [Cutline](https://apps.apple.com/us/app/id6805730750) | 7 days free, then $9.99 once | on device | photos, sketches, logos → SVG, DXF, PNG, PDF | not collected | none yet |
| [Stencilsmith](https://apps.apple.com/us/app/id6819163438) | free to start; Pro $14.99 once | on device | photos, sketches → SVG, PDF, PNG | not collected | none yet |
| [PicSvg](https://apps.apple.com/us/app/id6762873671) | free, no purchases listed | on device | photos, logos, drawings → SVG | **tracking, linked to you** | 4.4 (8) |
| [SVG Converter: Image to SVG](https://apps.apple.com/us/app/id6777888034) | free, no purchases listed | mentions uploads | PNG, JPEG, WebP, HEIC → SVG | data linked to you | 4.4 (26) |
| [SVG Converter, SVG to PNG](https://apps.apple.com/us/app/id1567057122) | free with ads | says "local engine" | SVG and raster, both ways | tracking, linked to you | 3.8 (24) |

Privacy labels are what each developer declares; Apple does not verify them. PicSvg's text
says it collects no data while its label lists tracking.

### What users praise and complain about

From written reviews in the US store, summarised. Apps not listed have no or too few reviews.

| App (reviews read) | Praise | Complaints |
|---|---|---|
| The Vector Converter (141) | easy; many formats | empty or failed files; subscription charges; black and white when colour was wanted |
| Vector Q (150) | many art styles; fine control; long-time users | cannot save without paying, found only at export; crashes; confusing editor |
| SvgTrace Classic (19) | easy; files open in cutting software; pay once | freezes and crashes; messy on textured pictures; pay before trying |
| PNG to SVG (6) | does the job; helpful support | moved to subscription; export failed |
| SVG Converter, SVG to PNG (7) | (none of substance) | heavy advertising; conversion fails |

## Other ways people do this today

| Tool | Where | Price | Note |
|---|---|---|---|
| [Adobe Capture](https://apps.apple.com/us/app/id1040200189) | iPhone | free | camera to vectors with 1 to 32 colours; 4.8 (24,343); last updated 2023 |
| [Linearity Curve](https://apps.apple.com/us/app/id1219074514) | iPhone, iPad | free to download | full design app with auto-trace; 4.5 (14,525) |
| [Vector Magic](https://vectormagic.com/pricing) | web, desktop | about $9.95 a month online, $295 desktop | free to preview, pay to download |
| [Vectorizer.AI](https://vectorizer.ai/pricing) | web | about $9.99 a month (third-party listings) | free to upload and preview |
| [SVGcode](https://svgco.de/) | web | not checked | converts raster images to SVG |

Cutting-machine software (Cricut Design Space, Silhouette, xTool) is mostly where the SVG goes
next; xTool's iPad app also converts pictures to paths.

## Complaint themes

Written reviews with three stars or fewer of seven tracing apps, matched by keyword, so one
review can count twice.

| Theme | All years, 2015–2026 (111 reviews) | Since 2025 (19 reviews) |
|---|---|---|
| Payment: paywall, subscription, charges | 31 (27%) | 10 |
| Does not work, crashes, freezes | 31 (27%) | 5 |
| Saving, exporting or finding the file | 25 (22%) | 4 |
| Result quality, or empty or broken output | 21 (18%) | 4 |
| Advertising | 3 (2%) | 3 |

Two general file converters from one developer (The Vector Converter and The Image Converter)
are kept apart: they alone have 227 such reviews, 61% about payment.

Written reviews lean negative: the same apps often have high star averages.

## Gaps and positioning

What the evidence suggests is under-served:

1. **A colour photo of a person, pet or object, made into good-looking art with no settings.**
   The direct apps lead with logos, line art, cutting files or manual controls. Cutline
   and SvgTrace Pro accept photos and remove backgrounds, so they are close.
2. **No surprise at the end.** Full preview, then save and share with no paywall.
3. **It works or says why.** The exported file is the previewed one and is easy to find.

**Proposed positioning (to be tested, not decided):**

> For people who want their pet, friend or favourite thing as clean vector art: one tap on
> iPhone, free, no account, nothing uploaded.

Three differentiators, none unique on its own:

1. Subject-first photo art that looks right without touching a setting.
2. Free, with no paywall, account or advertising.
3. Honest and reliable: the preview is the file, clear errors, no tracking.

**Owner's decisions (2026-12-13):** fully free, no advertising, private, and usable inside any
creative workflow including an API. None of the 96 apps' descriptions mentions an API, and no
converter among them mentions Shortcuts or Siri, so workflow integration is a fourth
differentiator.

The first is the only one that would make someone tell a friend, and it is unproven. If the
[quality study](https://github.com/moldovancsaba/pixel2svg/issues/36) does not show it,
reposition before any design.

The other direction, cut-ready files for crafters, has clear demand signals but Cutline and
Stencilsmith already offer editing, layers and real-size export.

## App Review risk

- **[Guideline 4.2](https://developer.apple.com/app-store/review/guidelines/#minimum-functionality),
  minimum functionality: low.** On-device conversion with preview, cut-out, detail levels and
  sharing is more than a wrapped website.
- **[Guideline 4.3(b)](https://developer.apple.com/app-store/review/guidelines/#spam), spam:
  moderate.** Apple says "Don't submit apps that are indistinguishable from what's already widely
  available." In crowded categories it expects a meaningfully different or better experience.
  Vectorisers are not among the categories it names.
- **Mitigation:** ship the differentiator in 1.0, describe the app by what it makes rather than as
  a converter, and explain the difference in the review notes.

These ratings are a judgement, not Apple's.

## What this changes

| Where | Change |
|---|---|
| [Scope](https://github.com/moldovancsaba/pixel2svg/issues/40) | name a delighter that the direct apps do not offer; "private" is expected, not a headline |
| [Quality study](https://github.com/moldovancsaba/pixel2svg/issues/36) | judge colour photos of subjects, side by side with another app's result |
| [Interviews](https://github.com/moldovancsaba/pixel2svg/issues/37) | include crafters; ask about colours, single layer, DXF and real size |
| [Price](https://github.com/moldovancsaba/pixel2svg/issues/38) | free with no paywall removes one of the most common complaints |
| [Screen flows](https://github.com/moldovancsaba/pixel2svg/issues/44) | decide on opening a photo from the Photos share sheet (Cutline has it) |
| Later features | DXF export, colour count, real-size export |

## Limits of this research

- **No side-by-side output comparison.** It needs pictures uploaded to other services or apps
  installed on an iPhone; neither was done. It is the main thing still missing.
- US store only. Search results and reviews change over time.
- Features come from store descriptions; no competing app was run.
- No trademark or name check. No app named "pixel2svg" appeared in these searches; see
  [name and brand](https://github.com/moldovancsaba/pixel2svg/issues/43).

## Sources

Apple's [iTunes Search API](https://itunes.apple.com/search?term=image+to+svg&entity=software&country=us)
and customer review feed, the App Store pages linked above, the pricing pages linked above, and
the App Review Guidelines.
