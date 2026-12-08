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
| Wardrobe / costume | 03-wardrobe | Keeps Lina identical in every beat and owns the character prompt block. |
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
6. Media does not go in the repo. Each stage writes a manifest line per binary: path, size, md5, and which agent's workspace holds it. A manifest without an md5 is a draft.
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

`status` is one of `draft`, `review`, `signed`. `signed_by` and `signed_at` are filled only by the director's office, and only when status becomes `signed`.

## Definition of done, per stage

| Stage | Signed when |
|---|---|
| 00-brief | The lesson fits in one sentence, the hook is written, every factual claim carries a source line, and the brief matches what he actually asked for. |
| 01-script | It reads naturally aloud, every line has a visual beat and every beat has a line, captions fit the character limit, and the voice style is named. |
| 02-sets | Every beat has a location, every plate is licensed and logged with its source URL, and the palette matches the bible. |
| 03-wardrobe | The character prompt block matches the bible exactly, with no unexplained variation between beats. |
| 04-shots | Every beat maps to a script line, no two consecutive beats share setup and framing (that is a jump cut), the caption safe box is respected, and the QA frame times are named. |
| 05-sound | The voice is intelligible with the text off, loudness is measured against the target, no window is bed-only, and every phrase boundary is recorded. |
| 06-edit | The master matches the beat list, cuts land on the voice, captions are inside the safe box, loudness is met, and the build is reproducible from the manifest. |
| 07-qa | The gate returns PASS on the exact md5 that would publish, and every override is named with frame evidence. |

## The director's OK

Nothing leaves the studio without it. The director's office reads the stage artifact against its definition of done and either signs it or sends it back with the reason in the artifact's `## Blocked` section. The last signature is on 07-qa, and only then does an episode become publishable.

## Blockers

A blocker is written into the stage artifact under `## Blocked`, with what is stuck, what was tried, and the two or three ways forward. The director's office decides, or asks main when the answer is his to give. A blocker is never resolved by quietly narrowing the job.

## Commit convention

`EP013 04-shots: draft v1` - episode, stage, status. One stage per commit, so the history reads as the production.

## Where artifacts live - two layers

**The repo is the record.** Briefs, scripts, beat lists, decisions, sign-offs, manifests with checksums, and the small text artifacts that define the work. This is what survives when a working folder is cleaned, and it will be cleaned.

**The working area is for bytes.** Renders, frames, stills, audio stems and cuts are large and do not belong in the repo. They live under a stage folder in the shared working area, and the repo holds only the manifest line: path, byte size, md5, and which stage wrote it.

Name every file so the name tells you what it is: `04-shots/ep013-beat04-v2.png`, never `IMG_2034.png`. Stage prefix, episode, beat, version. An unnamed artifact is lost the moment it lands next to a thousand others.

**A path is not a handoff until the next stage has opened it.** The producing stage writes the path and md5 in its manifest; the consuming stage records that it read the file, or the handoff failed. If a path is not readable by the next stage, the artifact does not exist for that stage, and the fix is to copy the small text into the repo or regenerate the binary - not to argue about the folder.

## A stage is done when the next stage says so

Files appearing is not a handoff. A stage is done when the next stage has read its artifact and confirmed it is usable: it opened the files, the manifest md5s match, and nothing needed to build is missing. That confirmation is written at the top of the consuming stage's artifact, with a timestamp. Without it, the stage stays `review`, whatever the folder looks like.
