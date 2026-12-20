# 05-sound - voice, stems, bed, levels

**Artifact:** `EP0NN-audio.md` and the stem manifest.

## It must contain

- The voice-over file: path, duration, md5.
- Phrase stems with in and out points, so the editor can cut on the voice rather than near it.
- The bed: source, licence, and where it ducks.
- The gain and ducking map per window.
- The loudness target and the measured result on the delivered file: -14 LUFS integrated, true peak at or below -1.5 dB.

## Rules that come from real failures

- The voice starts at 0.0. A silent head segment reads to the gate as a level jump, and it reads to a viewer as a mistake.
- No window is bed-only. If the voice pauses, the bed lifts inside that window.
- Every phrase boundary is recorded. An unrecorded boundary is an edit that lands off the word.

## What the next stage needs from it

The editor needs the exact voice start, the stem boundaries and the bed level per window.

## Emotional voice storytelling (2026-12-14, mandatory)
`skills/emotional-voice-storytelling/SKILL.md` — the voice reacts with
feeling while telling the story: emotion-arc mapping per beat,
character-emotion description while speaking (inner state, body, breath,
pace, pitch, volume, pauses, emphasis), a voice-direction sheet per film,
brain-immersion mechanics and 7/7 QC. No audio artifact is signed without
its voice-direction sheet and declared emotion arc (one peak, real contrast).

## Signed, not draft

Signed when the voice is intelligible with the text off, the loudness is measured on the delivered file, no window is bed-only, and every boundary is in the manifest.

## Closa Sync voice casting (2026-12-17, mandatory)
`../04-shots/skills/closa-sync/SKILL.md` — woman character =
woman voice, man = man voice, narrator distinct; age/tone match
the character bible; never pitch-shift to fake gender; hardest
line audition + transcribe-back; garbled Arabic = veto.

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
