# Motion graphics

Animated architecture diagrams for his LinkedIn posts: a short loop that makes a technical point look deliberate instead of like a screenshot. This is not a video stage and no episode depends on it. It uses the studio palette and nothing else from the studio.

**To change the content: edit the labels in `specs.json`, then run `python3 motion/render.py <name>`.** That is the whole interface. Nothing else in the folder should need touching for a normal content change.

## Files

| File | What it is |
|---|---|
| `render.py` | The renderer. Draws frames with Pillow, encodes with ffmpeg. |
| `specs.json` | One block per variant. The only file a content change should touch. |
| `palette.json` | The colours. Navy, cream, orange, taken from `CHARACTER-BIBLE-LINA.md`; change it here and every variant follows. |
| `renders.md` | Manifest of the last render: file, size, sha256, Drive link. |
| `out/` | Renders, local only, never committed. |

## The variants

| Name | What it shows | What you edit |
|---|---|---|
| `service-queue` | A request walking API → queue → worker → DB, a retry arc over the worker, the queue filling and draining. | `nodes`, `notes`, `title` |
| `refactor` | The same four components tangled, then pulled into a column with one owner per layer. The change is the animation. | `nodes`, `before_caption`, `after_caption`, `notes` |
| `stack` | A write walking down four layers with an ack walking back up, each layer lighting as it is crossed. | `layers`, `layer_notes`, `notes` |
| `outbox` | The service writing a state row and an outbox row in one transaction, dying before it publishes, and a poller reading the unsent row, publishing it and marking it sent. The row outliving the process is the point. | `service`, `poller`, `broker`, `store`, `rows`, `tx_label`, `unsent`, `sent`, `dead_label`, `notes` |

`service-queue-ar` in `specs.json` is the same variant with `"lang": "ar"`, kept as the worked example of Arabic.

## Spec keys

| Key | Meaning |
|---|---|
| `variant` | Which of the three templates to use. |
| `title`, `subtitle`, `eyebrow` | The header block. The eyebrow is the small orange line above the title. |
| `nodes` / `layers` | The labels. Four nodes for the first two variants, four layers for the stack. |
| `notes` | Up to three short lines at the foot of the frame. Keep them under about 40 characters. |
| `layer_notes` | The right-hand descriptor on each stack layer. |
| `lang` | `"ar"` shapes the text right to left and mirrors the pipeline so it reads in the right direction. |
| `service`, `poller`, `broker`, `rows` | The outbox variant's boxes and its two row names. |
| `tx_label`, `unsent`, `sent`, `dead_label` | The outbox variant's four pieces of text: the transaction bracket, the two chip states, and what the dying process is labelled. |
| `duration` | Loop length in seconds. 4 or 5. |
| `poster` | Which point in the loop the still is taken from, 0 to 1. |

## Arabic

Set `"lang": "ar"` and write the labels in Arabic in the same block. The renderer shapes the text with raqm (Pillow built with raqm, which this machine has) and flips the pipeline so the first node sits on the right. Do not letter-space Arabic: the eyebrow drops the tracking automatically for that reason.

## What the renders hold to

- One idea per frame. Four to six shapes, no more.
- Nothing below 24 px at 1080 wide, so it still reads at the size of a phone feed.
- 4 or 5 seconds, no audio, seamless: every frame is a pure function of the loop phase, so the last frame joins the first with no jump.
- No logos, no stock imagery, no screenshots of anything real. Generic service names only: API, queue, worker, DB, edge, store. Nothing that names his employer, a real customer or an internal system.
- Loop-safe by construction. If you add motion, express it as a function of the phase, not as a running total, or the loop will jump.

## Checking a render before it goes out

1. `ffprobe` the file: 1080x1080, the expected duration, `h264`, `yuv420p`, no audio stream.
2. Watch the last half second and the first half second together. If it jumps, a phase function wrapped badly.
3. Look at the still at about 200 px wide. If a label is unreadable there, it is unreadable in the feed.

## What this is not

Not a design tool. The layout is fixed per variant and the type is set by the code, so a new kind of diagram means a new function in `render.py`, not a new spec.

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
