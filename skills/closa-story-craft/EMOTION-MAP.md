# Emotion map — his emotion skills and our expression block

His `viral-video-system` repo carries 14 emotion files (`emotions/<name>.md`), each with
lighting, sound, facial, body, voice, camera, colour and a ready "prompt add-on", plus a
gate: readable muted in a still frame and audible in voice-only. Our `lookup.json` carries
`expression` per subject as five physical fields.

They describe the same thing from two ends, so they are wired rather than duplicated:

| His field (`emotions/<name>.md`) | Our field (`expression`) |
|---|---|
| **Facial:** e.g. "jaw tight, scanning eyes" | `jaw`, `eyes`, `brows` |
| **Body:** e.g. "stillness, grip object, held breath" | the hand verb in `hands` |
| **Lighting:** e.g. "single hard source, blinds shadow" | the place's `light` |
| **Colour:** e.g. "cold with one warm practical" | the accent colour's job in `wardrobe` |
| **Voice:** e.g. "controlled, short sentences" | the caption line length and delivery |
| **Prompt add-on** | appended verbatim to the image prompt |

**Precedence: his file wins.** Where his facial line and our expression line disagree, the
emotion file is the instruction and our line is a suggestion; the disagreement is logged in
the build notes rather than silently resolved.

**Subject to emotion.** A subject in `lookup.json` names the default emotion for its beat -
`objection` is tension, `first_impression` and `training` are joy, `lost_customer` is
sadness - so a film does not have to pick twice. When the brief declares a different
emotion for a beat (Stage 4.5 of his pipeline requires it per beat), the declared emotion
wins and the subject's line is overridden for that beat only.

**Build wiring.** `build_prompt.py --emotion-file <path>` reads his emotion file and prints
its prompt add-on after the expression block, so one prompt carries both. Without the flag,
the subject's expression line stands alone, exactly as before.
