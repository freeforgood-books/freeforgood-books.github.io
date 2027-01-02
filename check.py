"""Checks that the shelf agrees with itself: page, books, covers, sizes, versions and fingerprints.
Usage: python3 check.py   (changes nothing; exits 1 if anything fails)"""
import hashlib, html, posixpath, re, sys, zipfile
from html.parser import HTMLParser
from pathlib import Path
import build_reader

HERE = Path(__file__).resolve().parent
# SHA-256 of each finished EPUB, exactly as the owner delivered it
BOOKS = {
    "A_Practical_Stoic_Guide.epub": "795ef76b2df13c102f0e463d12f229301fbed93b841795c0b686cb87ad2d3b2b",
    "Many_Lamps_One_Light.epub": "20c849733d988cbf10d233ebaba6a6998642cd66c53a25535a9e4f91e4f6b13f",
    "Psalms_and_Proverbs.epub": "20671f08cbc5d9ef785f9074e8280452598cb25dc02f7d533ebec1453e00cf20",
    "The_Bhagavad_Gita.epub": "5514a6e49580bf3eff6d0506550d2eac3a48e11784312e81993b5ec6a175e41e",
    "The_Four_Gospels.epub": "b21e82673e0b61478dc59e13b903f4e7d002f02d4e0a245577485d6dfa6eb6cb",
    "The_Hermetic_Writings.epub": "4c63bfc563bbd105b49c9e16fbe0be77fef9e750becafa6da841c52d4e6e5217",
    "The_Lotus_Sutra_A_New_Translation_from_the_Chinese.epub": "df42fde6652bda0cad0c7706a7846ba7173e6300b8847285de53ff1d8673bb2a",
    "The_Three_Principles.epub": "2bc8d9e443e1a1ff9d6941dd4c67305bbd061eb0c80e4a642e893e5478e2d9ab",
    "World_Religions.epub": "70344d0c49702266d806f950eeec0cca4e38bad82bad15206c71946379d04597",
}

page = (HERE / "index.html").read_text(encoding="utf-8")
live = re.sub(r"<!--.*?-->", "", page, flags=re.S)
css = "".join((HERE / f).read_text(encoding="utf-8") for f in ("colors.css", "style.css", "reader.css"))
fails = []

def check(ok, what):
    print(("PASS " if ok else "FAIL ") + what)
    if not ok:
        fails.append(what)

shelf = live[live.index('<ul class="shelf"'):]
blocks = re.findall(r"<li [^>]*>.*?</li>", shelf[:shelf.index("</ul>")], flags=re.S)
linked, covers = [], []
for b in blocks:
    title = re.search(r"<h3>(.*?)</h3>", b).group(1)
    book = re.search(r'class="get" href="books/([^"]+)" download', b).group(1)
    cover = re.search(r'src="covers/([^"]+)"', b).group(1)
    alt = re.search(r'alt="([^"]*)"', b).group(1)
    linked.append(book)
    covers.append(cover)
    path = HERE / "books" / book
    check(path.is_file() and (HERE / "covers" / cover).is_file(), f"{title}: book and cover files exist")
    if not path.is_file():
        continue
    data = path.read_bytes()
    check(hashlib.sha256(data).hexdigest() == BOOKS.get(book), f"{title}: file matches its fingerprint")
    with zipfile.ZipFile(path) as z:
        check(z.testzip() is None and z.read("mimetype") == b"application/epub+zip", f"{title}: opens as an EPUB")
        opf = z.read("EPUB/content.opf").decode("utf-8")
    check(re.search(r"<dc:title[^>]*>(.*?)</dc:title>", opf).group(1) == title, f"{title}: title matches the book")
    check(f"EPUB, {len(data) / 1e6:.1f} MB" in b, f"{title}: size on the page is right")
    check(f'<span class="vh">{title}</span>' in b and len(alt) > 20, f"{title}: button name and cover description")
    check('class="terms"><strong>Free to share' in b, f"{title}: sharing terms shown")
    here = re.search(r'id="([a-z]+)"', b).group(1)
    check(f'<a class="read" href="read/{here}/">Read here <span class="vh">{title}</span></a>' in b, f"{title}: opens in the reader")
    check(("not to sell" in opf) == ("not to sell" in b), f"{title}: selling rule matches the book")

