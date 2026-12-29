# Changelog

## 1.4.0 (Dec 29, 2026)

A simpler reader. Every reading page is now plain paper: black letters on off-white, with one book typeface, a small bar on top and quiet credits at the bottom. It stays light even when your device is dark. For a dark page, tap Aa and pick Dark, and it's remembered on your device only. Places and text sizes saved before carry over.

Tested: Chrome on Linux, headless, on a local copy (Dec 29, 2026). The self-test passed all 57 checks at 3 sizes. `check.py` passed all 80 checks, including every chapter matching its EPUB word for word. The release check passed with no leads. The accessibility checker found nothing on all 94 pages, at 4 sizes, or on 3 chapters with the dark page on. By hand: every book opened and paged through to the end, the five downloads identical, 27 checks of the saved place, 8 of the page color and of saves made by 1.3.0, text at 200% and wider spacing on every page at 8 sizes, and keyboard order and focus rings. On a real iPhone, in Safari 27.4 on the live page, the self-test passed all 57 checks (Dec 29, 2026). Not yet tested: a Kindle or Android phone, or a screen reader.

## 1.3.0 (Dec 29, 2026)

Read the books right on the shelf. Every book has a new Read here button that opens it in the browser, with its cover, a contents list, and Next and Previous at the end of each chapter. Long chapters have a Sections list for jumping to a psalm or a chapter. The book remembers your place, with a Continue button to go back to it and a Forget it button to clear it. The Aa button makes the words bigger or smaller, in every book. Both are saved on your device only. Each book keeps its own colors, light or dark. Its credits and sharing terms are at the bottom of every page. The downloads are still there, and the EPUBs, their file names and their sharing terms are unchanged.

Tested: Chrome on Linux, headless, on a local copy (Dec 29, 2026). The self-test passed all 50 checks at 3 sizes, and caught 5 of 5 bugs planted in the script. `check.py` passed all 80 checks, including every chapter of all five books matching its EPUB word for word (its reader checks caught 10 of 10 planted mistakes on Dec 28). The release check passed. The accessibility checker found nothing on all 94 pages, at 4 sizes in light and dark, or with the text size panel open. By hand: every book opened from the shelf and paged through to the end at phone size, the five downloads from the reader identical to their files, and 27 checks of the saved place, including turning the phone, reloading, changing the text size, blocked storage, damaged saves and scripts turned off. Color pairs for all five books (lowest 6.4 to 1), text at 200% and wider text spacing on every page at 8 sizes, and keyboard order and focus rings. No outside requests or personal details. Not yet tested: a real iPhone, Kindle or Android phone, or a screen reader.

## 1.2.0 (Dec 28, 2026)

One new book at the top: A Practical Stoic Guide, a beginner's guide to Stoicism with short exercises. It uses the shelf's navy and gold colors. On wide screens the covers are slightly smaller, so all five fit in one row. The other four books, their file names and their sharing terms are unchanged.

Tested: Chrome on Linux, headless, on a local copy (Dec 28, 2026). `check.py` passed all 48 checks. The release check passed (no self-test page, so that line is skipped). The accessibility checker found nothing at 4 sizes in light and dark. By hand: the new scene's 8 color pairs (lowest 7.9 to 1), text at 200% and wider text spacing at 13 widths from 320 to 1920 pixels, keyboard order and focus rings, and all five covers, back links and downloads tapped at phone size. Each download is identical to its file on the shelf. The new book matches the owner's finished file, passes EPUBCheck with no errors or warnings, and has no personal details, scripts or outside requests inside. Not yet tested: a real iPhone, Kindle or Android phone, or a screen reader.

## 1.1.0 (Dec 26, 2026)

A new look. All the covers come first: pick one and the page takes you to that book. Each book has its own scene, with its cover art across the page, its own colors and its own edge (lotus petals, hills, waves or beads). New lettering, sharper cover pictures, and a "Back to all covers" link after each book. The books, their file names and their sharing terms are unchanged.

Tested: Chrome on Linux, headless, on a local copy (Dec 26, 2026). `check.py` passed all 40 checks and caught 10 of 10 planted mistakes. The release check passed (no self-test page, so that line is skipped). The accessibility checker found nothing at 4 sizes in light and dark. By hand: 62 color pairs (lowest text 6.4 to 1), text at 200% and wider text spacing at 13 widths from 320 to 2000 pixels, keyboard order and focus rings, Reduce Motion, tap target sizes, and all four covers and back links tapped at phone size. All four downloads are identical to the 1.0.0 files. The security review found no personal details, scripts or outside requests, and the fonts match their published originals. Not yet tested: a real iPhone, Kindle or Android phone, or a screen reader.

## 1.0.0 (Dec 26, 2026)

The first shelf: The Lotus Sutra, Psalms and Proverbs, The Four Gospels and World Religions. Each has its cover, a short description, its sharing terms and a download button.

Tested: Chrome on Linux, headless, on a local copy (Dec 26, 2026). `check.py` passed all 38 checks and caught 7 of 7 planted mistakes. The release check passed (no self-test page, so that line is skipped). The accessibility checker found nothing at 4 sizes in light and dark. By hand: 12 color pairs, keyboard order and focus rings, text at 200% and wider text spacing. Tapping each Download button gave a file identical to the finished book. The security review found no personal details, scripts or outside requests in the page or inside the four books. Not yet tested: a real iPhone, Kindle or Android phone, or a screen reader.
