# Yusra — يسرا

The channel's presenter. One face, one voice, one source frame. Every department
reads this before it touches a frame with her in it.

```
stage: cross-cutting
episode: every episode, all tiers
version: v1
status: review
owner: wardrobe + director's office
reads: -
signed_by:
signed_at:
```

## Index - read these first

1. **This file** - who she is, her voice, and the two hard rules below.
2. `docs/HOOK-PIXELS.md` - the hook law: the hook opens a question the viewer
   cannot answer yet, the payoff is withheld until the end, and the hook's words
   have a minimum pixel height (78 px cap height at 1080x1920, derived there).
3. `skills/hook-taxonomy-mandatory/SKILL.md` - the 36 hook types and the
   most-exciting-scene story law she performs inside.

## Who she is

Yusra (يسرى) presents Closa. She is the person talking to the shop owner:
warm, direct, a little amused, never a clown. Egyptian Arabic, the register of a
sales coach talking to one seller, not a television host talking to a country.

## Her voice

- **Voice: Gemini Achernar.** That voice, not a near neighbour of it, not a
  re-generation of it.
- **Delivery direction: soft, close-mic, intimate, not an announcer.** She is
  close to the microphone and close to one person. No projection, no broadcast
  cadence, no rising announcer lilt on the last word, no hard consonants
  slammed for emphasis. When a take reads as a presenter addressing a room, it
  is wrong even if every word is right.
- Changing the voice, or the delivery direction, is a change to this file, not
  an episode decision.

## One identity, one source frame

**Every frame of her is an edit of her own face crop. Never a generated
identity.** The crop is on the identity lock sheet in this folder
(`yusra-identity-lock.png`), and it is the only origin any frame is allowed to
have.

What that means in practice:

- A new still is her face crop re-lit, re-dressed, re-positioned and re-set. The
  face is carried across, not re-rolled.
- A generation that produces a plausible woman in a hijab is not her. Same
  scene, same wardrobe, same lighting, different face - discard it, do not
  adjust it.
- The 42-shot library in this folder is the proof that one crop can carry 42
  different frames. That is the standard, and it is the whole point of the
  folder.

## What stays, what may change, what fails a frame

Read from the identity lock sheet, and restated here so this file works alone.

**Fixed - never changes, whatever the scene:**

- The same face proportions and the same bone structure.
- The same eyes, and the same smile: open, teeth showing, natural.
- The same skin tone, with real texture and pores.
- The hijab is always worn, always covering, in the same drape.
- The same way of wrapping the hijab.

**May change per scene:**

- Hijab colour and fabric: blue, cream, maroon, pink, olive green.
- Wardrobe, per setting: denim, knit, trench, blazer, coat.
- Lighting and background, per scene.
- Props: camera, shopping bag, cup, headset, file, phone - whatever the beat
  needs in her hands.

**Fails the frame:**

- A different face, or a different age.
- Visible hair or an exposed neck.
- A hard or artificial smile.
- A prop in the frame with no reason to be there, or an eye-line with nothing
  behind it.
- A small face, or a crop that is not 9:16.

Any failure is a re-edit from the crop, not a note in the edit list.

## The hook frame - one rule, every episode

**The first frame of every episode is Yusra holding or doing something that
belongs to that episode's subject, and the setting follows the subject too.**

The director's words, kept here so the requirement travels with the file:
«تخليها دايما اول صورة ماسكة في ايدها حاجة بتعملها مناسبة للفيديو».

- Price episode: she is holding a price tag. Call-centre episode: a headset.
  Objection episode: a contract, or a rejected form.
- The hook frame is made for the episode. It is **not** picked from the 42-shot
  library - that library is body shots. See `MANIFEST.md`.
- A commission for a hook frame names the subject, the object, the action and
  the setting. Never left to inference.
- **Not enforced by the gate yet.** The empty-handed-first-frame check is a
  pending change to `edit_qa.py` and is owned by the gate lane. Until it lands,
  the build lane holds this by eye on frame 0 before rendering, and the brief
  records what should be there.

## Format

- Master 1080x1920, 9:16, 24 fps.
- The face is large in frame and reads on a phone. The sheets in this folder are
  built at that scale for that reason.
- Hook text obeys `docs/HOOK-PIXELS.md`: 78 px cap height minimum at 1080.

## What is in this folder

- `yusra-identity-lock.png` - the identity lock: the canonical crop, the three
  context frames (hook, counter, desk), and the fixed / may-change / fails
  panels.
- `yusra-sheet-01-kitchen-market-callcentre.png` - shots K1-K5, M1-M5, C1-C5.
- `yusra-sheet-02-pyramids-mall-sea-cafe.png` - shots PY1-PY4, ML1-ML4,
  SE1-SE4, CF1-CF4.
- `yusra-sheet-03-street-office-event.png` - shots ST1-ST4, OF1-OF4, EV1-EV3.
- `MANIFEST.md` - the 42 shot IDs, their sizes and md5s, and where the
  individual frames live.

The four sheets are committed here because they are the character's identity
source of truth, not episode media. The repo's media rule (README: "Renders,
stills and audio do not live here") still governs episode material: the 42
individual frames stay in the production workspace and are referenced by
manifest, not committed.

## Changing this file

Only the director's office signs a new version. Bump the version, write what
changed and why, and every stage re-reads it. A stage that needs a deviation
records it in its own artifact and gets it signed; it does not change the
character quietly.

## Changelog

### v1 - 20 Dec 2026

- First version. Yusra named and split out as the channel's presenter: identity
  locked to her own face crop, voice locked to Gemini Achernar with a soft,
  close-mic, intimate delivery.
- The hook frame rule recorded with the director's own words.
- The four identity sheets committed; the 42 individual frames referenced by
  manifest.
