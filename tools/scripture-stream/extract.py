"""Extract Scripture refs, in order, from cached bibleread.online message pages.

usage: python extract.py <book: romans|hebrews> <from> <to>
Writes refs/<book>/<n>.json  = {"refs": [...], "flags": [[ref, context], ...]}
"""
import html, json, re, sys
from counts import COUNTS
from pathlib import Path

HERE = Path(__file__).parent

BOOKS = [
    ("Genesis", ["Gen", "Genesis"]), ("Exodus", ["Exo", "Exod", "Ex", "Exodus"]),
    ("Leviticus", ["Lev", "Leviticus"]), ("Numbers", ["Num", "Numbers"]),
    ("Deuteronomy", ["Deut", "Deuteronomy"]), ("Joshua", ["Josh", "Joshua"]),
    ("Judges", ["Judg", "Judges"]), ("Ruth", ["Ruth"]),
    ("1 Samuel", ["1 Sam", "1 Samuel"]), ("2 Samuel", ["2 Sam", "2 Samuel"]),
    ("1 Kings", ["1 Kings"]), ("2 Kings", ["2 Kings"]),
    ("1 Chronicles", ["1 Chron", "1 Chronicles"]), ("2 Chronicles", ["2 Chron", "2 Chronicles"]),
    ("Ezra", ["Ezra"]), ("Nehemiah", ["Neh", "Nehemiah"]), ("Esther", ["Esth", "Esther"]),
    ("Job", ["Job"]), ("Psalm", ["Psa", "Psalm", "Psalms", "Ps"]), ("Proverbs", ["Prov", "Proverbs"]),
    ("Ecclesiastes", ["Eccl", "Ecclesiastes"]), ("Song of Songs", ["S.S", "Song of Songs"]),
    ("Isaiah", ["Isa", "Isaiah"]), ("Jeremiah", ["Jer", "Jeremiah"]),
    ("Lamentations", ["Lam", "Lamentations"]), ("Ezekiel", ["Ezek", "Ezekiel"]),
    ("Daniel", ["Dan", "Daniel"]), ("Hosea", ["Hosea", "Hos"]), ("Joel", ["Joel"]),
    ("Amos", ["Amos"]), ("Obadiah", ["Obad", "Obadiah"]), ("Jonah", ["Jonah"]),
    ("Micah", ["Micah", "Mic"]), ("Nahum", ["Nahum"]), ("Habakkuk", ["Hab", "Habakkuk"]),
    ("Zephaniah", ["Zeph", "Zephaniah"]), ("Haggai", ["Hag", "Haggai"]),
    ("Zechariah", ["Zech", "Zechariah"]), ("Malachi", ["Mal", "Malachi"]),
    ("Matthew", ["Matt", "Matthew"]), ("Mark", ["Mark"]), ("Luke", ["Luke"]),
    ("John", ["John"]), ("Acts", ["Acts"]), ("Romans", ["Rom", "Romans"]),
    ("1 Corinthians", ["1 Cor", "1 Corinthians"]), ("2 Corinthians", ["2 Cor", "2 Corinthians"]),
    ("Galatians", ["Gal", "Galatians"]), ("Ephesians", ["Eph", "Ephesians"]),
    ("Philippians", ["Phil", "Philippians"]), ("Colossians", ["Col", "Colossians"]),
    ("1 Thessalonians", ["1 Thes", "1 Thess", "1 Thessalonians"]),
    ("2 Thessalonians", ["2 Thes", "2 Thess", "2 Thessalonians"]),
    ("1 Timothy", ["1 Tim", "1 Timothy"]), ("2 Timothy", ["2 Tim", "2 Timothy"]),
    ("Titus", ["Titus"]), ("Philemon", ["Philem", "Philemon"]), ("Hebrews", ["Heb", "Hebrews"]),
    ("James", ["James"]), ("1 Peter", ["1 Pet", "1 Peter"]), ("2 Peter", ["2 Pet", "2 Peter"]),
    ("1 John", ["1 John"]), ("2 John", ["2 John"]), ("3 John", ["3 John"]),
    ("Jude", ["Jude"]), ("Revelation", ["Rev", "Revelation"]),
]
SINGLE_CHAPTER = {"Obadiah", "Philemon", "2 John", "3 John", "Jude"}
ABBR = {}
CASED = set()
for full, names in BOOKS:
    for n in names:
        ABBR[n.lower()] = full
        CASED.add(n)
        for d, w in (("1 ", "First "), ("2 ", "Second "), ("3 ", "Third ")):
            if n.startswith(d):
                ABBR[(w + n[2:]).lower()] = full
                CASED.add(w + n[2:])
