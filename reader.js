/* Remembers your place in each book, your text size, and a dark page if you pick one. Used only by the reading pages in read/ and selftest.html.
   Everything stays in this browser, under one key. Nothing is sent anywhere: the page's privacy lock blocks it.
   Without this script the pages still work. They just don't remember. */
"use strict";

const Reader = (() => {
  const KEY = document.documentElement.dataset.key || "freeforgoodbooks-v1"; // the self-test uses its own
  const SIZES = [80, 90, 100, 110, 125, 150, 175, 200]; // percent
  const BLOCKS = "p, li, h2, h3, tr, figure";
  const byId = (id) => document.getElementById(id);

  // ---- saving ----
  /** Only what this script knows, with every value checked. Anything damaged or unknown is left out. */
  function tidy(raw) {
    const clean = { v: 1, size: 100, dark: false, books: {} };
    if (!raw || typeof raw !== "object") return clean;
    if (SIZES.includes(raw.size)) clean.size = raw.size;
    clean.dark = raw.dark === true;
    const books = raw.books && typeof raw.books === "object" ? raw.books : {};
    for (const id of Object.keys(books).slice(0, 200)) {
      const b = books[id];
      if (!/^[a-z]{1,30}$/.test(id) || !b || typeof b !== "object") continue;
      if (typeof b.page !== "string" || !/^[a-z0-9-]{1,120}\.html$/.test(b.page)) continue;
      if (!Number.isInteger(b.block) || b.block < 0 || !(b.part >= 0 && b.part <= 1)) continue;
      clean.books[id] = { page: b.page, block: b.block, part: b.part };
    }
    return clean;
  }
  function load() {
    try { return tidy(JSON.parse(localStorage.getItem(KEY))); } catch { return tidy(null); }
  }
  /** Reads what's saved now, changes one thing, and saves it, so two open tabs don't undo each other. */
  function change(edit) {
    try {
      const state = load();
      edit(state);
      const text = JSON.stringify(state);
      localStorage.setItem(KEY, text);
      return localStorage.getItem(KEY) === text;
    } catch { return false; }
  }

  // ---- your place: which paragraph is at the top, and how far through it. This survives a new text size or a turned phone ----
  function topEdge() {
    const bar = document.querySelector(".bar");
    return bar && getComputedStyle(bar).position === "sticky" ? bar.getBoundingClientRect().height : 0;
  }
  const blocks = () => [...document.querySelectorAll("article :is(" + BLOCKS + ")")];
  function whereNow() {
    const edge = topEdge() + 1, all = blocks();
    let i = all.findIndex((el) => el.getBoundingClientRect().bottom > edge);
    if (i < 0) i = Math.max(all.length - 1, 0);
    if (!all[i]) return null;
    const r = all[i].getBoundingClientRect();
    return { block: i, part: r.height ? Math.min(Math.max((edge - r.top) / r.height, 0), 1) : 0 };
  }
  function goTo(place) {
    const all = blocks(), el = all[Math.min(place.block, all.length - 1)];
    if (!el) return;
    const r = el.getBoundingClientRect();
    const start = place.block === 0 && place.part === 0;
    scrollTo({ top: start ? 0 : scrollY + r.top + place.part * r.height - topEdge() - 1, behavior: "instant" });
  }

  // ---- page color: paper unless the reader picks dark, whatever the device is set to ----
  function showDark(dark) {
    document.documentElement.dataset.paper = dark ? "dark" : "light";
    if (!byId("r-dark")) return;
    byId("r-dark").setAttribute("aria-pressed", dark);
    byId("r-light").setAttribute("aria-pressed", !dark);
  }

  // ---- text size ----
  function showSize(size) {
    document.documentElement.style.setProperty("--size", size / 100);
    if (!byId("r-now")) return;
    byId("r-now").textContent = size + "%";
    byId("r-smaller").setAttribute("aria-disabled", size === SIZES[0]);
    byId("r-larger").setAttribute("aria-disabled", size === SIZES.at(-1));
  }
  function setUpSize() {
    const button = byId("r-aa"), panel = byId("r-size");
    if (!button) return;
    let size = load().size;
    const step = (by) => {
      const next = SIZES[SIZES.indexOf(size) + by];
      if (!next) return;
      const place = scrollY > 0 ? whereNow() : null;
      size = next;
      showSize(size);
      if (place) goTo(place);
      byId("r-unsaved").hidden = change((s) => { s.size = size; });
    };
    const paint = (dark) => {
      showDark(dark);
      byId("r-unsaved").hidden = change((s) => { s.dark = dark; });
    };
    byId("r-light").addEventListener("click", () => paint(false));
    byId("r-dark").addEventListener("click", () => paint(true));
    const open = (yes) => { panel.hidden = !yes; button.setAttribute("aria-expanded", yes); };
    button.addEventListener("click", () => open(panel.hidden));
    byId("r-smaller").addEventListener("click", () => step(-1));
    byId("r-larger").addEventListener("click", () => step(1));
    addEventListener("keydown", (e) => {
      if (e.key !== "Escape" || panel.hidden) return;
      if (panel.contains(document.activeElement)) button.focus();
      open(false);
    });
    showSize(size);
    showDark(load().dark);
    button.hidden = false;
  }

  // ---- a chapter ----
  function setUpChapter(book, page) {
    let moved = false; // the reader has scrolled, so the place on screen is theirs
    let timer = 0;
    let here = null; // the last place the reader settled on
    let width = innerWidth;
    const save = () => {
      clearTimeout(timer);
      timer = 0;
      // Mid-turn, the words have moved but the reader hasn't: wait for the resize below to put them back
      if (!moved || innerWidth !== width) return;
      here = whereNow();
      if (here) change((s) => { s.books[book] = { page, ...here }; });
    };
    const saved = load().books[book];
    // Come back after Continue, and after a reload too (phones reload tabs that sat for a while)
    const visit = performance.getEntriesByType("navigation")[0];
    const reloaded = Boolean(visit) && visit.type === "reload" && !location.hash;
    const back = (location.hash === "#r-here" || reloaded) && saved && saved.page === page;
    const looking = location.hash === "#r-look" || location.hash === "#r-here"; // came by an arrow in the bar, or Continue
    if (looking) history.replaceState(null, "", location.pathname + location.search);
    let touched = false;
    for (const type of ["wheel", "touchstart", "keydown", "pointerdown"]) addEventListener(type, () => { touched = true; }, { passive: true });
    if (back) {
      here = saved;
      history.scrollRestoration = "manual"; // or the browser moves the page too
      addEventListener("pagehide", () => { history.scrollRestoration = "auto"; });
      // Letters and pictures that arrive late can shift the page, so go there again, unless the reader has started
      const again = () => { if (!touched) goTo(saved); };
      again();
      document.fonts.ready.then(again);
      if (document.readyState !== "complete") addEventListener("load", again);
    }
    // Tapping Next at the end of a chapter moves your place there straight away.
    // The arrows in the bar don't, until you scroll, so a tap by mistake never loses your place
    const previous = document.querySelector("a.previous");
    if (!looking && saved && previous && previous.getAttribute("href") === saved.page) change((s) => { s.books[book] = { page, block: 0, part: 0 }; });
    addEventListener("scroll", () => {
      if (!moved && scrollY < 80) return;
      moved = true;
      if (!timer) timer = setTimeout(save, 400);
    }, { passive: true });
    // Turning the phone or resizing the window: stay at the same words
    addEventListener("resize", () => {
      if (innerWidth === width) return;
      width = innerWidth;
      if (here) goTo(here); // even from the top: Chrome can drop to 0 while it redraws
    });
    addEventListener("pagehide", save);
    document.addEventListener("visibilitychange", () => { if (document.hidden) save(); });
  }

  // ---- a book's opening page ----
  function setUpOpening(book) {
    const link = byId("r-continue"), note = byId("r-saved");
    const show = () => {
      const saved = load().books[book];
      // Only a chapter that's in this book's contents, named the way the contents name it
      const chapter = saved && [...document.querySelectorAll(".contents a")].find((a) => a.getAttribute("href") === saved.page);
      link.hidden = note.hidden = !chapter;
      document.body.classList.toggle("has-place", Boolean(chapter));
      if (!chapter) return;
      link.setAttribute("href", saved.page + "#r-here");
      link.querySelector("small").textContent = chapter.textContent;
    };
    byId("r-forget").addEventListener("click", () => {
      const done = change((s) => { delete s.books[book]; });
      show();
      byId("r-told").textContent = done ? "Forgotten." : "This browser wouldn’t forget it. Try again.";
      if (done) document.querySelector(".start").focus();
    });
    addEventListener("pageshow", () => { show(); showDark(load().dark); }); // also when coming Back to this page
    show();
  }

  function setUp() {
    const { book, page } = document.body.dataset;
    setUpSize();
    if (byId("r-continue")) setUpOpening(book);
    else if (page) setUpChapter(book, page);
  }

  // Before the words are drawn, so nothing jumps or flashes
  showSize(load().size);
  showDark(load().dark);
  if (document.documentElement.dataset.key === undefined) document.addEventListener("DOMContentLoaded", setUp);
  return { KEY, SIZES, tidy, load, change, whereNow, goTo, showSize, showDark, setUp };
})();
