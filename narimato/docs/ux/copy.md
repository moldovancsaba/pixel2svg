# On-screen text

Task [#46](https://github.com/moldovancsaba/pixel2svg/issues/46). **Draft for the owner's
approval.** The one place for every word the user sees. English only in 1.0.

## Screens

| Where | Text |
|---|---|
| Library title | Library |
| Empty library | Hi, I'm Narimato. / Give me a photo and I'll turn it into vectors. It stays on your iPhone. |
| Main buttons | Choose photo · Take photo |
| Library toolbar | Select · New folder · About |
| Converting | Tracing… (after 10 s: Still working. Large photos take longer.) |
| Result title | New |
| Result toolbar | Cancel · Done |
| Failed result, leave | Close |
| New folder, rename | New folder · Rename · Name (field) · Save · Cancel |
| Move to | Move · Library · folder names · Cancel |
| Comparison | Show: SVG · Original |
| Colours | Colours: 4 · 8 · Full |
| Detail | Detail: Simple · Medium · Fine |
| Subject switch | Subject only |
| No subject | No subject found. The whole photo was converted. |
| File line | {shapes} shapes, {size}, {layers} layers |
| Large file | Large file. Some apps may be slow to open it. |
| Actions | Copy · Share · Rename · Move · Delete |
| After copy | Copied |
| Delete question | Delete "{name}"? It is removed from all your devices. / Delete · Cancel |
| Delete question, iCloud off | Delete "{name}"? / Delete · Cancel |
| Downloading | Downloading from iCloud… |
| Folder, empty | This folder is empty. |
| About | Privacy policy · Support · Licences · Version {version} (engine {engine}) |
| Share entry | Saved. Open the narimato.com app to convert it. · Done |
| Share entry, not an image | narimato.com works with photos and pictures. |

## Errors

Case names and when they happen: [ARCHITECTURE.md](../../ARCHITECTURE.md#errors).

| Case | Title | Message | Buttons |
|---|---|---|---|
| `unreadablePhoto` | Not a photo | This file could not be read as a photo. | Choose another |
| `photoUnavailable` | Photo not downloaded | The photo could not be downloaded. Check your connection. | Try again · Choose another |
| `nothingToTrace` | Nothing to trace | There is nothing to trace in this picture. | Turn off Subject only · Choose another |
| `tooDetailed` | Too detailed | This picture is too detailed at this level. | Use a simpler level |
| `outOfMemory` | Not enough memory | Not enough memory for this level. | Use a simpler level |
| `timedOut` | Too slow | This is taking too long. | Use a simpler level · Try again |
| `storageFull` | Storage full | Your iPhone is out of storage. Share the result to keep it. | Share · Try again |
| `engine(code)` | Something went wrong | Something went wrong while tracing. | Try again · Choose another |
| `nameTaken` | Name already used | Choose a different name. | OK |
| `fileUnavailable` | Not downloaded | This file is still in iCloud. Check your connection. | Try again |
| `fileFailed` | Something went wrong | The file could not be changed. | Try again |
| `cancelled` | none | not shown | |

## Permission and Shortcuts

| Where | Text |
|---|---|
| Camera permission | narimato.com uses the camera to take the photo you want to turn into SVG. The photo stays on your iPhone. |
| Camera denied | Camera access is off. Turn it on in Settings, or choose a photo. / Open Settings |
| Shortcuts action | Convert Image to SVG: Image · Detail · Colours · Subject only |
| Shortcuts action | Find SVGs: Name contains · Folder · Newest first · Limit |
| Shortcuts, too slow | This picture takes too long for Shortcuts. Use a simpler level or open the app. |

## VoiceOver

| Element | Label |
|---|---|
| Preview | SVG preview, {shapes} shapes, {colours} colours (or: Original photo) |
| Progress | Tracing, {percent} percent |
| Library item | {name}, SVG, {date} |
| Narimato, first screen | Narimato, the app's character |
| Finished | SVG ready |
