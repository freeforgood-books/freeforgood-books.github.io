# How to update the shelf

## Before any book goes up

- The owner has seen the book and said yes to making it public.
- Its waiting date, if it has one, has passed. **Anything in this repo is public right away, even if the page doesn't show it.** So a waiting book's file stays off GitHub completely.
- The sharing terms on the page match the book's own "Copyright and credits" page.

## Add a book from your iPhone: the easy way

1. In the Ebooks Studio Project in Claude, start a new chat on Opus 5.6, High.
2. Attach the finished EPUB.
3. Send: "Release work on Opus 5.6, High. Add this book to the bookshelf. Read PROGRESS.md and how-to-update.md in freeforgood-books/freeforgood-books.github.io first. Show me the page before you publish."
4. Look at the preview and say yes.

Claude makes the cover picture, writes the block, makes the reading pages, runs the checks and publishes.

## Add a book from your iPhone: by hand

Have two files ready in the Files app: the EPUB, and its cover as a tall JPG (1000 by 1600 is ideal). Use only letters, numbers and `_` in both names. The EPUB must be under 25 MB, GitHub's limit for uploading in a browser.

**1. Upload the EPUB.** In Safari, sign in to GitHub and open `github.com/freeforgood-books/freeforgood-books.github.io`. Tap the `books` folder → **Add file** → **Upload files** → pick the EPUB → **Commit changes**. If you can't see Add file, ask Safari for the desktop website from the page menu next to the address.

**2. Upload the cover.** The same way, in the `covers` folder.

**3. Add the cover and the block.** Open `index.html` → the pencil (Edit). Two pastes, and SHORTNAME is one lowercase word (like `lotus`), the same in both.

First, find the line that starts `<!-- ADD NEW COVERS HERE`. Paste this right under it:

```html
  <li><a href="#SHORTNAME"><img src="covers/COVER_FILE.jpg" width="640" height="1024" alt="TITLE"></a></li>
```

Then find the line that starts `<!-- ADD NEW BOOKS HERE`. Paste this right under it, then change every part in CAPITALS:

```html
<!-- BOOK START: TITLE -->
<li class="book SHORTNAME" id="SHORTNAME">
  <a class="back" href="#covers">All books</a>
  <img class="cover" src="covers/COVER_FILE.jpg" width="640" height="1024" alt="Cover: WHAT THE PICTURE SHOWS.">
  <div class="label">
    <h3>TITLE</h3>
    <p class="sub">SUBTITLE</p>
    <p>ONE OR TWO SHORT SENTENCES.</p>
    <p class="terms"><strong>Free to share.</strong> ANY TERMS FROM THE BOOK'S CREDITS PAGE.</p>
    <a class="get" href="books/BOOK_FILE.epub" download>Download <span class="vh">TITLE</span> <small>EPUB, SIZE MB</small></a>
  </div>
</li>
<!-- BOOK END -->
```

A book added by hand has no Read here button yet, because its reading pages have to be made first. Claude adds both in step 6.

If the book can't be sold, write "Free to share, not to sell." in the bold part. If it has a Creative Commons license, copy the license link line from another book with the same license.

The new book's scene is navy and gold until it gets its own colors. Claude can add those later: one light and one dark line for SHORTNAME under "book colors" in `colors.css`. The scene shows the lower two thirds of the cover, so the title can stay at the top.

**4. Raise the version.** Near the bottom of `index.html`, change both version numbers (for example 1.2.0 → 1.3.0). Tap **Commit changes**.

**5. Look.** Wait two minutes, open the shelf, tap the new cover, and try its Download button.

**6. Tidy up later.** Ask Claude to make the reading pages, add the Read here button, run the checks and update the README, CHANGELOG.md, PROGRESS.md and `check.py`.

Capital letters matter: `Book.epub` and `book.epub` are different files here.

## Replace or remove a book

- **New edition:** upload the new EPUB with exactly the same name, then update the size on the page and the fingerprint in `check.py`, and ask Claude to make its reading pages again.
- **Remove:** delete its block from `index.html`, then its files, and its folder in `read/`. Old copies stay in the repo's history, so anything that must really disappear needs GitHub Support or a fresh repo.

## Release steps (for Claude)

1. Edit, then raise the version: the APP_VERSION comment and the footer in `index.html`, the APP_VERSION comment in `selftest.html`, and the newest entry in `CHANGELOG.md`.
2. Give a new book its Read here button (copy the line from another block), then run `python3 build_reader.py`. It stops if a book has anything it doesn't know. Run it again after any change to a book's block. Never edit `read/` by hand.
3. Run `python3 check.py`. Add a new book's SHA-256 to its list only after matching it to the owner's file.
4. Run the owner's release check, with `selftest.html` as the extra page (no `--click` needed). Then the accessibility checker:
   - every time: `index.html` with each book picked (`index.html#lotus` and so on), once more with both folded parts open (`--click '#open' --click '#about'`), and one chapter with `--click '#r-aa'` for the settings panel, then again adding `--click '#r-dark'` for the dark page.
   - every page in `read/`, if the release changes anything in `read/`, `reader.css`, `reader.js` or `fonts/`, or changes or removes a line in `colors.css` that the reader uses. A new book counts: check its pages, and all the others too if any of those shared files changed. When unsure, run them all, in batches of about 30 (roughly 9 minutes in all).

   Then the accessibility and security reviews. Every line should pass.
5. Take before and after screenshots at phone, tablet and desktop size, light and dark: the covers, and at least two books picked.
6. Update the README (book table and Tested on), `CHANGELOG.md` and `PROGRESS.md`.
7. Show the owner the page and the book list. Wait for a yes.
8. Push through the owner's push check. Confirm the tag workflow passed and the pushed files match the tested ones. If `reader.js` or `reader.css` changed, ask the owner to run `/selftest.html` on an iPhone.

## Must not break

- The page never loads anything from another site and the shelf has no scripts. The reading pages run only `reader.js`, which can't send anything. Each page's privacy lock enforces this.
- EPUBs are never changed here. Fixes happen in the book itself.
- File names in `books/` stay the same once shared, so old links keep working.
- No names or personal details anywhere in this repo.
