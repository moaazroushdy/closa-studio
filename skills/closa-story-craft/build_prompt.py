#!/usr/bin/env python3
"""Build the story-craft block and the image.edit prompt for one episode beat.

Called by the pipeline after 00-brief and before 02-sets/03-wardrobe.

    python3 skills/closa-story-craft/build_prompt.py --subject price \
        --object "price tag" --episode EP014

It prints two things, in this order:
  1. the story_craft YAML block for the episode artifact
  2. the exact image.edit prompt to hand the renderer

It never writes a face description. The identity always comes from the crop at
characters/yusra/yusra-ref-face.jpg, per characters/yusra/CHARACTER.md.

Stdlib only. No network.
"""

import argparse
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, "..", ".."))
LOOKUP = os.path.join(HERE, "lookup.json")

HEADER = (
    "Use the woman in the reference image as the character, exactly as she is: "
    "same face shape, same eye shape and spacing, same thick dark brows, same "
    "nose, same wide smile with teeth, same cheek fullness, same skin tone. "
    "Do not invent a face, do not change her age, do not slim or stylise her "
    "features."
)

FOOTER = (
    "Framing: vertical 9:16, chest-up, she fills the frame, three-quarter to "
    "camera or facing the lens, mid-sentence or mid-reaction, eyes on the lens. "
    "The setting reads clearly behind her but stays softly blurred so her face "
    "is the sharpest thing in frame. Warm bright light, sharp focus on the eyes "
    "and the object. No text, no watermark, no logos, no other people."
)

GATES = [
    ("G1", "object readable", "downscale the finished frame to 390 px wide; the object must still be identifiable"),
    ("G2", "one accent", "count distinct hues (skin and background neutrals excluded); at most 2"),
    ("G3", "nobody else", "no second person, face or figure anywhere in frame"),
    ("G4", "hands have a verb", "holding, showing, pointing, writing or lifting; empty palms only if the beat declares it"),
    ("G5", "identity", "face matches characters/yusra/yusra-ref-face.jpg at face-crop zoom"),
    ("G6", "place continuity", "one location family per episode unless the script changes room"),
    ("G7", "no borrowed objects", "every background element answers 'she owns this because ...'"),
    ("G8", "expression fits the beat", "the face matches the subject's expression line, not the reference photo's smile; a pressure beat never beams"),
]


def load():
    with open(LOOKUP, encoding="utf-8") as fh:
        return json.load(fh)


def build(data, subject_key, obj, episode):
    try:
        row = data["subjects"][subject_key]
    except KeyError:
        sys.exit(
            "unknown subject %r. known: %s"
            % (subject_key, ", ".join(sorted(data["subjects"])))
        )

    place = row["place"]
    wardrobe = row["wardrobe"]
    expression = row.get("expression") or ""
    hands = row["hands"]
    exclusions = list(dict.fromkeys(data["exclusions_default"] + row.get("exclusions", [])))

    block = {
        "story_craft": {
            "episode": episode,
            "subject": subject_key,
            "place": {
                "family": place["family"],
                "time": place["time"],
                "light": place["light"],
            },
            "wardrobe": {
                "hijab": wardrobe["hijab"],
                "garment": wardrobe["garment"],
                "emblem": wardrobe["emblem"],
                "accent_job": wardrobe["accent_job"],
            },
            "hands": {
                "verb": hands["verb"],
                "object": obj,
                "height": hands["height"],
                "facing": hands["facing"],
            },
            "expression": expression,
            "background": row["background"],
            "empty_space": row["empty_space"],
            "exclusions": exclusions,
            "identity_source": data["identity_source"],
            "gate": [g[0] for g in GATES],
        }
    }

    prompt = "\n\n".join(
        [
            HEADER,
            "Wardrobe: a %s hijab covering her hair and neck completely with no "
            "hair showing, and her %s. The accent colour's job in this beat: %s. "
            "The emblem garment is the %s." % (
                wardrobe["hijab"], wardrobe["garment"], wardrobe["accent_job"], wardrobe["emblem"]
            ),
            "New scene: %s, %s. Light: %s." % (place["family"], place["time"], place["light"]),
            "Hands: she %s the %s at %s, %s. One clear verb, the object unmistakable "
            "and large enough to read on a phone." % (
                hands["verb"], obj, hands["height"], hands["facing"]
            ),
            "Expression: %s. Do not default to the smile in the reference photograph "
            "when the beat is not a warm one." % expression,
            "Behind her: %s. Every one of these is hers. %s" % (
                ", ".join(row["background"]),
                "The frame is full behind her." if row["empty_space"] == "filled"
                else "Leave the frame deliberately empty behind her.",
            ),
            "Not in frame: %s." % "; ".join(exclusions),
            FOOTER,
        ]
    )

    return block, prompt, exclusions


def emit_yaml(block, indent=0):
    """Small YAML writer so the script stays stdlib-only."""
    pad = "  " * indent
    out = []
    for key, value in block.items():
        if isinstance(value, dict):
            out.append("%s%s:" % (pad, key))
            out.extend(emit_yaml(value, indent + 1))
        elif isinstance(value, list):
            out.append("%s%s:" % (pad, key))
            for item in value:
                out.append('%s  - "%s"' % (pad, str(item).replace('"', '\\"')))
        else:
            out.append('%s%s: "%s"' % (pad, key, str(value).replace('"', '\\"')))
    return out


def main():
    ap = argparse.ArgumentParser(description="Build a story-craft block and image.edit prompt.")
    ap.add_argument("--subject", required=True, help="one key from lookup.json")
    ap.add_argument("--object", required=True, help="what her hand holds, in the brief's words")
    ap.add_argument("--episode", default="EP0NN")
    ap.add_argument("--json", action="store_true", help="print the block as JSON instead of YAML")
    ap.add_argument("--prompt-only", action="store_true", help="print only the image.edit prompt")
    args = ap.parse_args()

    data = load()
    block, prompt, exclusions = build(data, args.subject, args.object, args.episode)

    if args.prompt_only:
        print(prompt)
        return

    if args.json:
        print(json.dumps(block, ensure_ascii=False, indent=2))
    else:
        print("\n".join(emit_yaml(block)))

    print()
    print("# ---- image.edit prompt ----")
    print(prompt)
    print()
    print("# ---- gates ----")
    for code, name, check in GATES:
        print("%s  %-22s %s" % (code, name, check))
    print()
    print("# identity source: %s" % os.path.join(REPO, data["identity_source"]))
    print("# exclusions in force: %d" % len(exclusions))


if __name__ == "__main__":
    main()
