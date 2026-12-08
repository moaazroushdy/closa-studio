> Tier: directed. This is the photoreal presenter, used on episodes built shot by shot. The fast tier is Lina, anime, see CHARACTER-BIBLE-LINA.md. The tier is chosen at the brief.

```
stage: cross-cutting
episode: directed episodes
version: v1
status: review
owner: wardrobe
reads: -
signed_by:
signed_at:
```

# Mariam - character bible v1

The photoreal presenter. Every department reads this before it touches a directed episode. Drift between beats is what makes the channel look inconsistent, and this file is the only thing that prevents it.

## Who she is

Mariam presents Closa on directed episodes. She is the person talking to the shop owner: warm, direct, a little amused, never a clown. She is selling an idea, not a product. She is a sharp saleswoman: direct eye contact, a slight smile at the corner of the mouth rather than a beam, the posture of someone who has closed this conversation a hundred times.

## Style

Photoreal. Real human skin with visible texture and pores, real fabric, real light. Not illustrated, not cel shaded, and not a filter or style transfer over the anime character: every still starts from a photoreal generation seeded by the approved reference still.

## Reference still

The approved reference is the camel-tan candidate still, the one the client picked. Face, hijab colour and wardrobe are read from that still and from nothing else. A generation that does not match it is discarded, not adjusted.

## Fixed features - never change without a bible version bump

- Face: oval, heart-shaped, with a defined jaw. Warm tan skin. Striking, high cheekbones, and unmistakably not stock: the kind of face that holds a phone screen at a glance.
- Eyes: hazel-honey, warm amber-brown with a golden catchlight, clearly lighter and warmer than dark brown. Catchlight in both, clean iris.
- Hijab: camel tan, worn the Turkish way - a smooth drape over an undercap, no tight wrapping, no exposed neck, the fabric falling over one shoulder in one clean fold. Present in every frame.
- Wardrobe: navy blue blazer over a cream high-collar pleated blouse.
- Hands: five fingers, correct knuckles and nails, no fusion, nothing floating.
- Skin: warm tan, natural texture. No airbrushing, no plastic smoothing.

Never on Mariam: the orange waist sash, the hair ribbon, the orange diamond earrings, visible hair at the front, a grey, rust or rose hijab, dark brown eyes.

## Palette

Navy, cream and camel tan, against warm interior light: shop interiors with jars and produce, late-afternoon sun. The near-white studio background belongs to the fast tier and reads as a different world; do not mix it into a directed scene beat.

## Framing

- Master format 1080x1920, 24 fps.
- Chest-up for any beat where she speaks. Full body only when the action needs the whole body.
- Speech framing, mouth width at 1080: the band is 90-150 px. A seed for a talking beat targets 110-150, the upper part of the band, because a larger mouth is easier to read at phone size and easier to sync. The approved reference still measures about 150 px and sits at the top of the band, so it can seed a talking beat exactly as it is.
- One action per beat. The action has to read at phone size, so the hands and the prop carry it.
- Caption safe box: top edge y=288, bottom edge 192 px above the frame bottom. That is the strictest of Shorts, Reels and TikTok.
- Caption block: one line at a time, centred on x=486, block top at y=1330. A block at the old y=330 crosses her eyes in chest-up framing.

## Camera

Gentle drift or a slow push on stills, 2.5D. No aggressive zoom: a fast zoom on a still trips the gate's jump-cut detector and reads as a cut that is not there. Talking beats are not 2.5D: they come from the lip-sync generator, and the still that seeds one has to pass the check below first.

## Voice

Egyptian Arabic, female, warm and direct, a sales coach talking to one seller, unhurried, a beat before each turn. Locked to the EP013 render until a new voice is signed. Changing the voice is a bible change, not an episode decision.

## She has to talk

Standing craft requirement: the characters talk, mouth matching the words, looking at the camera, clean.

The lip-sync generator takes a photoreal still plus an audio stem and returns about 8 seconds at 720p with her mouth moving to the Arabic line. Stills alone cannot do it, so an episode built only from stills fails this rule by construction, and the brief has to say so before the script is written.

What that means downstream:

- The seed still is chest-up, mouth 90-150 px wide at 1080, targeting 110-150, facing the lens, mouth open mid-word.
- One phrase stem per clip, so the narration stays in the approved voice.
- The generator returns 720p, which is a 1.5x upscale into 1080x1920. Name it in the beat list so the softness is a documented choice.

## Resolution and source rules

- Stills: the generator caps at 941x1672 even when asked for 4K, so a still lands with a 1.15x upscale into 1080x1920. Accepted, and named in the beat list.
- B-roll: no source below 1080x1920 for a full-frame shot unless there is no alternative. When there is no alternative, name the source resolution and the upscale factor in the beat list. Landscape 16:9 cropped to vertical is the worst case: 640x360 needs about 5.3x and 960x506 about 3.8x, and it reads as cheap. Prefer native vertical b-roll even when it is less pretty.
- Flow returns 720p, a 1.5x upscale into 1080x1920. Named in the beat list, every time.
- The illustrated bank at 720x1280 belongs to the fast tier. It is not a Mariam source.

## The prompt block

Paste this into every Mariam generation, with the reference still attached:

> Keep the character exactly as in the first reference: same oval heart-shaped face with a defined jaw, same warm tan skin with real texture and pores, same hazel-honey eyes, warm amber-brown with a golden catchlight, same camel tan hijab worn the Turkish way - a smooth drape over an undercap, no tight wrapping, no exposed neck, the fabric falling over one shoulder in one clean fold - same navy blue blazer over a cream high-collar pleated blouse. Photoreal, real skin and fabric, natural light. Hands with five fingers, correct knuckles, nothing floating. No text, no lettering, no logos, no watermark. No sash, no hair ribbon, no earrings, no visible hair at the front.

## Check a still before it is accepted

1. Eyes: hazel-honey, clean iris, catchlight in both, no smear, no drift between them.
2. Hands: five fingers, correct knuckles and nails, no fusion, nothing floating.
3. Face matches the reference still.
4. Hijab: camel tan, smooth drape over an undercap, no tight wrap, neck covered, one clean fold over the shoulder.
5. No sash, no ribbon, no earrings, no visible hair at the front.
6. No text, lettering or logo anywhere in frame.
7. Framing matches the beat: chest-up for speech, mouth 90-150 px at 1080, 110-150 for a talking seed.
8. Palette matches the beat's set.

Any failure is a re-generation, not a note in the edit. Eyes and hands are checked first, before anything else in the frame is judged.

## Changing the bible

Only the director's office signs a new version. Bump the version, write what changed and why, and every stage re-reads it. A stage that needs a deviation records it in its own artifact and gets it signed; it does not change the character quietly.

## Changelog

### v1 - 8 Dec 2026

- First version. Mariam split out from Lina as a separate character file: Lina is the fast tier and keeps her v1 file, Mariam is the directed tier and lives here.
- Face, hijab and wardrobe taken from the approved camel-tan reference still.
- Mouth band 90-150 px at 1080, talking seed 110-150. The approved reference measures about 150 px and sits at the top of the band, so no separate wider seed is needed. The earlier 70-90 figure carried over from the illustrated version was too tight and was disproved by the first successful talking clip, which synced cleanly on a still measuring about 110 px.
- Resolution and source rules, the caption safe box and the voice are restated here rather than cross-referenced, so this file works on its own.