names_sorted = sorted(CASED, key=len, reverse=True)
BOOK_PAT = "|".join(re.escape(n).replace(r"\ ", r"\s") for n in names_sorted)
DASH = "[-–—]"
# a chapter:verse list following a book name, e.g. "5:12-6:23; 8:2, 6, 10-11"
CV = rf"\d+(?::\d+(?:{DASH}\d+(?::\d+)?)?(?:\s*,\s*\d+(?:{DASH}\d+)?(?![:\d]))*)?(?:ff?\b)?"
NB = r"(?!\s+(?:[A-Z][a-z]|S\.S))"
CVC = rf"\d+:\d+(?:{DASH}\d+(?::\d+)?)?(?:\s*,\s*\d+(?:{DASH}\d+)?(?![:\d]))*(?:ff?\b)?"
CONT = rf"(?:{CVC}|\d+(?:{DASH}\d+)?(?![:\d]){NB})"
CVLIST = rf"{CV}(?:(?:\s*;\s*|\s+and\s+(?=\d)|\s+through\s+(?=\d)){CONT})*"
TOKEN = re.compile(
    rf"(?P<book>\b(?:{BOOK_PAT}))\.?\s+(?:(?i:chapters?)\s+)?(?P<list>{CVLIST})"
    rf"|(?P<bare>(?<![\w:.])\d+:\d+(?:{DASH}\d+(?::\d+)?)?(?:\s*,\s*\d+(?:{DASH}\d+)?(?![:\d]))*(?:\s*;\s*{CONT})*)"
    rf"|(?P<vv>\b(?i:verses?|vv?\.)\s+\d+(?:{DASH}\d+)?(?:(?:\s*,\s*|\s+and\s+)\d+(?:{DASH}\d+)?)*)"
    rf"|(?P<chof>\b(?i:chapters?)\s+(?P<chofn>\d+(?:(?:\s*{DASH}\s*|\s+through\s+|\s*,\s*|\s+and\s+)\d+)*)\s+of\s+(?:the\s+book\s+of\s+)?(?P<chofb>(?:{BOOK_PAT}))\b)"
    rf"|(?P<chv>\b(?i:chapter)\s+(?P<chn>\d+),?\s+(?:verses?|vv?\.)\s+(?P<chvl>\d+(?:{DASH}\d+)?(?:(?:\s*,\s*|\s+and\s+)\d+(?:{DASH}\d+)?)*))"
    rf"|(?P<ch>\b(?i:chapters?)\s+\d+(?:(?:\s*{DASH}\s*|\s+through\s+|\s*,\s*|\s+and\s+)\d+)*)",
)


def body_text(path):
    s = path.read_text(encoding="utf-8")
    i = s.find("region_lifestudy")
    j = s.find("<script", i)
    seg = s[i:j]
    seg = re.sub(r"</p>|<br\s*/?>|</h\d>", "\n", seg)
    seg = re.sub(r"<[^>]+>", " ", seg)
    t = html.unescape(seg).replace("\xa0", " ")
    t = re.sub(r"[ \t]+", " ", t)
    k = t.find("Scripture Reading")
    return t[k if k >= 0 else 0:].strip()


def expand(book, chap, v1, chap2, v2):
    """One row per chapter. Returns list of keys."""
    if chap2 is None or chap2 == chap:
        if v1 is None:
            return [f"{book} {chap}"]
        return [f"{book} {chap}:{v1}" + (f"-{v2}" if v2 and v2 != v1 else "")]
    out = [f"{book} {chap}:{v1}-END" if v1 not in (None, 1) else f"{book} {chap}"]
    for c in range(chap + 1, chap2):
        out.append(f"{book} {c}")
    out.append(f"{book} {chap2}" if v2 is None else (f"{book} {chap2}:1" + (f"-{v2}" if v2 != 1 else "")))
    return out


