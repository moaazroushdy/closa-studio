"""Glyph gate: stop the build before a bad character reaches a frame.

Two rules, both fatal:
  1. No symbols in on-screen Arabic. A card is written in Arabic words, never
     in punctuation, even when the font happens to carry the glyph.
  2. Every other character must exist in the render font's cmap, or it draws
     as an empty box.

Walks every string in the config, whatever its key is called and however deep
it sits, so a config shape nobody anticipated is still checked.
"""
import json
import sys

from fontTools.ttLib import TTFont

FONT = "/usr/share/fonts/truetype/noto/NotoSansArabic-Bold.ttf"

# ':' and '-' ARE in NotoSansArabic-Bold, so the cmap scan alone waves them
# through. The rule is the owner's, not the font's.
BANNED = set(":-=/—%")
ALLOW_ASCII = set(" 0123456789")


def load_cmap(path):
    cmap = set()
    for table in TTFont(path)["cmap"].tables:
        cmap |= set(table.cmap.keys())
    return cmap


def walk(node, path, cmap, hits):
    """Collect hits and count the text fields visited."""
    fields = 0
    if isinstance(node, dict):
        for key, value in node.items():
            fields += walk(value, f"{path}/{key}", cmap, hits)
    elif isinstance(node, list):
        for i, value in enumerate(node):
            fields += walk(value, f"{path}[{i}]", cmap, hits)
    elif isinstance(node, str):
        fields = 1
        symbols = sorted({ch for ch in node if ch in BANNED})
        missing = sorted({
            ch for ch in node
            if ch not in BANNED and ch not in ALLOW_ASCII and ord(ch) not in cmap
        })
        if symbols:
            hits.append((path, node, "symbol in Arabic card", symbols))
        if missing:
            hits.append((path, node, "glyph missing from font", missing))
    return fields


def main(argv):
    if not argv:
        print("FAIL no config given - the gate checked nothing")
        return 1

    try:
        cmap = load_cmap(FONT)
    except Exception as exc:
        print(f"FAIL cannot read the render font {FONT}: {exc}")
        return 1

    ok = True
    checked = 0
    for path in argv:
        try:
            with open(path, encoding="utf-8") as fh:
                data = json.load(fh)
        except Exception as exc:
            print(f"FAIL {path}: cannot read JSON ({exc})")
            ok = False
            continue

        hits = []
        fields = walk(data, path, cmap, hits)
        for hit_path, text, why, chars in hits:
            ok = False
            print(f"MISSING {hit_path}: {chars} - {why} in {text!r}")

        if fields == 0:
            ok = False
            print(f"FAIL {path}: no text field found - the gate checked nothing")
        else:
            print(("OK   " if not hits else "FAIL ") + f"{path} ({fields} text fields)")
        checked += fields

    if checked == 0:
        print("FAIL nothing was checked")
        ok = False
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