wall = re.search(r'<ul class="wall".*?</ul>', live, flags=re.S).group(0)
picks = re.findall(r'<li><a href="#([^"]+)"><img src="covers/([^"]+)" width="640" height="1024" alt="([^"]+)"></a></li>', wall)
shown = [(re.search(r'<li class="book[^"]*" id="([^"]+)"', b).group(1), c, re.search(r"<h3>(.*?)</h3>", b).group(1)) for b, c in zip(blocks, covers)]
check(picks == shown and len(picks) == wall.count("<li>") and len({p[0] for p in picks}) == len(picks), "the covers up top match the books below, in the same order")
check('id="covers"' in live and live.count('class="back" href="#covers"') == len(blocks), "every book links back to the covers")
check(".book:not(:target) { display: none; }" in css and all(b.split("\n")[1].strip() == '<a class="back" href="#covers">All books</a>' for b in blocks), "one book shows at a time, with the way back first")
check("No scholar or other human expert has reviewed these books" in re.sub(r"<details>.*?</details>", "", live, flags=re.S), "the no-human-review note is in view, not folded away")
check(sorted(linked) == sorted(p.name for p in (HERE / "books").iterdir()) == sorted(BOOKS), "no missing, extra or hidden books")
check(sorted(covers) == sorted(p.name for p in (HERE / "covers").iterdir()), "no missing or extra covers")
versions = re.findall(r'APP_VERSION = "([\d.]+)"', page) + re.findall(r"version ([\d.]+)</p>", live)
newest = re.search(r"^## ([\d.]+)", (HERE / "CHANGELOG.md").read_text(encoding="utf-8"), flags=re.M).group(1)
check(len(versions) == 2 and set(versions) == {newest}, f"versions agree ({newest})")
check("<script" not in live.lower() and not re.search(r"\son\w+=", live), "no scripts")
loads = re.findall(r'(?:src|srcset)="([^"]+)"', live) + re.findall(r'<link [^>]*href="([^"]+)"', live) + re.findall(r"url\(([^)]+)\)", css)
check(loads and not any("//" in u or u.startswith("data:") for u in loads) and "@import" not in css, "nothing loads from another site")
check(all((HERE / u).is_file() for u in loads), "every file the page loads exists")


# ---- the reader ----
class Reader(HTMLParser):
    """The words inside <h1> and <article>, plus every id, link, picture, stylesheet and tag on a page."""
    def __init__(self):
        super().__init__()
        self.words, self.ids, self.links, self.files, self.scripts, self.tags, self.attrs, self.keep = [], [], [], [], [], set(), set(), 0
    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        self.tags.add(tag)
        self.attrs.update(a)
        self.keep += tag in ("h1", "article")
        self.ids += [a["id"]] if "id" in a else []
        self.links += [a["href"]] if tag == "a" else []
        self.scripts += [a.get("src")] if tag == "script" else []
        self.files += [a["src"]] if "src" in a else [a["href"]] if tag == "link" else []
    def handle_endtag(self, tag):
        self.keep -= tag in ("h1", "article")
    def handle_data(self, data):
        if self.keep:
            self.words.append(data)


def squash(text):
    return re.sub(r"\s+", "", text)


read = HERE / "read"
check(not build_reader.stale(build_reader.build()), "reader pages match a fresh build (python3 build_reader.py)")
pages = {}
for p in sorted(read.rglob("*.html")):
    pages[p] = Reader()
    pages[p].feed(p.read_text(encoding="utf-8"))
for b, (here, _, title) in zip(blocks, shown):
    folder = read / here
    mine = {p: r for p, r in pages.items() if p.parent == folder}
    # The book's words, read straight from the EPUB without the builder's code
    with zipfile.ZipFile(HERE / "books" / re.search(r'href="books/([^"]+)"', b).group(1)) as z:
        texts = [z.read(n).decode("utf-8") for n in sorted(z.namelist()) if re.fullmatch(r"EPUB/text/ch\d+\.xhtml", n)]
    want = [squash(html.unescape(re.sub(r"<[^>]+>", "", t[t.index("<body"):]))) for t in texts]
    got = [squash("".join(r.words)) for p, r in mine.items() if p.name != "index.html"]
    skipped = [w for w in want if w not in got]
    check(len(got) == len(set(got)) and set(got) <= set(want) and all(w.startswith(squash(title)) and len(w) < 400 for w in skipped) and len(skipped) <= 1,
          f"{title}: all {len(got)} chapters are word for word the EPUB's")
    at = folder / "index.html"
    contents = [h for h in pages[at].links if re.fullmatch(r"[a-z0-9-]+\.html", h)] if at in pages else []
    check([squash("".join(pages[folder / h].words)) for h in contents[1:len(got) + 1]] == [w for w in want if w not in skipped], f"{title}: contents list every chapter, in order")
    terms = re.search(r'<p class="terms">(.*?)</p>', b).group(1)
    raw = {p: p.read_text(encoding="utf-8") for p in mine}
    check(mine and all('<section class="credits"' in t and f"<p>{terms}</p>" in t and 'href="copyright-and-credits.html">Full copyright and credits' in t
              and "No scholar or other human expert has reviewed it" in t for t in raw.values()), f"{title}: credits and sharing terms on all {len(raw)} pages")