def parse_list(book, lst):
    """'5:12-6:23; 8:2, 6' -> keys; returns (keys, last_chapter)."""
    keys, last = [], None
    lst = re.sub(r"\s+through\s+", "-", lst.strip())
    toks = re.split(r"\s*(;|\band\b)\s*", lst)
    sep = ";"
    for part in toks:
        if part in (";", "and"):
            sep = part
            continue
        part = re.sub(r"ff?$", "", part.strip())
        if not part:
            continue
        if ":" not in part and sep == "and" and last is not None and keys and ":" in keys[-1]:
            m = re.fullmatch(rf"(\d+)(?:{DASH}(\d+))?", part)
            if m:
                keys += expand(book, last, int(m[1]), None, int(m[2]) if m[2] else None)
            continue
        if ":" not in part:
            m = re.fullmatch(rf"(\d+)(?:{DASH}(\d+))?", part)
            if not m:
                continue
            a, b = int(m[1]), int(m[2] or m[1])
            if book in SINGLE_CHAPTER:
                keys.append(f"{book} 1:{a}" + (f"-{b}" if b != a else ""))
                last = 1
                continue
            for c in range(a, b + 1):
                keys.append(f"{book} {c}")
            last = b
            continue
        chap_s, rest = part.split(":", 1)
        chap = int(chap_s)
        pieces = [p.strip() for p in rest.split(",")]
        first = pieces[0]
        m = re.fullmatch(rf"(\d+)(?:{DASH}(\d+)(?::(\d+))?)?", first)
        if m:
            v1 = int(m[1])
            if m[3]:
                keys += expand(book, chap, v1, int(m[2]), int(m[3]))
                last = int(m[2])
            else:
                keys += expand(book, chap, v1, None, int(m[2]) if m[2] else None)
                last = chap
        for p in pieces[1:]:
            m = re.fullmatch(rf"(\d+)(?:{DASH}(\d+))?", p)
            if m:
                keys += expand(book, last if last else chap, int(m[1]), None, int(m[2]) if m[2] else None)
    return keys, last


