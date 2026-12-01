"""Batch translation of classical Chinese Daoist texts into English Markdown.

Run with:  python -I -X utf8 translate.py <command> [options]

Commands
  prepare SET...                     split the texts of the given sets into chunks and print a cost estimate
  submit SET... --tag T --model M    send all chunks without a finished result for tag T as Message Batches
  status --tag T                     show the state of the batches of tag T
  collect --tag T                    download the results of finished batches of tag T
  assemble SET... --tag T            join finished chunks into one Markdown file per text
  cost --tag T                       sum the billed usage of tag T

`submit --only refused,truncated,empty,wrong_language,copied_source,stray_text,errored` resubmits chunks in those states, e.g. with another model.
The API key is read from ANTHROPIC_API_KEY, or else from the file given by --key-file.
"""

import argparse
import fnmatch
import json
import re
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
WORK = HERE / "work"
CHUNKS = WORK / "chunks"
STYLES = HERE / "styles"
OUTPUT = HERE / "translations"
DEFAULT_KEY_FILE = Path.home() / ".config" / "anthropic" / "translation_key.txt"

TARGET_CHARS = 3000
MAX_CHARS = 4000
MIN_CHARS_BEFORE_HEADING = 1500
CONTEXT_CHARS = 300
MAX_TOKENS = 32000
REQUESTS_PER_BATCH = 2000

# USD per million tokens at standard rates: input, output, cache read. Batch requests bill at half.
PRICES = {
    "claude-sonnet-5-5": (2.00, 10.00, 0.10),
    "claude-sonnet-5": (2.00, 10.00, 0.20),
    "claude-opus-5-5": (4.00, 20.00, 0.20),
    "claude-haiku-5-5": (0.10, 0.50, 0.01),
}
BATCH_DISCOUNT = 0.5
CACHE_WRITE_1H_FACTOR = 2.0

# Estimated tokens per source character, from earlier translations of this corpus.
EST_INPUT_TOKENS_PER_CHAR = 1.2
EST_OUTPUT_TOKENS_PER_CHAR = 1.8

HEADING_RE = re.compile(r"卷之|^\s*卷[一二三四五六七八九十百千]+|^\s*第[一二三四五六七八九十百千]+[章品篇]")
CHAPTER_NUMBER = "第[一二三四五六七八九十百零〇叁]+"
# A novel chapter heading on its own line. The last character of 第N回 can be misprinted or missing.
CHAPTER_RE = re.compile(rf"^\s*{CHAPTER_NUMBER}(?:回|国?(?:\s|$))")
# The gap before a chapter heading that directly follows the end of a sentence on the same line.
MIDLINE_CHAPTER_RE = re.compile(rf"(?<=[。！？；”])[ \u3000]*(?={CHAPTER_NUMBER}(?:回|国?[ \u3000]))")
SENTENCE_END_RE = re.compile(r"(?<=[。！？；])")

INSTRUCTIONS = """You translate classical Chinese Daoist scriptures into English for a reader who enjoys these texts for their content: their cosmology, hierarchies of deities, and ritual methods (thunder rites, talismans, incantations, visualizations). The reader is not a specialist.

Each request gives you one chunk of a longer text, plus the end of the preceding chunk as context. Translate only the chunk, completely and in order, from its first character to its last. Do not summarize, skip, or abridge anything, including repetitive litanies, lists of names, and incantations.

Style
- Clear, readable modern English that stays close to the source. Keep the solemn tone of liturgy and the terse tone of instructions.
- Incantations and hymns: translate them as verse, one line per Chinese line or phrase, in a Markdown blockquote.
- Names of deities, offices, talismans, seals and rites: follow the glossary below. For terms not in the glossary, give a clear English rendering with the Chinese in parentheses on its first occurrence in the chunk.
- Secret names, mantra syllables, and "Hidden Language" words that have no meaning to translate: give pinyin with the Chinese in parentheses.
- Interlinear notes and commentary in the source (often small-print notes run into the text): put them in square brackets, marked "[Note: ...]".
- Where the source plainly refers to a talisman, diagram, seal image or chart that is not present in the text, write "[talisman — image not in source]" (or diagram/seal/chart) at that point.
- Where the source text is garbled or a character is unreadable (often shown as □ or ?), translate what can be read and mark the gap as "[…]".
- Recipes with toxic substances (cinnabar, mercury, realgar, arsenic, lead and similar): translate them faithfully and add "[Toxic: …]" naming the substance once per recipe.
- Add a translator's note in square brackets only where a reader would otherwise be lost; keep such notes short.

Markdown
- Scroll and section titles become headings: "## " for a scroll (卷), "### " for a section or method within it, with the Chinese title after the English, e.g. "## Scroll 2: The Central Pivot of Thunder (道法会元卷之二)".
- Paragraphs as in the source. Lists of deities or items as Markdown lists.
- Output only the translation of the chunk: no preamble, no closing remarks, no repetition of the context.
"""


