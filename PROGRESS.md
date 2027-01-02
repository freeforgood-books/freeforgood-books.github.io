# Progress

## Brief

A small public bookshelf for family and friends, on GitHub Pages: one page of covers, where the picked book shows its title, short description, sharing terms, Read here button and download button, plus reading pages for each book. Address: https://freeforgood-books.github.io/

Ground rules:
- No accounts, tracking, ads or outside requests. No scripts on the shelf. The reading pages run one small script of our own, `reader.js`, and nothing else.
- Only finished books made with Claude, and only after the owner has seen the page and said yes.
- EPUBs go up exactly as delivered.
- No names or personal details in any file, commit or note. Write "the owner".
- Work only in this org.

Where things live: the shelf is `index.html` and `style.css`. The reading pages are in `read/`, made from the EPUBs by `build_reader.py` and styled by `reader.css`. `reader.js` remembers the place, text size and page color, and `selftest.html` checks it on a real phone. Shared lettering and the book colors are in `colors.css`. Steps are in `how-to-update.md`. The books' fingerprints are in `check.py`.

## Decisions

- **Reading pages are plain web pages made ahead of time (1.3.0):** a reader that opens EPUBs in the browser needs a lot of code. So `build_reader.py` turns each chapter into its own page, and the books still open and read with scripts off.
- **One small script on the reading pages (1.3.0):** the owner asked for a remembered place and a text size button. The lock there is `script-src 'self'`, so only this site's own files can run, and `connect-src 'none'` still means nothing can be sent. `check.py` allows only `reader.js`.
- **What's saved:** one key, `freeforgoodbooks-v1`, holding the text size, the dark choice and, for each book, the chapter, which paragraph, and how far through it. A paragraph, not a scroll position, so the place survives a new text size or a turned phone. No backup, since losing it costs little. Never rename the key.
- **When a place is saved:** once you scroll, or tap the big Next. Opening the credits, glossary or answer key leaves it alone.
- **The words come from the EPUB, the terms from the shelf's block:** nothing is typed twice. `check.py` compares every chapter with its EPUB, word for word, with its own separate code.
- **Left out of the reader:** the EPUB's cover page, title page, half-title page and contents. The book's opening page does their job.
- **Credits on every reading page,** not just the first, since people share links to single chapters.
- **Reading pages are plain paper (1.4.0):** the owner asked for a simpler e-reader look, black on off-white, for the chapters and each book's opening page. No book colors, shapes or color band there. The shelf keeps its colors. The reader's own colors are at the top of `reader.css`.
- **The reader stays light on a dark device (1.4.0):** the owner's pick. Dark is a choice under Aa, saved as `dark` in the same key.
- **Chapter addresses come from chapter titles** (the words before any colon or bracket), so links stay the same if chapters are added.
- **Name:** "Free for Good Books". The owner picked it.
- **Look (1.1.0):** the owner asked for three draft looks combined into one clean, elegant page. Covers first, then one scene per book: cover art across the page, the book's own colors, and an edge in its own shape. Light and dark follow the device.
- **One book at a time (1.7.0):** the owner found the page too long to scroll. Now it opens on just the covers, and the picked book gets the page to itself, with an "All books" button on its picture. Picking a book is still a plain link to its scene (like `#lotus`), and `style.css` shows only that one, so it needs no script, old links keep working, and the Back button works. `check.py` makes sure the covers match the books, in order.
- **The page name stays for screen readers (1.7.0)** when a book is picked, so every view has a main heading. Browsers too old for `:has()` show the covers above the picked book.
- **Help is folded, the review note isn't (1.7.0):** "How to open a book" and "Good to know" open with a tap. The line saying no human expert has reviewed the books always shows, and `check.py` makes sure.
- **The full reading-page accessibility check runs only when a release touches those pages (Dec 30, 2026):** the owner okayed it, since it checks every page (168 now) and most releases don't change them. The exact rule is in `how-to-update.md`.
- **Gallery colors (1.8.0):** the owner wanted the covers to stand out more, and picked this from three drafts (the others were a midnight blue and a wooden shelf). The shelf is warm cream, or warm charcoal on a dark device, with deeper shadows behind the covers and a thin light edge around them in dark mode. Each book's own page keeps its colors. The values are at the top of `colors.css`.
- **Next and Previous are real buttons (1.8.0),** Next solid and Previous outlined, since the owner found the old links too easy to miss.
- **Arrows in the reader's bar (1.8.0):** the owner chose them so chapters can be changed without scrolling to the end. They carry a mark (`#r-look` ahead, `#r-here` back) that `reader.js` reads and removes. Looking ahead doesn't move your place until you scroll, and going back finds your words again, so a tap by mistake costs nothing. The big Next button still moves your place right away.
- **On the smallest phones, chapters with a Sections link hide Shelf in the bar (1.8.0),** so it stays on one line. Contents leads to the shelf.
- **Three covers in a row on phones (1.7.0, was two),** to keep the covers page short.
- **Shorter pictures on tablets (1.7.0),** so the buttons sit higher.
- **The scene is the cover file, cropped by the page:** a new book needs only one picture. The crop keeps the cover's lettering out of view, so on wide screens the picture must stay wider than tall.
- **Navy and gold is now the fallback** for a book with no colors of its own yet. The owner picked it for A Practical Stoic Guide, since it suits the stormy sea cover. The Bhagavad Gita has green and gold from its own cover, so the two don't look alike side by side (1.5.0). The Hermetic Writings is black and gold on a pale sand color, or gold on near-black in dark mode (1.6.0). The two icons stay navy and gold.
- **Covers beside the page name on wide screens (1.9.0), five in a row, then four (1.10.0):** in 1.9.0 the owner picked covers beside the name over one long row of small covers, or bigger covers with some scrolling. With a ninth book, rows of four left one cover alone in a third row, so the owner picked five across from two drafts. All nine fit on a laptop screen without scrolling, and tablets match. Covers stay up to 8.25rem wide. To make room, the page name is a little smaller and can take three lines. A tenth book fills the second row; an eleventh starts a third. With very large text the covers drop below the name.
- **The Three Principles is aqua, navy and red (1.10.0),** from its own cover, or aqua on deep blue in dark mode. Its picture sits higher on tablets, so the whole head stays in view. Its description says it isn't medical or mental health advice, as the book does.
- **Many Lamps, One Light is peach and plum (1.9.0),** from its own cover, or amber on deep plum in dark mode.
- **"Timeline of voices" and "By tradition" count as look-up pages (1.9.0),** so opening them doesn't move your place.
- **No thin line under the pictures (1.9.0):** on wide screens the curved edge runs a pixel past the scene and is cut off there. Without that, rounding showed a faint line of the picture at some widths.
- **The Hermetic Writings has its own spacing on small laptops (1.6.0):** its terms are longer because they carry the source text's credit line, and a taller scene would show the cover's lettering. Its picture also sits a little higher at every size, so the head, hands and stars stay in view (phones and tablets too since 1.7.0). The rules are in `style.css`.
- **"Key words" counts as a look-up page (1.6.0),** like a glossary, so opening it doesn't move your place.
- **Hymn lines in The Hermetic Writings** sit close together with wrapped lines indented, as in the EPUB. The rule is in `reader.css`.
- **Two shape files per edge:** one for the bottom of the picture on phones, and a `-side` one for wide screens.
- **Credit:** "Written and translated by Claude, an AI". The owner picked it.
- **Newest first:** a new book goes at the top. The first four are in the order they were started, newest first, since all were finished the same day.
- **Plain HTML, no scripts on the shelf:** the safest page is one with no code. It also means a book can be added by hand from a phone.
- **CSS and fonts in their own files:** this keeps `index.html` short enough to edit on a phone.
- **No offline mode or install prompt:** the page is a place to download from. The books work offline once saved.
- **Self-test page (1.3.0):** `selftest.html`, now that there's code to check. It uses its own storage key. Nothing on the shelf links to it.
- **Sharing terms differ on purpose:** they come from each book's source texts. The Lotus Sutra can't be sold.
- **Waiting books stay off GitHub:** the repo is public, so a file here is published even if the page doesn't show it.
- **Privacy lock with `script-src 'none'` on the shelf:** stricter than fingerprints, since no script can run at all.
- **`.nojekyll`:** GitHub serves the files as they are, with no build step.

