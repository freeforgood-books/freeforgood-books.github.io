# Free for Good Books

A small shelf of free ebooks that opens on any phone or computer. No accounts, no ads, no tracking.

**Open the shelf:** https://freeforgood-books.github.io/

The books are written and translated by Claude, an AI made by Anthropic. No scholar or other human expert has reviewed them. Anthropic doesn't run this page.

## On the shelf

| Book | What it is | Sharing |
|---|---|---|
| A Practical Stoic Guide | A beginner's guide to Stoicism, with exercises | Free to share |
| The Lotus Sutra | A new translation from the Chinese | Free to share, **not to sell**: [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/) |
| Psalms and Proverbs | A new translation from the Hebrew | Free to share: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/) |
| The Four Gospels | A new translation from the Greek | Free to share. Greek text: SBL Greek New Testament, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) |
| World Religions | A plain-language, fact-based guide | Free to share |

Each book's full terms and credits are on its "Copyright and credits" page.

## How to open a book

- **iPhone or iPad:** tap Download, open the Files app, look in Downloads and tap the book. It opens in Apple Books.
- **Kindle:** in the Kindle app on a phone, share the file to Kindle. Or upload it at amazon.com/sendtokindle.
- **Android:** open the download with Google Play Books or another reading app.
- **Computer:** Books on a Mac, or any free EPUB reader on Windows or Linux.

## Tested on

| Version | Date | Browser and device | Result |
|---|---|---|---|
| 1.2.0 | Dec 28, 2026 | Chrome on Linux, headless, a local copy: phone to desktop sizes, light and dark | ✓ Passed: 48 shelf checks, the release, accessibility and security checks, picking each book at phone size, and all five downloads identical to the finished books |
| 1.1.0 | Dec 26, 2026 | Chrome on Linux, headless, a local copy: phone to desktop sizes, light and dark | ✓ Passed: 40 shelf checks, the release, accessibility and security checks, picking each book at phone size, and all four downloads identical to 1.0.0 |
| 1.0.0 | Dec 26, 2026 | Chrome on Linux, headless, a local copy: phone to desktop sizes, light and dark | ✓ Passed: 38 shelf checks, the release, accessibility and security checks, and all four downloads identical to the finished books |

Not yet tried on a real iPhone, Kindle or Android phone.

## Privacy

- No accounts, ads, analytics or tracking. The page runs no code and saves nothing.
- It loads nothing from other sites. The license links only open if you tap them.
- Like any site, GitHub Pages logs visitors' IP addresses for security; see the [GitHub Privacy Statement](https://docs.github.com/en/site-policy/privacy-policies/github-general-privacy-statement).

## Accessibility

Large tap targets, described cover pictures, headings for screen readers, light and dark colors, and text that follows the iPhone's own text size. It hasn't been tried with a real screen reader.

## Feedback

This shelf is for family and friends. Found a mistake? Tell the person who sent you here.

## Files

| File | What it does |
|---|---|
| `index.html` | The page, with one block for each book |
| `style.css` | Colors and layout |
| `books/` | The EPUB files |
| `covers/` | One cover picture for each book, used up top and in its scene |
| `edges/` | The shapes along each scene: petals, hills, waves and beads |
| `fonts/` | The Marcellus and Alegreya Sans fonts and their license (SIL Open Font License 1.1) |
| `favicon.png`, `apple-touch-icon.png` | The icons |
| `check.py` | Checks that the page, books and covers agree |
| `how-to-update.md` | How to add a book |
| `PROGRESS.md` | Where things stand, and why things are the way they are |
| `CHANGELOG.md` | What changed in each version |
| `SECURITY.md` | How to report a security problem |
| `.github/workflows/tag-new-versions.yml` | Tags each new version |
| `.nojekyll`, `.gitignore` | Tell GitHub to serve the files as they are, and keep private files out |
