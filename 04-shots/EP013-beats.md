> Built against bible v1 (anime). EP013 shipped as the v1 cut. Not a template for v2 episodes - see 06-edit/EP013-edit.md.

```
stage: 04-shots
episode: EP013
version: v1
status: draft
owner: camera
reads: 01-script/EP013-script.md@v1  02-sets/EP013-sets.md(pending)  CHARACTER-BIBLE-LINA.md@v1
signed_by:
signed_at:
```

# EP013 - beat list, direction v7 "in-scene"

30.00 s at 24 fps = 720 frames, 14 beats. Lina acts inside real scenes (generated stills off the reference, cut against real plates and licensed stock), rather than the same cartoon body against a white background.

## Beats

| # | Frames | In | Out | Source | Action | Camera |
|---|---|---|---|---|---|---|
| 1 | 42 | 0.000 | 1.750 | stock street1 | Cairo street, establishing | slow push |
| 2 | 38 | 1.750 | 3.333 | stock shop1 | customer and shopkeeper in the shop | pan |
| 3 | 62 | 3.333 | 5.917 | still cand-shop-B | Lina behind the counter, listening | push |
| 4 | 34 | 5.917 | 7.333 | stock note1 | hand writing a number in a notebook | pan |
| 5 | 62 | 7.333 | 9.917 | still cand-shop-A | Lina, the customer leaving | drift |
| 6 | 38 | 9.917 | 11.500 | stock hand2 | hands, papers, the deal | pan |
| 7 | 62 | 11.500 | 14.083 | still cand-phone-A | Lina on the phone | push |
| 8 | 43 | 14.083 | 15.875 | stock shop2 | shopkeeper, arms folded | pan |
| 9 | 58 | 15.875 | 18.292 | still cand-phone-A | Lina, the same call, held | drift |
| 10 | 38 | 18.292 | 19.875 | stock walk1 | someone walking away | pan |
| 11 | 58 | 19.875 | 22.292 | stock note1 | the notebook again, 2.6 s in | pan |
| 12 | 41 | 22.292 | 24.000 | stock walk2 | walking out of frame | pan |
| 13 | 72 | 24.000 | 27.000 | still cand-door-A | Lina at the shop door, waving the customer off | drift |
| 14 | 72 | 27.000 | 30.000 | stock street1 | street, the close | slow push |

Frame counts sum to 720. Stills: `cand-shop-B`, `cand-phone-A`, `cand-door-A`, all generated from the reference still with the character prompt block. The kitchen look-test still (`cand-A`) is a look test and is not in the episode.

## Edit reasons

- Beats 1 and 14 are the same street plate, opening and closing the loop. That is deliberate: it returns the viewer to where the story started.
- Beats 3, 5, 7, 9, 13 are Lina. She appears at the moment the narration talks about what the seller does, not while it defines the problem.
- Beat 11 exists because beat 10 and 12 are the same setup (someone walking). Putting the notebook between them is what stops three jump cuts in a row.

## The jump-cut rule this episode learned the hard way

Two consecutive beats that share setup and framing read as one clip pasted twice. The gate calls it `butted_cuts` and it is what he saw and rejected in EP012. Before signing, check every adjacent pair: different setup, different framing, or a deliberate return with something changed.

## QA frame times

Six frames at 0, 5, 10, 15, 20, 25 s, or the nearest shot midpoint. They go out as one strip with the gate verdict.

## Frame manifest

Binaries are held by the video pipeline agent in its own private workspace. Another department cannot open these paths - that filesystem is private to that agent. Before EP013 moves, the camera stage publishes each file to a stable URL and commits the URL plus hash here:

- `/downloads/EP013-v7-in-scene.mp4`
- `/downloads/qa014/` annotated frames from the last gate run
- `/downloads/cand-shop-B.png`, `/downloads/cand-phone-A.png`, `/downloads/cand-door-A.png`
- stock plates in `/downloads/stock/hq/`

The camera stage copies this list into the manifest with sizes and md5s before the stage is signed. The stills are 9:16, generated with `tools image edit --model-mode smart --aspect-ratio 9:16 --image-size 2K` from the reference plus a real plate.
