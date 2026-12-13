# Creative workflows

Task [#59](https://github.com/moldovancsaba/pixel2svg/issues/59). Checked 2026-12-13.
**Desk research only.** Nothing below has been tried on an iPhone yet.

## What iOS allows

| Fact | Source |
|---|---|
| A Shortcuts action can take and return files | Apple, [IntentFile](https://developer.apple.com/documentation/appintents/intentfile) |
| An action in the background gets about 30 seconds. Extending it needs iOS 27 | Apple, [LongRunningIntent](https://developer.apple.com/documentation/appintents/longrunningintent) |
| A share extension has far less memory than an app, about 120 MB | Developer reports on [Apple's forums](https://developer.apple.com/forums/thread/115259); not an Apple document |
| Registering image file types alone does not reliably list an app in the Photos share sheet | [Developer reports](https://developer.apple.com/forums/thread/772501) |

## What it means

- **The Shortcuts action** runs as the app, so our conversion fits. It must finish within
  30 seconds: it gives up at 25 with a clear message.
- **The share sheet entry cannot convert inside the extension** (our budget is 600 MB).
  Two routes to test on a phone:
  1. A share extension that hands the photo to the app and asks the user to open the app.
  2. A shortcut with *Show in Share Sheet* that uses our action. No extension to build, but
     the user sets it up once.
- **Sending to an API** stays in Shortcuts (*Get Contents of URL*). The app itself sends nothing.

Build route 1 as the visible entry and test route 2 with it; it comes free with the action.

## To do with the owner

| Destination | Result |
|---|---|
| The owner's design tool (which one?) | not tested |
| Files | not tested |
| AirDrop to a Mac | not tested |
| Mail | not tested |
| An address, by *Get Contents of URL* | not tested |

Needed: the tools the owner and users work in, any API to send to, and an iPhone to try them.
