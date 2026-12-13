# Architecture

The one source for technical decisions and shared contracts. Issues link here and do not
repeat it. Change a contract here, in the same pull request as the code.

Reviewed against the [requirements](docs/requirements.md) on 2026-12-13
([#50](https://github.com/moldovancsaba/pixel2svg/issues/50)). The requirements are still
provisional, and nothing here has run on an iPhone yet.

## Principles

- **Native iOS, following Apple's guidance.** SwiftUI, system components, Apple
  frameworks, [Human Interface Guidelines](https://developer.apple.com/design/human-interface-guidelines).
  No third-party UI libraries. The [brand look](docs/brand.md#look) (one dark appearance, brand
  colours, square buttons, background art) is applied to those components; screens that iOS
  draws (permission box, photo picker, camera, share sheet, alerts) keep Apple's shape.
- **Everything happens on the phone.** The app makes no network requests of its own.
- **Web pages** (privacy, support) use only the
  [General Design System](https://github.com/sovereignsquad/general-design-system).
  It is a web library and does not apply to the iOS app (owner decision, 2026-12-13).
- **One implementation of each thing.** Level settings live only in the engine.

## Platform

| | |
|---|---|
| Minimum iOS | 18.0: the same iPhones as iOS 17 (XS, XR and later), with the Swift Vision API |
| Language | Swift 6, strict concurrency; Rust (edition 2024) for tracing |
| Tools | Xcode 27, Swift Package Manager, `rust-toolchain.toml` pins Rust |
| Devices | iPhone for 1.0 |

## Layout and module rules

The app lives in the `narimato/` folder of the repository, and these paths start there.

```
App/                     Xcode project "Narimato": entry point, Shortcuts actions, Info.plist, assets
ShareExtension/          takes a photo from another app's share sheet
Packages/P2SKit/
  Sources/P2SCore/       types, protocols, converter, conversion model (no UIKit, no SwiftUI)
  Sources/P2SImaging/    photo loading, sheet finding, subject lifting
  Sources/P2SEngine/     Swift wrapper around the engine
  Sources/P2SLibrary/    the collection: files, folders, iCloud, thumbnails
  Sources/P2SUI/         SwiftUI screens
engine/                  Rust crate p2s-engine and its XCFramework build script
web/                     the website
```

`P2SCore` imports no other module. `P2SImaging`, `P2SEngine`, `P2SLibrary` and `P2SUI` import
only `P2SCore` (`P2SEngine` also the binary target). `App` wires them together. So screens can
be built against fakes before the engine exists. The share extension only copies the photo
into the shared App Group. Words the user sees come from
[copy.md](docs/ux/copy.md) and live in a String Catalog.

## Runtime flow

```mermaid
flowchart LR
  A[PhotosPicker or camera] --> B[PhotoLoading<br/>decode, orient, sRGB, max 2048]
  B --> C{Subject only?}
  C -- yes --> S{Sheet of paper?<br/>SheetFinding}
  S -- yes --> T[Straightened sheet]
  S -- no --> D[SubjectLifting<br/>Vision mask]
  C -- no --> E[Tracing]
  T --> E
  D --> E
  E --> F[engine: resize, clean alpha,<br/>median filter, vtracer]
  F --> G[SVG file in tmp] --> H[Preview, share, copy]
```

Pixels stay in Swift and Rust memory. Screens see only the source preview and file URLs.

A `Converter` in `P2SCore` runs these steps and owns the default settings. The screens (through
`ConversionModel`) and the Shortcuts action both call it, so there is one pipeline. Photos are
downsampled while decoding (ImageIO), never decoded at full size first. The camera is the
system camera screen (`UIImagePickerController`).

## Workflow integration

The app makes no network requests, including here. To send a result to an API, the user adds
Apple's Shortcuts step *Get Contents of URL* after the narimato.com action; the address and any
key stay in the user's shortcut.

| Way in or out | How |
|---|---|
| Out | Share sheet, Files, clipboard |
| In and out, automated | App Intent *Convert Image to SVG*: image file in, SVG file out, with detail, colours and subject only |
| Out, automated | App Intent *Find SVGs*: saved files by name and folder, newest first |
| In, from another app | Share extension: it puts the photo in the App Group and asks the user to open the app, which converts it and deletes the photo |

- The intents run in the app and call the same `Converter` and library as the screens.
- A result made by Shortcuts is saved to the collection like any other.
- A shortcut with *Show in Share Sheet* that uses our action is the second way in from other
  apps; it needs no code of its own.
- Its identifier and parameter names do not change after release: users' shortcuts depend on them.
- iOS gives share extensions much less memory than an app, so the extension never converts
  ([research](docs/research/workflows.md)).

## Collection

No login and no server. The collection is a folder of real SVG files.

- Every finished result is saved automatically, named `narimato-YYYYMMDD-HHMMSS.svg` until
  renamed. One file per photo: changing a setting replaces its contents and keeps its name.
- Folders are folders and names are file names, so the collection also shows in the Files app.
- With iCloud Drive on, it lives in the app's iCloud container and iOS syncs it; otherwise it
  stays on the iPhone. The app still makes no network requests of its own.
- Only the SVG is kept, never the photo.
- The library screen is our own SwiftUI grid over that folder, not Apple's document browser:
  the browser cannot show our empty state and lets the user wander out of the collection.
  The cost is building rename, move, delete and folders ourselves, with system controls.
- So that Files shows the same folders: `UIFileSharingEnabled` and
  `LSSupportsOpeningDocumentsInPlace` on the iPhone, and a public iCloud Drive container
  (`NSUbiquitousContainers`).
- In iCloud, every read and write goes through `NSFileCoordinator`, and the list comes from
  `NSMetadataQuery`, which also tells which files are not downloaded yet.
- A name already in use gets `-2`, `-3` and so on, so two results in one second both survive.
- Thumbnails are a cache that can be rebuilt. iOS has no public SVG image loader, so the app
  renders them itself: try `QLThumbnailGenerator` first, else a snapshot of the preview, else
  draw them in the engine.
- The user can put any SVG into this folder through Files. So the preview runs no script and
  blocks every load other than the file itself (a `WKContentRuleList`).

## Domain types

```swift
public enum DetailLevel: String, CaseIterable, Sendable { case simple, medium, fine }
public enum ColourStyle: String, CaseIterable, Sendable { case four, eight, full }
public enum PhotoSource: Sendable { case data(Data), cameraImage(CGImage, orientation: CGImagePropertyOrientation) }

public struct SourcePhoto: Sendable {
    public let id: UUID
    public let image: CGImage            // upright, sRGB, longest side <= 2048
    public let originalPixelSize: CGSize
}

public struct RGBAImage: Sendable {      // 8-bit sRGB, straight alpha, row-major, no padding
    public let width: Int, height: Int
    public let pixels: Data              // count == width * height * 4
}

public struct ConversionSettings: Hashable, Sendable {
    public var detail: DetailLevel
    public var colours: ColourStyle
    public var subjectOnly: Bool
}

public struct LibraryItem: Identifiable, Sendable, Hashable {
    public let id: URL                   // the file or folder
    public let name: String
    public let modified: Date
    public let isFolder, isDownloaded: Bool
}

public struct TraceOutput: Sendable { public let svg: Data; public let shapeCount, width, height: Int }

public struct ConversionResult: Sendable, Equatable {
    public let settings: ConversionSettings
    public let svgURL: URL
    public let byteCount, shapeCount, width, height: Int
    public let duration: Duration
}
```

## Protocols

```swift
public protocol PhotoLoading: Sendable {
    func load(_ source: PhotoSource) async throws(P2SError) -> SourcePhoto
}
public protocol SheetFinding: Sendable {
    /// A painting or drawing on paper, cut out and straightened; nil if no sheet is found.
    func sheet(in photo: SourcePhoto) async throws(P2SError) -> CGImage?
}
public protocol SubjectLifting: Sendable {
    /// The photo with everything but its subjects made transparent; nil if there is no subject.
    func subject(in photo: SourcePhoto) async throws(P2SError) -> CGImage?
}
public protocol Tracing: Sendable {
    /// Cancelling the task stops the engine. `progress` goes from 0 to 1.
    func trace(_ image: RGBAImage, detail: DetailLevel, colours: ColourStyle,
               progress: @escaping @Sendable (Double) -> Void) async throws(P2SError) -> TraceOutput
}
public protocol Converting: Sendable {
    /// The settings used when the user has chosen nothing.
    func defaultSettings(for photo: SourcePhoto) async throws(P2SError) -> ConversionSettings
    func convert(_ photo: SourcePhoto, settings: ConversionSettings,
                 progress: @escaping @Sendable (Double) -> Void) async throws(P2SError) -> ConversionResult
}
public protocol LibraryStoring: Sendable {
    func items(in folder: URL?) async throws(P2SError) -> [LibraryItem]   // nil is the top folder
    func save(_ svg: Data, replacing item: LibraryItem?) async throws(P2SError) -> LibraryItem
    func rename(_ item: LibraryItem, to name: String) async throws(P2SError) -> LibraryItem
    func move(_ items: [LibraryItem], to folder: URL?) async throws(P2SError)
    func delete(_ items: [LibraryItem]) async throws(P2SError)
    func makeFolder(named name: String, in folder: URL?) async throws(P2SError) -> LibraryItem
}
```

## Errors

One enum. The words the user sees are only in [docs/ux/copy.md](docs/ux/copy.md#errors).

| `P2SError` | When | Recovery offered |
|---|---|---|
| `unreadablePhoto` | the data is not an image we can decode | Choose another |
| `photoUnavailable` | a photo stored only in iCloud cannot be fetched | Try again, choose another |
| `nothingToTrace` | no visible pixels to trace | Turn off Subject only, choose another |
| `tooDetailed` | the SVG would pass the size limit | Use a simpler level |
| `outOfMemory` | memory runs out while tracing | Use a simpler level |
| `timedOut` | the time limit passes | Use a simpler level, try again |
| `storageFull` | the result cannot be written | Share, try again |
| `engine(code)` | any other engine failure | Try again, choose another |
| `nameTaken` | a rename or new folder uses a name already there | Choose another name |
| `fileUnavailable` | a saved file is still in iCloud and cannot be fetched | Try again |
| `fileFailed` | a saved file cannot be read, moved or deleted | Try again |
| `cancelled` | the user or a newer request stopped it (not shown) | |

"No subject found" is not an error: the app converts the whole photo and says so. It applies
when neither a sheet nor a subject is found.

## Conversion model

`ConversionModel` is `@MainActor @Observable`, in `P2SCore`.

```
empty ──select──▶ loading ──▶ converting(settings, progress) ──▶ result
                     │                  │  ▲                     │
                     └──▶ failed ◀──────┘  └──── change settings ┘
result or failed ──clear──▶ empty
```

- The newest request wins. Changing a setting cancels the running trace. One trace at a time.
- Results are cached per settings for the current photo only.
- Defaults: `colours = .full` (at 8 colours paintings lose their colours); `subjectOnly = true`
  when a sheet or a subject is found; `detail = .fine` for a cut-out and `.medium` for the
  whole photo.

## Engine contract

C interface in `engine/include/p2s_engine.h`:

```c
typedef enum { P2S_OK, P2S_CANCELLED, P2S_INVALID_INPUT, P2S_NOTHING_TO_TRACE,
               P2S_TOO_DETAILED, P2S_INTERNAL } p2s_status;
typedef enum { P2S_SIMPLE, P2S_MEDIUM, P2S_FINE } p2s_detail;
typedef enum { P2S_COLOURS_4, P2S_COLOURS_8, P2S_COLOURS_FULL } p2s_colours;
typedef struct p2s_cancel p2s_cancel;
typedef struct { uint8_t *svg; size_t svg_len; uint32_t shapes, width, height; } p2s_output;
typedef void (*p2s_progress_fn)(float fraction, void *context);

p2s_cancel *p2s_cancel_new(void);
void        p2s_cancel_trigger(p2s_cancel *token);      /* any thread */
void        p2s_cancel_free(p2s_cancel *token);
p2s_status  p2s_trace(const uint8_t *rgba, size_t len, uint32_t width, uint32_t height,
                      p2s_detail detail, p2s_colours colours, const p2s_cancel *cancel,
                      p2s_progress_fn progress, void *context, p2s_output *out);
void        p2s_output_free(p2s_output *out);
const char *p2s_version(void);                          /* static, do not free */
```

Rules: no panic crosses the boundary (`P2S_INTERNAL`); on any status but `P2S_OK`, `out`
is zeroed; the caller keeps ownership of `rgba`; progress is called on the calling thread.

Input: `len == width * height * 4`, each side 1 to 4096. Output: UTF-8 SVG with `width`,
`height` and `viewBox`, shapes as `<path>` with solid fills, no script, no external links.

Paintings and drawings, and photographed objects, have settings tuned on real pictures: the
`painting` and `photo` presets of the web converter's
[converter.py](https://github.com/moldovancsaba/pixel2svg/blob/main/converter.py). Start from
them. Paintings also need the sheet cut out of the photo first
([web/vision.swift](web/vision.swift) shows both cuts, sheet first).

The website's and the prototype's pictures were made on a Mac by that converter, which runs
vtracer with its own preparation steps in Python. The app's engine has to reproduce those
steps where they help; until [#15](https://github.com/moldovancsaba/pixel2svg/issues/15) it is
not known that results on an iPhone look the same.

With 4 or 8 colours the file is made to be edited:

- at most that many colours, chosen so that small accents survive (the website converter's
  palette logic is the starting point);
- shapes do not overlap and each colour is one `<g>`;
- a first layer, the whole silhouette in the commonest colour, hides hairline gaps between
  neighbouring shapes.

## Budgets and limits

| Limit | Value |
|---|---|
| Loaded photo, longest side | 2048 px |
| "Still working" notice | after 10 s |
| Conversion time limit | 60 s |
| Shortcuts action | gives up at 25 s (iOS allows about 30) |
| SVG size warning | over 2 MB |
| SVG size limit | over 8 MB gives `tooDetailed` |
| Target, default settings | 5 s or less on the reference iPhone |
| Peak app memory | 600 MB or less |

## Files and privacy

- Working files: `tmp/p2s/<photo id>/`. Deleted on a new photo, on clear and at launch.
  Saved results are in the collection and are removed only by the user.
- Exported name: `narimato-YYYYMMDD-HHMMSS.svg`, never the photo's own name.
- No analytics, no tracking, no third-party SDKs. Camera is the only permission.
- A photo shared from another app waits in the App Group until the app reads it, then is deleted.
- The privacy manifest declares the
  [file timestamp reasons](https://developer.apple.com/documentation/bundleresources/app-privacy-configuration/nsprivacyaccessedapitypes/nsprivacyaccessedapitype)
  `C617.1` and `DDA9.1` (the collection sorts and shows dates), and any other listed API used.
- The licence texts of the engine's crates are gathered when the XCFramework is built and shown
  under About.

## Logging

`Logger(subsystem: <bundle id>, category:)` with categories `load`, `subject`, `engine`,
`export`, `model`; signpost intervals `load`, `subject`, `trace`. Allowed fields: detail,
subjectOnly, pixel sizes, shape count, byte count, duration, error case. Never image data,
file names, paths, or anything from photo metadata.

## Accessibility baseline

Every screen: VoiceOver labels, values and reading order; Voice Control names that match
the visible text; Dynamic Type up to the largest accessibility size without clipping;
Switch Control and Full Keyboard Access; targets at least 44 by 44 points; contrast at
least 4.5:1; never colour alone; respects Reduce Motion, Reduce Transparency and Increase
Contrast; state changes are announced.

## Why these choices

| Choice | Instead of | Reason |
|---|---|---|
| Convert on the phone | the website's API | Private, offline, no 4 MB or rate limits, no server cost |
| vtracer 1.0 (MIT or Apache 2.0), which the web converter also runs | porting the whole web converter | Has progress and cancellation; far fewer shapes on photos; only the preparation steps that help are ported |
| Small C interface | generated bindings | Six functions; nothing extra to build |
| `WKWebView` to draw the SVG | a second SVG renderer | iOS has no public SVG image loader; used only to draw, with scripts and outside loads off |
| Own grid for the collection | Apple's document browser | Our empty state and screens; the user stays in the collection |
| `Converter` in `P2SCore` | the intent calling the screen model | One pipeline, usable without a screen |

## Where each requirement lives

| Requirements | Home |
|---|---|
| F1, F2 photo and camera | `P2SUI`, `P2SImaging` |
| F3, F4, F19 defaults, subject and sheet | `Converter` in `P2SCore`, `P2SImaging` |
| F5, F6 colours and detail | `engine` through `P2SEngine` |
| F7 compare and zoom | `P2SUI` |
| F8 progress and cancel | `ConversionModel`, engine contract |
| F9 share, Files, copy | `P2SUI` |
| F10, F11, F12 collection and iCloud | `P2SLibrary` |
| F13, F14 Shortcuts | `App` intents over `Converter` and `P2SLibrary` |
| F15 share sheet | `ShareExtension`, App Group |
| F16 About | `P2SUI`; pages in `web` |
| F17, F18 errors and size limits | `P2SError`, `ConversionModel`, engine limits |
| N1, N2, N9 private and safe | no networking code; preview rules; engine output rules |
| N3, N4, N5, N6 speed and memory | the budgets above |
| N7 accessibility | the baseline above, on every screen |
| N8 iOS 18 and small screens | SwiftUI layouts, tested on the smallest and the foldable iPhone |
| N10 English | String Catalog from `copy.md` |

## Risks, and how each is proven early

| Risk | Likelihood, effect | Proof, in the first stage that can | Fallback |
|---|---|---|---|
| The Rust engine cannot be built or runs badly on iPhone | Low, high | XCFramework and one trace on the device (#7, #12). [Rust lists both iOS targets](https://doc.rust-lang.org/rustc/platform-support.html); vtracer 1.0.0 is recent, so pin it | Trace each colour layer with Vision's contour detection (rougher edges), or write the tracer in Swift |
| Results are not good enough to love | Medium, high | Owner judges on their iPhone before the screens are built (#15) | Ship cut-outs only, or change the styles |
| Over 5 s or 600 MB on an older iPhone | Medium, medium | Timing and Instruments on the oldest device to hand (#15) | Load at 1536 px; simpler default |
| Subject lifting fails, or does not run in the Simulator (not confirmed) | Medium, medium | Try on device first (#14) | Whole photo, which must always work; a fake in Simulator tests |
| Shortcuts runs out of time or memory in the background | Medium, medium | Largest photo through Shortcuts on the device (#60) | Smaller input for the action, or open the app |
| The share route is clumsy | High, low | Try both routes on the device (#61) | Keep only the shortcut route |
| Thumbnails or large previews are slow | Medium, medium | A folder of 100 results (#62, #17) | Draw thumbnails in the engine |
| iCloud conflicts or half-downloaded files | Medium, medium | Two devices (#63) | Ship 1.0 without sync, as the cut list allows |
| A foreign SVG makes the preview load from the network | Low, high | Open a test file that points outside and watch the traffic (#17) | Draw only files the app made |
| Layout breaks on the foldable iPhone's open screen | Medium, low | Its Simulator, open and closed (#24) | One centred column |