def die(msg):
    print(msg, file=sys.stderr)
    sys.exit(1)


def load_config():
    cfg = json.loads((HERE / "texts.json").read_text("utf-8"))
    root = (HERE / cfg["root"]).resolve()
    roots = {name: (HERE / path).resolve() for name, path in cfg.get("roots", {}).items()}
    return root, cfg["sets"], roots


def read_source(path):
    """Text of a source file with Unix line endings: UTF-16 if it starts with a UTF-16 BOM, else UTF-8."""
    data = path.read_bytes()
    if data[:2] in (b"\xff\xfe", b"\xfe\xff"):
        text = data.decode("utf-16", errors="replace")
    else:
        text = data.decode("utf-8", errors="replace")
    return text.removeprefix("\ufeff").replace("\r\n", "\n").replace("\r", "\n")


def resolve_texts(set_names):
    default_root, sets, roots = load_config()
    texts, seen = [], set()
    for name in set_names:
        if name not in sets:
            die(f"unknown set {name!r}; known sets: {', '.join(sets)}")
        for entry in sets[name]:
            root = roots[entry["root"]] if "root" in entry else default_root
            if "glob" in entry:
                folder = root / Path(entry["glob"]).parent
                pattern = Path(entry["glob"]).name
                items = [{"id": p.stem, "path": str(p.relative_to(root))}
                         for p in sorted(folder.iterdir()) if fnmatch.fnmatch(p.name, pattern)]
            else:
                items = [entry]
            for item in items:
                if item["id"] in seen:
                    continue
                seen.add(item["id"])
                item = dict(item)
                item["abspath"] = root / item["path"]
                if not item["abspath"].is_file():
                    die(f"missing source file: {item['abspath']}")
                texts.append(item)
    return texts


def split_long_line(line):
    pieces, buf = [], ""
    for sentence in SENTENCE_END_RE.split(line):
        if buf and len(buf) + len(sentence) > TARGET_CHARS:
            pieces.append(buf)
            buf = ""
        buf += sentence
        while len(buf) > MAX_CHARS:
            pieces.append(buf[:TARGET_CHARS])
            buf = buf[TARGET_CHARS:]
    if buf:
        pieces.append(buf)
    return pieces


def chunk_text(text):
    lines = text.read_lines()
    units = []
    for line in lines:
        if len(line) > MAX_CHARS:
            units.extend(split_long_line(line))
        else:
            units.append(line)
    chunks, cur, cur_len = [], [], 0
    for unit in units:
        is_heading = bool(HEADING_RE.search(unit)) or (text.style == "tales" and bool(CHAPTER_RE.search(unit)))
        if cur and (cur_len + len(unit) > MAX_CHARS
                    or cur_len >= TARGET_CHARS
                    or (is_heading and cur_len >= MIN_CHARS_BEFORE_HEADING)):
            chunks.append("\n".join(cur))
            cur, cur_len = [], 0
        cur.append(unit)
        cur_len += len(unit)
    if cur and "".join(cur).strip():
        chunks.append("\n".join(cur))
    return chunks


class Text:
    def __init__(self, item):
        self.id = item["id"]
        self.path = item["path"]
        self.abspath = item["abspath"]
        self.start_line = item.get("start_line")
        self.end_line = item.get("end_line")
        self.style = item.get("style")
        self.names = item.get("names")
        self.fixed_title = item.get("title")
        self.source = item.get("root", "dzg2.0/道藏")

    def read_lines(self):
        lines = read_source(self.abspath).split("\n")
        if self.start_line:
            lines = lines[self.start_line - 1:self.end_line]
        if self.style == "tales":
            lines = MIDLINE_CHAPTER_RE.sub("\n", "\n".join(lines)).split("\n")
        return [l.rstrip() for l in lines if l.strip()]

    def title(self):
        if self.fixed_title:
            return self.fixed_title
        lines = read_source(self.abspath).split("\n", 1)
        return lines[0].strip() or self.abspath.stem

    def chunk_dir(self):
        return CHUNKS / self.id

    def chunks(self):
        d = self.chunk_dir()
        files = sorted(d.glob("*.txt")) if d.is_dir() else []
        return [f.read_text("utf-8") for f in files]


