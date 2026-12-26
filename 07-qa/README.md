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

<!-- bounded-hill-climbing:v1 -->
## Bounded Hill Climbing — every stage + final whole

Core: [skills/bounded-hill-climbing/SKILL.md](../skills/bounded-hill-climbing/SKILL.md). This repo uses bounded
candidate tournaments at every meaningful stage and again on the final whole:
diverse candidates → frozen objective + hard gates → cheap screening → diverse
beam/Pareto → one-lever refinement → keep only measured improvement above noise →
ledger → final-whole climb. Micro budget = 3 candidates/beam 2/1+1 rounds.
Standard = 5–8 screened to beam 3, max 2 refinement rounds/stage + max 3 final
rounds. Deep only by explicit owner order. Stop on target, 2 no-keep rounds,
marginal gain/noise, evaluator disagreement, or cap — never very long loops.

- **Domain:** video
- **Stage map:** Stage 0 Viral Front Gate → idea → packaging → script/dialogue → character/art → motion/transition → voice → edit → final whole → publish/measure
- **Every existing skill** carries a skill-specific Bounded Hill-Climb Contract.
- **Ledger:** `docs/hill-climb-ledger.md`.

**Stage 0 Viral Front Gate is mandatory before script/render:** seed viewer/persona,
demand evidence, one promise, packaging candidates, presentation/process opening,
hook, retention architecture, share/save/comment triggers, emotion arc, and
calibrated score/gate. No production before pass or logged owner override.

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

<!-- kienobi-content-system:v1 -->
## Kienobi duty — 07-qa (owner order 2026-12-26)
Thumbnail/cover/still S8 stamp test + funnel look/stay/act + 24/48h one-variable measurement declared; Arabic veto, music only when ordered. Load `../skills/kienobi-content-system/SKILL.md`. Never lowers Arabic veto, music-only-when-ordered, safe zones, beauty gate.


<!-- abdulrhman-cinematic-system -->
## AbdUlrh Man Cinematic System (2026-12-26)
Skill: `skills/abdulrhman-cinematic-system/SKILL.md`. Routed here: Presenter/ads/images §5 lip-sync §3. Owner laws win; measure 24/48h.
