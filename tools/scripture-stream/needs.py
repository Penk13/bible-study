"""Seed per-verse cache from verses.js and list the single verses a batch still needs.

usage: python needs.py <book> <from> <to>
cache.json: {"Book C:V": [nkjv, tb2]}
Prints missing keys and the per-verse refs not yet in cache, grouped by chapter.
"""
import json, re, sys
from pathlib import Path

HERE = Path(__file__).parent
VJS = Path(__file__).resolve().parents[2] / "shared" / "verses.js"
sys.path.insert(0, str(HERE))
from counts import COUNTS  # {"Book C": n_verses}

ENTRY = re.compile(r'^  "([^"]+)": \{\n(.*?)\n  \},?$', re.M | re.S)
FIELD = re.compile(r'^\s+(\w+): "((?:[^"\\]|\\.)*)",?$', re.M)


def entries():
    js = VJS.read_text(encoding="utf-8")
    out = {}
    for m in ENTRY.finditer(js):
        out[m[1]] = {f[1]: json.loads('"' + f[2] + '"') for f in FIELD.finditer(m[2])}
    return out


def numbered(text):
    """'1 In the..\n2 The..' -> {1: '..'} or None."""
    lines = text.split("\n")
    res = {}
    for ln in lines:
        m = re.match(r"(\d+) (.*)", ln)
        if not m:
            return None
        res[int(m[1])] = m[2]
    return res


def seed():
    cache_p = HERE / "cache.json"
    cache = json.loads(cache_p.read_text(encoding="utf-8")) if cache_p.exists() else {}
    for k, e in entries().items():
        if "text" not in e or "tb2" not in e:
            continue
        m = re.fullmatch(r"(.+) (\d+):(\d+)", k)
        if m:
            cache.setdefault(k, [e["text"], e["tb2"]])
            continue
        if ":" not in k or re.fullmatch(r"(.+) (\d+):(\d+)-(\d+)", k):
            a, b = numbered(e["text"]), numbered(e["tb2"])
            if a and b:
                book_ch = k.split(":")[0]
                for v in a:
                    if v in b:
                        cache.setdefault(f"{book_ch}:{v}", [a[v], b[v]])
    cache_p.write_text(json.dumps(cache, ensure_ascii=False, indent=0), encoding="utf-8")
    return cache


def verses_of(key):
    m = re.fullmatch(r"(.+) (\d+)(?::(\d+)(?:-(\d+))?)?", key)
    book, ch = m[1], int(m[2])
    if m[3] is None:
        n = COUNTS[f"{book} {ch}"]
        return [f"{book} {ch}:{v}" for v in range(1, n + 1)]
    a = int(m[3]); b = int(m[4]) if m[4] else a
    return [f"{book} {ch}:{v}" for v in range(a, b + 1)]


def resolve(key):
    """Turn '-END' into the chapter's last verse."""
    if key.endswith("-END"):
        base = key[:-4]
        book_ch = base.split(":")[0]
        n = COUNTS[book_ch]
        v = int(base.split(":")[1])
        return base if v == n else f"{base}-{n}"
    return key


def batch_refs(book, a, b):
    out = {}
    for n in range(a, b + 1):
        refs = json.loads((HERE / "refs" / book / f"{n}.json").read_text(encoding="utf-8"))["refs"]
        out[n] = [resolve(r) for r in refs]
    return out


def main():
    book, a, b = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
    cache = seed()
    have = set(entries())
    refs = batch_refs(book, a, b)
    bad = sorted({r for rs in refs.values() for r in rs if r.rsplit(":", 1)[0].split(":")[0] not in COUNTS})
    if bad:
        print("UNKNOWN CHAPTER (check counts / bad ref):", bad)
    missing = sorted({r for rs in refs.values() for r in rs} - have)
    need = []
    for k in missing:
        if k.split(":")[0] in COUNTS or ":" not in k and k in COUNTS:
            need += [v for v in verses_of(k) if v not in cache]
    need = sorted(set(need), key=lambda s: (s.rsplit(" ", 1)[0], *map(int, s.rsplit(" ", 1)[1].split(":"))))
    print(f"missing keys: {len(missing)}; verses to write: {len(need)}")
    grouped = {}
    for v in need:
        bc, vv = v.split(":")
        grouped.setdefault(bc, []).append(int(vv))
    for bc, vs in grouped.items():
        print(f"{bc}: {vs}")


if __name__ == "__main__":
    main()
