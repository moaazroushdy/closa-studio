---
name: thumbnail-prompt
description: Turn one film's script into that film's thumbnail prompt, and then into the frame. Grounded in the channel's own laws - frame 0 is the thumbnail, the hook opens a question and withholds the payoff, one idea per film - plus the measured teardown rules about what a feed frame must contain. Use for every episode; a film is not ready without its thumbnail.
---

# Thumbnail prompt — one film, one frame, one question

**Status: ours.** This skill was written by the studio, not supplied by the owner.
The rules it rests on are his and are cited by file; everything below them that is a
craft choice is labelled **[ours]**.

## What it produces

Input: a film's script (the spoken lines, in order) and its subject.
Output, in this order:

1. `thumbnail_block` - the decision: which line is the hook, what object carries it,
   what her face is doing, what the caption says, what is excluded.
2. `thumbnail_prompt` - one prompt for an image model, ready to send.
3. the frame itself, harvested at native size (see `skills/image-harvest`).

## The rules this rests on, and where they live

| Rule | Source |
|---|---|
| Frame 0 is a composed image with the subject already in it; it *is* the thumbnail | studio pack `story-and-hook/SKILL.md`, hook rule 1 |
| The hook opens a question and the payoff lands at the end | `docs/HOOK-PIXELS.md` |
| Hook text has a measured size floor: 78 px tall at 1080 reads as ~20 px in a 280 px thumbnail | `docs/HOOK-PIXELS.md` (the 280 px working) |
| Every film declares its hook type from the taxonomy; the thumbnail must carry the same type, not a different one | `skills/hook-taxonomy-mandatory/SKILL.md` |
| An incomplete list is what makes a viewer finish; the thumbnail may show the list, never complete it | `skills/incomplete-list-open-loop/SKILL.md` |
| The feed frame is a close-up: one face, one emotion, the object of the question in frame, empty space around it, the handle small and out of the centre | studio pack `marketing-and-distribution/SKILL.md` (measured teardowns, three separate sources) |
| One idea per film; a second idea is a second film | studio pack `story-and-hook/SKILL.md` |

Nothing above is a named designer's advice and nothing here invents a quotation. Where
this skill goes past those rules it says so.

## The decision, step by step

1. **Pick the hook line, not the title.** It is the line that opens the question. For
   EP014 that is p02: the customer who takes your number and says he will call. **[ours]**
2. **Name the object the question turns on.** It must be a physical thing she can hold
   and a stranger can recognise at 280 px wide. For EP014: the phone carrying the voice
   note. **[ours]**
3. **Face:** the beat's expression from `closa-story-craft`'s `expression` block, never
   the reference photograph's smile. A question-shaped hook reads level and closed, not
   beaming. **[ours]** - the failure that produced this line is in
   `skills/closa-story-craft/CHANGELOG.md`.
4. **Caption:** at most three words of the hook line, in the channel's Arabic, no
   number and no promise. The caption states the question; it never answers it. **[ours]**
5. **Composition:** subject at centre, object large in the lower third, empty space on
   one side for the caption, no second face, no signage, no logo, nothing bright behind
   her head. (Composition from the teardown rules above; the lower-third placement is
   **[ours]**.)
6. **Declare what is excluded** before generating, not after.

## Output shape

```yaml
thumbnail_block:
  episode: EP014
  hook_line: "<the line that opens the question>"
  hook_type: "<from hook-taxonomy-mandatory>"
  object: "<the thing the question turns on>"
  face: "<expression line, physical>"
  caption: "<three words at most>"
  composition: "centre face, object lower third, caption in the clear side"
  exclusions: ["no second face", "no signage or logos", "no number", "no promise"]
```

The prompt is built from that block: identity from the crop first, then wardrobe and
place from `closa-story-craft`, then the object, the face, the caption rule, the
composition, and the exclusions. `build_thumbnail_prompt.py` prints it.

## Checks before the frame is accepted

- **T1 the question is visible** without the caption: someone who cannot read Arabic
  still sees that something is unresolved.
- **T2 the object reads at 280 px wide.** Shrink it and look.
- **T3 the caption is three words or fewer** and carries no number and no promise.
- **T4 one face, one emotion.** No second person anywhere.
- **T5 the payoff is not in the frame.** If the thumbnail answers the film's question,
  the film has nothing left to give.
- **T6 it does not contradict the film.** No object, claim or promise the script does
  not contain.

Any of T1, T5 or T6 failing rejects the frame outright; the others regenerate.

## Harvest

Generate, then pull the file at native size with `skills/image-harvest` (canvas export
first). Record the site, the model and the pixel size next to the frame.

## Identity lock (binding)

Her look never changes - facial structure, features, skin tone, apparent age and face shape
come from the reference crop and are not open to interpretation. Lighting, camera, wardrobe,
hijab colour, expression, framing, background and render quality may all change. A thumbnail
is the same woman, just louder. The full lock, its allowed list and the exact comparison that
enforces it live in `skills/closa-story-craft/IDENTITY-LOCK.md`; a frame that drifts is
rejected, never accepted as close enough.
