# Requirements for version 1.0

Tasks [#40](https://github.com/moldovancsaba/pixel2svg/issues/40) (scope) and
[#41](https://github.com/moldovancsaba/pixel2svg/issues/41) (specification).

**Provisional.** Waits for the quality study (#36), the interviews (#37), the workflow test
(#59) and the owner's approval. Why the app exists: [PLAN.md](../PLAN.md).

## Scope

### Must: without it the job fails

| Feature | Job it serves |
|---|---|
| Choose or take a photo | Get the object or pet in |
| Convert on the phone with good defaults | One tap, private |
| Subject only | A draft without the background |
| Paintings and drawings on paper: the sheet alone, straightened | A child's drawing or a painting becomes artwork (owner, 2026-12-13) |
| Colours 8, 4 or full, one layer per colour | Recolour in a design tool |
| Detail: simple, medium, fine | Trade likeness against file size |
| Compare with the original | Judge the result before using it |
| Share, save to Files, copy | Put it into the workflow |
| Shortcuts action, share sheet entry | Any workflow, an API included (owner decision) |
| Collection with names and folders, iCloud | Keep and find results (owner decision) |
| Privacy policy, licences, accessibility | Publishing, and use by everyone |

### Delight: the reason to tell a friend

A photo of a prop becomes a draft that is already sorted into colour layers.

### Later, one issue each on the board

Hashtags, gradients, PNG export, a logo mode, an iPad layout, more languages.

### Not planned

| Cut | Reason |
|---|---|
| Editing shapes in the app | Design tools do it better |
| Accounts, a server of our own, a web or team library | Free and private, nothing to run |
| Android | A second app; iPhone first |
| A custom camera, batch conversion | No job needs them yet |

### If 1.0 is too big

The list is large for a first version. Cut in this order: the Find action (#64), iCloud sync
(#63), the in-app camera (#20). Each can follow in an update without breaking anything.

## Functional requirements

| ID | The app | Test | Issues |
|---|---|---|---|
| F1 | takes a photo from the system picker without library permission | A chosen photo starts converting; no permission prompt | #13, #18 |
| F2 | takes a photo, asking for the camera only then | Denied camera shows how to allow it | #20 |
| F3 | converts at once: full colour; subject only if found; fine for a cut-out, else medium | Defaults match on both kinds of photo | #14, #16 |
| F4 | turns Subject only on or off; says when there is no subject | A landscape converts whole, with a notice | #14, #19 |
| F5 | offers 8, 4 or full colour | With 4 or 8: at most that many colours, one `<g>` each, no gaps | #66, #19 |
| F6 | offers three levels of detail | File size grows with detail on the test picture | #11, #19 |
| F7 | compares result and original and zooms | Both views reachable without gestures | #17, #19 |
| F8 | shows progress and can cancel | Cancel stops the engine; no late result appears | #7, #16, #19 |
| F9 | shares, saves to Files and copies the SVG | The file opens in Safari on a Mac and in the owner's design tool | #21 |
| F10 | saves every finished result, one file per photo | Changing a setting keeps one file, same name | #62 |
| F11 | renames, moves and deletes files; makes folders | The same names and folders show in Files | #62 |
| F12 | syncs the collection through iCloud Drive when on | A file appears on a second device | #63 |
| F13 | offers *Convert Image to SVG* in Shortcuts | Photo to SVG to an address, file identical | #60 |
| F14 | offers *Find SVGs* in Shortcuts | The newest saved file is returned | #64 |
| F15 | accepts a photo from another app's share sheet | From Photos and from Files it ends in an SVG | #61 |
| F16 | shows privacy policy, support, licences and version | All four reachable | #22, #27 |
| F17 | explains every error and offers a way out | Each error case is reachable in a test | #19, #24 |
| F18 | warns over 2 MB and refuses over 8 MB | Large fixtures show the warning and the error | #11, #19 |
| F19 | cuts a painting or drawing out of its photo and straightens it, when Subject only is on | The reference paintings fill the result without table or floor | #73 |

## Non-functional requirements

| ID | Requirement | Test | Issues |
|---|---|---|---|
| N1 | The app makes no network requests of its own | A full run in airplane mode; no networking code | #8, #24, #51 |
| N2 | No account, analytics, tracking or third-party SDK | Dependency list and privacy manifest | #29 |
| N3 | Default conversion in 5 s or less on the reference iPhone (the model is not chosen yet) | Timed on the device | #15 |
| N4 | Peak memory 600 MB or less | Instruments on the largest photo | #15, #23 |
| N5 | "Still working" after 10 s; stops at 60 s | Slow fixture | #16 |
| N6 | The Shortcuts action finishes or fails within 25 s | Slow fixture through Shortcuts | #60 |
| N7 | Accessibility as in the [baseline](../ARCHITECTURE.md#accessibility-baseline) | Manual pass on every screen | #25 |
| N8 | Works on iOS 18 and on a 375 by 667 point screen | UI tests on the smallest simulator | #6, #24 |
| N9 | SVG has width, height and viewBox, no script, no external links | Engine test | #7 |
| N10 | English only | Review | #46 |

## Gaps found

- N6 is new: added to [#60](https://github.com/moldovancsaba/pixel2svg/issues/60).
- F15: the route must change with what iOS allows, see [workflows](research/workflows.md).
- F19 was missing although the website shows paintings: added [#73](https://github.com/moldovancsaba/pixel2svg/issues/73).
