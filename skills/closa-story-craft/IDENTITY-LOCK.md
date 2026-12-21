# Identity lock — her look never changes

Owner order 2026-12-21, his words: «ظبط الاسكيل بحيث انها ما تغيرش شكل الشخصية ممكن تحسيمات بس» -
fix the skill so her look does not change; improvements only.

This is a hard lock, not a preference. It binds every skill that produces a frame of her:
`closa-story-craft`, `thumbnail-prompt`, `image-harvest`.

## Fixed - not open to the generator's interpretation

- facial structure and proportions
- features: eye shape and spacing, brows, nose, mouth and lip shape
- skin tone
- apparent age
- face shape, cheek and jaw line

These come from the reference crop and from nothing else: `characters/yusra/yusra-ref-face.jpg`
(sha256 `06ea2dd215caa66ecbb36c3a7983b87d27fc7ec98020caa5e525890fe45cff5f`). A written
description of her face is never used to regenerate her identity.

## Allowed to change - this is where craft lives

- lighting and grade
- camera angle, height and lens
- wardrobe, and the hijab colour
- expression
- framing and crop
- background and set
- render quality and resolution

Improvements are expected inside that list. Nothing outside it moves.

## Enforcement - what the comparison actually is

A generated frame cannot enter a build until it has been compared against the crop. Be exact
about the method, because it is not a face-match score and must never be described as one:

1. **Native-pixel side-by-side.** The reference crop and the candidate frame at 1:1, no
   rescaling of the candidate, reviewed by a named reviewer. This catches shape, spacing and
   feature drift. It does not produce a number.
2. **Provenance check.** `presenter_check.py` on the build directory: the recorded character
   reference sha must equal the character package's sha, every source still's sha must match
   the record, and no superseded still may appear in the cut.
3. **Recorded verdict.** The reviewer's verdict is written next to the frame. "Close enough"
   is not a verdict: a frame that drifts is rejected and regenerated.

What we do not have, and therefore do not claim: a biometric face-similarity score, a
landmark comparison, or an embedding distance. If one is added later, this file says so and
names the tool.

## Engine order that follows from the lock

Gemini (his account) is the primary image engine because it holds her face. ChatGPT is a
fallback, and a ChatGPT frame is only usable after the comparison above passes; its result is
recorded next to the frame with the reviewer's name. A failed check means the frame is
rejected, not softened into acceptance.
