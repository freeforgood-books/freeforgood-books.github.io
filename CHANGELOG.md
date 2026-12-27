# Changelog

## 1.1.0 (Dec 26, 2026)

A new look. All the covers come first: pick one and the page takes you to that book. Each book has its own scene, with its cover art across the page, its own colors and its own edge (lotus petals, hills, waves or beads). New lettering, sharper cover pictures, and a "Back to all covers" link after each book. The books, their file names and their sharing terms are unchanged.

Tested: Chrome on Linux, headless, on a local copy (Dec 26, 2026). `check.py` passed all 40 checks and caught 10 of 10 planted mistakes. The release check passed (no self-test page, so that line is skipped). The accessibility checker found nothing at 4 sizes in light and dark. By hand: 62 color pairs (lowest text 6.4 to 1), text at 200% and wider text spacing at 13 widths from 320 to 2000 pixels, keyboard order and focus rings, Reduce Motion, tap target sizes, and all four covers and back links tapped at phone size. All four downloads are identical to the 1.0.0 files. The security review found no personal details, scripts or outside requests, and the fonts match their published originals. Not yet tested: a real iPhone, Kindle or Android phone, or a screen reader.

## 1.0.0 (Dec 26, 2026)

The first shelf: The Lotus Sutra, Psalms and Proverbs, The Four Gospels and World Religions. Each has its cover, a short description, its sharing terms and a download button.

Tested: Chrome on Linux, headless, on a local copy (Dec 26, 2026). `check.py` passed all 38 checks and caught 7 of 7 planted mistakes. The release check passed (no self-test page, so that line is skipped). The accessibility checker found nothing at 4 sizes in light and dark. By hand: 12 color pairs, keyboard order and focus rings, text at 200% and wider text spacing. Tapping each Download button gave a file identical to the finished book. The security review found no personal details, scripts or outside requests in the page or inside the four books. Not yet tested: a real iPhone, Kindle or Android phone, or a screen reader.
