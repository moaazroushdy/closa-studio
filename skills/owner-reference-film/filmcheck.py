import sys, json
from fontTools.ttLib import TTFont
F = "/usr/share/fonts/truetype/noto/NotoSansArabic-Bold.ttf"
cmap = set()
for t in TTFont(F)["cmap"].tables:
    cmap |= set(t.cmap.keys())
ALLOW_ASCII = set(" 0123456789")
def bad(s):
    out = []
    for ch in s:
        if ch in ALLOW_ASCII: continue
        if ord(ch) not in cmap: out.append(ch)
    return out
KEYS = {"badge","num","kw","card","text","sub","lab"}
def walk(o, path=""):
    hits = []
    if isinstance(o, dict):
        for k, v in o.items():
            if k in KEYS: hits += walk(v, path + "/" + k)
    elif isinstance(o, list):
        for i, v in enumerate(o): hits += walk(v, path + f"[{i}]")
    elif isinstance(o, str):
        b = bad(o)
        if b: hits.append((path, o, b))
    return hits
if __name__ == "__main__":
    ok = True
    for p in sys.argv[1:]:
        hits = walk(json.load(open(p)))
        for path, s, b in hits:
            ok = False
            print(f"MISSING {p}{path}: {b} in {s!r}")
        print(("OK   " if not hits else "FAIL ") + p)
    sys.exit(0 if ok else 1)
