"""Build a static reading site from translations/ and curated/ into site/.

Run with:  python -I -X utf8 build_site.py [--out site]

English and Chinese titles come from site_titles.json where present.
Each text becomes a folder t/<text id>/ with an index page and one page per scroll or chapter.
Texts are split at their "## " headings. Consecutive headings that name the same
scroll number (卷之N) are merged into one page, sections shorter than
MIN_SECTION_CHARS are appended to the page before them, and pages longer than
MAX_PAGE_CHARS are split again at "### " headings.
"""

import argparse
import html
import json
import re
import shutil
from pathlib import Path

import markdown

HERE = Path(__file__).resolve().parent
ASSETS = HERE / "site_assets"
TRANSLATIONS = HERE / "translations"
CURATED = HERE / "curated"
SITE_TITLE = "Daozang Selection in English"
REPO_URL = "https://github.com/Maximilian-Winter/daozang-selection-english"
SOURCE_BASE = ("https://github.com/qinxiaozhi/dzg2.0/blob/"
               "42f8944f29cdb954fd838f4e558441250f0fcc70/")

TITLES = json.loads((HERE / "site_titles.json").read_text("utf-8"))

MIN_SECTION_CHARS = 1200
MAX_PAGE_CHARS = 150_000
PART_CHARS = 100_000

# Set in texts.json, title on the library page, folder in translations/.
GROUPS = [
    ("thunder", "Thunder rites, exorcism and spirit codes", "main"),
    ("talismans", "Talisman texts", "main"),
    ("hierarchy", "Celestial hierarchies and cosmology", "main"),
    ("duren_commentaries", "Commentaries on the Duren jing", "main"),
    ("foundations", "Foundations: early scriptures, body gods, petitions, alchemy and morality", "main"),
    ("yunji", "Encyclopedia", "main"),
    ("handbooks", "War manuals and divination boards", "handbooks"),
    ("novels", "Novels of gods, immortals and demons", "novels"),
]
CURATED_FILES = [
    "sanhuang_neimiwen_seal_chapters",
    "dongshen_badi_yuanbian_jing",
    "dongshen_badi_miaojing",
    "dongshen_sanhuang_ordination",
    "xuannu_dossier",
]

SCROLL_KEY_RE = re.compile(r"卷(?:之)?([一二三四五六七八九十百千零〇两]+)")
BLOCK_TAG_RE = re.compile(r"<(p|li|h2|h3|h4)>")


class Page:
    def __init__(self, heading, text):
        self.heading = heading
        self.text = text


def split_text(md):
    """Return (title, source_line, pages) for one translation file."""
    lines = md.replace("\r\n", "\n").split("\n")
    title, source, body_start = "", "", 0
    for i, line in enumerate(lines):
        if line.startswith("# "):
            title = line[2:].strip()
            body_start = i + 1
            break
    rest = lines[body_start:]
    for i, line in enumerate(rest[:6]):
        if line.startswith("*Source:"):
            source = line
            rest = rest[i + 1:]
            while rest and rest[0].strip() in ("", "---"):
                rest = rest[1:]
            break

    sections, cur_head, cur = [], None, []
    for line in rest:
        if line.startswith("## "):
            if cur_head is not None or "".join(cur).strip():
                sections.append([cur_head, cur])
            cur_head, cur = line[3:].strip(), []
        else:
            cur.append(line)
    if cur_head is not None or "".join(cur).strip():
        sections.append([cur_head, cur])

    merged = []
    for head, body in sections:
        key_match = SCROLL_KEY_RE.search(head or "")
        key = key_match.group(1) if key_match else None
        size = sum(len(l) for l in body)
        if merged and key and key == merged[-1]["key"]:
            merged[-1]["lines"].extend(body)
        elif merged and size < MIN_SECTION_CHARS:
            if head:
                merged[-1]["lines"].append(f"## {head}")
            merged[-1]["lines"].extend(body)
        else:
            merged.append({"head": head, "key": key, "lines": list(body)})

    pages = []
    for sec in merged:
        text = "\n".join(sec["lines"]).strip()
        head = sec["head"] or title
        if len(text) <= MAX_PAGE_CHARS:
            pages.append(Page(head, text))
            continue
        parts, buf, size = [], [], 0
        for line in sec["lines"]:
            if line.startswith("### ") and size >= PART_CHARS:
                parts.append("\n".join(buf).strip())
                buf, size = [], 0
            buf.append(line)
            size += len(line)
        if buf:
            parts.append("\n".join(buf).strip())
        for n, part in enumerate(parts, 1):
            pages.append(Page(f"{head} — part {n} of {len(parts)}", part))
    return title, source, pages