def cmd_prepare(args):
    texts = [Text(t) for t in resolve_texts(args.sets)]
    total_chars = total_chunks = 0
    for t in texts:
        chunks = chunk_text(t)
        d = t.chunk_dir()
        d.mkdir(parents=True, exist_ok=True)
        for old in d.glob("*.txt"):
            old.unlink()
        for i, c in enumerate(chunks):
            (d / f"{i:04d}.txt").write_text(c, "utf-8")
        chars = sum(len(c) for c in chunks)
        total_chars += chars
        total_chunks += len(chunks)
        print(f"{t.id:45s} {chars:>9,} chars  {len(chunks):>5} chunks  (max {max(map(len, chunks)) if chunks else 0})")
    print(f"{'TOTAL':45s} {total_chars:>9,} chars  {total_chunks:>5} chunks")
    for model, (pin, pout, _) in PRICES.items():
        est = (total_chars * EST_INPUT_TOKENS_PER_CHAR * pin
               + total_chars * EST_OUTPUT_TOKENS_PER_CHAR * pout) / 1e6 * BATCH_DISCOUNT
        print(f"  estimated batch cost with {model}: ${est:,.2f}")


def tag_dir(tag):
    return WORK / tag


def load_manifest(tag):
    p = tag_dir(tag) / "manifest.json"
    if p.is_file():
        return json.loads(p.read_text("utf-8"))
    return {"chunks": {}, "batches": {}}


def save_manifest(tag, manifest):
    d = tag_dir(tag)
    d.mkdir(parents=True, exist_ok=True)
    tmp = d / "manifest.json.tmp"
    tmp.write_text(json.dumps(manifest, ensure_ascii=False, indent=1), "utf-8")
    tmp.replace(d / "manifest.json")


def make_client(args):
    import os
    import anthropic
    if os.environ.get("ANTHROPIC_API_KEY"):
        return anthropic.Anthropic()
    key_file = Path(args.key_file)
    if key_file.is_file():
        return anthropic.Anthropic(api_key=key_file.read_text("utf-8").strip())
    die(f"no API key: set ANTHROPIC_API_KEY or write the key to {key_file}")


def system_blocks(style=None, names=None):
    """System prompt, followed by the glossary.

    Without a style the prompt is INSTRUCTIONS. With one it is styles/voice.md and styles/<style>.md,
    plus the book's own word list styles/names/<names>.md if the text has one.
    """
    instructions = INSTRUCTIONS
    if style:
        files = ["voice", style] + ([f"names/{names}"] if names else [])
        instructions = "\n".join((STYLES / f"{name}.md").read_text("utf-8") for name in files)
    glossary = (HERE / "glossary.md").read_text("utf-8")
    return [
        {"type": "text", "text": instructions},
        {"type": "text", "text": glossary, "cache_control": {"type": "ephemeral", "ttl": "1h"}},
    ]


def user_message(text, chunks, i):
    context = chunks[i - 1][-CONTEXT_CHARS:] if i > 0 else "(this is the beginning of the text)"
    return (f"Text: {text.title()}\n"
            f"Chunk {i + 1} of {len(chunks)}\n\n"
            f"<preceding_context>\n{context}\n</preceding_context>\n\n"
            f"<chunk>\n{chunks[i]}\n</chunk>\n\n"
            f"Translate the chunk into English.")


MAX_CJK_SHARE = 0.19


def cjk_share(text):
    cjk = len(re.findall(r"[一-鿿]", text))
    latin = len(re.findall(r"[A-Za-z]", text))
    return cjk / (cjk + latin + 1)


def has_untranslated_line(text):
    """True if a line has at least 8 Chinese characters and no Latin letters.

    Table rows and lines in parentheses (a chapter's Chinese title below its heading) are not checked.
    """
    return any(len(re.findall(r"[一-鿿]", line)) >= 8 and not re.search(r"[A-Za-z]", line)
               for line in text.splitlines() if not line.lstrip().startswith(("|", "(", "（")))


def has_stray_text(text):
    """True if a novel chunk talks about the translation itself or has a chapter heading that is not from the source.

    A heading counts as not from the source if it says "(continued)", or if neither it nor the line below it
    contains Chinese.
    """
    if re.search(r"the chunk|translation follows|^hmm", text, re.IGNORECASE | re.MULTILINE):
        return True
    lines = [line for line in text.splitlines() if line.strip()]
    return any(line.startswith("## ") and ("(continued)" in line
                                           or not re.search(r"[一-鿿]", " ".join(lines[i:i + 2])))
               for i, line in enumerate(lines))


