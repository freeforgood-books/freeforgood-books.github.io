# Progress

## Brief

A small public bookshelf for family and friends, on GitHub Pages: one page with a cover, title, short description, sharing terms and download button for each book. Address: https://freeforgood-books.github.io/

Ground rules:
- No accounts, tracking, ads, scripts or outside requests.
- Only finished books made with Claude, and only after the owner has seen the page and said yes.
- EPUBs go up exactly as delivered.
- No names or personal details in any file, commit or note. Write "the owner".
- Work only in this org.

Where things live: the page is `index.html` and `style.css`. Steps are in `how-to-update.md`. The books' fingerprints are in `check.py`.

## Decisions

- **Name and look:** "Free for Good Books", navy and gold, light and dark following the device. The owner picked these.
- **Credit:** "Written and translated by Claude, an AI". The owner picked it.
- **Newest first:** a new book goes at the top. The first four are in the order they were started, newest first, since all were finished the same day.
- **Plain HTML, no scripts:** the safest page is one with no code. It also means a book can be added by hand from a phone.
- **CSS and fonts in their own files:** this keeps `index.html` short enough to edit on a phone.
- **No offline mode or install prompt:** the page is a place to download from. The books work offline once saved.
- **No self-test page:** there's no code to test. `check.py` covers what can go wrong.
- **Sharing terms differ on purpose:** they come from each book's source texts. The Lotus Sutra can't be sold.
- **Waiting books stay off GitHub:** the repo is public, so a file here is published even if the page doesn't show it.
- **Privacy lock with `script-src 'none'`:** stricter than fingerprints, since no script can run at all.
- **`.nojekyll`:** GitHub serves the files as they are, with no build step.

## Where things stand

- **Version:** 1.0.0, released Dec 26, 2026. The owner saw the page and said yes to these four books. The release, accessibility and security checks all passed.
- **Open:** the owner checks that Pages is on and tries the four downloads on the live page.
- **Monthly security sweep:** this repo isn't in it yet. The owner has been asked.
- **Not checked:** a real iPhone, Kindle or Android phone, and a real screen reader.

## Next up

Finish 1.0.0. Done when:
- Someone can open the link on a phone, see the four books, and download each one.
- Each downloaded file is identical to the owner's finished EPUB.

Then: one more book is waiting, and can't go up before January 1, 2027. The owner has it, with its cover and page block ready.
