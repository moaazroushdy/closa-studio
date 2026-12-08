```
stage: 06-edit
episode: EP013
version: v1
status: published
owner: editor
reads: 04-shots/EP013-beats.md@v1  05-sound/EP013-audio.md@v1
signed_by:
signed_at:
```

# EP013 - build state

## Published as v7, 8 Dec 2026

EP013 went out as the v7 anime cut: YouTube Shorts `Gq0oYuDN3F8` at 16:43:42 Cairo, Instagram reel `DgsQDo5oR6c` at about 16:46, title "الرقم مش موعد: السؤال الواحد اللي بيسيب ميعاد | كلوزا #Shorts".

It shipped without a gate pass on the file that published: the verdict in `07-qa/EP013-gate.md` was recorded against an earlier picture, and the rebuild that was meant to replace it died before it was gated. That is how this episode ended, and it is the reason for the photoreal reset that follows.

**v7 is the fast tier's first episode.** Lina is the fast tier and her look is not retired: `CHARACTER-BIBLE-LINA.md` stays at v1 and stays current. The directed tier is a different character, Mariam, with her own file, so nothing here is superseded by her.

What v7 does establish is the fast-tier pattern: illustrated stills, licensed stock b-roll, burned-in Arabic captions, no lip sync. Copy the pattern, not the numbers. The caption block at y=330 was set for this framing and has to be re-checked against any new beat list, and the gate findings in `07-qa/EP013-gate.md` are the list the next fast episode has to avoid rather than repeat.

## Build files (held by the video pipeline agent's workspace)

- `/downloads/build014/build.py` - picture only: 14 beats, 720 frames, 2.5D zoompan on stills, caption overlays.
- `/downloads/build014/audio.py` - first audio pass, 14-beat segmentation.
- `/downloads/build014/audio2.py` - audio pass driven by the gate's own shot list from `qa1.json`. Use this one.
- `/downloads/build014/timeline.json` - beat times and caption cues; `cues.json` is the gate's caption input.
- `/downloads/build014/qa1.json` - last full gate run, JSON.
- `/downloads/EP013-v7-in-scene.mp4` - the current render: 720 frames, 30.00 s, 1080x1920, -14.4 LUFS, true peak -2.0.

## Caption spec

Safe box corrected by the parent: top y=288, bottom edge 192 px above the frame bottom, on 1080x1920 - the strictest of Shorts, Reels and TikTok. The render puts the caption block top at y=330, centred on x=486, one line at a time.

## Known-broken at seed time

- The caption scrim was drawing over Lina's eyes on some frames: the scrim box was computed from the wrong bounding box. Fix before the next gate run, and check the frames by eye, not by the numbers.
- The rebuild at 16:14 died with `picture rc -9`: the filter graph with 24 looped inputs was killed, almost certainly out of memory. The fix in progress is two-pass: render the caption layer to an alpha movie first, then overlay it once in the picture pass.
- Because of that, the `.mp4` on disk is the previous picture (with the broken caption scrim) muxed to the new audio. It is not the cut that anyone has gated.

## Open

- Rebuild picture with the two-pass caption layer.
- Re-mux, re-run the gate, and record the verdict in `07-qa/EP013-gate.md` against the new md5.
- Write the output line here (path, bytes, duration, frames, md5) only for a file that passed.
