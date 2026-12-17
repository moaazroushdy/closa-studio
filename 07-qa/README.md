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

## Fine-Arts Character Drawing wiring (2026-12-17)
Skill: `../03-wardrobe/skills/fine-arts-character-drawing/SKILL.md` — user conditional order ("ولو طلعت حلوة حطها فى البايبلاين بتاع كل الفيديو ريبوز واعمل كومييت"), condition MET: v3 character art passed the beauty rubric (Sami avg ~8.8, Leila ~8.9; appeal/anatomy/silhouette/expression/color/consistency all ≥8). **Character-art QC gate — mandatory whenever a film/explainer has drawn or generated characters, before render/publish:** the character sheet is scored on the beauty rubric (appeal / anatomy / silhouette / expression / color / consistency), **avg ≥8 and no axis <7**, else regenerate/rework — no publish below the bar. **Kindergarten Figure ban:** crude code-drawn figures are banned as final art; generated/painted art at the beauty bar is mandatory (code may composite, rig and animate approved art, never originate final character drawing below the bar). Never lowers existing rules.
