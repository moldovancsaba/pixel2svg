# Wireframes

Task [#45](https://github.com/moldovancsaba/pixel2svg/issues/45). **Draft for the owner's
approval.** Low fidelity: it shows what is where, not the final look. Colours, symbols and
type come from iOS system components.

![Wireframes of every screen](wireframes.svg)

The look is not here: see the [clickable prototype](flows.md#clickable-version) and
[brand.md](../brand.md#look).

Drawn at 375 by 667 points, the smallest screen that runs iOS 18. Source:
[wireframes.py](wireframes.py). Screens and states: [flows.md](flows.md). Words:
[copy.md](copy.md).

- The preview gives way first; controls scroll when text is large.
- Choices with three options use segmented controls, which become a list at large text sizes.
- S8 cannot open the app: iOS offers no supported way. The app converts the photo when next opened.
- S2 (photo picker), S3 (camera) and the share sheet are Apple's own screens: not drawn.
- S6 Folder looks like the library, with the folder's name and a back button.
