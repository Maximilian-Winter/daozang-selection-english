"use strict";

const BOOKMARKS_KEY = "dz.bookmarks";
const PROGRESS_KEY = "dz.progress";
const root = document.body.dataset.root || "";

function load(key, fallback) {
  try {
    const raw = localStorage.getItem(key);
    return raw ? JSON.parse(raw) : fallback;
  } catch {
    return fallback;
  }
}

function save(key, value) {
  try {
    localStorage.setItem(key, JSON.stringify(value));
    return true;
  } catch {
    return false;
  }
}

function pageUrl(text, page) {
  return page === "sayings" ? "sayings.html" : `t/${text}/${page}.html`;
}

/* Reading pages: bookmark buttons and reading position */
function initReader(main) {
  const { text, textTitle, page, pageTitle } = main.dataset;
  const blocks = main.querySelectorAll('.reader [id^="p"]');
  const bookmarks = load(BOOKMARKS_KEY, []);
  const marked = new Set(bookmarks.filter(b => b.text === text && b.page === page).map(b => b.pid));

  for (const el of blocks) {
    const btn = document.createElement("button");
    btn.type = "button";
    btn.className = "bm";
    btn.setAttribute("aria-label", "Bookmark this paragraph");
    const on = marked.has(el.id);
    btn.setAttribute("aria-pressed", String(on));
    btn.textContent = on ? "★" : "☆";
    el.classList.toggle("bookmarked", on);
    el.append(btn);
  }

  main.addEventListener("click", event => {
    const btn = event.target.closest(".bm");
    if (!btn) return;
    const el = btn.parentElement;
    const list = load(BOOKMARKS_KEY, []);
    const id = `${text}/${page}#${el.id}`;
    const index = list.findIndex(b => b.id === id);
    if (index >= 0) {
      list.splice(index, 1);
    } else {
      const clone = el.cloneNode(true);
      clone.querySelectorAll(".bm").forEach(b => b.remove());
      list.push({
        id, text, textTitle, page, pageTitle, pid: el.id,
        excerpt: clone.textContent.trim().slice(0, 200),
        note: "", added: new Date().toISOString(),
      });
    }
    save(BOOKMARKS_KEY, list);
    const on = index < 0;
    btn.setAttribute("aria-pressed", String(on));
    btn.textContent = on ? "★" : "☆";
    el.classList.toggle("bookmarked", on);
  });

  if (text === "sayings") return;
  let timer = 0;
  const record = () => {
    const first = Array.from(blocks).find(el => el.getBoundingClientRect().bottom > 0);
    if (!first) return;
    const progress = load(PROGRESS_KEY, {});
    progress[text] = { page, pid: first.id, pageTitle, textTitle, at: new Date().toISOString() };
    save(PROGRESS_KEY, progress);
  };
  addEventListener("scroll", () => {
    clearTimeout(timer);
    timer = setTimeout(record, 500);
  }, { passive: true });
  record();
}

/* Library and contents pages: "continue reading" links */
function initProgress() {
  const progress = load(PROGRESS_KEY, {});
  for (const el of document.querySelectorAll("[data-progress-for]")) {
    const p = progress[el.dataset.progressFor];
    if (!p) continue;
    const a = document.createElement("a");
    a.href = `${root}${pageUrl(el.dataset.progressFor, p.page)}#${p.pid}`;
    a.textContent = `Continue: ${p.pageTitle}`;
    el.replaceChildren(a);
  }
}

/* Bookmarks page */
function initBookmarksPage() {
  const listEl = document.getElementById("bm-list");
  const status = document.getElementById("bm-status");

  const render = () => {
    const list = load(BOOKMARKS_KEY, []);
    listEl.replaceChildren();
    if (!list.length) {
      listEl.textContent = "No bookmarks yet. Tap ☆ beside a paragraph while reading.";
      return;
    }
    const groups = new Map();
    for (const b of list) {
      if (!groups.has(b.text)) groups.set(b.text, []);
      groups.get(b.text).push(b);
    }
    for (const items of groups.values()) {
      const section = document.createElement("section");
      section.className = "bm-group";
      const h = document.createElement("h2");
      h.textContent = items[0].textTitle;
      section.append(h);
      items.sort((a, b) => a.page.localeCompare(b.page) || parseInt(a.pid.slice(1)) - parseInt(b.pid.slice(1)));
      for (const b of items) {
        const item = document.createElement("div");
        item.className = "bm-item";
        const link = document.createElement("a");
        link.href = `${root}${pageUrl(b.text, b.page)}#${b.pid}`;
        link.textContent = b.pageTitle;
        const excerpt = document.createElement("p");
        excerpt.className = "excerpt";
        excerpt.textContent = b.excerpt;
        const note = document.createElement("textarea");
        note.placeholder = "Note";
        note.setAttribute("aria-label", `Note for bookmark in ${b.pageTitle}`);
        note.value = b.note || "";
        note.addEventListener("input", () => {
          const all = load(BOOKMARKS_KEY, []);
          const entry = all.find(x => x.id === b.id);
          if (entry) { entry.note = note.value; save(BOOKMARKS_KEY, all); }
        });
        const remove = document.createElement("button");
        remove.type = "button";
        remove.className = "remove";
        remove.textContent = "Remove";
        remove.addEventListener("click", () => {
          save(BOOKMARKS_KEY, load(BOOKMARKS_KEY, []).filter(x => x.id !== b.id));
          render();
        });
        item.append(link, excerpt, note, remove);
        section.append(item);
      }
      listEl.append(section);
    }
  };

  document.getElementById("bm-export").addEventListener("click", () => {
    const data = { bookmarks: load(BOOKMARKS_KEY, []), progress: load(PROGRESS_KEY, {}) };
    const blob = new Blob([JSON.stringify(data, null, 1)], { type: "application/json" });
    const a = document.createElement("a");
    a.href = URL.createObjectURL(blob);
    a.download = `daozang-bookmarks-${new Date().toISOString().slice(0, 10)}.json`;
    a.click();
    URL.revokeObjectURL(a.href);
  });

  document.getElementById("bm-import").addEventListener("change", async event => {
    const file = event.target.files[0];
    if (!file) return;
    try {
      const data = JSON.parse(await file.text());
      const current = load(BOOKMARKS_KEY, []);
      const ids = new Set(current.map(b => b.id));
      const added = (data.bookmarks || []).filter(b => b && b.id && !ids.has(b.id));
      save(BOOKMARKS_KEY, current.concat(added));
      const progress = load(PROGRESS_KEY, {});
      for (const [text, p] of Object.entries(data.progress || {})) {
        if (!progress[text] || (p.at || "") > (progress[text].at || "")) progress[text] = p;
      }
      save(PROGRESS_KEY, progress);
      status.textContent = `Imported ${added.length} new bookmark${added.length === 1 ? "" : "s"}.`;
      render();
    } catch {
      status.textContent = "That file could not be read as a bookmarks export.";
    }
    event.target.value = "";
  });

  render();
}

const main = document.querySelector("main");
if (main.classList.contains("reading")) initReader(main);
if (main.classList.contains("bookmarks-page")) initBookmarksPage();
initProgress();
