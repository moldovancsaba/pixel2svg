# Screens and flows

Task [#44](https://github.com/moldovancsaba/pixel2svg/issues/44). **Draft for the owner's
approval.** Based on the provisional [requirements](../requirements.md).

## One home screen

The library is home. It is empty on first launch and fills itself. No onboarding screens.

```mermaid
flowchart TD
  L[S1 Library] -->|Choose photo| P[S2 System photo picker]
  L -->|Take photo| C[S3 System camera]
  P -->|photo| R[S4 Result]
  C -->|photo| R
  P -->|cancel| L
  C -->|cancel| L
  X[S8 Share from another app] -.->|when the app is next opened| R
  R -->|Done, already saved| L
  L -->|tap a file| V[S5 Saved file]
  L -->|tap a folder| F[S6 Folder]
  F --> V
  V -->|back| L
  L -->|About| A[S7 About]
  A --> L
```

## Result screen

```mermaid
stateDiagram-v2
  [*] --> Loading
  Loading --> Converting
  Loading --> Failed: unreadable or unavailable
  Converting --> Result
  Converting --> Failed: any error
  Result --> Converting: a setting changes
  Failed --> Converting: retry or simpler level
  Converting --> [*]: cancel
  Failed --> [*]: close
  Result --> [*]: done
```

## Screens, states and exits

| Screen | States | Way out |
|---|---|---|
| S1 Library | empty, filled, iCloud off, files still downloading | Every button |
| S2 Photo picker | system | Choose or cancel |
| S3 Camera | system; permission asked, denied, no camera (button hidden) | Capture, cancel, Open Settings |
| S4 Result | loading, converting, result, no subject, large file, failed | Cancel, Done, another photo |
| S5 Saved file | shown, downloading from iCloud, delete confirmation | Back |
| S6 Folder | empty, filled | Back |
| S7 About | one page | Back |
| S8 Share entry | photo received, not an image | Done |

A saved file cannot be converted again: the photo is not kept. The settings live on S4 only.

## Interruptions

| What happens | Behaviour |
|---|---|
| The app goes to the background while converting | It finishes if iOS allows, else starts again on return |
| A new photo arrives while converting | The newest wins |
| Memory pressure | Stop, explain, offer a simpler level |
| No network | Everything works; a photo stored only in iCloud says it needs a connection |
| Phone storage full | Explain; keep the result on screen so it can be shared |

Every error case in [ARCHITECTURE.md](../../ARCHITECTURE.md#errors) is the *failed* state of S4;
the words are in [copy.md](copy.md).

A painting or drawing on paper needs no extra screen: the sheet is found automatically when
*Subject only* is on ([requirements](../requirements.md) F19).

## Clickable version

<https://prototype.doneisbetter.com/narimato/> walks these screens and states in the app's look.
Where it differs from this page or from [copy.md](copy.md), these two win. In it, Share and
Delete work on one selected file at a time and Move on many: proposed, not yet approved.
