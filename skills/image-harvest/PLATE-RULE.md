# The plate rule

## Two routes, two sizes: the plate rule

Since EP014 there are two engines and two native sizes, and the film has to stay honest about both.
Two rules, no exceptions:

1. **No plate in the film was upscaled.** Every plate is placed at its native pixel size inside the
   stage. A plate smaller than the frame area it needs means the shot is reframed or the still is
   regenerated at the size the motion stage needs, never enlarged. Scaling a 756-wide file up to
   1080 is the "unclear and dated" look the owner rejected, dressed up as resolution.
2. **No two routes on the same subject in one film unless the report says so.** If a film mixes a
   Gemini-native plate and a plate built on our own edit route, the report names the route per
   still and gives the identity verdict per still. Running two standards silently is what makes a
   film look stitched together.

### Worked example, EP014 (2026-12-21)

The hook plate had to be wide (waist-up, shop around her, foreground layer) and sharp. Gemini's
9:16 ceiling is **756x1344** even when asked for maximum resolution. Our own edit route, given the
Gemini frame as the composition reference and the face crop for identity, returns **941x1672** -
same composition, sharper, still not upscaled at the size the stage shows it.

Measured verdict, recorded with the file: our route holds her at plate scale, and at face-crop zoom
there is a small drift in the eye shape (hers slightly narrower, lids a touch lower). So the split
that went into the film is:

- plates that carry the frame (hook, counter, closing): our route, 941x1672
- wide scene plates that sit at native width anyway: Gemini native, 756x1344

Both verdicts and both sizes are written into `sources.json` next to the still, with the reviewer
named. The zoom sheet used to make the call is kept with the build, so the judgement can be checked
rather than trusted.
