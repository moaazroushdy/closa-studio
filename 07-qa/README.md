# 07-qa - the gate verdict on the exact file

**Artifact:** `EP0NN-gate.md`

## It must contain

- The gate command and the pack it ran from.
- The exact file it ran on, with its md5. A verdict without an md5 is not a verdict.
- The verdict, verbatim, and then each FAIL in plain language with the stage that owns the fix.
- Every accepted override, with frame evidence and the reason.
- The frame strip.

## Rules

- A PASS is valid only on the exact md5 that would publish. Re-render, re-run.
- An override is named, never silent. If the gate flags stock footage for text it does not contain, the override says which frames and what the text actually is.
- QA does not fix the episode. It names the failure and the owner.

## Signed, not draft

Signed when the gate returns PASS on that md5, every override is documented with evidence, and the director's office has seen the frame strip.

## Closa Sync gate (2026-12-17, mandatory)
`../04-shots/skills/closa-sync/SKILL.md` section 7 checklist is
part of the gate: shot-length floors, whip rationing, voice
gender match, caption word-sync, muted confusion test. A sync
FAIL names the stage that owns the fix (04/05/06).

<!-- kienobi-content-system:v1 -->
## Kienobi duty — 07-qa (owner order 2026-12-26)
Thumbnail/cover/still S8 stamp test + funnel look/stay/act + 24/48h one-variable measurement declared; Arabic veto, music only when ordered. Load `../skills/kienobi-content-system/SKILL.md`. Never lowers Arabic veto, music-only-when-ordered, safe zones, beauty gate.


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
