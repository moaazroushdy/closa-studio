# Closa studio

The production repo for Closa's Egyptian-Arabic sales Shorts (@ClosaEG). One folder per stage, in the order a video is made. Every stage writes its artifact here and the next stage reads it, so the whole crew works off one brief and one visual language.

Task agents cannot message each other. This repo is the channel.

## Where everything lives

| Folder | Stage | Owner |
|---|---|---|
| 00-brief | what the episode is, and why | director's office + researcher |
| 01-script | what is said, line by line | writer |
| 02-sets | where it happens | set designer |
| 03-wardrobe | What the character wears - read from the bible of the tier the brief names | wardrobe |
| 04-shots | how it is framed and cut into beats | camera |
| 05-sound | voice, stems, bed, levels | sound |
| 06-edit | the cut and the master build | editor + assembler |
| 07-qa | the gate verdict on the exact file | QA |

Cross-cutting, read by every stage: `CHARACTER-BIBLE-LINA.md` (fast tier) and `CHARACTER-BIBLE-MARIAM.md` (directed tier), plus `STUDIO.md`. Tooling: `tools/`.

Not a video stage: `motion/` holds the animated-diagram templates for his LinkedIn posts. Each one renders from a text spec, so the words are edited in `motion/specs.json` and nothing else moves. See `motion/README.md`.

Input, not studio work: `signals/` is written by the market-signals agent only. The dated file is the source of truth, `latest.json` is a convenience copy, and the researcher stage reads both. No studio department edits that folder.

## Episodes

| Episode | Stage it is at | State |
|---|---|---|
| EP013 | 07-qa | Published 8 Dec 2026 as v7 - the fast tier's first episode, anime Lina, no lip sync. The v8 directed rebuild (Mariam, talking) is in progress; nothing further publishes from EP013 until v8 passes the gate. |

## Read first

1. `STUDIO.md` - the crew, the handoff rules, and what "signed" means.
2. `CHARACTER-BIBLE-LINA.md` (fast tier) and `CHARACTER-BIBLE-MARIAM.md` (directed tier) - the look, palette, wardrobe, voice and framing every department holds to, at the tier the brief names.

## Media

Renders, stills and audio do not live here. Each stage writes a manifest with the file path, size and md5. The repo holds the decisions and the checksums, not the bytes.


## Presentation Opening Gate (owner 2026-12-18)
Mandatory `presentation-opening-video` skill before script/render: first 2 seconds, muted, stranger knows topic + stakes + open question (دخلة جامدة from legendary-presentations). No title/logo/agenda/definition first. Declaration + Gates G-OPEN-1..6; fail = rework opening.

<!-- bounded-hill-climbing:v1 -->
## Bounded Hill Climbing — every stage + final whole

Core: [skills/bounded-hill-climbing/SKILL.md](skills/bounded-hill-climbing/SKILL.md). This repo uses bounded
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

## First-Time-Right Art (owner order 2026-12-19)
Mandatory before any art/visual production in this repo: read and apply
`docs/FIRST_TIME_RIGHT_ART.md` — style bible + proof frame, 5–8 art-direction
candidates screened to beam 3, blind pairwise finalists, beauty rubric
avg>=8/no axis<7, Docker-terminal golden anchor, no full render/build before
proof frame passes, predicted-vs-owner-verdict ledger. Openings: 5–8 candidates,
muted first-2s topic+stakes+open question. Every transition declares intentional
SFX or deliberate silence with reason in the SFX ledger; QC fails missing declarations.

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

## Motion-Graphics Style Clone (owner order 2026-12-19)

Reference-video style extraction lives at `skills/motion-graphics-style-clone/SKILL.md` (forensic Phase 1 -> reusable style package Phase 2 -> validation Phase 3). Pipeline rule: when the owner sends a reference video and asks for its style (انسخ الستايل / اعمل زي الفيديو ده), run this skill first — measure HEX palette, type %H, motion ms+easing/stagger/overshoot, scene table, parameterized templates — then produce inside this repo's pipeline. Viral Stage 0, bounded hill-climbing tournaments, proof frame, captions-artistry, Arabic RTL words-only, SFX per transition. Style only; never copyrighted characters/logos/music.

## Abdo Builds Things skills in this pipeline (owner order 2026-12-19)

Extracted by studying the Abdo Builds Things channel; canonical source: https://github.com/moaazroushdy/abdo-builds-things-skills (money figures there are the creator's claims pre-expenses, never profit promises). Invoke each skill at its pipeline stage, not as parked files:

