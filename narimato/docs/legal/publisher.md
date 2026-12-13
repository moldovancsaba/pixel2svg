# Publisher setup

Task [#39](https://github.com/moldovancsaba/pixel2svg/issues/39). Checked 2026-12-13 against
Apple's pages. This is not legal advice. **The owner decides.**

## Decided

- The app is published from the owner's existing Apple Developer account, an **Individual**
  account (as Xcode on the owner's Mac shows it).
- No D-U-N-S number is needed, because Apple asks for one only from organisations
  ([enrolment](https://developer.apple.com/programs/enroll/)). Being a Hungarian or EU company,
  or the app being free without ads, would not exempt an organisation.
- The App Store shows the owner's personal legal name as the seller.
- The owner publishes everything personally, the app and the website, not the company. The name
  and contact email on the site are in [`web/src/site.tsx`](../../web/src/site.tsx), the one
  place for them.

## Open

- **EU trader status.** It must be declared, free app or not: without it no update can be
  submitted. Check it in App Store Connect under *Business*. Apple lists these signs of
  a trader: revenue from the app, promoting products or services, VAT registration, and developing
  in connection with a business
  ([trader requirements](https://developer.apple.com/help/app-store-connect/manage-compliance-information/manage-european-union-digital-services-act-trader-requirements/)).
  A free app without ads removes only some of them. A trader's address or P.O. box, phone number
  and email are shown on the EU product page.
- A lawyer has not checked the website's legal text, including what Hungarian rules require a
  private publisher to show there, such as an address.

## Working with an outside team

Read on Apple's pages on 2026-12-13.

- An Individual account cannot add developers to its team. Added App Store Connect users can
  manage the listing and TestFlight by role, but have no access to certificates, so they cannot
  sign builds as the owner ([roles](https://developer.apple.com/help/account/access/roles/)).
- **The owner releases.** A service provider may not submit to the App Store or use TestFlight
  on the publisher's behalf
  ([licence agreement](https://developer.apple.com/support/terms/apple-developer-program-license-agreement/), 2.9).
  Upload from the owner's Mac, or from an Xcode Cloud workflow the owner sets up. Whether a
  build the team's push starts counts as the owner's is not stated by Apple.
- A developer runs the app on their own iPhone with their own paid membership, or with a free
  Personal Team: seven days at a time, no iCloud
  ([memberships](https://developer.apple.com/support/compare-memberships/)).
- Never share the Apple Account, the distribution certificate or API keys.

Never put identity documents, bank details or private numbers in this repository.
