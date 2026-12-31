/* The reader's self-test. Made-up words, its own storage key, wiped before and after every run. */
"use strict";
{
  const $ = (id) => document.getElementById(id);
  const wait = (ms) => new Promise((done) => setTimeout(done, ms));
  const article = $("st-words");
  const add = (parent, tag, text) => { const el = document.createElement(tag); if (text) el.textContent = text; parent.append(el); return el; };

  function table(heads, rows, wide) {
    const t = add(article, "table");
    t.className = wide ? "stack wide" : "stack";
    const head = add(add(t, "thead"), "tr"), body = add(t, "tbody");
    for (const h of heads) add(head, "th", h).scope = "col";
    for (let i = 0; i < rows; i++) {
      const row = add(body, "tr");
      for (const h of heads) add(row, "td", "September or early October").dataset.head = h;
    }
  }
  function fill() {
    for (const id of ["one", "two"]) {
      const s = add(article, "section");
      s.id = id;
      add(s, "h2", "Section " + id);
      for (let i = 1; i <= 30; i++) add(s, "p", `Paragraph ${i}. ` + "The quick brown fox reads a long and gentle book by the river. ".repeat(1 + (i % 4)));
    }
    table(["Faith", "Ultimate reality", "Main aim", "Key texts"], 4, true);
    table(["Holiday", "Usual season", "What it marks"], 4, false);
    add(article, "p", "Purnamaitrayaniputra".repeat(4));
  }

  const results = [];
  const check = (ok, what) => results.push([Boolean(ok), what]);
  const clone = (x) => JSON.parse(JSON.stringify(x));

  async function run() {
    const { KEY, SIZES, tidy, load, change, whereNow, goTo, showSize, showDark } = Reader;
    results.length = 0;
    const others = Object.keys(localStorage).filter((k) => k !== KEY).map((k) => [k, localStorage.getItem(k)]);
    localStorage.removeItem(KEY);
    showSize(100);

    // Saving
    check(KEY === "freeforgoodbooks-selftest", "uses its own storage");
    check(load().size === 100 && !Object.keys(load().books).length, "starts empty");
    check(change((s) => { s.books.test = { page: "two.html", block: 3, part: 0.5 }; s.size = 125; }), "saves on this device");
    check(load().books.test.block === 3 && load().size === 125, "reads it back");
    change((s) => { s.books.other = { page: "a.html", block: 0, part: 0 }; });
    check(load().books.test && load().books.other, "keeps each book apart");
    change((s) => { delete s.books.test; });
    check(!load().books.test && load().books.other, "forgets one book only");
    localStorage.setItem(KEY, "{broken");
    check(load().size === 100, "survives damaged data");
    const good = { page: "a.html", block: 1, part: 0.2 };
    const bad = [
      ["a page on another site", { page: "https://example.com/a.html" }], ["code as a page", { page: "javascript:alert(1).html" }],
      ["a page in another folder", { page: "../a.html" }], ["a tag as a page", { page: "<img src=x>.html" }],
      ["a negative place", { block: -1 }], ["a place that isn't a number", { block: "1" }], ["a part over 1", { part: 2 }], ["a missing part", { part: undefined }],
    ];
    for (const [name, wrong] of bad) check(!tidy({ books: { test: { ...good, ...wrong } } }).books.test, "ignores " + name);
    check(tidy({ size: 101 }).size === 100 && tidy({ size: "125" }).size === 100, "ignores an unknown text size");
    check(tidy({ books: JSON.parse('{"__proto__": {"page": "a.html", "block": 1, "part": 0}}') }).books.page === undefined && {}.page === undefined, "ignores a booby-trapped save");
    check(JSON.stringify(tidy(clone({ v: 1, size: 150, dark: true, books: { test: good } }))) === JSON.stringify({ v: 1, size: 150, dark: true, books: { test: good } }), "keeps a good save as it is");
    const older = tidy(clone({ v: 1, size: 150, books: { test: good } })); // saved by version 1.3.0
    check(older.size === 150 && older.books.test && older.dark === false, "keeps a save from before the dark choice");
    check(tidy({ dark: "yes" }).dark === false, "ignores a damaged dark choice");
    localStorage.removeItem(KEY);

    // Your place, at every text size, and from one size to another
    const paragraphs = [...article.querySelectorAll("p")];
    for (const size of SIZES) {
      showSize(size);
      await wait(30);
      const want = { block: 25, part: 0.4 };
      goTo(want);
      await wait(30);
      const got = whereNow();
      check(got.block === want.block && Math.abs(got.part - want.part) < 0.06, `finds your place at ${size}%`);
      check(document.documentElement.scrollWidth <= innerWidth + 1, `nothing wider than the screen at ${size}%`);
    }
    const kept = whereNow();
    showSize(100);
    goTo(kept);
    await wait(30);
    check(whereNow().block === kept.block, "keeps your place when the size changes");
    goTo({ block: 0, part: 0 });
    check(scrollY === 0, "goes back to the very top");
    goTo({ block: 99999, part: 0 });
    check(scrollY > 0, "copes with a place past the end");

    // The words really change size, and stay readable
    const px = (el) => parseFloat(getComputedStyle(el).fontSize);
    const normal = px(paragraphs[0]);
    showSize(200);
    check(Math.abs(px(paragraphs[0]) / normal - 2) < 0.02, "200% is twice as big");
    showSize(100);
    check(normal >= 16, `words are at least 16px (${Math.round(normal)}px here)`);

    // The buttons, pressed for real
    check(!$("r-aa").hidden, "the Aa button shows");
    $("r-aa").click();
    check(!$("r-size").hidden && $("r-aa").getAttribute("aria-expanded") === "true", "Aa opens the text size panel");
    $("r-larger").click();
    check($("r-now").textContent === "110%" && load().size === 110, "Larger works and is saved");
    for (let i = 0; i < 12; i++) $("r-larger").click();
    check($("r-now").textContent === "200%" && $("r-larger").getAttribute("aria-disabled") === "true", "stops at 200%");
    for (let i = 0; i < 12; i++) $("r-smaller").click();
    check($("r-now").textContent === "80%" && load().size === 80, "stops at 80%");

    // Paper unless you pick dark, and easy to read either way
    const rgb = (color) => color.match(/[\d.]+/g).slice(0, 3).map((n) => n / 255).map((c) => (c <= 0.04045 ? c / 12.92 : ((c + 0.055) / 1.055) ** 2.4));
    const light = (color) => { const [r, g, b] = rgb(color); return 0.2126 * r + 0.7152 * g + 0.0722 * b; };
    const contrast = (el) => { const a = light(getComputedStyle(el).color), b = light(getComputedStyle(document.body).backgroundColor); return (Math.max(a, b) + 0.05) / (Math.min(a, b) + 0.05); };
    const quiet = document.querySelector(".band > p");
    const solid = () => { const s = getComputedStyle(document.querySelector(".next")), a = light(s.color), b = light(s.backgroundColor); return (Math.max(a, b) + 0.05) / (Math.min(a, b) + 0.05) >= 7 && Math.abs(b - light(getComputedStyle(document.body).backgroundColor)) > 0.5; };
    showDark(load().dark);
    check(light(getComputedStyle(document.body).backgroundColor) > 0.8, "starts as light paper, even on a dark device");
    check(contrast(paragraphs[0]) >= 7 && contrast(quiet) >= 4.5, `light page is easy to read (${contrast(paragraphs[0]).toFixed(1)} and ${contrast(quiet).toFixed(1)} to 1)`);
    check(solid(), "the Next button stands out on the light page");
    $("r-dark").click();
    check(light(getComputedStyle(document.body).backgroundColor) < 0.05 && load().dark === true && $("r-dark").getAttribute("aria-pressed") === "true", "Dark works and is saved");
    check(contrast(paragraphs[0]) >= 7 && contrast(quiet) >= 4.5, `dark page is easy to read (${contrast(paragraphs[0]).toFixed(1)} and ${contrast(quiet).toFixed(1)} to 1)`);
    check(solid(), "the Next button stands out on the dark page");
    $("r-light").click();
    check(light(getComputedStyle(document.body).backgroundColor) > 0.8 && load().dark === false, "Light goes back to paper");
    const small = [...document.querySelectorAll(".bar a, button, summary, .turn a")].filter((el) => el.getClientRects().length)
      .filter((el) => { const r = el.getBoundingClientRect(); return r.height < 43.5 || (!el.matches("summary") && r.width < 43.5); });
    check(!small.length, "buttons and links are at least 44px" + small.map((el) => " / " + el.textContent.trim()).join(""));
    dispatchEvent(new KeyboardEvent("keydown", { key: "Escape" }));
    check($("r-size").hidden, "Esc closes the panel");
    const arrows = [...document.querySelectorAll(".step a")].map((el) => el.getBoundingClientRect());
    check(arrows.length === 2 && arrows.every((r) => r.left >= 0 && r.right <= innerWidth) && arrows[0].right <= arrows[1].left + 1, "both arrows show at the top");
    showSize(100);

    // Scrolling saves your place by itself
    localStorage.removeItem(KEY);
    goTo({ block: 12, part: 0.2 });
    await wait(900);
    check(load().books.test && load().books.test.page === "two.html" && load().books.test.block === 12, "scrolling saves your place");

    // The privacy lock
    let sent = true;
    try { await fetch("https://example.com/"); } catch { sent = false; }
    check(!sent, "nothing can be sent anywhere");
    const s = document.createElement("script");
    s.textContent = "window.ranInline = true";
    document.head.append(s);
    s.remove();
    check(!window.ranInline, "code added to the page can't run");

    localStorage.removeItem(KEY);
    check(others.every(([k, v]) => localStorage.getItem(k) === v), "your real places weren't touched");
    showSize(100);
    showDark(false);
    scrollTo(0, 0);

    const failed = results.filter(([ok]) => !ok);
    $("st-sum").value = [
      failed.length ? `FAILED: ${failed.length} of ${results.length} checks` : `PASSED: all ${results.length} checks`,
      `Reader ${(document.head.innerHTML.match(/APP_VERSION = "([\d.]+)"/) || [])[1]}, screen ${innerWidth} by ${innerHeight}, words ${Math.round(normal)}px`,
      navigator.userAgent,
      ...failed.map(([, what]) => "✗ " + what),
      ...results.filter(([ok]) => ok).map(([, what]) => "✓ " + what),
    ].join("\n");
  }

  fill();
  Reader.setUp();
  $("st-go").addEventListener("click", async () => {
    $("st-go").disabled = true;
    $("st-sum").value = "Running…";
    try { await run(); } catch (e) { $("st-sum").value = "FAILED: the test itself stopped\n✗ " + e.message; }
    $("st-go").disabled = false;
  });
}
