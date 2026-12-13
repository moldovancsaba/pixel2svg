# Business model

Task [#38](https://github.com/moldovancsaba/pixel2svg/issues/38). Checked 2026-12-13.

## Decision

**Completely free: no advertising, no purchases, no account.** Decided by the owner on
2026-12-13, so that freelancers and enthusiasts get real help from it at no cost.

No tip jar either: it would be a purchase.

## What free spares us

- No Paid Apps Agreement, banking or tax forms: Apple needs those
  [only to sell apps or in-app purchases](https://developer.apple.com/help/app-store-connect/manage-agreements/sign-and-update-agreements).
  Apple may still ask the account holder to accept the newest agreements before a submission.
- No purchase code, no receipts, no Small Business Program.

## Running costs per year

| Item | Cost (USD) | Needed |
|---|---|---|
| [Apple Developer Program](https://developer.apple.com/programs/whats-included/) | 99 | Yes. Includes 25 Xcode Cloud hours a month |
| Domain `narimato.com` | the owner's existing domain; renewal price not checked | In use for the app's site |
| Website hosting, [Vercel Hobby](https://vercel.com/docs/limits/fair-use-guidelines) | 0 | Only for non-commercial personal use |
| Website hosting, [Vercel Pro](https://vercel.com/pricing) | 240 (20 a month) | If the publisher is a business |
| [GitHub Actions](https://docs.github.com/en/billing/concepts/product-billing/github-actions), public repository | 0 | Standard runners are free for public repositories |

**Lowest: 99 a year. With a domain and business hosting: about 354 a year.**

The server cost does not grow with users: conversion happens on their phones. The only
server is the existing website and its rate-limited API.
