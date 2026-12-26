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

<!-- hook-taxonomy-mandatory:v1 -->
## Hooks Mandatory (owner order 2026-12-20)
Every video/output here MUST pass the hook gate
(`skills/hook-taxonomy-mandatory/SKILL.md`, 36 hook types:
anticipation, fake-out, danger, curiosity gap, incomplete list,
process-first, before/after, impossible number, villain, confession,
wrong-answer, countdown, comparison, shock, question, pattern
interrupt, audio/text hooks, and more). No script/render without
declared hook: types, source scene, Frame 0, 0-4 word text, first
line, first sound, open question, stakes, partial/full payoff times.
STORY LAW: open at the MOST EXCITING scene (cold open / in medias
res), withhold its outcome, then rewind/continue and return to that
scene for payoff; never setup/greeting/logo/title/definition first.
Muted 2s: topic+stakes+question. Hill-climb 5-8 hook TYPES -> beam 3
-> blind pairwise; partial payoff ~25%, re-hook 40-60%, full payoff +
callback. Adaptation here: most-exciting-scene cold open for stories; anticipation/fake-out/danger where they fit; wisdom/verdict as payoff. Truth/Arabic veto;
measure VVSA/stayed + APV/completion, predicted vs realised logged.
Evidence: Sam Foundation reel anticipation/fake-out/danger (creator
claim, lead-magnet engagement, not proof); no hook guarantees virality.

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
Skill: `skills/abdulrhman-cinematic-system/SKILL.md`. Routed here: Presenter/ads/images §5 lip-sync §3. Owner laws win; measure 24/48h.
