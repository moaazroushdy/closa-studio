```
stage: 07-qa
episode: EP013
version: v1
status: draft
owner: qa
reads: 06-edit/EP013-edit.md@v1  04-shots/EP013-beats.md@v1
signed_by:
signed_at:
```

# EP013 - gate verdict

## The gate

Pack: `/downloads/pack/short-form-editing`. Run as:

```
python3 tools/edit_qa.py <file>.mp4 --captions /downloads/build014/cues.json --annotate <dir>
```

A verdict belongs to one md5. Any re-render invalidates it.

## Verdict on the last recorded run: FAIL

Passing at that point: frame size, montage cuts, long shot, static shots, uniform lengths, text mid-frame, audio present, loudness (-14.3 LUFS), true peak (-2.0 dB), and all six caption checks.

Failing:

| Check | What it said | Owner |
|---|---|---|
| butted_cuts | 3 jump cuts in a row, 22.8 s to 23.8 s: the same setup pasted end to end with no b-roll between them | camera + editor |
| level_jumps | Windows where only the bed plays (0.0-0.12 s, 9.88-10.38 s), plus segments the gate cuts at caption pops | sound, and the gate itself |
| text_outside_safe_box | 69 text blocks flagged, first at 0.0 s | edit, or override (below) |
| text_over_face | 29 text blocks flagged over the head band, first at 0.0 s | edit, or override (below) |
| one_text_block | flagged with the above | edit, or override (below) |

## The four accepted overrides

Four flags are the gate reading text that is inside the stock footage itself: an awning, a chalkboard menu, and shop signage. They are not our captions and they cannot be removed. Each run restates them with the annotated frames in `/downloads/qa014/` as evidence. An override without frames is not an override.

Note the separation the pipeline proved on 8 Dec: not repeating a false positive is a different claim from catching a real one. The fixtures exist; the verdict has to say which one it is resting on.

## What is not covered by this verdict

The current `.mp4` on disk is a previous picture muxed to the new audio, after a memory failure in the rebuild. No gate run has been recorded against it. It is not gated, and a file that is not gated is not publishable, whatever an earlier run said.

## Before this stage can be signed

1. A render whose md5 is recorded in `06-edit/EP013-edit.md`.
2. The gate run on that exact md5, output pasted here verbatim.
3. Every override named with frame evidence.
4. The six-frame strip attached and looked at by the director's office.
