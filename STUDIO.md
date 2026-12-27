# The studio

One episode at a time, one brief, one visual language. This file is the contract between the crew.

## Why the repo is the coordination layer

Task agents cannot message each other. Each one talks only to the director's office. So the repo is the only channel between departments: a stage reads the signed artifacts before it, writes its own, and stops. Nothing is agreed in chat. If it is not in the repo, it did not happen.

## The crew

| Role | Stage | Job in one line |
|---|---|---|
| Director's office (the manager he asked for) | all | Reviews every stage, signs it or sends it back, and is the only route to him. |
| Researcher | 00-brief | Pulls the facts, numbers and sources the brief stands on, from the sites he gave us. |
| Writer | 01-script | Turns the brief into the narration and the on-screen lines, one beat per line. |
| Set designer | 02-sets | Chooses every location and plate, and keeps the palette and continuity. |
| Wardrobe / costume | 03-wardrobe | Keeps the character identical in every beat, at the tier the brief names. Owns the character prompt block. |
| Camera / shots | 04-shots | Shot list, framing, camera move, and the frame picks for QA. |
| Sound | 05-sound | Voice-over, phrase stems, bed, and levels to the loudness target. |
| Editor | 06-edit | Decides the cut points and assembles the picture to the voice. |
| Assembler | 06-edit | Builds the master and the package: captions burned in, mux, manifest, checksums. |
| QA | 07-qa | Runs the gate on the exact file that would publish and records the verdict. |
| Skill developer | none (cross-cutting) | Keeps each role's skill file current from what QA and the director's office learn. Never touches an episode artifact. |

## Handoff rules

1. Read before you write. A stage reads the signed artifact of every stage before it, plus `CHARACTER-BIBLE-LINA.md` at the version the brief names.
2. One folder per stage. An agent writes only its own folder. The director's office writes the sign-off lines and the episode state in `README.md`.
3. A stage cannot start until the previous artifact is signed. Drafts are readable, but nothing is built from a draft.
4. A signed artifact is frozen. Any change is a new version file (`EP013-script-v2.md`) with a first section saying what changed and why. Never edit a signed file in place.
5. Nothing leaves the studio without the director's OK. No specialist publishes, queues, schedules or messages him. Only the director's office reports to main, and main is the only one who talks to him.
6. Media does not go in the repo. Each stage commits a manifest line per binary: the stable URL, the size, the hash, and a one-line description. A manifest without a hash is a draft, and a path on one agent's own disk is not a URL.
7. Every artifact opens with the header block below. No header, no stage.

## The header block

Every artifact starts with exactly this, filled in:

```
stage: 04-shots
episode: EP013
version: v1
status: draft
owner: camera
reads: 00-brief/EP013-brief.md@<commit> 01-script/EP013-script.md@<commit>
signed_by:
signed_at:
```

`status` is one of `draft`, `review`, `signed`, `published`. `published` means it left the studio: the artifact is frozen, superseded by a new version, and never edited. `signed_by` and `signed_at` are filled only by the director's office, and only when status becomes `signed`.

## Definition of done, per stage

| Stage | Signed when |
|---|---|
| 00-brief | The lesson fits in one sentence, the hook is written, every factual claim carries a source line, and the brief matches what he actually asked for. |
| 01-script | It reads naturally aloud, every line has a visual beat and every beat has a line, captions fit the character limit, and the voice style is named. |
| 02-sets | Every beat has a location, every plate is licensed and logged with its source URL, and the palette matches the bible. |
| 03-wardrobe | The character prompt block matches the bible exactly, with no unexplained variation between beats. |
| 04-shots | Every beat maps to a script line, no two consecutive beats share setup and framing (that is a jump cut), the caption safe box is respected, the QA frame times are named, and the closa-sync timing table passes (cuts on beats, dialogue >=2.0s, reaction >=1.2s, whips <=3/30s). |
| 05-sound | The voice is intelligible with the text off, loudness is measured against the target, no window is bed-only, every phrase boundary is recorded, and closa-sync voice casting matches each character (woman=woman voice, man=man voice, narrator distinct). |
| 06-edit | The master matches the beat list, cuts land on the voice per closa-sync, captions are word-synced inside the safe box, loudness is met, and the build is reproducible from the manifest. |
| 07-qa | The gate returns PASS on the exact md5 that would publish, the closa-sync checklist (skill section 7) passes, and every override is named with frame evidence. |

## Two characters, two tiers, two bibles

The tier is chosen at the brief and written into it, before the script exists. A directed episode and a fast episode have different characters, different beat structures and different budgets, and discovering which one you are making halfway through is the failure this rule is there to design out.

| Tier | Character | Her bible | What it is for |
|---|---|---|---|
| fast | Lina | `CHARACTER-BIBLE-LINA.md` | the every-five-hours slot: illustrated, bank clips, licensed stock b-roll |
| directed | Mariam | `CHARACTER-BIBLE-MARIAM.md` | episodes made with direction: photoreal, lip-sync route, longer build |

