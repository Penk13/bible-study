"""Merge add/*.json ({"Book C:V": [nkjv, tb2]}) into cache.json."""
import json
from pathlib import Path

HERE = Path(__file__).parent
cache_p = HERE / "cache.json"
cache = json.loads(cache_p.read_text(encoding="utf-8")) if cache_p.exists() else {}
n = 0
for f in sorted((HERE / "add").glob("*.json")):
    for k, v in json.loads(f.read_text(encoding="utf-8")).items():
        assert isinstance(v, list) and len(v) == 2 and all(v), (f.name, k)
        if k not in cache:
            n += 1
        cache[k] = v
cache_p.write_text(json.dumps(cache, ensure_ascii=False, indent=0), encoding="utf-8")
print("added", n, "total", len(cache))
