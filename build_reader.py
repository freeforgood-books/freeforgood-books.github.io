"""Makes the read-it-here pages in read/ from the EPUBs on the shelf.
Usage: python3 build_reader.py          writes read/ (changes nothing else)
       python3 build_reader.py --check  changes nothing; exits 1 if read/ is out of date

Only books with a block in index.html get pages. Titles, sharing terms, covers and downloads come from that
block, so the shelf and the reader can't disagree. The words come straight from the EPUB, which is never changed.
Any tag, attribute or link this script doesn't know stops it, so nothing unexpected gets published."""
import html, posixpath, re, sys, zipfile
import xml.etree.ElementTree as ET
from pathlib import Path

HERE = Path(__file__).resolve().parent
OUT = HERE / "read"
XHTML, OPF = "{http://www.w3.org/1999/xhtml}", "{http://www.idpf.org/2007/opf}"
XML = "{http://www.w3.org/XML/1998/namespace}"
TAGS = set("section h1 h2 h3 p ul ol li strong em a span div blockquote table thead tbody tr th td figure figcaption img br".split())
VOID = {"img", "br"}
CLASSES = {"v", "vn", "ptitle", "he", "grc", "zh", "verse", "poem", "timeline", "stack", "wide"}
STACK_FROM, WIDE_FROM = 3, 4  # tables with this many columns stack into cards on a very narrow screen, or on any phone
JUMP_FROM = 3  # chapters with at least this many sections get a list of sections
CSP = ("default-src 'none'; script-src 'self'; style-src 'self'; img-src 'self'; font-src 'self'; connect-src 'none'; "
       "form-action 'none'; base-uri 'none'; object-src 'none'; frame-src 'none'; media-src 'none'")
# Pages people look things up in, so opening one doesn't move their place in the book
LOOK_UP = {"Copyright and credits", "Glossary", "Key words", "Answer key", "Timeline of voices", "By tradition"}
esc = html.escape
SIZE = """<button type="button" id="r-aa" aria-label="Aa, text size and page color" aria-expanded="false" aria-controls="r-size" hidden>Aa</button>
<div class="size" id="r-size" role="group" aria-label="Text size and page color" hidden>
<div>
<button type="button" id="r-smaller">Smaller</button>
<span id="r-now" role="status">100%</span>
<button type="button" id="r-larger">Larger</button>
</div>
<div>
<button type="button" id="r-light" aria-pressed="true">Light</button>
<button type="button" id="r-dark" aria-pressed="false">Dark</button>
</div>
<p id="r-unsaved" role="status" hidden>This browser isn’t saving your choice.</p>
</div>"""


# ---- reading the shelf ----
def shelf_books():
    """One dict per book block in index.html, in shelf order."""
    page = re.sub(r"<!--.*?-->", "", (HERE / "index.html").read_text(encoding="utf-8"), flags=re.S)
    shelf = page[page.index('<ul class="shelf"'):]
    books = []
    for b in re.findall(r"<li [^>]*>.*?</li>", shelf[:shelf.index("</ul>")], flags=re.S):
        get = lambda pattern: re.search(pattern, b, flags=re.S).group(1)
        books.append({
            "id": get(r'id="([a-z]+)"'), "title": get(r"<h3>(.*?)</h3>"), "sub": get(r'<p class="sub">(.*?)</p>'),
            "terms": get(r'<p class="terms">(.*?)</p>'), "epub": get(r'class="get" href="(books/[^"]+)"'),
            "size": get(r"<small>(.*?)</small>"), "cover": get(r'src="(covers/[^"]+)"'), "alt": get(r'alt="([^"]*)"'),
        })
    return books


# ---- reading an EPUB ----
def text_of(el):
    return re.sub(r"\s+", " ", "".join(el.itertext())).strip()


def slug(title):
    """'2. The Stoics: from Zeno' -> '2-the-stoics'. The words before any colon or bracket."""
    return re.sub(r"[^a-z0-9]+", "-", re.split(r"[:(]", title)[0].lower()).strip("-")


def chapters(z, title):
    """The book's chapters in reading order. Its cover, title pages and contents become the opening page instead."""
    opf = ET.fromstring(z.read("EPUB/content.opf"))
    files = {i.get("id"): i.get("href") for i in opf.iter(OPF + "item")}
    found = []
    for ref in opf.iter(OPF + "itemref"):
        name = files[ref.get("idref")]
        if name in ("text/cover.xhtml", "text/title_page.xhtml", "nav.xhtml"):
            continue
        top = ET.fromstring(z.read("EPUB/" + name)).find(XHTML + "body").findall(XHTML + "section")
        if len(top) != 1 or top[0][0].tag != XHTML + "h1":
            raise SystemExit(f"{title}: {name} isn't one section that starts with its title")
        name_shown = text_of(top[0][0])
        if name_shown == title:  # a half-title page
            continue
        prepare_tables(top[0])
        found.append({"file": posixpath.basename(name), "title": name_shown, "slug": slug(name_shown), "body": top[0]})
    if len({c["slug"] for c in found}) != len(found) or any(c["slug"] in ("", "index") for c in found):
        raise SystemExit(f"{title}: two chapters would share an address")
    return found


