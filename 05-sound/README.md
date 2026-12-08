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

## Signed, not draft

Signed when the voice is intelligible with the text off, the loudness is measured on the delivered file, no window is bed-only, and every boundary is in the manifest.
