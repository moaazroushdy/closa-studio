# 06-edit - the cut and the master build

Two roles, one folder. The **editor** decides where the cut lands. The **assembler** builds the master and the package.

**Artifact:** `EP0NN-edit.md` and the build manifest.

## It must contain

- The assembly order and every cut point, tied to a phrase boundary.
- The transitions, named.
- The caption burn-in spec: font, size, position, the safe box it respects.
- The exact render command, or the script path that runs it.
- The output line: path, byte size, duration, fps, frame count, md5.

## Rules

- Cuts land on the voice, on meaning. Never where one clip happens to end.
- Captions stay inside the safe box on every frame, not on the frame that was checked.
- Someone else must be able to reproduce the master from the manifest. If the build lives only in one agent's shell history, it is not a build, it is an accident.

## Signed, not draft

Signed when the master matches the beat list, the cuts land on the voice, the captions are inside the box on every frame, the loudness target is met, and the output md5 is recorded.

## Closa Sync edit (2026-12-17, mandatory)
`../04-shots/skills/closa-sync/SKILL.md` — cuts only on beats/
speaker changes/reactions, captions word-by-word in sync (gold
current word, safe zone), silence = no caption + visible tension,
whoosh only on real rationed transitions.

<!-- raw-to-edited-layers:v1 -->
## Raw-to-Edited Layers — طبقات من الخام للممنتج (owner order 2026-12-26)
Mandatory at edit/QC/pre-publish: load `skills/raw-to-edited-layers/SKILL.md`.
5-layer gate Raw story → Captions → Zoom/pattern interrupts (visual change
≤2-3s, no still >3s) → Graphics (purpose test, ≤3 elements) → BGM&SFX
(music ONLY when owner ordered; Arabic veto stands). Raw-vs-edited
before/after proof strip in package; one-variable 24/48h measurement.
Never lowers captions-artistry/trending-caption-motion/hollywood-camera/
sound-library-sfx/professional-montage rules.

<!-- kienobi-content-system:v1 -->
## Kienobi duty — 06-edit (owner order 2026-12-26)
Raw-to-edited 5-layer gate; captions word-sync + E-reframe; cut list before cut; corrections become written rules (S6). Load `../skills/kienobi-content-system/SKILL.md`. Never lowers Arabic veto, music-only-when-ordered, safe zones, beauty gate.


<!-- abdulrhman-cinematic-system -->
## AbdUlrh Man Cinematic System (2026-12-26)
Skill: `skills/abdulrhman-cinematic-system/SKILL.md`. Routed here: Presenter/ads/images §5, B-roll §5.23, clothing AI §5.24, lip-sync §3.15. Owner laws win conflicts; measure one variable 24/48h.

<!-- closa-motion-explainer:v1 -->
## Closa Motion Explainer — مستوى Bardy (owner 2026-12-29)
Mandatory: load `skills/closa-motion-explainer/SKILL.md`. NO static image scenes:
continuous motion every scene, still >1.0s = QC FAIL, motion-strip frame-diff proof.
Grammar: vanity-hook contrast -> dialogue dashboard -> mechanism chain -> leak ->
comparison bars -> rule-of-3 checklist -> single CTA. Real-example animated numbers
on every claim. Components only from `tools/motion_explainer/render.py`.