def render_md(text):
    out = markdown.markdown(text.replace("<", "&lt;"), extensions=["tables"])
    counter = iter(range(1, 10 ** 7))
    return BLOCK_TAG_RE.sub(lambda m: f'<{m.group(1)} id="p{next(counter)}">', out)


def inline_md(text):
    """Render a single line of Markdown without the surrounding <p>."""
    text = re.sub(r"^(\d+)\. ", r"\1\\. ", text)
    out = markdown.markdown(text.replace("<", "&lt;"))
    return re.sub(r"^<p>|</p>$", "", out.strip())


def plain(text):
    return re.sub(r"[*_`]", "", text)


def english_title(title, pages, text_id):
    for p in pages[:3]:
        m = re.match(r"(.+?)\s*\(([^)]*)\)\s*$", plain(p.heading))
        if m and not m.group(1).lower().startswith("scroll") and title[:2] in m.group(2):
            return m.group(1).strip()
    return text_id.replace("_", " ").capitalize()


def layout(title, body, root, main_attrs=""):
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="color-scheme" content="light dark">
<title>{html.escape(title)} · {SITE_TITLE}</title>
<link rel="icon" href="{root}assets/icon.svg">
<link rel="stylesheet" href="{root}assets/style.css">
<script src="{root}assets/app.js" defer></script>
</head>
<body data-root="{root}">
<header class="site-header">
<a class="site-name" href="{root}index.html">{SITE_TITLE}</a>
<nav><a href="{root}index.html">Library</a><a href="{root}bookmarks.html">Bookmarks</a><a href="{root}sayings.html">Sayings</a></nav>
</header>
<main{main_attrs}>
{body}
</main>
<footer class="site-footer">Machine and curated English translations of texts from the <i>Zhengtong Daozang</i>, a Tang war manual, and Ming and Qing novels.
Sources: <a href="https://github.com/qinxiaozhi/dzg2.0">dzg2.0</a>. <a href="{REPO_URL}">Repository</a>. GPL-3.0.</footer>
</body>
</html>
"""


def write(path, content):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content, "utf-8")


def source_link(source_line):
    m = re.search(r"`dzg2\.0/(.+?)`", source_line)
    if not m:
        return ""
    from urllib.parse import quote
    rel = m.group(1)
    extra = source_line[m.end():].split(".")[0].strip()
    lines = f" {html.escape(extra)}" if extra.startswith("(lines") else ""
    return (f'<p class="source">Source: <a href="{SOURCE_BASE}{quote(rel)}">'
            f'dzg2.0/{html.escape(rel)}</a>{lines}</p>')


def build_text(out, text_id, md_path, kind):
    title, source, pages = split_text(md_path.read_text("utf-8"))
    if text_id in TITLES:
        en, zh = TITLES[text_id]
    elif kind != "curated":
        en, zh = english_title(title, pages, text_id), title
    else:
        en, zh = plain(title), ""
    tdir = out / "t" / text_id
    display = f"{en} ({zh})" if zh and zh not in en else en
    attrs_base = (f' data-text="{text_id}" data-text-title="{html.escape(display, quote=True)}"')

    for n, page in enumerate(pages, 1):
        nav = ['<nav class="pager">']
        nav.append(f'<a href="{n - 1:03d}.html" rel="prev">← Previous</a>' if n > 1 else "<span></span>")
        nav.append('<a href="index.html">Contents</a>')
        nav.append(f'<a href="{n + 1:03d}.html" rel="next">Next →</a>' if n < len(pages) else "<span></span>")
        nav.append("</nav>")
        nav_html = "".join(nav)
        body = (f'<p class="crumb"><a href="index.html">{html.escape(display)}</a> · {n} of {len(pages)}</p>'
                f"{nav_html}"
                f'<h1 class="page-title">{inline_md(page.heading)}</h1>'
                f'<article class="reader">{render_md(page.text).replace(chr(34) + "img/", chr(34) + "../../img/")}</article>'
                f"{nav_html}")
        attrs = attrs_base + (f' data-page="{n:03d}" data-page-title="{html.escape(plain(page.heading), quote=True)}"'
                              ' class="reading"')
        write(tdir / f"{n:03d}.html", layout(f"{plain(page.heading)} — {en}", body, "../../", attrs))

    toc = "".join(f'<li><a href="{n:03d}.html">{inline_md(p.heading)}</a></li>'
                  for n, p in enumerate(pages, 1))
    intro = ""
    if kind != "curated":
        images = " Talisman images are not in the source text." if kind != "novels" else ""
        intro = (source_link(source) +
                 f'<p class="note">Machine translation, made chunk by chunk.{images}</p>')
    body = (f'<h1>{html.escape(en)}</h1>'
            + (f'<p class="zh">{html.escape(zh)}</p>' if zh else "")
            + intro
            + f'<p class="continue" data-progress-for="{text_id}"></p>'
            + f'<ol class="toc">{toc}</ol>')
    write(tdir / "index.html", layout(en, body, "../../", attrs_base))
    chars = len(md_path.read_text("utf-8"))
    return {"id": text_id, "en": en, "zh": zh, "pages": len(pages), "chars": chars}


def build(out):
    if out.exists():
        shutil.rmtree(out)
    (out / "assets").mkdir(parents=True)
    for f in ASSETS.iterdir():
        shutil.copy(f, out / "assets" / f.name)
    shutil.copytree(CURATED / "img", out / "img")

    sets = json.loads((HERE / "texts.json").read_text("utf-8"))["sets"]
    library = []
    for set_name, set_title, folder in GROUPS:
        paths = [TRANSLATIONS / folder / f'{entry["id"]}.md' for entry in sets[set_name]]
        items = [build_text(out, p.stem, p, folder) for p in paths if p.is_file()]
        library.append((set_title, items))
    curated = [build_text(out, i, CURATED / f"{i}.md", "curated") for i in CURATED_FILES]

    def item_html(it):
        zh = f' <span class="zh">{html.escape(it["zh"])}</span>' if it["zh"] else ""
        pages = f'{it["pages"]} page' + ("s" if it["pages"] != 1 else "")
        return (f'<li><a href="t/{it["id"]}/index.html">{html.escape(it["en"])}</a>{zh}'
                f' <span class="meta">{pages}</span>'
                f'<span class="continue" data-progress-for="{it["id"]}"></span></li>')

    parts = [f"<h1>{SITE_TITLE}</h1>",
             "<p>English translations of Daoist scriptures from the Ming-dynasty Daoist Canon (正统道藏): "
             "thunder rites, talismans, the hierarchies of heaven, and the foundational texts. "
             "The library also has Li Quan's Tang war manual, which includes the Dunjia and Liuren boards, and eight "
             "Ming and Qing novels of gods, immortals and demons. "
             "Tap the ☆ beside any paragraph to bookmark it; your bookmarks and reading position are saved in this browser.</p>",
             '<section><h2>Curated translations</h2><ul class="library">',
             "".join(item_html(it) for it in curated), "</ul></section>"]
    for set_title, items in library:
        parts.append(f'<section><h2>{html.escape(set_title)}</h2><ul class="library">')
        parts.append("".join(item_html(it) for it in items))
        parts.append("</ul></section>")
    write(out / "index.html", layout("Library", "".join(parts), ""))

    sayings_title, _, sayings_pages = split_text((CURATED / "sayings.md").read_text("utf-8"))
    sayings_md = "\n\n".join((f"## {p.heading}\n\n" if p.heading != sayings_title else "") + p.text
                             for p in sayings_pages)
    sayings_html = render_md(sayings_md.replace("](../translations/main/", "](translations/main/"))
    sayings_html = re.sub(r'href="translations/main/([^".]+)\.md"', r'href="t/\1/index.html"', sayings_html)
    write(out / "sayings.html", layout("Sayings", f"<h1>{html.escape(plain(sayings_title))}</h1>"
                                       f'<article class="reader">{sayings_html}</article>', "",
                                       ' data-text="sayings" data-text-title="Sayings" data-page="sayings"'
                                       ' data-page-title="Sayings" class="reading"'))

    bm_body = ("<h1>Bookmarks</h1>"
               "<p>Bookmarks and reading positions are stored in this browser only. "
               "Export them to a file to keep a copy or to move them to another device.</p>"
               '<p class="tools"><button type="button" id="bm-export">Export</button> '
               '<label class="button">Import<input type="file" id="bm-import" accept="application/json" hidden></label></p>'
               '<p id="bm-status" role="status"></p>'
               '<div id="bm-list"></div>')
    write(out / "bookmarks.html", layout("Bookmarks", bm_body, "", ' class="bookmarks-page"'))
    write(out / ".nojekyll", "")
    total = sum(it["pages"] for _, items in library for it in items) + sum(it["pages"] for it in curated)
    print(f"built {sum(len(i) for _, i in library) + len(curated)} texts, {total} pages into {out}")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--out", default=str(HERE / "site"))
    args = ap.parse_args()
    build(Path(args.out))


if __name__ == "__main__":
    main()