def custom_id(text_id, i):
    return f"{text_id}__{i:04d}"


def cmd_submit(args):
    from anthropic.types.message_create_params import MessageCreateParamsNonStreaming
    from anthropic.types.messages.batch_create_params import Request

    texts = [Text(t) for t in resolve_texts(args.sets)]
    manifest = load_manifest(args.tag)
    resubmit = set(args.only.split(",")) if args.only else None
    requests, id_map, styles = [], {}, {}
    for t in texts:
        chunks = t.chunks()
        system = system_blocks(t.style, t.names)
        if not chunks:
            die(f"no chunks for {t.id}; run prepare first")
        for i in range(len(chunks)):
            cid = custom_id(t.id, i)
            state = manifest["chunks"].get(cid, {}).get("status")
            if resubmit is not None:
                if state not in resubmit:
                    continue
            elif state is not None:
                continue
            requests.append(Request(
                custom_id=f"r{len(id_map):06d}",
                params=MessageCreateParamsNonStreaming(
                    model=args.model,
                    max_tokens=MAX_TOKENS,
                    output_config={"effort": args.effort},
                    system=system,
                    messages=[{"role": "user", "content": user_message(t, chunks, i)}],
                ),
            ))
            id_map[requests[-1]["custom_id"]] = cid
            styles[cid] = t.style
    if not requests:
        print("nothing to submit")
        return
    if args.dry_run:
        print(f"would submit {len(requests)} requests with {args.model} (effort {args.effort})")
        print("--- first request user message ---")
        print(requests[0]["params"]["messages"][0]["content"][:1500])
        return
    client = make_client(args)
    for start in range(0, len(requests), REQUESTS_PER_BATCH):
        part = requests[start:start + REQUESTS_PER_BATCH]
        batch = client.messages.batches.create(requests=part)
        manifest["batches"][batch.id] = {
            "model": args.model, "effort": args.effort, "created": time.strftime("%Y-%m-%d %H:%M:%S"),
            "collected": False, "ids": {r["custom_id"]: id_map[r["custom_id"]] for r in part},
        }
        for r in part:
            cid = id_map[r["custom_id"]]
            manifest["chunks"][cid] = {"status": "submitted", "batch": batch.id, "model": args.model,
                                       "style": styles[cid]}
        save_manifest(args.tag, manifest)
        print(f"submitted batch {batch.id}: {len(part)} requests")


def cmd_status(args):
    manifest = load_manifest(args.tag)
    client = make_client(args)
    for bid, info in manifest["batches"].items():
        b = client.messages.batches.retrieve(bid)
        rc = b.request_counts
        print(f"{bid} {info['model']:18s} {b.processing_status:12s} "
              f"processing={rc.processing} succeeded={rc.succeeded} errored={rc.errored} "
              f"expired={rc.expired} collected={info['collected']}")
    counts = {}
    for c in manifest["chunks"].values():
        counts[c["status"]] = counts.get(c["status"], 0) + 1
    print("chunk states:", counts)


def cmd_collect(args):
    manifest = load_manifest(args.tag)
    client = make_client(args)
    out_root = tag_dir(args.tag) / "out"
    for bid, info in manifest["batches"].items():
        if info["collected"]:
            continue
        if client.messages.batches.retrieve(bid).processing_status != "ended":
            print(f"{bid}: not finished yet")
            continue
        n = {}
        for res in client.messages.batches.results(bid):
            cid = info["ids"][res.custom_id]
            entry = manifest["chunks"][cid]
            kind = res.result.type
            if kind == "succeeded":
                msg = res.result.message
                u = msg.usage
                entry["usage"] = {
                    "input": u.input_tokens, "output": u.output_tokens,
                    "cache_read": u.cache_read_input_tokens or 0,
                    "cache_write": u.cache_creation_input_tokens or 0,
                    "model": msg.model,
                }
                text = "".join(b.text for b in msg.content if b.type == "text")
                if msg.stop_reason == "refusal":
                    entry["status"] = "refused"
                elif msg.stop_reason == "max_tokens":
                    entry["status"] = "truncated"
                elif not text.strip():
                    entry["status"] = "empty"
                elif cjk_share(text) > MAX_CJK_SHARE:
                    entry["status"] = "wrong_language"
                elif entry.get("style") == "tales" and has_untranslated_line(text):
                    entry["status"] = "copied_source"
                elif entry.get("style") == "tales" and has_stray_text(text):
                    entry["status"] = "stray_text"
                else:
                    entry["status"] = "done"
                if text:
                    text_id, idx = cid.rsplit("__", 1)
                    p = out_root / text_id / f"{idx}.md"
                    p.parent.mkdir(parents=True, exist_ok=True)
                    p.write_text(text, "utf-8")
            else:
                entry["status"] = kind
                if kind == "errored":
                    entry["error"] = str(res.result.error)
            n[entry["status"]] = n.get(entry["status"], 0) + 1
        info["collected"] = True
        save_manifest(args.tag, manifest)
        print(f"{bid}: {n}")


