#!/usr/bin/env python3
"""Build a film's thumbnail block and prompt from its script.

    python3 skills/thumbnail-prompt/build_thumbnail_prompt.py \
        --script /downloads/build014/script014.md --subject objection --episode EP014

Prints the thumbnail_block as YAML and the image prompt after it. Stdlib only.
"""
import argparse, json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, "..", ".."))
LOOKUP = os.path.join(REPO, "skills", "closa-story-craft", "lookup.json")

IDENTITY = (
    "Use the woman in the reference image as the character, exactly as she is: same face "
    "shape, same eye shape and spacing, same thick dark brows, same nose, same mouth and "
    "lip shape, same cheek fullness, same skin tone. Do not invent a face, do not change "
    "her age, do not stylise her features. The expression she wears in the reference "
    "photograph is not part of her identity: take the face, not the mood."
)


def read_lines(path):
    """Pull the spoken lines out of a script markdown table (| p01 | line |)."""
    out = []
    for line in open(path, encoding="utf-8"):
        m = re.match(r"\|\s*(p\d+)\s*\|\s*(.+?)\s*\|\s*$", line.strip())
        if m:
            out.append((m.group(1), m.group(2)))
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--script", required=True)
    ap.add_argument("--subject", required=True)
    ap.add_argument("--episode", default="EP0NN")
    ap.add_argument("--hook-line-id", default="p02")
    ap.add_argument("--object", required=True)
    ap.add_argument("--caption", required=True, help="three words at most, from the hook line")
    a = ap.parse_args()

    lines = read_lines(a.script)
    if not lines:
        sys.exit("no spoken lines found in %s - expected | p01 | line | rows" % a.script)
    hook = dict(lines).get(a.hook_line_id) or lines[1][1]
    if len(a.caption.split()) > 3:
        sys.exit("caption must be three words or fewer: %r" % a.caption)

    data = json.load(open(LOOKUP, encoding="utf-8"))
    row = data["subjects"][a.subject]
    expr = row.get("expression", {})
    place, wardrobe, hands = row["place"], row["wardrobe"], row["hands"]

    block = {
        "thumbnail_block": {
            "episode": a.episode,
            "hook_line": hook,
            "hook_line_id": a.hook_line_id,
            "object": a.object,
            "face": expr.get("label", ""),
            "caption": a.caption,
            "composition": "centre face, object in the lower third, caption in the clear side",
            "exclusions": ["no second face", "no signage or logos", "no number", "no promise"],
        }
    }
    print("thumbnail_block:")
    for k, v in block["thumbnail_block"].items():
        if isinstance(v, list):
            print("  %s:" % k)
            for item in v:
                print('    - "%s"' % item)
        else:
            print('  %s: "%s"' % (k, v))
    print()
    print("# ---- thumbnail prompt ----")
    print(IDENTITY)
    print()
    print("Wardrobe: a %s hijab covering her hair and neck completely, no hair showing, and "
          "her %s." % (wardrobe["hijab"], wardrobe["garment"]))
    print("Place: %s, %s. Light: %s." % (place["family"], place["time"], place["light"]))
    print("Hands: she holds the %s at chest height, turned toward the lens so it reads "
          "clearly." % a.object)
    print("Face: mouth %s; eyes %s; brows %s; jaw %s. Intensity: %s." % (
        expr.get("mouth", ""), expr.get("eyes", ""), expr.get("brows", ""),
        expr.get("jaw", ""), expr.get("intensity", "")))
    print("Composition: vertical 9:16 thumbnail. Her face at centre, the %s large in the "
          "lower third, clear space on one side for a short caption, one face only, no "
          "second person anywhere in frame." % a.object)
    print("Caption on the image: %s - set it in a clean bold Arabic face, high contrast, "
          "inside the safe area, never over her mouth or eyes." % a.caption)
    print("Not in frame: no second face; no signage, logos or brand names; no number; no "
          "promise; nothing bright directly behind her head; no hair showing under the "
          "hijab band.")
    print()
    print("# ---- checks ----")
    for code, text in [("T1", "the question is visible without the caption"),
                       ("T2", "the object reads at 280 px wide"),
                       ("T3", "caption is three words or fewer, no number, no promise"),
                       ("T4", "one face, one emotion"),
                       ("T5", "the payoff is not in the frame"),
                       ("T6", "nothing contradicts the film")]:
        print("%s  %s" % (code, text))


if __name__ == "__main__":
    main()
