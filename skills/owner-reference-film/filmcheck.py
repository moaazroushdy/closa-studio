"""Glyph gate: stop the build before a bad character reaches a frame.

Three rules, all fatal:
  1. No symbols in on-screen Arabic. A card is written in Arabic words, never
     in punctuation, even when the font happens to carry the glyph.
  2. Every character must exist in the font that field is rendered with, or it
     draws as an empty box. A character the film can draw with some other font
     does not count: the renderer draws each field with one font.
  3. A field is checked with the font in effect for it - the nearest font
     declared on the field or above it - and only when nothing is declared,
     with --font or the default Noto Arabic.

Walks every string in the config, whatever its key is called and however deep
it sits, so a config shape nobody anticipated is still checked.

    python3 filmcheck.py film.json
    python3 filmcheck.py --font /path/to/Font.ttf film.json [more.json ...]

A config declares fonts two ways:
  - "fonts": {"ar": "/path/NotoKufiArabic-Bold.ttf", "en": "DejaVuSans.ttf"}
    a registry of names to files, resolved next to the config or on the
    system font path;
  - "font": "ar" (or a path) on the config, or on the object that holds the
    text fields, which applies to everything under it.
A font named but not resolvable is a FAIL: the gate cannot check a field
against a font it cannot find, and guessing would be the same hole.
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
FONT_KEYS = {"font", "font_path", "font_file", "fontPath", "fontFile", "typeface"}
FONT_REGISTRY_KEYS = {"fonts"}
FONT_SUFFIXES = (".ttf", ".otf", ".ttc")

# ':' and '-' ARE in NotoSansArabic-Bold, so the cmap scan alone waves them
# through. The rule is the owner's, not the font's.
BANNED = set(":-=/—%")
ALLOW_ASCII = set(" 0123456789")


def resolve_file(name, base_dir):
    """A font name as a real path, or None when no file by that name exists."""
    if not isinstance(name, str) or not name:
        return None
    candidate = name if os.path.isabs(name) else os.path.join(base_dir, name)
    if os.path.isfile(candidate):
        return candidate
    if name.lower().endswith(FONT_SUFFIXES):
        for directory in FONT_DIRS:
            found = os.path.join(directory, os.path.basename(name))
            if os.path.isfile(found):
                return found
        return candidate  # named but missing: reported, not silently dropped
    for directory in FONT_DIRS:
        found = os.path.join(directory, name)
        if os.path.isfile(found):
            return found
    return None


def collect_registry(node, found):
    """Every "fonts" mapping in the config, merged into one name -> value map."""
    if isinstance(node, dict):
        for key, value in node.items():
            if key in FONT_REGISTRY_KEYS and isinstance(value, dict):
                for name, target in value.items():
                    if isinstance(target, str):
                        found.setdefault(name, target)
            else:
                collect_registry(value, found)
    elif isinstance(node, list):
        for value in node:
            collect_registry(value, found)
    return found


class Gate:
    def __init__(self, base_dir, fallback_font, registry):
        self.base_dir = base_dir
        self.fallback_font = fallback_font
        self.registry = registry
        self.cmaps = {}
        self.hits = []
        self.errors = []

    def resolve(self, name, path):
        """Font in effect for a declaration, or None after recording an error."""
        target = self.registry.get(name, name)
        resolved = resolve_file(target, self.base_dir)
        if resolved is None:
            self.errors.append(
                f"FAIL {path}: font {name!r} cannot be resolved - name the file "
                f'or map it in "fonts"'
            )
            return None
        if not os.path.isfile(resolved):
            self.errors.append(f"FAIL {path}: font {name!r} not found at {resolved}")
            return None
        return resolved

    def cmap(self, font_path):
        if font_path not in self.cmaps:
            cmap = set()
            for table in TTFont(font_path)["cmap"].tables:
                cmap |= set(table.cmap.keys())
            self.cmaps[font_path] = cmap
        return self.cmaps[font_path]

    def declared_here(self, node, path):
        for key, value in node.items():
            if key in FONT_KEYS and isinstance(value, str):
                return self.resolve(value, f"{path}/{key}")
        return None

    def walk(self, node, path, font):
        """Count the text fields checked, collecting hits per field font."""
        fields = 0
        if isinstance(node, dict):
            here = self.declared_here(node, path)
            if here:
                font = here
            for key, value in node.items():
                if key in FONT_KEYS or key in FONT_REGISTRY_KEYS:
                    continue  # a font declaration is the gate's input, not copy
                fields += self.walk(value, f"{path}/{key}", font)
        elif isinstance(node, list):
            for i, value in enumerate(node):
                fields += self.walk(value, f"{path}[{i}]", font)
        elif isinstance(node, str):
            fields = 1
            used = font or self.fallback_font
            label = os.path.basename(used)
            symbols = sorted({ch for ch in node if ch in BANNED})
            if symbols:
                self.hits.append((path, node, f"symbol in Arabic card ({label})", symbols))
            try:
                cmap = self.cmap(used)
            except Exception as exc:
                self.errors.append(f"FAIL {path}: cannot read font {used}: {exc}")
                return fields
            missing = sorted({
                ch for ch in node
                if ch not in BANNED and ch not in ALLOW_ASCII and ord(ch) not in cmap
            })
            if missing:
                self.hits.append((path, node, f"glyph missing from {label}", missing))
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

    fallback = font or DEFAULT_FONT
    if not os.path.isfile(fallback):
        print(f"FAIL --font not found: {fallback}")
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

        gate = Gate(
            os.path.dirname(os.path.abspath(path)),
            fallback,
            collect_registry(data, {}),
        )
        fields = gate.walk(data, path, None)
        for hit_path, text, why, chars in gate.hits:
            ok = False
            print(f"MISSING {hit_path}: {chars} - {why} in {text!r}")
        for error in gate.errors:
            ok = False
            print(error)

        if fields == 0:
            ok = False
            print(f"FAIL {path}: no text field found - the gate checked nothing")
        else:
            passed = not gate.hits and not gate.errors
            print(("OK   " if passed else "FAIL ")
                  + f"{path} ({fields} text fields, fallback font: {os.path.basename(fallback)})")
        checked += fields

    if checked == 0:
        print("FAIL nothing was checked")
        ok = False
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
