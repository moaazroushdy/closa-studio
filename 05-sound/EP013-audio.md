```
stage: 05-sound
episode: EP013
version: v1
status: draft
owner: sound
reads: 01-script/EP013-script.md@v1
signed_by:
signed_at:
```

# EP013 - voice, bed, levels

## Voice-over

- File: `/downloads/speech-20261208-133535-3c05e1f6.wav` (held by the video pipeline agent's workspace).
- Egyptian Arabic, female, sales-coach delivery. Eleven phrase stems at `/downloads/phrases/p01.wav` to `p11.wav`, cut at silence boundaries, timings in `01-script/EP013-script.md`.
- Last phrase ends at 27.25 s; the master runs 30.00 s.

## Bed

- `/downloads/youtube-pipeline/assets/bed-ep7.mp3`, ducked under the voice, faded out from 27.6 s.

## Levels as delivered

- Integrated loudness -14.4 LUFS, true peak -2.0 dB. Target met.

## What still fails, and why

The gate measures mean volume per shot segment and calls a jump any window that differs by more than its threshold. Two kinds of window trip it:

1. Windows where only the bed plays, because the voice is silent: 0.0-0.12 s before the voice starts, and 9.88-10.38 s inside a voice pause. Fix: start the voice at 0.0 instead of +0.35 s and re-time the cues, or keep the 0.35 s and put a music-only pre-roll so segment 0 is never silent; and lift the bed inside 9.88-10.38 s.
2. Segments the gate cuts at caption pops, which do not follow the audio at all. That is a gate segmentation problem, not a mix problem, and it is being handled on the gate side.

The parent's direction on 8 Dec was explicit: do not flatten the mix to satisfy the detector. Keep the mix, fix the two real windows, and fix the gate where it segments on captions.

## Open

- Re-measure on the final master and record the values here with the md5 of the file measured.