def extract(book_full, path):
    text = body_text(path)
    sr = []
    m0 = re.search(r"Scripture Reading:([^\n]*)", text[:2000])
    src = m0[1] if m0 else None
    if src is None:
        for mm in TOKEN.finditer(text[:1500]):
            if mm["book"] and ABBR[re.sub(r"\s+", " ", mm["book"]).lower()] == book_full:
                src = mm[0]
                break
    if src:
        cb = book_full
        for mm in TOKEN.finditer(src):
            if mm["book"]:
                cb = ABBR[re.sub(r"\s+", " ", mm["book"]).lower()]
            lst = mm["list"] or mm["bare"]
            if lst and cb == book_full:
                ks, _ = parse_list(book_full, lst)
                for k in ks:
                    x = re.fullmatch(r".+ (\d+)(?::(\d+)(?:-(\d+|END))?)?", k)
                    c = int(x[1]); a = int(x[2] or 1); e = x[3]
                    b = COUNTS.get(f"{book_full} {c}", 999) if (e == "END" or x[2] is None) else int(e or a)
                    sr.append((c, a, b))
    refs, flags = [], []
    cur_book, cur_ch = book_full, None
    ch_book = book_full
    main_ch = None
    last_inline = False

    def in_paren(pos):
        seg = text[text.rfind("\n", 0, pos) + 1:pos]
        return seg.count("(") > seg.count(")")
    for m in TOKEN.finditer(text):
        if refs and refs[-1].startswith(book_full + " "):
            main_ch = int(re.match(r".+ (\d+)", refs[-1].split(":")[0])[1])
        ctx = text[max(0, m.start() - 60): m.end() + 20].replace("\n", " ")
        if m["book"]:
            b = ABBR[re.sub(r"\s+", " ", m["book"]).lower()]
            keys, last = parse_list(b, m["list"])
            if not keys:
                continue
            refs += keys
            cur_book, cur_ch = b, last
            last_inline = not in_paren(m.start())
            if b == book_full:
                ch_book = book_full
            if ":" not in m["list"] and b not in SINGLE_CHAPTER:
                flags.append([" | ".join(keys), ctx])
        elif m["bare"]:
            keys, last = parse_list(book_full, m["bare"])
            if cur_book != book_full and any(
                    (lambda x: f"{book_full} {x[1]}" not in COUNTS or (x[2] and int(x[2]) > COUNTS[f"{book_full} {x[1]}"]))(
                        re.fullmatch(r".+ (\d+)(?::(\d+))?.*", k)) for k in keys):
                keys, last = parse_list(cur_book, m["bare"])
            refs += keys
            ch_book = book_full
            cur_book, cur_ch = book_full, last
        elif m["vv"]:
            nums = re.findall(rf"\d+(?:{DASH}\d+)?", m["vv"])
            first_v = int(re.search(r"\d+", m["vv"])[0])
            hits = {c for c, a, b in sr if a <= first_v <= b}
            if len(hits) == 1 and not (cur_book != book_full and last_inline):
                main_ch = hits.pop()
            use_cur = main_ch is None or (cur_book != book_full and last_inline)
            vb, vc = (cur_book, cur_ch) if use_cur else (book_full, main_ch)
            alt = (book_full, main_ch) if use_cur else (cur_book, cur_ch)
            if vc is not None and first_v > COUNTS.get(f"{vb} {vc}", 0) and alt[1] is not None and first_v <= COUNTS.get(f"{alt[0]} {alt[1]}", 0):
                vb, vc = alt
            if (vc is None or first_v > COUNTS.get(f"{vb} {vc}", 0)) and hits:
                vb, vc = book_full, min(hits)
            if vc is None:
                flags.append(["?? no chapter for " + m["vv"], ctx])
                continue
            keys = []
            for n in nums:
                ab = re.split(DASH, n)
                keys += expand(vb, vc, int(ab[0]), None, int(ab[1]) if len(ab) > 1 else None)
            refs += keys
            flags.append([" | ".join(keys), ctx])
        elif m["chof"]:
            b = ABBR[re.sub(r"\s+", " ", m["chofb"]).lower()]
            nums = [int(x) for x in re.findall(r"\d+", m["chofn"])]
            span = re.search(rf"{DASH}|through", m["chofn"])
            chs = list(range(nums[0], nums[-1] + 1)) if span and len(nums) == 2 else nums
            keys = [f"{b} {c}" for c in chs]
            refs += keys
            cur_book, cur_ch, ch_book = b, chs[-1], b
            flags.append([" | ".join(keys), ctx])
        elif m["chv"]:
            ch = int(m["chn"])
            keys = []
            for n in re.findall(rf"\d+(?:{DASH}\d+)?", m["chvl"]):
                ab = re.split(DASH, n)
                keys += expand(ch_book, ch, int(ab[0]), None, int(ab[1]) if len(ab) > 1 else None)
            refs += keys
            cur_book, cur_ch = ch_book, ch
            flags.append([" | ".join(keys), ctx])
        elif m["ch"]:
            nums = [int(x) for x in re.findall(r"\d+", m["ch"])]
            span = re.search(rf"{DASH}|through", m["ch"])
            chs = list(range(nums[0], nums[-1] + 1)) if span and len(nums) == 2 else nums
            keys = [f"{ch_book} {c}" for c in chs]
            refs += keys
            cur_book, cur_ch = ch_book, chs[-1]
            flags.append([" | ".join(keys), ctx])
    ok = []
    for r in refs:
        m = re.fullmatch(r"(.+) (\d+)(?::(\d+)(?:-(\d+|END))?)?", r)
        bc = f"{m[1]} {m[2]}"
        if bc not in COUNTS or (m[3] and int(m[3]) > COUNTS[bc]) or (m[4] and m[4] != "END" and int(m[4]) > COUNTS[bc]):
            flags.append(["DROPPED " + r, ""])
            continue
        ok.append(r)
    return ok, flags


def main():
    book, a, b = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
    full = {"romans": "Romans", "hebrews": "Hebrews"}[book]
    out = HERE / "refs" / book
    out.mkdir(parents=True, exist_ok=True)
    for n in range(a, b + 1):
        refs, flags = extract(full, HERE / "src" / book / f"{n}.html")
        (out / f"{n}.json").write_text(json.dumps({"refs": refs, "flags": flags}, ensure_ascii=False, indent=1), encoding="utf-8")
        print(f"{n}: {len(refs)} refs, {len(flags)} flags")


if __name__ == "__main__":
    main()
