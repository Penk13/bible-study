"""Apply a batch: add missing verses.js entries (Bible order) and insert verses-stream sections.

usage: python apply.py <book> <from> <to>
"""
import json, re, sys
from pathlib import Path

HERE = Path(__file__).parent
sys.path.insert(0, str(HERE))
from counts import COUNTS, _V
from needs import batch_refs, verses_of

ROOT = Path(__file__).resolve().parents[2]
VJS = ROOT / "shared" / "verses.js"
ORDER = list(_V)
TB2 = {
    'Genesis': 'Kejadian', 'Exodus': 'Keluaran', 'Leviticus': 'Imamat', 'Numbers': 'Bilangan', 'Deuteronomy': 'Ulangan',
    'Joshua': 'Yosua', 'Judges': 'Hakim-hakim', 'Ruth': 'Rut', '1 Samuel': '1 Samuel', '2 Samuel': '2 Samuel',
    '1 Kings': '1 Raja-raja', '2 Kings': '2 Raja-raja', '1 Chronicles': '1 Tawarikh', '2 Chronicles': '2 Tawarikh',
    'Ezra': 'Ezra', 'Nehemiah': 'Nehemia', 'Esther': 'Ester', 'Job': 'Ayub', 'Psalm': 'Mazmur', 'Proverbs': 'Amsal',
    'Ecclesiastes': 'Pengkhotbah', 'Song of Songs': 'Kidung Agung', 'Isaiah': 'Yesaya', 'Jeremiah': 'Yeremia',
    'Lamentations': 'Ratapan', 'Ezekiel': 'Yehezkiel', 'Daniel': 'Daniel', 'Hosea': 'Hosea', 'Joel': 'Yoel',
    'Amos': 'Amos', 'Obadiah': 'Obaja', 'Jonah': 'Yunus', 'Micah': 'Mikha', 'Nahum': 'Nahum', 'Habakkuk': 'Habakuk',
    'Zephaniah': 'Zefanya', 'Haggai': 'Hagai', 'Zechariah': 'Zakharia', 'Malachi': 'Maleakhi', 'Matthew': 'Matius',
    'Mark': 'Markus', 'Luke': 'Lukas', 'John': 'Yohanes', 'Acts': 'Kisah Para Rasul', 'Romans': 'Roma',
    '1 Corinthians': '1 Korintus', '2 Corinthians': '2 Korintus', 'Galatians': 'Galatia', 'Ephesians': 'Efesus',
    'Philippians': 'Filipi', 'Colossians': 'Kolose', '1 Thessalonians': '1 Tesalonika', '2 Thessalonians': '2 Tesalonika',
    '1 Timothy': '1 Timotius', '2 Timothy': '2 Timotius', 'Titus': 'Titus', 'Philemon': 'Filemon', 'Hebrews': 'Ibrani',
    'James': 'Yakobus', '1 Peter': '1 Petrus', '2 Peter': '2 Petrus', '1 John': '1 Yohanes', '2 John': '2 Yohanes',
    '3 John': '3 Yohanes', 'Jude': 'Yudas', 'Revelation': 'Wahyu',
}
KEY_RE = re.compile(r"(.+) (\d+)(?::(\d+)(?:-(\d+))?)?$")


def sort_key(k):
    x = re.fullmatch(r"(.+) (\d+):(\d+)-\d+:\d+", k)  # legacy cross-chapter keys
    if x:
        return (ORDER.index(x[1]), int(x[2]), int(x[3]), 999)
    m = KEY_RE.fullmatch(k)
    book, ch = m[1], int(m[2])
    a = int(m[3]) if m[3] else 0
    b = int(m[4]) if m[4] else (a if m[3] else 999)
    return (ORDER.index(book), ch, a, b)


