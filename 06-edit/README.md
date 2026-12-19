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

<!-- incomplete-list-open-loop:v1 -->
## Incomplete-List Open Loop (owner order 2026-12-19)
Where a list/table/checklist genuinely fits, consider the empty-table
retention pattern (`skills/incomplete-list-open-loop/SKILL.md`): Frame 0
shows a titled incomplete table/list/scale with named rows, muted-readable
(topic + stakes + open question in 2s, presentation-opening and
process-first compatible); rows fill one by one on beats, strongest/verdict
row last, completed table held at the end. Adaptation here: verdict/evidence table fills on story beats; strongest row last.
Declare row count + fill times in the brief/plan; every promised row paid
off, no fake/padded rows, safe-zone/168px readability, SFX or deliberate
silence per row fill. Bounded hill-climb tournament on list title, row
order, fill timing; measure stayed/VVSA, APV/completion, rewatch, share/save
vs comparable work, one variable per test. Evidence: Logan Forsyth breakdown
(8.3M -> 43.9M creator-reported repost example, not controlled proof).