## Where things stand

- **Live version:** 1.10.0, released Jan 1, 2027: The Three Principles joins the shelf, nine books in all, and wide screens show five covers in a row. The owner sent the finished file, saw the page at phone and laptop size, light and dark, with a list of what would go public, picked the layout, and said yes. The release, accessibility and security checks all passed. The other eight books, `reader.js` and `reader.css` are unchanged.
- **Before that:** 1.9.0, released Jan 1, 2027: Many Lamps, One Light joins the shelf, eight books in all, with a new layout for wide screens. It waited for this date because of one 1931 translation it quotes (Trotter's Pascal), now in the public domain in the United States. The owner saw the page at phone and laptop size, light and dark, with a list of what would go public, picked the layout, and said yes. The release, accessibility and security checks all passed. The other seven books, `reader.js` and `reader.css` are unchanged.
- **Before that:** 1.8.0, released Dec 30, 2026: new shelf colors, bigger Next and Previous buttons, and arrows in the reader's bar. The owner picked each from drafts and saw pictures of the page. The release, accessibility and security checks all passed. The books are unchanged.
- **Before that:** 1.7.0, released Dec 30, 2026: a much shorter shelf. The owner picked this layout from two drafts, saw the finished page at phone and laptop size, light and dark, and said yes. The release, accessibility and security checks all passed. The books, their reading pages, `reader.js` and `reader.css` are unchanged.
- **Before that:** 1.6.0, released Dec 30, 2026: The Hermetic Writings joins the shelf, seven books in all. The owner sent the finished file and said yes to making it public, with the checks run first. The release, accessibility and security checks all passed. The other six books and `reader.js` are unchanged. `reader.css` gained one line, for the new book only.
- **Before that:** 1.5.0, released Dec 29, 2026: The Bhagavad Gita joins the shelf, six books in all. The owner saw the page at phone and laptop size, light and dark, with a list of what would go public, and said yes. The release, accessibility and security checks all passed. The other five books and the reader's script and styles are unchanged.
- **Before that:** 1.4.0, released Dec 29, 2026: the plain paper reader. The owner saw a private preview and said yes.
- **Before that:** 1.3.0, released Dec 29, 2026: the books can be read on the page. The owner saw a private preview, including the one script on the reading pages, and said yes.
- **Before that:** 1.2.0, released Dec 28, 2026: A Practical Stoic Guide joins the shelf, five books in all. The owner saw the page at phone and laptop size, light and dark, with the book list, and said yes. The release, accessibility and security checks all passed. The other four books are unchanged.
- **Confirmed after the 1.10.0 push (Jan 1, 2027):** the v1.10.0 tag is on the release commit, and the files on GitHub match the tested ones byte for byte. In a cloud browser, the live page shows all nine covers in the new layout, the new book's page and a chapter open, and the live self-test passes all 60 checks. The self-test wasn't run on an iPhone for this version, since the reader's script and styles are the same as in 1.8.0, which passed there.
- **Confirmed after the 1.9.0 push (Jan 1, 2027):** the v1.9.0 tag is on the release commit, and the files on GitHub match the tested ones byte for byte. In a cloud browser, the live page shows all eight covers in the new layout, the new book opens and reads, its EPUB downloads, and the live self-test passes all 60 checks. The self-test wasn't run on an iPhone for this version, since the reader's script and styles are the same as in 1.8.0, which passed there.
- **Confirmed after the 1.8.0 push (Dec 30, 2026):** the v1.8.0 tag is on the release commit, the files on GitHub match the tested ones byte for byte, and the live covers page and a live chapter show the new look in a cloud browser. The live self-test passed all 60 checks on a real iPhone (Safari 27.4).
- **Confirmed after the 1.7.0 push (Dec 30, 2026):** the v1.7.0 tag is on the release commit, the files on GitHub match the tested ones byte for byte, and a book opens from its own link on the live page in a cloud browser. The live self-test passed all 57 checks on a real iPhone (Safari 27.4). It checks the reading pages, not the shelf.
- **Measure phone length at 402 by 654 with 17px text:** that's what Safari shows on the owner's iPhone with its bars up. At that size the 1.7.0 covers page is about 1.9 screens (was about 16.4), and the last cover ends at about 1.25. The preview's "1.3 screens" used the full screen height and 16px text, so it was too low.
- **Confirmed after the 1.6.0 push (Dec 30, 2026):** the v1.6.0 tag is on the release commit, the files on GitHub match the tested ones byte for byte, the live shelf shows all seven books, and the new book's opening page loads. The live self-test passed all 57 checks on a real iPhone (Safari 27.4).
- **Confirmed after the 1.5.0 push (Dec 29, 2026):** the v1.5.0 tag is on the release commit, the files on GitHub match the tested ones byte for byte, and in a cloud browser the live page shows all six books, the new book's pages open, and the live self-test passes all 57 checks. The owner ran the 1.4.0 self-test on a real iPhone, where it passed all 57; the reader's script and styles are the same in 1.5.0.
- **Open:** trying the nine downloads on the live page.
- **Monthly security sweep:** this repo isn't in it yet. The owner has been asked.
- **Not checked:** a Kindle or Android phone, and a real screen reader. On the iPhone, only the self-test has been run.

## Next up

Left from 1.8.0:
- The whole shelf fits in about a screen and a half on an iPhone. (All the covers do. The whole page, with the notes under them, is about 1.9. The owner has been asked whether to trim it.)
- Every book is one tap away, and its Read here and Download buttons still work.
- Each book on the shelf opens and reads in the browser, on a phone and a laptop, light and dark.
- The Continue button goes back to the same words, and Aa changes the text size, on both.
- Every download still works, and every reading page shows the book's credits and sharing terms.

Also left from 1.2.0:
- Each file downloaded from the live page is identical to the owner's finished EPUB. (The files on GitHub already match.)

No books are waiting.
