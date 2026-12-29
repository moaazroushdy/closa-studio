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

- **youtube-agent-11** (2026-12-23): 11 YouTube skills studied full (plan/viral-outliers/script-hooks21/package/retention/shorts/edit/SEO/chapters/comments/audit), MIT source adapted own words, mapped to pipeline stages; owner laws override. `skills/youtube-agent-11/SKILL.md`

## Motion Explainer upgrade (2026-12-29)
Bardy-level motion-graphics explainer skill: `skills/closa-motion-explainer/SKILL.md`,
engine `tools/motion_explainer/render.py`. Hard law: no static image scenes, still >1s = QC FAIL.
