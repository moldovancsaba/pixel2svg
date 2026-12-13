# Handover: the actual state, 2026-12-13

For the development team: start here.

You are building [narimato.com](../PLAN.md): a free iPhone app that turns a photo into SVG on
the phone, with no account, no tracking and no server.

## What you can code

**Today: nothing.** On the board, #6 and #7 depend on the readiness gate
([#58](https://github.com/moldovancsaba/pixel2svg/issues/58)), and every other build task
depends on them. The gate is open work: preparation is not finished or signed off.

### Ready as soon as the owner opens the gate

Stage M0, *prove the engine*. These twelve need no artwork, no screen design and no further
decision. #6 and #7 can run side by side.

| Order | Issue | What you build | After |
|---|---|---|---|
| 1 | [#6](https://github.com/moldovancsaba/pixel2svg/issues/6) | Xcode project, Swift package modules, protocols and fakes | the gate |
| 1 | [#7](https://github.com/moldovancsaba/pixel2svg/issues/7) | Engine core in Rust: pixels to SVG, progress, cancel, size limits | the gate |
| 2 | [#9](https://github.com/moldovancsaba/pixel2svg/issues/9) | Logging | #6 |
| 2 | [#10](https://github.com/moldovancsaba/pixel2svg/issues/10) | Image preparation in the engine | #7 |
| 2 | [#8](https://github.com/moldovancsaba/pixel2svg/issues/8) | Checks on every pull request | #6, #7 |
| 3 | [#13](https://github.com/moldovancsaba/pixel2svg/issues/13) | Photo loading | #6, #9 |
| 3 | [#11](https://github.com/moldovancsaba/pixel2svg/issues/11) | Three detail levels | #10 |
| 4 | [#14](https://github.com/moldovancsaba/pixel2svg/issues/14) | Subject cut-out | #13 |
| 4 | [#73](https://github.com/moldovancsaba/pixel2svg/issues/73) | Sheet finding for paintings and drawings | #13 |
| 4 | [#66](https://github.com/moldovancsaba/pixel2svg/issues/66) | Colours: 4, 8, full | #11 |
| 5 | [#12](https://github.com/moldovancsaba/pixel2svg/issues/12) | The engine packaged for iPhone, with its Swift wrapper | #6, #7, #66 |
| 6 | [#15](https://github.com/moldovancsaba/pixel2svg/issues/15) | Evaluation build for the owner's iPhone | #11, #12, #14, #66, #73 |

Start the engine from the web converter's
[converter.py](https://github.com/moldovancsaba/pixel2svg/blob/main/converter.py), and the two
cuts from [web/vision.swift](../web/vision.swift). M0 ends when the owner runs the evaluation
build and says go or no-go.

### Not ready, even with the gate open

| Issues | What | Waits for |
|---|---|---|
| #16, #17, #22 | Conversion model, SVG preview, About | Go or no-go (#15) |
| #18, #19, #20, #21 | Screens | Go or no-go, and sign-off of flows, words and prototype (#44 to #47) |
| #60, #61, #64 | Shortcuts and share sheet | The workflow test (#59): no design tool or API is named, nothing is tried on an iPhone |
| #62, #63 | Collection and iCloud | The screens; iCloud also needs signing set up (#26) |
| #23, #24, #25 | Interruptions, end-to-end tests, accessibility | The screens |
| #28, #29, #30 | Icon, privacy manifest, release automation | The app; the icon also the artwork |
| #26, #31, #32, #33 | Apple setup, TestFlight, App Store | The owner: releasing is the owner's job ([why](legal/publisher.md#working-with-an-outside-team)) |
| #65, #67 to #71 | Later ideas | Not part of 1.0 |

The web pages ([#27](https://github.com/moldovancsaba/pixel2svg/issues/27)) are built and
live. Only the link from the About screen is left.

## Before the team starts

The owner's checklist, [#74](https://github.com/moldovancsaba/pixel2svg/issues/74). None of
it is done:

- The team can read the repository but cannot change it or use the board.
- No agreement on who owns the code is recorded.
- The artwork and test photos are on the owner's computer, not sent. M0 needs no artwork.
- The decisions, among them opening the gate for M0, are not made.

## What exists, and what does not

| | State |
|---|---|
| App code | None. The one Swift file, `web/vision.swift`, is a Mac script |
| On an iPhone | Nothing has run: engine, cuts, Shortcuts and share route are untried |
| Website | Live at <https://www.narimato.com>, code in [web/](../web/README.md), checks pass |
| Clickable prototype | <https://prototype.doneisbetter.com/narimato/>, not tried on a real iPhone or with VoiceOver |
| Web converter | At the root of this [repository](../../README.md), which is public |
| Documents | Drafts. None is signed off; the requirements are provisional |
| Preparation tasks | 1 done, 10 waiting for the owner's review, 6 in progress, 9 not started |
| Not started | Usability test (#48), accessibility review (#49), privacy and threat review (#51), test and release plan (#52), legal texts (#53), store checklist (#54), website page designs (#56, though the site is live), support plan (#57), the gate (#58) |
| Users | Nobody has been asked whether they want this (#37) |
| Estimates and dates | None |

## Stages and roles

| Stage | Ends when |
|---|---|
| M0 · Prove the engine | The owner's go or no-go (#15) |
| M1 · Version 1.0 build | Every [requirement](requirements.md) passes its test |
| M2 · TestFlight beta | The exit criteria of #31 are met |
| M3 · App Store 1.0 | The app is in the App Store |

| The owner | The team |
|---|---|
| Decides, signs off, gives go or no-go | Designs within the architecture; writes code, tests and documentation |
| Releases to TestFlight and the App Store | Builds and tests in the Simulator and on its own iPhones |
| Supplies artwork, test photos and testers | Keeps the pictures out of the repository unless the owner decides otherwise |

## What may go wrong

- The website's and the prototype's pictures were made on a Mac by the web converter. The app's
  engine may not match them.
- Each iPhone risk has a proof step and a fallback in
  [the risks](../ARCHITECTURE.md#risks-and-how-each-is-proven-early).
- Drafts with 4 or 8 colours can lose small accents, and none has been opened in a design tool.
- The EU trademark register has not been searched for the name ([brand.md](brand.md)).

## Your machine

- A Mac with Xcode 27.
- Rust through `rustup`, with the targets `aarch64-apple-ios` and `aarch64-apple-ios-sim`.
- `cargo-about`, for the licence texts.
- Your own iPhone for device checks. The owner's Apple account cannot sign your builds.

Build and test commands arrive with the project skeleton (#6).

## How to work

- The rules are in [AGENTS.md](../../AGENTS.md), with the Definition of Ready.
- One [project board](https://github.com/users/moldovancsaba/projects/81). One branch and one
  pull request per issue; sections 18 to 22 of the issue say what done means.
- A contract changes in [ARCHITECTURE.md](../ARCHITECTURE.md) in the same pull request as the code.

## Read next

1. [PLAN.md](../PLAN.md): what and why
2. [ARCHITECTURE.md](../ARCHITECTURE.md): modules, contracts, limits
3. [Requirements](requirements.md): what 1.0 does and how each point is tested
4. [Screens](ux/flows.md), [wireframes](ux/wireframes.md), [words](ux/copy.md), [look](brand.md#look)
5. [Publisher setup](legal/publisher.md): the Apple account and its limits
