# Product plan

narimato.com for iPhone: choose or take a photo, the app lifts the subject off its
background, simplifies it into flat colour shapes and gives you an SVG to save or share.
It all happens on the phone.

Decided by the owner on 2026-12-13: **completely free, no advertising, no purchases,
private**, and **usable inside any creative workflow**, including sending results to an API.

Technical decisions are in [ARCHITECTURE.md](ARCHITECTURE.md). Stages, gates, roles and the
handover are in [docs/delivery.md](docs/delivery.md). Work and order are on the
[project board](https://github.com/users/moldovancsaba/projects/81).

## Who it is for

Freelancers and enthusiasts, who get a free and private tool that helps with real work
(owner, 2026-12-13). Two uses to prove:

- **Draft artwork from a prop.** Photograph an object on a plain background in good light,
  tap once, drop the SVG into a design tool, then scale and recolour it. It is a working
  draft and a stand-in until the professional artwork exists, not finished artwork: edges follow the photo and lettering becomes shapes.
- **Pet portraits** that can be printed at any size and edited.

Not the aim: stickers (iPhone makes those) or shop listing photos (shops want ordinary
images).

## Jobs, promise and measures

*Draft for the owner's approval ([#34](https://github.com/moldovancsaba/pixel2svg/issues/34)).*

**Promise:** a photo in, an editable vector draft out, free and private, on your iPhone.

| When ... | I want ... | so that ... |
|---|---|---|
| I need artwork of an object before the professional version exists | to photograph it and get an editable SVG | I can start the layout now and swap it later |
| I want a picture of my pet at any size | a one-tap illustration | it prints sharp and I can recolour it |
| My child drew or painted something | to photograph it and get a clean SVG | it can be printed at any size (owner, 2026-12-13) |
| I have a flat sign, mark or drawing and no file | clean shapes | I can reuse it (not yet tested on drawings or logos) |
| I already work in other tools | the result to arrive there | I do not move files by hand |

| Measure, three months after release | Target (proposed) | Source |
|---|---|---|
| People who say they used a result in real work | at least 5 | Reviews, support messages, testers |
| App Store rating | 4.5 or better | App Store Connect |
| Sessions without a crash | 99.5% or better | Xcode Organizer, from users who share diagnostics |
| Installs | watched, no target | App Store Connect |

No tracking is added to measure anything.

## One app, no login

Decided by the owner on 2026-12-13. One tap makes the SVG, and it lands in the user's own
collection. There are no Personal and Pro versions, no account and no server of ours.

- Results are real SVG files: rename them, sort them into folders, find them in Files.
- With iCloud Drive on, they follow the user to their other Apple devices. We cannot see them.
- Hashtags and finding by hashtag follow after 1.0.
- Shortcuts can send results anywhere, or fetch saved ones into a workflow.

## Evidence

Measured on a Mac on 2026-12-13 with three of Apple's sample camera photos and one
product shot. "Website" is the pixel2svg converter, made for flat artwork.

| Picture | Website | vtracer, whole photo | vtracer, subject only |
|---|---|---|---|
| Leaf | 3.6 MB, 15,116 shapes | 941 KB, 886 | 45 KB, 46 |
| Waterfall | 4.8 MB, 28,296 | 370 KB, 146 | no subject found |
| Flower bed | 14.7 MB, 80,284 | 1.6 MB, 1,562 | 1.4 MB, 1,371 |
| Shoe | 803 KB, 3,705 | 259 KB, 227 | 324 KB, 252 |

- The result is a clean illustration, not a copy of the photo: fine detail is lost.
- Cutting out the subject works very well for one clear object and finds nothing in a
  landscape, so "whole photo" must always work.
- Semi-clear edge pixels leave a thin outline. Removing them before tracing fixes it.
- Faces and people are not tested yet, and are probably the hardest case.

The comparison pictures stay on the owner's computer (they contain the owner's image).

Nine of the owner's photos, the same day, also on a Mac:

- In full colour almost every shape has its own colour, which is hard to edit.
- With 8 colours, shapes grouped by colour and a base layer behind them, pet and product
  cut-outs had 255 to 504 shapes (285 to 610 KB) with no gaps.
- Pet portraits are clearly better at *fine* than at *medium*.
- Small accents can still be lost: green eyes turned grey.
- Drafts have not yet been opened in design tools.

Nine paintings and eight product photos, the same day, on a Mac with the website converter
(details in [#36](https://github.com/moldovancsaba/pixel2svg/issues/36)):

- Cut out the sheet first, then keep every shade: paintings look like the original at about
  0.5 to 1.7 MB.
- Cut out the object, smooth the grain: about 50 to 700 KB.

## Version 1.0

Features, cuts and requirements are in [docs/requirements.md](docs/requirements.md).
Later ideas are issues on the [board](https://github.com/users/moldovancsaba/projects/81).

## Price and privacy

Free, with no advertising and no purchases. No account, analytics or tracking. A photo leaves
the phone only when the user sends it somewhere. A result also goes to the user's own iCloud
Drive, if that is on.

## Apple's rules that shape this

- [Guideline 4.2](https://developer.apple.com/app-store/review/guidelines/): an app must be
  more than a repackaged website.
- Guideline 5.1.1: a privacy policy linked in the listing and in the app.

## Risks

| Risk | Answer |
|---|---|
| People do not like the look on their photos | The first milestone ends with a go or no-go on the owner's iPhone |
| The engine has not been built for iPhone yet | It is in the first milestone |
| Many converter apps exist, several private | One-tap colour art of a subject, Shortcuts for any workflow, free with nothing to pay or watch |
| iOS limits background and share-sheet work | Prove both routes on a real iPhone before relying on them |
| iCloud sync needs the paid developer membership | It exists ([publisher setup](docs/legal/publisher.md)); the collection also works without iCloud |
| Busy scenes make large files | Size warning and limit; simpler levels, fewer colours |
| A draft is awkward to edit in a design tool | Open drafts in real design tools before the go or no-go |