# ---- writing safe HTML ----
def link(href, pages):
    if re.match(r"https?://", href):
        return href
    file, _, anchor = href.partition("#")
    if file and file not in pages:
        raise SystemExit(f"unknown link {href}")
    return (pages[file] if file else "") + ("#" + anchor if anchor else "")


def prepare_tables(top):
    """Marks wide tables, and gives each cell its column's name, so reader.css can stack them on a phone.
    The roles keep them tables for screen readers, since stacking would otherwise hide that."""
    for table in top.iter(XHTML + "table"):
        heads = [text_of(th) for th in table.iter(XHTML + "th")]
        if len(heads) < STACK_FROM:
            continue
        table.set("class", "stack wide" if len(heads) >= WIDE_FROM else "stack")
        table.set("role", "table")
        for row in table.iter(XHTML + "tr"):
            row.set("role", "row")
            cells = row.findall(XHTML + "td")
            if cells and len(cells) != len(heads):
                raise SystemExit("a table row doesn't match its headings")
            for cell, head in zip(cells, heads):
                cell.set("role", "cell")
                cell.set("data-head", head)
        for th in table.iter(XHTML + "th"):
            th.set("role", "columnheader")


def write(el, pages, images):
    """One element and everything in it, from known tags and attributes only."""
    tag = el.tag.removeprefix(XHTML)
    if tag not in TAGS:
        raise SystemExit(f"unknown tag <{tag}>")
    out = []
    for key, value in el.attrib.items():
        if key == "class":
            value = " ".join(c for c in value.split() if c in CLASSES)
            if not value:
                continue
        elif key == "href":
            value = link(value, pages)
            if value.startswith("http"):
                out.append(' rel="noreferrer"')
        elif key == "src":
            images.add(posixpath.normpath(posixpath.join("EPUB/text", value)))
            value = posixpath.basename(value)
        elif key in (XML + "lang", "{http://www.idpf.org/2007/ops}type"):
            continue
        elif key == "id":
            if value.startswith("r-"):
                raise SystemExit(f"id {value} clashes with the reader's own")
        elif key not in ("lang", "dir", "alt", "role", "data-head"):
            raise SystemExit(f"unknown attribute {key} on <{tag}>")
        out.append(f' {key}="{esc(value)}"')
    if tag == "th":
        out.append(' scope="col"')
    start = f"<{tag}{''.join(out)}>"
    return start if tag in VOID else start + inside(el, pages, images) + f"</{tag}>"


def inside(el, pages, images, skip_first=False):
    parts = [esc(el.text or "", quote=False)]
    for i, child in enumerate(el):
        if not (skip_first and i == 0):
            parts.append(write(child, pages, images))
        parts.append(esc(child.tail or "", quote=False))
    return "".join(parts)


# ---- the pages ----
def shell(book, title, bar, main, page=""):
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<!-- Made by build_reader.py. Don't edit by hand. Privacy lock: only this site's own files, and nothing can be sent anywhere. -->
<meta http-equiv="Content-Security-Policy" content="{CSP}">
<meta name="referrer" content="no-referrer">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<meta name="color-scheme" content="light">
<title>{title}</title>
<link rel="icon" href="../../favicon.png" type="image/png">
<link rel="apple-touch-icon" href="../../apple-touch-icon.png">
<link rel="stylesheet" href="../../colors.css">
<link rel="stylesheet" href="../../reader.css">
<script src="../../reader.js"></script>
</head>
<body data-book="{book['id']}"{f' data-page="{page}"' if page else ""}>
<nav class="bar" aria-label="Book">
{bar}
</nav>
<main>
{main}
{credits(book)}
</main>
</body>
</html>
"""


def credits(book):
    return f"""<section class="credits" aria-labelledby="r-credits">
<h2 id="r-credits">Credits and sharing</h2>
<p><cite>{book['title']}: {book['sub']}</cite>. By Claude, an AI model made by Anthropic. No scholar or other human expert has reviewed it.</p>
<p>{book['terms']}</p>
<p class="links"><a href="{book['credits']}">Full copyright and credits</a> <a href="../../{book['epub']}" download>Download the EPUB</a></p>
</section>"""


def opening(book, chaps):
    rows = "\n".join(f'<li><a href="{c["slug"]}.html">{esc(c["title"], quote=False)}</a></li>' for c in chaps)
    main = f"""<header class="band open">
