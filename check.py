"""Checks that the shelf agrees with itself: page, books, covers, sizes, versions and fingerprints.
Usage: python3 check.py   (changes nothing; exits 1 if anything fails)"""
import hashlib, re, sys, zipfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
# SHA-256 of each finished EPUB, exactly as the owner delivered it
BOOKS = {
    "A_Practical_Stoic_Guide.epub": "795ef76b2df13c102f0e463d12f229301fbed93b841795c0b686cb87ad2d3b2b",
    "Psalms_and_Proverbs.epub": "20671f08cbc5d9ef785f9074e8280452598cb25dc02f7d533ebec1453e00cf20",
    "The_Four_Gospels.epub": "b21e82673e0b61478dc59e13b903f4e7d002f02d4e0a245577485d6dfa6eb6cb",
    "The_Lotus_Sutra_A_New_Translation_from_the_Chinese.epub": "df42fde6652bda0cad0c7706a7846ba7173e6300b8847285de53ff1d8673bb2a",
    "World_Religions.epub": "70344d0c49702266d806f950eeec0cca4e38bad82bad15206c71946379d04597",
}

page = (HERE / "index.html").read_text(encoding="utf-8")
live = re.sub(r"<!--.*?-->", "", page, flags=re.S)
css = (HERE / "style.css").read_text(encoding="utf-8")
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
    check(("not to sell" in opf) == ("not to sell" in b), f"{title}: selling rule matches the book")

wall = re.search(r'<ul class="wall".*?</ul>', live, flags=re.S).group(0)
picks = re.findall(r'<li><a href="#([^"]+)"><img src="covers/([^"]+)" width="640" height="1024" alt="([^"]+)"></a></li>', wall)
shown = [(re.search(r'<li class="book[^"]*" id="([^"]+)"', b).group(1), c, re.search(r"<h3>(.*?)</h3>", b).group(1)) for b, c in zip(blocks, covers)]
check(picks == shown and len(picks) == wall.count("<li>") and len({p[0] for p in picks}) == len(picks), "the covers up top match the books below, in the same order")
check('id="covers"' in live and live.count('class="back" href="#covers"') == len(blocks), "every book links back to the covers")
check(sorted(linked) == sorted(p.name for p in (HERE / "books").iterdir()) == sorted(BOOKS), "no missing, extra or hidden books")
check(sorted(covers) == sorted(p.name for p in (HERE / "covers").iterdir()), "no missing or extra covers")
versions = re.findall(r'APP_VERSION = "([\d.]+)"', page) + re.findall(r"version ([\d.]+)</p>", live)
newest = re.search(r"^## ([\d.]+)", (HERE / "CHANGELOG.md").read_text(encoding="utf-8"), flags=re.M).group(1)
check(len(versions) == 2 and set(versions) == {newest}, f"versions agree ({newest})")
check("<script" not in live.lower() and not re.search(r"\son\w+=", live), "no scripts")
loads = re.findall(r'(?:src|srcset)="([^"]+)"', live) + re.findall(r'<link [^>]*href="([^"]+)"', live) + re.findall(r"url\(([^)]+)\)", css)
check(loads and not any("//" in u or u.startswith("data:") for u in loads) and "@import" not in css, "nothing loads from another site")
check(all((HERE / u).is_file() for u in loads), "every file the page loads exists")
print(f"{len(blocks)} books, {len(fails)} failed")
sys.exit(1 if fails else 0)