def cmd_assemble(args):
    texts = [Text(t) for t in resolve_texts(args.sets)]
    manifest = load_manifest(args.tag)
    out_root = tag_dir(args.tag) / "out"
    dest = OUTPUT / args.tag
    dest.mkdir(parents=True, exist_ok=True)
    for t in texts:
        chunks = t.chunks()
        parts, missing = [], []
        for i in range(len(chunks)):
            cid = custom_id(t.id, i)
            p = out_root / t.id / f"{i:04d}.md"
            state = manifest["chunks"].get(cid, {}).get("status")
            if state == "done" and p.is_file():
                parts.append(p.read_text("utf-8").strip())
            else:
                missing.append(i + 1)
                parts.append(f"> **[Chunk {i + 1} of {len(chunks)} not translated: {state or 'not submitted'}]**")
        lines = f" (lines {t.start_line}–{t.end_line or 'end'})" if t.start_line else ""
        images = "" if t.style == "tales" else "; talisman images are not in the source text"
        header = (f"# {t.title()}\n\n"
                  f"*Source: `{t.source}/{t.path}`{lines}. Machine translation, chunk by chunk{images}.*\n\n---\n\n")
        (dest / f"{t.id}.md").write_text(header + "\n\n".join(parts) + "\n", "utf-8")
        status = f"{len(chunks) - len(missing)}/{len(chunks)} chunks"
        print(f"{t.id:45s} {status}" + (f"  missing: {missing[:20]}" if missing else ""))


def cmd_cost(args):
    manifest = load_manifest(args.tag)
    total, per_model = 0.0, {}
    for c in manifest["chunks"].values():
        u = c.get("usage")
        if not u:
            continue
        model = next((m for m in PRICES if u["model"].startswith(m)), None)
        if model is None:
            print(f"no price for model {u['model']}")
            continue
        pin, pout, pread = PRICES[model]
        cost = (u["input"] * pin + u["output"] * pout + u["cache_read"] * pread
                + u["cache_write"] * pin * CACHE_WRITE_1H_FACTOR) / 1e6 * BATCH_DISCOUNT
        agg = per_model.setdefault(model, {"chunks": 0, "input": 0, "output": 0, "cache_read": 0, "cache_write": 0, "usd": 0.0})
        agg["chunks"] += 1
        for k in ("input", "output", "cache_read", "cache_write"):
            agg[k] += u[k]
        agg["usd"] += cost
        total += cost
    for model, a in per_model.items():
        print(f"{model}: {a['chunks']} chunks, input {a['input']:,}, output {a['output']:,}, "
              f"cache read {a['cache_read']:,}, cache write {a['cache_write']:,} -> ${a['usd']:.2f}")
    print(f"total: ${total:.2f}")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--key-file", default=str(DEFAULT_KEY_FILE))
    sub = ap.add_subparsers(dest="command", required=True)

    p = sub.add_parser("prepare")
    p.add_argument("sets", nargs="+")
    p.set_defaults(func=cmd_prepare)

    p = sub.add_parser("submit")
    p.add_argument("sets", nargs="+")
    p.add_argument("--tag", required=True)
    p.add_argument("--model", default="claude-sonnet-5-5")
    p.add_argument("--effort", default="medium", choices=["low", "medium", "high", "xhigh", "max"])
    p.add_argument("--only", help="comma-separated chunk states to resubmit, e.g. refused,truncated,empty,wrong_language,copied_source,stray_text,errored,expired")
    p.add_argument("--dry-run", action="store_true")
    p.set_defaults(func=cmd_submit)

    for name, func in (("status", cmd_status), ("collect", cmd_collect), ("cost", cmd_cost)):
        p = sub.add_parser(name)
        p.add_argument("--tag", required=True)
        p.set_defaults(func=func)

    p = sub.add_parser("assemble")
    p.add_argument("sets", nargs="+")
    p.add_argument("--tag", required=True)
    p.set_defaults(func=cmd_assemble)

    args = ap.parse_args()
    args.func(args)


if __name__ == "__main__":
    main()