<img src="../../{book['cover']}" width="640" height="1024" alt="{book['alt']}">
<div>
<h1>{book['title']}</h1>
<p class="sub">{book['sub']}</p>
<p>By Claude, an AI model made by Anthropic</p>
<p class="buttons"><a class="go" id="r-continue" href="./" hidden>Continue <small></small></a> <a class="go start" href="{book['start']}">Start reading</a> <a class="get" href="../../{book['epub']}" download>Download <small>{book['size']}</small></a></p>
<p id="r-saved" hidden>Your place is saved on this device only. <button type="button" id="r-forget">Forget it</button></p>
<p id="r-told" role="status"></p>
</div>
</header>
<section class="contents" aria-labelledby="r-contents">
<h2 id="r-contents">Contents</h2>
<ul role="list">
{rows}
</ul>
</section>"""
    return shell(book, f"{book['title']}: read it here", '<a href="../../#covers">Shelf</a>', main)


def chapter(book, chaps, i, pages, images):
    c = chaps[i]
    sections = [(s.get("id"), text_of(s[0])) for s in c["body"].findall(XHTML + "section")]
    jump = ""
    bar = '<a href="../../#covers">Shelf</a>\n<a href="./">Contents</a>'
    if len(sections) >= JUMP_FROM:
        rows = "\n".join(f'<li><a href="#{esc(a)}">{esc(t, quote=False)}</a></li>' for a, t in sections)
        jump = f'<details class="jump" id="r-jump">\n<summary>Sections on this page</summary>\n<ul role="list">\n{rows}\n</ul>\n</details>\n'
        bar += '\n<a href="#r-jump">Sections</a>'
    turn, step = [], []
    # The arrows in the bar carry a mark that reader.js reads: going back finds your words again, and looking ahead keeps your place
    for j, word, mark in ((i - 1, "Previous", "r-here"), (i + 1, "Next", "r-look")):
        if 0 <= j < len(chaps):
            step.append(f'<a class="to-{word.lower()}" href="{chaps[j]["slug"]}.html#{mark}" aria-label="{word}: {esc(chaps[j]["title"])}"></a>')
            turn.append(f'<a class="{word.lower()}" href="{chaps[j]["slug"]}.html"><small>{word}</small> {esc(chaps[j]["title"], quote=False)}</a>')
    bar += '\n<span class="step">' + "".join(step) + "</span>\n" + SIZE
    title = esc(c["title"], quote=False)
    band_title = re.sub(r" (?=\d)", "\u00a0", title)  # keeps "Book 1" on one line
    main = f"""<header class="band">
<p>{book['title']}</p>
<h1>{band_title}</h1>
</header>
{jump}<article>{inside(c['body'], pages, images, skip_first=True)}</article>
<nav class="turn" aria-label="Chapters">
{chr(10).join(turn)}
</nav>"""
    return shell(book, f"{title} · {book['title']}", bar, main, "" if c["title"] in LOOK_UP else c["slug"] + ".html")


def build():
    """Every file in read/, as {path: bytes}."""
    made = {}
    for book in shelf_books():
        with zipfile.ZipFile(HERE / book["epub"]) as z:
            chaps = chapters(z, book["title"])
            pages = {c["file"]: c["slug"] + ".html" for c in chaps}
            own = [i for i, c in enumerate(chaps) if c["title"] == "Copyright and credits"]
            if len(own) != 1 or "No scholar or other human expert has reviewed it" not in text_of(chaps[own[0]]["body"]):
                raise SystemExit(f"{book['title']}: its credits page isn't what the reader says")
            book["credits"], book["start"] = pages[chaps[own[0]]["file"]], pages[chaps[own[0] + 1]["file"]]
            images = set()
            made[f"{book['id']}/index.html"] = opening(book, chaps).encode()
            for i, c in enumerate(chaps):
                made[f"{book['id']}/{c['slug']}.html"] = chapter(book, chaps, i, pages, images).encode()
            for name in images:
                made[f"{book['id']}/{posixpath.basename(name)}"] = z.read(name)
    return made


def stale(made):
    """What differs between read/ and a fresh build."""
    have = {p.relative_to(OUT).as_posix(): p.read_bytes() for p in OUT.rglob("*") if p.is_file()} if OUT.exists() else {}
    return sorted(k for k in made.keys() | have.keys() if made.get(k) != have.get(k))


if __name__ == "__main__":
    made = build()
    changed = stale(made)
    if "--check" in sys.argv:
        print("up to date" if not changed else "out of date: " + ", ".join(changed))
        sys.exit(1 if changed else 0)
    for name in changed:
        path = OUT / name
        if name in made:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_bytes(made[name])
        else:
            path.unlink()
    print(f"{len(made)} files in read/, {len(changed)} changed")
