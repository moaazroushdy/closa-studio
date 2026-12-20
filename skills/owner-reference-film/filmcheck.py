"""Glyph gate: stop the build before a bad character reaches a frame.

Three rules, all fatal:
  1. No symbols in on-screen Arabic. A card is written in Arabic words, never
     in punctuation, even when the font happens to carry the glyph.
  2. Every other character must exist in the font the film is rendered with,
     or it draws as an empty box.
  3. The gate checks with the font the film will actually render with: the
     config's own declared font when it names one, else --font, else the
     default Noto Arabic.

Walks every string in the config, whatever its key is called and however deep
it sits, so a config shape nobody anticipated is still checked.

    python3 filmcheck.py film.json
    python3 filmcheck.py --font /path/to/Font.ttf film.json [more.json ...]

A config declares its font with a key such as "font", "font_path",
"fontFile" or a "fonts" mapping. A value counts as a font when it ends in
.ttf/.otf/.ttc or resolves to a file; a bare kind label like "ar" is ignored
because it does not name a file.
"""
import json
import os
import sys

from fontTools.ttLib import TTFont

DEFAULT_FONT = "/usr/share/fonts/truetype/noto/NotoSansArabic-Bold.ttf"

FONT_DIRS = [
    "/usr/share/fonts/truetype/noto",
    "/usr/share/fonts/truetype/dejavu",
    "/usr/share/fonts",
    "/Library/Fonts",
    "/System/Library/Fonts",
]
FONT_KEYS = {"font", "font_path", "font_file", "fontPath", "fontFile", "typeface", "fonts"}
FONT_SUFFIXES = (".ttf", ".otf", ".ttc")

# ':' and '-' ARE in NotoSansArabic-Bold, so the cmap scan alone waves them
# through. The rule is the owner's, not the font's.
BANNED = set(":-=/—%")
ALLOW_ASCII = set(" 0123456789")


def load_cmap(paths):
    """Union of the cmaps of every font the film renders with."""
    cmap = set()
    for path in paths:
        for table in TTFont(path)["cmap"].tables:
            cmap |= set(table.cmap.keys())
    return cmap


def resolve_font(name, base_dir):
    """A declared font as a real path, or None when the value names no file."""
    if not isinstance(name, str) or not name:
        return None
    candidate = name if os.path.isabs(name) else os.path.join(base_dir, name)
    if os.path.isfile(candidate):
        return candidate
    looks_like_file = name.lower().endswith(FONT_SUFFIXES)
    if looks_like_file:
        for directory in FONT_DIRS:
            found = os.path.join(directory, os.path.basename(name))
            if os.path.isfile(found):
                return found
        return candidate  # named but missing: reported, not silently dropped
    return None


def declared_fonts(node, base_dir, found):
    if isinstance(node, dict):
        for key, value in node.items():
            if key in FONT_KEYS:
                if isinstance(value, str):
                    path = resolve_font(value, base_dir)
                    if path:
                        found.append(path)
                elif isinstance(value, dict):
                    for inner in value.values():
                        path = resolve_font(inner, base_dir)
                        if path:
                            found.append(path)
            declared_fonts(value, base_dir, found)
    elif isinstance(node, list):
        for value in node:
            declared_fonts(value, base_dir, found)
    return found


def walk(node, path, cmap, hits):
    """Collect hits and count the text fields visited."""
    fields = 0
    if isinstance(node, dict):
        for key, value in node.items():
            if key in FONT_KEYS:
                continue  # the font declaration is the gate's input, not copy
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


def parse_args(argv):
    font = None
    files = []
    i = 0
    while i < len(argv):
        arg = argv[i]
        if arg in ("-h", "--help"):
            print(__doc__.strip())
            raise SystemExit(0)
        if arg == "--font":
            if i + 1 >= len(argv):
                print("FAIL --font needs a path")
                raise SystemExit(1)
            font = argv[i + 1]
            i += 2
            continue
        if arg.startswith("--font="):
            font = arg.split("=", 1)[1]
            i += 1
            continue
        files.append(arg)
        i += 1
    return font, files


def main(argv):
    font, files = parse_args(argv)
    if not files:
        print("FAIL no config given - the gate checked nothing")
        return 1

    ok = True
    checked = 0
    for path in files:
        try:
            with open(path, encoding="utf-8") as fh:
                data = json.load(fh)
        except Exception as exc:
            print(f"FAIL {path}: cannot read JSON ({exc})")
            ok = False
            continue

        if font:
            fonts = [font]
        else:
            fonts = sorted(set(declared_fonts(data, os.path.dirname(os.path.abspath(path)), [])))
        if not fonts:
            fonts = [DEFAULT_FONT]

        missing_fonts = [f for f in fonts if not os.path.isfile(f)]
        if missing_fonts:
            for f in missing_fonts:
                print(f"FAIL {path}: render font not found: {f}")
            ok = False
            continue

        try:
            cmap = load_cmap(fonts)
        except Exception as exc:
            print(f"FAIL {path}: cannot read font {', '.join(fonts)}: {exc}")
            ok = False
            continue

        hits = []
        fields = walk(data, path, cmap, hits)
        for hit_path, text, why, chars in hits:
            ok = False
            print(f"MISSING {hit_path}: {chars} - {why} in {text!r}")

        label = ", ".join(os.path.basename(f) for f in fonts)
        if fields == 0:
            ok = False
            print(f"FAIL {path}: no text field found - the gate checked nothing")
        else:
            print(("OK   " if not hits else "FAIL ") + f"{path} ({fields} text fields, font: {label})")
        checked += fields

    if checked == 0:
        print("FAIL nothing was checked")
        ok = False
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