Each character has exactly one bible file, and it is the only place her look, palette, wardrobe, voice and framing are written. Every stage reads the bible of the tier the brief names, at the version the brief names. A brief that does not name a tier and a bible version is not a brief.

A department that needs a deviation records it in its own artifact and gets it signed by the director's office. It does not edit the bible, and it does not restate her look in its own words: two descriptions of the same character is how drift starts. When a character changes, the wardrobe stage writes a new version of that character's own file, the director's office signs it, and every stage re-reads it before its next beat.

A stage that finds the bible contradicts the footage it has already been given stops and reports it, rather than picking one and carrying on. That is the failure EP013 hit: the cut was built, the character then changed under it, and the two were never reconciled before the file went out.

## The director's OK

Nothing leaves the studio without it. The director's office reads the stage artifact against its definition of done and either signs it or sends it back with the reason in the artifact's `## Blocked` section. The last signature is on 07-qa, and only then does an episode become publishable.

## Blockers

A blocker is written into the stage artifact under `## Blocked`, with what is stuck, what was tried, and the two or three ways forward. The director's office decides, or asks main when the answer is his to give. A blocker is never resolved by quietly narrowing the job.

## Write scope

A department writes inside its own stage folder, and nowhere else. The only files at the root are `README.md`, `STUDIO.md` and `CHARACTER-BIBLE-LINA.md`, and only the director's office edits the last two. An agent that is not in the crew does not commit here, with one documented exception: `signals/`.

`signals/` is input to the studio, not studio work. The market-signals agent owns it and writes nothing anywhere else in this repo:

- The dated file, `signals/YYYY-MM-DD.json`, is the source of truth.
- `signals/latest.json` is a copy for convenience. When the two disagree, the dated file wins and the copy is stale, not evidence.
- No studio department edits anything in `signals/`. The researcher stage reads it; nobody writes it.
- `signals/keywords/YYYY-MM-DD.json` is the keyword and demand record, written by the `keyword-trends` skill (`00-brief/skills/keyword-trends/`). It holds what Google's YouTube autocomplete offers, what Google Trends says about those terms on the YouTube Search property, and what Studio's Research showed, each with its own `read_at`. The dated file wins and `latest.json` is a copy, the same rule as the signals file.
- The researcher reads it when it picks the topic, and the writer reads it when it writes the title and the hook. Neither reads a stale copy.
- No source in that file may be replaced by an estimate. A source that could not be read is recorded as `not_measured` with its reason, and the brief repeats that.

## The write path, and its one trap

The GitHub integration in this studio is read-only: it reads files and issues, it cannot write. Commits go through the browser, signed in to github.com.

- To create a file: open `github.com/<owner>/<repo>/new/main?filename=<path>`, fill the editor, open the commit dialog, set the message, confirm.
- To change a file that already exists: open `github.com/<owner>/<repo>/edit/main/<path>`. The `/new/` URL for a path that already exists reports a successful commit and writes nothing. This caught us on 8 Dec: four updates appeared to land and none did.
- A click is not proof. After every commit, read the file back and check the content, not just that the commit dialog closed.

## Tooling: the Flow handover

`FLOW-HANDOVER.md` at the repo root is the working manual for Google Flow as it behaved on 8 December 2026: the credit arithmetic, the settings that only stick when they are set through the native setter, and the signed-URL route that gets a finished clip out of the browser.

It is a record of one day's behaviour, not a specification. Whoever uses it runs the first step against the live UI before trusting the rest, and corrects the file in the same session when the UI disagrees with it.

## Commit convention

`EP013 04-shots: draft v1` - episode, stage, status. The web editor commits one file at a time, so the history is one file per commit; keep the message on the artifact, not on the click.

## Where artifacts live - the repo is the only shared layer

Every agent has its own private filesystem. `/downloads`, the home directory, every working folder - private to one agent and its conversation with main. Nothing another department writes to a folder is visible to you, however finished it is.

So:

- **Anything two departments both need lives in the repo, committed.** Not in a folder someone assumed was shared.
- **Big binaries cannot go through git.** Renders, stems and frame sequences go somewhere with a stable URL; the producing department commits the URL, the hash, and a one-line description. The consuming department fetches from that URL and checks the hash before it uses the file.
- **An artifact that exists only on the producing agent's disk has not been handed off**, however finished it is.
- **A path in a manifest is a claim, not a file.** It says where the file was when the producing stage wrote it. It becomes a handoff when the consuming stage has fetched it and the hash matched.

Name every file so the name tells you what it is: `ep013-beat04-v2.png`, never `IMG_2034.png`. Stage prefix, episode, beat, version. The same naming goes in the URL and in the manifest line.

