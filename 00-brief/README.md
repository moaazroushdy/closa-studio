# 00-brief - what the episode is, and why

**Artifact:** `EP0NN-brief.md`, plus `EP0NN-sources.md` when the source list is long.

## It must contain

- The lesson in one sentence. If it needs two, it is two episodes.
- Who it is for, in one line.
- The hook line, written out.
- Format and length: duration, frame size, fps, language, caption style.
- The must-say facts, each with a source line. No unsourced number survives a signature.
- The character-bible version the episode is built against.
- What is out of scope.
- The state: held, active, or dead.

## Demand, from the keyword file

- The topic is chosen from the newest `signals/keywords/YYYY-MM-DD.json`, not from a hunch. The brief carries a `## Demand` block: the keyword, the source id it came from, the value that source gave, and the `read_at`.
- The keyword is spelled exactly as the file spells it. That spelling goes into the title and the hook, and the writer does not paraphrase it.
- A brief with a topic and no Demand block is a draft. If every source in the file came back `not_measured` that day, the block says so in one line and the brief can still be signed: an unmeasured demand is written down, never estimated.
- The skill behind the file is `skills/keyword-trends/SKILL.md` in this folder. It names what each source measures and what it cannot.

## What the next stage needs from it

The lesson sentence, the hook, the beat budget, the must-say facts with their sources, and the tone. A writer who has to invent any of those is working without a brief.

## Signed, not draft

Signed when the director's office confirms it matches what he actually asked for and every claim carries a source. A brief with an unsourced number is a draft, and nothing downstream may start.

## Blocked

Anything the brief cannot settle goes here with what was tried and the ways forward.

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
## Kienobi duty — 00-brief (owner order 2026-12-26)
Idea/packaging: `outlier_source:`+multiple (5x, small creators), structure stolen, `e_type:`, cover promise declared at brief (S8), recognizability check. Load `../skills/kienobi-content-system/SKILL.md`. Never lowers Arabic veto, music-only-when-ordered, safe zones, beauty gate.
