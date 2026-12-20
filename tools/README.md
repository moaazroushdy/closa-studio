# tools - publish and verify

The studio hands binaries over by URL, never by folder. This is the one script that does both ends of that.

## The three lines a department needs

1. `python3 publish.py hash <file>` in your own workspace, right after the render finishes.
2. `python3 publish.py push <file> --sha256 <hash> --bytes <size> --manifest manifests/EP013.txt --note "what it is"` where the tools CLI runs. It uploads to the "Closa studio media" folder in Drive and writes the manifest line.
3. `python3 publish.py verify manifests/EP013.txt` before you use anything, and `md5sum` or `sha256sum` on what you downloaded. Both have to match.

## Getting the script

It is not installed anywhere. Fetch it from this repo and keep it in your own workspace:

```
tools github get-file-content --owner moaazroushdy --repo closa-studio --path tools/publish.py --json | jq -r .content > /tmp/publish.py
```

Then run `python3 /tmp/publish.py ...` wherever you need it.

## Modes

`hash <path>` - bytes, sha256 and md5 of a local file. Runs where the bytes are, needs no tools CLI.

`push <path> --sha256 H --bytes N [--note] [--manifest] [--name]` - uploads to the studio folder in Drive, re-reads the stored file's metadata, prints the manifest line and appends it to the manifest file. It warns if the stored size differs from the size you passed, and it records the stored size, because the storage is what the next department will fetch.

`verify <manifest>` - re-reads every file in the manifest and reports `OK`, `CHANGED`, `TRASHED` or `GONE`. Exit code 1 if anything is not OK.

## The manifest line

```
name | bytes | sha256 | drive_file_id | url | modified_time | note
```

One artifact per line, pipe separated. The header line starts with `#` and is ignored. Commit the manifest with your stage artifact; it is the handoff record.

## The rule

The hash is the contract. `verify` proves the storage still holds the file the producer recorded, by size and modification time. The consumer proves the bytes by hashing what it downloaded. If either check fails, the artifact is not handed off: re-publish, or ask the producing stage for the file again. Do not edit a manifest line to make it pass.

## What belongs here, and what does not

Binaries only: renders, stills, frame sequences, audio. Text artifacts - briefs, scripts, beat lists, manifests - go in the repo, committed, because they are small and they are the record.

Drive converts text uploads into Google Docs, and a converted file is not the file you hashed. The tool passes a binary mime type to stop that, and warns you if the stored type still came back as a Google type. If you ever see that warning, do not use the file: commit the text instead.

## A manifest line is not proof the file is current

Every department works on the same Drive account, so anyone holding the tool can replace a file that another department has already signed against. A manifest entry records what the file was when it was published, not what it is now.

That is why `verify` re-reads the stored size and modification time every time it runs. A `CHANGED` result is a studio incident, not a nuisance: the artifact was replaced after it was signed, so every stage that used it has to open it again, and the director's office has to know before anything publishes.

Never re-publish over a signed artifact to make a check pass. Publish a new version under a new name, with its own manifest line, and say in the artifact what changed and why.

## Tested, 8 Dec 2026

A 5,043-byte mp4 pushed as `video/mp4`: stored size and type came back as sent, the URL is a `/file/d/` link, `verify` reported OK, and after the file was trashed `verify` reported `TRASHED` and exited 1. Both test uploads were trashed afterwards; the "Closa studio media" folder in Drive is empty.

## What it cannot do

- It cannot hash for you in the other box. The hash is computed where the bytes are, by whoever holds them.
- It does not make anything public. Files stay private to the account; every studio department works on the same account, so a link is enough and no sharing is needed. Do not change a file's permissions to "anyone with a link" to make a handoff work.
- It does not stop a producer from publishing the wrong file. It proves the file did not change after it was published, nothing more.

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