def build_entry(key, cache):
    m = KEY_RE.fullmatch(key)
    book = m[1]
    vs = verses_of(key)
    if len(vs) == 1:
        text, tb2 = cache[vs[0]]
    else:
        text = "\n".join(f"{v.split(':')[1]} {cache[v][0]}" for v in vs)
        tb2 = "\n".join(f"{v.split(':')[1]} {cache[v][1]}" for v in vs)
    shown = key.replace("-", "\u2013")
    rest = shown[len(book):]
    j = lambda s: json.dumps(s, ensure_ascii=False)
    return (f"  {j(key)}: {{\n    ref: {j(shown)},\n    refTB2: {j(TB2[book] + rest)},\n"
            f"    version: \"NKJV\",\n    text: {j(text)},\n    tb2: {j(tb2)}\n  }},\n")


def add_entries(new_keys, cache):
    js = VJS.read_text(encoding="utf-8")
    head_end = js.index("window.BIBLE_VERSES_NKJV = {\n") + len("window.BIBLE_VERSES_NKJV = {\n")
    foot_start = js.rindex("};")
    body = js[head_end:foot_start]
    # items: ("comment", book, text) | ("entry", key, text)
    items = []
    pat = re.compile(r'(  // --- (.+?) ---\n)|(  "([^"]+)": \{\n.*?\n  \},?\n)|(\s*\n)', re.S)
    pos = 0
    while pos < len(body):
        m = pat.match(body, pos)
        if not m:
            raise SystemExit(f"unparsed verses.js near: {body[pos:pos+80]!r}")
        if m[1]:
            items.append(("comment", m[2], m[1]))
        elif m[3]:
            t = m[3] if m[3].endswith(",\n") else m[3][:-1] + ",\n"
            items.append(("entry", m[4], t))
        else:
            items.append(("blank", None, m[0]))
        pos = m.end()
    for key in sorted(new_keys, key=sort_key):
        book = KEY_RE.fullmatch(key)[1]
        sk = sort_key(key)
        entry = ("entry", key, build_entry(key, cache))
        cur, best, sec, nxt = None, None, None, None
        for i, (kind, name, _) in enumerate(items):
            if kind == "comment":
                cur = name
                if name == book:
                    sec = i
                elif nxt is None and name in ORDER and ORDER.index(name) > ORDER.index(book):
                    nxt = i
            elif kind == "entry" and cur == book and sort_key(name) <= sk:
                best = i
        if best is not None:
            items.insert(best + 1, entry)
        elif sec is not None:
            items.insert(sec + 1, entry)
        else:
            at = nxt if nxt is not None else len(items)
            items[at:at] = [("comment", book, f"  // --- {book} ---\n"), entry, ("blank", None, "\n")]
    out = "".join(t for _, _, t in items)
    VJS.write_text(js[:head_end] + out + js[foot_start:], encoding="utf-8")


SECTION = """    <section class="verses-stream" id="scriptures" aria-label="Scriptures in message order">
      <h2>Scriptures in Message Order</h2>
      <p class="dek">All verses and passages cited in the original message, in exact order of appearance.</p>
      <ol class="verse-stream">
{items}
      </ol>
    </section>

"""


def add_section(page, refs):
    html = page.read_text(encoding="utf-8")
    items = "\n".join(f'        <li data-ref="{r}"></li>' for r in refs)
    new = SECTION.format(items=items)
    if 'class="verses-stream"' in html:
        i = html.index('    <section class="verses-stream"')
        j = html.index('    <nav class="pager"')
        html = html[:i] + new + html[j:]
    else:
        i = html.index('    <nav class="pager"')
        html = html[:i] + new + html[i:]
    page.write_text(html, encoding="utf-8", newline="")


def main():
    book, a, b = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
    cache = json.loads((HERE / "cache.json").read_text(encoding="utf-8"))
    refs = batch_refs(book, a, b)
    js = VJS.read_text(encoding="utf-8")
    have = set(re.findall(r'^  "([^"]+)": \{', js, re.M))
    missing = sorted({r for rs in refs.values() for r in rs} - have)
    add_entries(missing, cache)
    folder = ROOT / f"life-study-of-{book}"
    for n, rs in refs.items():
        page = next(folder.glob(f"{n:03d}-*.html"))
        add_section(page, rs)
    print(f"added {len(missing)} verse keys; sections for {book} {a}-{b}")


if __name__ == "__main__":
    main()