# The reading pages have the shelf's lock, plus this site's own script files and nothing else
lock = re.search(r'http-equiv="Content-Security-Policy" content="([^"]+)"', page).group(1)
check("script-src 'none'" in lock, "the shelf itself allows no scripts")
lock = lock.replace("script-src 'none'", "script-src 'self'")
check({p.name for p in read.iterdir()} == {s[0] for s in shown}, "the reader holds only books on the shelf")
check(all(f'content="{lock}"' in p.read_text(encoding="utf-8") for p in pages), f"the privacy lock is on all {len(pages)} reader pages")
check(not any(r.tags & {"style", "iframe", "form", "object", "embed", "base"} or any(a.startswith("on") or a == "style" for a in r.attrs) for r in pages.values()), "no forms, frames or code inside the reader's tags")
check(all(r.scripts == ["../../reader.js"] for r in pages.values()), "each reader page runs reader.js and nothing else")
selftest = (HERE / "selftest.html").read_text(encoding="utf-8")
check(f'content="{lock}"' in selftest and re.findall(r"<script[^>]*>", selftest) == ['<script src="reader.js">', '<script src="selftest.js" defer>'], "the self-test page has the same lock and only its own scripts")
reach = r"innerHTML|outerHTML|insertAdjacent|document\.write|\beval\b|Function\(|fetch|XMLHttp|WebSocket|EventSource|sendBeacon|import|cookie|indexedDB|https?:|localStorage\.clear|new Image|window\.open"
check(not re.search(reach, (HERE / "reader.js").read_text(encoding="utf-8")), "reader.js can't send, load or build anything from saved data")
starts = {p: re.search(r'data-page="([^"]*)"', p.read_text(encoding="utf-8")) for p in pages}
quiet = {"index.html", "copyright-and-credits.html", "glossary.html", "key-words.html", "answer-key.html", "timeline-of-voices.html", "by-tradition.html"}
check(all((m is None) == (p.name in quiet) and (m is None or m.group(1) == p.name) for p, m in starts.items()), "every chapter keeps your place, and look-up pages don't")
check(not any("//" in f or f.startswith("data:") or not (p.parent / f).is_file() for p, r in pages.items() for f in r.files), "the reader loads only its own files, and all exist")
check(all(len(r.ids) == len(set(r.ids)) for r in pages.values()), "no repeated anchors")
broken = []
for p, r in pages.items():
    for h in r.links:
        if re.match(r"https?://", h):
            continue
        file, _, anchor = h.partition("#")
        to = Path(posixpath.normpath((p.parent / file).as_posix())) if file else p
        to = to / "index.html" if to.is_dir() else to
        ids = pages[to].ids if to in pages else re.findall(r'id="([^"]+)"', live)
        if not to.is_file() or (anchor and anchor not in ids and not (to in pages and anchor in ("r-here", "r-look"))):
            broken.append(f"{p.name} -> {h}")
# The arrows in the bar go where the big buttons go
turns = lambda t, kind: re.findall(rf'<a class="{kind}" href="([a-z0-9-]+\.html)', t)
check(all(turns(t, "to-previous") == turns(t, "previous") and turns(t, "to-next") == turns(t, "next") and len(turns(t, "next") + turns(t, "previous")) >= 1
          for t in (p.read_text(encoding="utf-8") for p in pages if p.name != "index.html")), "the arrows in the bar match Next and Previous on every chapter")
check(not broken, "every link inside the reader works" + "".join(f"\n     {b}" for b in broken[:5]))
print(f"{len(blocks)} books, {len(fails)} failed")
sys.exit(1 if fails else 0)
