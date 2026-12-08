```
stage: cross-cutting
episode: all
version: v2
status: review
owner: wardrobe
reads: -
signed_by:
signed_at:
```

# Lina - character bible v2

Every department reads this before it touches an episode. Drift between beats is what makes the channel look inconsistent, and this file is the only thing that prevents it.

## Who she is

Lina presents Closa. She is the person talking to the shop owner: warm, direct, a little amused, never a clown. She is selling an idea, not a product.

## Style

Photoreal. Real human skin with visible texture and pores, real hair, real fabric, real light. Not illustrated, not cel shaded, and not a filter or style transfer over the anime version: every still starts from a photoreal generation seeded by the reference still. The anime look is retired and must not appear in any new beat.

## Fixed features - never change without a bible version bump

- Face: the same face in every generation, taken from the reference still.
- Eyes: amber-brown, dark almond shape, catchlight in both, clean iris.
- Hair: long, dark brown, loose waves, orange ribbon tied at one side.
- Earrings: orange diamond drops, present in every frame.
- Wardrobe: navy blue blazer, cream high-collar pleated blouse, rust-orange waist sash tied in a knot.
- Hands: five fingers, correct knuckles and nails, no fusion, nothing floating.
- Skin: warm brown, natural texture. No airbrushing, no plastic smoothing.

## Palette

Navy, cream and orange. Interiors and exteriors lean warm: Cairo streets at sunset, shop interiors with warm light. The near-white studio background is retired along with the illustrated bank - it reads as a different world.

## Framing

- Master format 1080x1920, 24 fps.
- Chest-up for any beat where she speaks. Full body only when the action needs the whole body.
- Speech framing: the mouth is 70-90 px wide at 1080, so the lip-sync generator has something to work with. Face roughly 220-260 px wide.
- One action per beat. The action has to read at phone size, so the hands and the prop carry it.
- Caption safe box: top edge y=288, bottom edge 192 px above the frame bottom. That is the strictest of Shorts, Reels and TikTok.
- Caption block: one line at a time, centred on x=486, block top at y=1330. A block at the old y=330 crosses her eyes now that she is photoreal and framed tighter.

## Camera

Gentle drift or a slow push on stills, 2.5D. No aggressive zoom: a fast zoom on a still trips the gate's jump-cut detector and reads as a cut that is not there. Talking beats are not 2.5D: they come from the lip-sync generator, and the still that seeds one has to pass the check below first.

## Voice

Egyptian Arabic, female, warm and direct, a sales coach talking to one seller, unhurried, a beat before each turn. Locked to the EP013 render until a new voice is signed. Changing the voice is a bible change, not an episode decision.

## She has to talk

Standing craft requirement, given 8 Dec 2026: the characters talk, mouth matching the words, looking at the camera, clean.

As of 8 Dec 2026 this is possible and approved. The lip-sync generator takes a photoreal still plus an audio stem and returns about 8 seconds at 720p with her mouth moving to the Arabic line. Stills alone still cannot do it, so an episode built only from stills still fails this rule by construction, and the brief has to say so before the script is written.

What that means downstream:

- The seed still is chest-up, mouth 70-90 px wide at 1080, facing the lens, mouth open mid-word.
- One phrase stem per clip, so the narration stays in the approved voice.
- The generator returns 720p, which is a 1.5x upscale into 1080x1920. Name it in the beat list so the softness is a documented choice.

## Resolution and source rules

- Stills: the generator caps at 941x1672 even when asked for 4K, so a still lands with a 1.15x upscale into 1080x1920. Accepted, and named in the beat list.
- B-roll: no source below 1080x1920 for a full-frame shot unless there is no alternative. When there is no alternative, name the source resolution and the upscale factor in the beat list. Landscape 16:9 cropped to vertical is the worst case: 640x360 needs about 5.3x and 960x506 about 3.8x, and it reads as cheap. Prefer native vertical b-roll even when it is less pretty.
- The illustrated muse bank (10 clips, all 720x1280) is retired. It cannot come back now that she is photoreal.

## The prompt block

Paste this into every photoreal generation, with the reference still attached:

> Keep the character exactly as in the first reference: same face, same warm brown skin with real texture and pores, same long dark brown wavy hair with the orange ribbon at one side, same amber-brown eyes, same navy blue blazer, cream high-collar pleated blouse, rust-orange waist sash, orange diamond drop earrings. Photoreal, real skin and fabric, natural light. Hands with five fingers, correct knuckles, nothing floating. No text, no lettering, no logos, no watermark. No headscarf.

## Check a still before it is accepted

1. Eyes: clean iris, catchlight in both, no smear, no drift between them.
2. Hands: five fingers, correct knuckles and nails, no fusion, nothing floating.
3. Face matches the reference still.
4. Wardrobe: blazer, blouse, sash, earrings, ribbon. No headscarf, no souvenir or tourist styling.
5. No text, lettering or logo anywhere in frame.
6. Framing matches the beat: chest-up for speech, mouth 70-90 px at 1080.
7. Palette matches the beat's set.

Any failure is a re-generation, not a note in the edit. Eyes and hands are checked first, before anything else in the frame is judged.

## Changing the bible

Only the director's office signs a new version. Bump the version, write what changed and why, and every stage re-reads it. A stage that needs a deviation records it in its own artifact and gets it signed; it does not change the character quietly.

## v2 changelog - 8 Dec 2026

- Style changed from anime illustration to photoreal, on the client's decision after watching EP013-v7. The anime look and the illustrated muse bank are retired.
- Fixed features restated for a real human: amber-brown eyes, rust-orange sash, orange diamond drop earrings, skin texture.
- Framing: added the 70-90 px mouth rule for speech beats and moved the caption block to y=1330.
- She has to talk: the lip-sync route is now approved and described, with its 720p cost named.
- Added the resolution and source rules, with the upscale factors measured on EP013-v7.
- The prompt block is rewritten for photoreal, with the no-headscarf line added after a failed first generation.
- The check order now puts eyes and hands first.