- `skills/abdo-builds-things/code-cartoon-channel/SKILL.md` — idea/script stage: measured style + approved start frame + voice-first before any animation/render.
- `skills/abdo-builds-things/agent-qc-before-delivery/SKILL.md` — pre-delivery gate: contact sheet, reference comparison, invented-items file before owner sees output.
- `skills/abdo-builds-things/design-system-from-reference/SKILL.md` — style-lock/proof-frame stage: one reference image -> measured design system for every screen/scene.
- `skills/abdo-builds-things/shorts-proof-of-work/SKILL.md` — publish cadence: proof-of-work Shorts that sell the long video and clients.
- `skills/abdo-builds-things/content-money-math/SKILL.md` — Stage 0 greenlight: RPM/break-even after subscription+time before producing content.
- `skills/abdo-builds-things/ai-ad-sample-outreach/SKILL.md` — offer/outreach stage: 10s sample for a chosen brand before pitching a full paid ad.
- `skills/abdo-builds-things/revision-pricing-credits/SKILL.md` — quote stage before production, and at every client change request (price what a revision regenerates).

Hard gates stay: approved start/proof frame before render, agent QC before delivery, break-even math before production spend, no invented numbers.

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

<!-- owner-reference-film:v1 -->
## Owner reference film — the format bar (owner 2026-12-20)
The owner's own published Closa film is the bar every new character film is measured
against: `skills/owner-reference-film/SKILL.md`, with its 51-frame storyboard stored
beside it as `reference-storyboard.png`. Reference film: «5 مهارات أساسية تخلي العميل
يشتري منك بنفسه», 0:50, https://www.youtube.com/watch?v=lXRE0rWaMMw (published
2026-12-20 16:39). Two characters in one sales scene facing each other, a stable
two-shot, a corner brand label, a counting skill badge, Arabic subtitle lines with one
highlighted keyword, in-scene Arabic skill and percentage cards whose numbers land on
the spoken words, voiced, no music, 45-55s. A single character talking to camera, a
24s film, or the bottom scoreboard strip is not this format.

<!-- sir-al-ishraq:v1 -->
## سر الإشراق — the dawah channel (owner order 2026-12-21)

A second channel, with its own pipeline. It is **not copied into this repo**: the contract
(`skills/sir-al-ishraq/SKILL.md`), the 13-stage pipeline, the gate and the 24 rules live in
`moaazroushdy/studio-stick-man-wow`, and [`docs/SIR-AL-ISHRAQ.md`](docs/SIR-AL-ISHRAQ.md) here says
where each piece is and why a pointer beats a copy. The four vetoes - the verse is the mushaf text,
no sung voice under recitation, no tofu on any Arabic line, hijab in every frame with a woman - are
restated there so a producer here does not have to open the other repo to know what it refuses.

<!-- text-placement-reel-2026-12-21 -->
## Text Placement — أماكن الكتابة (owner order 2026-12-21, reel عبدالرحمن خالد)
Mandatory at plan + QC via `skills/platform-text-safe-zones/SKILL.md` (all video repos EXCEPT explainer;
reel gave positions qualitatively, pixels = measured MASTER 1080x1920):
- TEXT HOOK at TOP: pill/banner x140-760, y300-420; 2-line hook may extend
  to y560 only if pill zone insufficient — declare which; never below eye line.
- EYE-LINE LOCK: eyes y≈640 (band y600-700, face y560-900), eye y within
  ±20px across cuts AND zoom/punch-in; zoom scales around the eye line.
- CAPTIONS lower-middle: x140-760, y990-1240, word-by-word synced.
- GREEN SAFE ZONE: MASTER x120-888, y288-1248 (below y840 x120-780).
- RED ERROR ZONE = HARD VETO / QC hard fail: top y<288, bottom y1248-1920,
  right rail x780-1080 below y840 — no text, no eyes/face-critical, no
  product-critical content there under any circumstances.
Source: https://www.facebook.com/reel/1546305397326050/ (2026-12-14 as shown).

- **youtube-agent-11** (2026-12-23): 11 YouTube skills studied full (plan/viral-outliers/script-hooks21/package/retention/shorts/edit/SEO/chapters/comments/audit), MIT source adapted own words, mapped to pipeline stages; owner laws override. `skills/youtube-agent-11/SKILL.md`