## A stage is done when the next stage says so

Files appearing is not a handoff. A stage is done when the next stage has read its artifact and confirmed it is usable: it opened the files, the hashes matched, and nothing needed to build is missing. That confirmation is written at the top of the consuming stage's artifact, with a timestamp and the hash it verified. Without it, the stage stays `review`, whatever the producing agent's folder looks like.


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

<!-- virality-analyzer-gates:v1 -->
## Virality Analyzer gates — BEFORE advice + AFTER final test (owner order 2026-12-19)

Every video in this repo passes the measuring instrument twice. Analyzer:
https://github.com/moaazroushdy/virality-analyzer-pipeline (embedded copy in
viral-video-system `tools/virality-analyzer/`). This adds measurement; it
never lowers any existing rule/gate in this repo — stricter rule wins.

### BEFORE production (Stage 0 / packaging / script lock — advice loop)
Once title + thumbnail concept + script/plan exist, BEFORE render or
generation spend:
```bash
python3 -m virality analyze --script script.txt --title "<title>" \
  --thumb-text "<=4 words>" --platform shorts --out <package>/before/
```
Apply ranked fixes one lever at a time (bounded hill-climbing: micro
3 candidates/1+1 rounds, standard beam 3, max 2 rounds/stage), re-score
each lever, keep only gains above noise (~3 pts). Target >=75; 60-74 fix
loop; <60 redesign premise/packaging before spending. Record BEFORE score
+ levers changed in the plan/brief.

### AFTER production (final gate before publish — test)
On the final mp4 with real title/thumbnail/transcript:
```bash
python3 -m virality analyze final.mp4 --title "<title>" \
  --thumbnail thumb.png --thumb-text "<hook>" --transcript captions.srt \
  --platform shorts --out <package>/after/
```
Exit code = gate: >=75 publish-eligible; 60-74 fix the ONE named lever,
re-score once (max 3 final-whole rounds); <60 reject/rework; garbled
Arabic veto at any score. Save report.md/json + contact sheet beside the
video package. No publish without an AFTER report or a recorded owner
override. After publishing, log predicted vs real (48h/7d) in the
viral-video-system calibration log; weights change only above the
500-view sample floor.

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

<!-- kienobi-content-system:v1 -->
## Kienobi Content System (owner order 2026-12-26)
Mandatory umbrella at EVERY stage: load `skills/kienobi-content-system/SKILL.md`.
Stage 0/idea: `outlier_source:` + multiple (5x rule, small creators <200K) or declared none, structure stolen named, `e_type:` (Entertaining/Emotional/Educational, weekly 3-2-1). Hook: taxonomy type + `opening_move:` (visual-opening-moves) + visual-hook way (difference/show-first/pattern-break/result-first/craft) + specificity+outcome+tension text; audio feeling declared, silence/SFX default. Script: dance context/conflict loops, rhythm varied, tone one-person, ending-first loop line, lens named, Big Proof->Exact Process->Actionable Numbers where proof exists. Plan/render: B-roll/asset bank with declared jobs, Wide/Medium/Tight coverage, location/light declared, AI-angle prompts name the move, credits declared. Edit: raw-to-edited-layers 5-layer gate, interrupts <=3s, cut list before cut, every correction becomes a written rule. Captions: word sync, hook text = spoken idea, E-reframe caption. Thumbnail/STILL IMAGE/cover/carousel: skill S8 checklist mandatory (difference/result/pattern-break, <=4-word specific tension, E-type, stamp test, bank asset) - owner: his advice executes in images too. Publish: funnel look/stay/act, SEO topic keywords, CTA only if deliverable, variant declared if testing. Measure: 24h read/48h verdict one variable, <500 = no conclusion, loser never deleted, double-down lever from data. Evidence = hypotheses (61 items studied of claimed 1,288; ledger in study package). Never lowers Arabic veto, music-only-when-ordered, safe zones, beauty gate, hook taxonomy, Stage 0, report-only virality score.
Closa image duty: there was NO thumbnail/still-image/cover stage in this repo; kienobi S8 creates it - every cover/poster/still passes S8 before publish, banked character/set/wardrobe stills tagged by E-type/emotion, Wide/Medium/Tight variants.


<!-- abdulrhman-cinematic-system -->
## AbdUlrh Man Cinematic System (2026-12-26)
Skill: `skills/abdulrhman-cinematic-system/SKILL.md`. Routed here: Presenter/ads/images §5 lip-sync §3. Owner laws win; measure 24/48h.


<!-- ace-music-production -->
## ACE Music (owner 2026-12-27)
Music generation via ACE Music V1 Flash fork + Colab T4 notebook, skill `ace-music-production`: Egyptian lyrics, style formula, 3-seed tournament, Arabic ear veto, -14 LUFS, licence check. Music ONLY when owner orders; never with Quran recitation.

