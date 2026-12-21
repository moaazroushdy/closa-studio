---
name: closa-story-craft
description: هيئات وأماكن ولبس تخدم الحكي — poses, places and wardrobe that serve the story. For any episode subject it returns the five things the renderer needs before a frame exists: what Yusra wears, where she stands, what her hands are doing, what is in frame behind her, and what must not be in frame. Every rule carries a named, published source; craft judgment is labelled as judgment, never dressed up as a quote.
---

# هيئات وأماكن ولبس تخدم الحكي — Story Craft

Owner order 2026-12-21 (Moaaz), verbatim:

> «هيئات واماكن مختلفة تناسب الحكى اعملها اسكيل مخصوص وضيفها للريبو ... اعمل
> اسكيل لافضل نصايح اشطر خمسين مخرج ازياء واماكن وحطها فى البايبلاين»

Different poses and places that suit the story, as a dedicated skill, in the
repo, wired into the pipeline. His own sourcing rule comes with it: every rule
carries where it came from, and nobody's mouth gets words put in it. So this
skill is built the way he asked: **12 published sources, 15 named working
practitioners, and everything else labelled as judgment.** The count is stated
in `SOURCES.md` and at the bottom of this file. It is not fifty. Fifty would
have meant inventing.

## الزتونة

**المكان بيقول الحكاية قبل ما تتكلم، والهدوم بتقول اللي جواها قبل الجملة،
والإيد لازم تكون شايلة حاجة.** One place, one garment, one object per episode,
chosen from the script line, and the same woman's face carried into all of it.

## 0. What this skill answers, and for whom

It is called once per episode, after `00-brief` declares the hook and before
`02-sets` and `03-wardrobe` write their artifacts. It answers five questions
and nothing else:

1. **Where is she?** one location family, with light direction and two depth layers.
2. **What is she wearing?** hijab colour and garment, from the bible palette, with the colour's job named.
3. **What are her hands doing?** one verb, and the object in the hand.
4. **What is behind her?** two or three named background elements, all of them hers.
5. **What must not be in frame?** the exclusion list, which is as binding as the rest.

The same five answers produce the **hook frame** (the first frame of the video)
and every later still of that episode. The 42-shot library in
`characters/yusra/` is body and cutaway coverage; it is not the hook and it is
not per-episode.

## 1. Input contract

```yaml
story_craft:
  episode: EP0NN
  subject: price            # one key from lookup.json
  object: "price tag"       # what her hand holds, in the script's own words
  hook_line: "الجملة الأولى اللي بتفتح السؤال"
  tier: directed            # directed = Yusra
  duration_s: 30
```

Two inputs are required and nothing else: **subject** and **object**. If the
object is missing, the episode is not ready for a hook frame, because the frame
has nothing to hold. That is a block, written in `02-sets`, not a silent
default.

## 2. The rules, with their sources

Each rule is stated as an instruction a renderer can execute, followed by who
it came from. Quotes are short and verbatim; the full ledger with URLs is in
`SOURCES.md`. Rule numbers are stable and cited by the gates.

### A. Place — المكان

**A1. Fix place, time and season before wardrobe, and fix them from the story.**
Ruth E. Carter asks herself one question before a single costume: *"Where am I?"*
and spells out what it covers: geography, history, emotion, era, season, time
of day, whether the world is "heavy or light, quiet or volatile". Her next
sentence is the reason this is rule one: *"Once I understand where I am, the
mood, the silhouette, the textures and the color language begin to reveal
themselves."* (Hollywood Rebound, Jan 2026.)
→ **Instruction:** every output block starts with place, time of day and light.
Wardrobe is written after it, never before.

**A2. The place is the relationship, not a backdrop.**
Lee Haven Jones, on choosing the house for *The Feast*: *"It's such a cliché to
say that the location is a character, but it's more than that: it's a metaphor
for the family, a physical manifestation of their relationships."* He then
changes the look as the story turns: *"It starts in muted hues of blue and
green, and then we ramp up the colour."* (BFI, Aug 2022. He is a director, not
a designer, and is labelled as such.)
→ **Instruction:** the location line must name the power in the scene. A
seller's own counter, a customer's doorway, a supplier's yard: each one is a
different relationship, so the same subject never gets the same room twice in
an episode.

**A3. Reject any place that cannot be lit or reached.**
John Rakich, president of the Location Managers Guild International: *"We could
find the most perfect place in the world but if you can't light it or you can't
get the gear to it, there's no point."* He names the two classic killers: *"the
sun is in the wrong spot, but it could be about access."* (British
Cinematographer, 2025.)
→ **Instruction:** every location in `lookup.json` carries a light direction
(window left, window right, open shade, practical lamps) and is only used at the
time of day that gives her face one soft key and a falloff behind. A generated
plate that arrives with flat frontal light or a blown window behind her head is
regenerated, not graded.

**A4. The place is hunted for the shot the story needs, and one place may be
several places.**
Barbara Ling, production designer, and Rick Schuler, location manager, on
*Once Upon a Time in Hollywood*: the house that carries one unbroken camera move
took *"months and months"* of hunting, and the finished interior was not that
house at all. *"Rick's interior, I built on a stage, because that was too
specific for Quentin"*, and the pool was a six-inch miniature. (Rotten
Tomatoes, Jan 2020.)
→ **Instruction:** a plate is judged by whether it can carry the beat's action
in one frame, not by whether it is a real single place. Compose from a reference
and a build if that is what the action needs.

**A5. Read the script, then pitch the place early.**
Gareth Skelding, location manager (Doctor Who, Sherlock): *"After reading the
script, I pitch my ideas for locations to the writer, producer and director"*,
and he wants to start early *"to have the greatest creative influence"*. (Royal
Television Society, Aug 2021.)
→ **Instruction:** this skill is called at brief stage, not after the script is
locked. Its output is an input to `01-script`, not a repair of it.

### B. Wardrobe — اللبس

**B1. Wardrobe starts from the script line, not from taste.**
Jenny Beavan's reported method: her work *"begins with the script"*, and from it
she plots *"the characters within that particular world"*. (IndieWire, Feb 2025.)
→ **Instruction:** the wardrobe line in the output block quotes the beat's
script line above it. A garment that cannot be traced to that line is a bible
change, and goes to the director's office.

**B2. Colour states the inner life, so one colour carries one meaning per
episode.**
Luis Sequeira, on *The Shape of Water*: *"Color is always that way, it tells you
about the character's inner life."* He moves Elisa from *"drab, muddy tones"* to
red *"because of her passion"*. (Variety, 2018.)
→ **Instruction:** the output block names the accent colour and its job in one
word (want, doubt, authority, relief). One accent per episode. The hijab is
where the accent lives, because it is the largest colour area next to her face.

**B3. A single colour can carry pressure, if the texture does the work.**
Consolata Boyle on Queen Victoria: *"I used black and lace and jewels and
textures, so you see this woman buried beneath her position, tradition and what
society expects."* (Variety, 2018.)
→ **Instruction:** when the beat is pressure or constraint, keep one colour and
change the surface: knit instead of poplin, matte instead of sheen, a heavier
drape. Do not solve pressure with a second colour.

**B4. One garment can be the emblem of the whole episode.**
Jacqueline Durran on Belle: *"That yellow was part of the story of this Disney
princess."* (Variety, 2018.)
→ **Instruction:** each episode names its emblem garment in the output block.
The emblem is the thing a viewer would describe if asked what she was wearing,
so it must be the thing the hook frame shows.

**B5. Dress her for what her hands and body actually do in the frame.**
Bina Daigeler built roughly six versions of the Mulan armour: *"One was for the
horse riding, another one was for underwater."* (Variety, Mar 2021.)
→ **Instruction:** the wardrobe line is checked against the action verb. If the
action is carrying, lifting, reaching overhead or kneeling, the garment is cut
for it. A sleeveless or tight-cuff garment in a lifting beat is a fail.

**B6. Practicality beats period accuracy, and nothing on her may pull the eye
out of the scene.**
Mark Bridges: *"sometimes an actor's safety outweighs the historical moment in
time"*, and on the modern sole that showed for seconds in *There Will Be Blood*,
*"We don't want to have some of our techniques showing which might take somebody
out of the scene."* (Variety, Mar 2021.)
→ **Instruction:** in a 9:16 phone frame, the same logic applies to costume
mechanics: no visible pin, no fabric edge that reads as a seam artefact, no
jewellery that catches a highlight brighter than her eyes.

### C. Hands and the object — الإيد والحاجة

**C1. The object is a hero prop, and a hero prop is named in the script.**
Annie Atkins, graphic designer for film (The Grand Budapest Hotel): a hero prop
*"gets a bit [more] screen time or has a kind of character of its own"*, and
*"You can generally tell what a hero prop is because it will have a description
in the script."* (99% Invisible.)
→ **Instruction:** the object in the hand is quoted from the brief, in the
brief's words. This skill does not invent the object; it designs around it.

**C2. The object must be readable at phone size, not merely present.**
Atkins again, on the design that supports rather than competes: *"The attention
of the audience should really be on the drama that's unfolding between the
characters"*, and the design should be noticed *"only subconsciously"*. The
repo's own hook law sets the readable floor for text at 78 px cap height
(`docs/HOOK-PIXELS.md`).
→ **Instruction:** the object is held at chest height, turned flat to the lens,
and occupies at least one eighth of the frame's width. The check is mechanical:
downscale the finished frame to 390 px wide and confirm the object still reads.
If it does not, the frame is re-rendered with the object larger or closer, not
shipped.

**C3. Put the colour where the story is, not everywhere.**
Jessie Chaffin, production designer, working a limited location: *"I wanted to
add color wherever I could and add landing areas of color."* (No Film School,
Mar 2025.)
→ **Instruction:** background colour is allowed in two landing areas per frame,
both behind her shoulders, never behind her head, and never in the same hue as
the accent she is wearing.

### D. What must not be in frame — اللي ممنوع

**D1. Nothing in the background that competes with her face.**
Jade Healy, production designer, on *Marriage Story*: *"We wanted to elevate the
story without distracting from it."* She also chose a deliberately dull rental:
*"It's so tempting to make things beautiful."* (Variety, Nov 2019.)
→ **Instruction:** the exclusion list is mandatory: no other people, no
readable signage, no logos, no brand names, no mirrored highlights, no bright
object directly behind her head, no second face on a poster or screen.

**D2. Every object behind her belongs to her.**
Barbara Ling on Rick Dalton's house: the saddle from a Western, the Spanish bar
with palomino skins, *"It's not a female-driven home; it's very male-driven."*
(Rotten Tomatoes, Jan 2020.)
→ **Instruction:** each background element in the output block is listed with
the sentence "she owns this because ...". An element that cannot answer that is
removed. Stock-market clutter and generic shop shelves fail this test.

**D3. Empty space is a tool, and it must be chosen.**
Healy: *"We talked about negative space and how that would accentuate the
separation between the two of them."* (Variety, Nov 2019.)
→ **Instruction:** beats about loss, refusal or doubt get more empty frame
behind her, and beats about proof or gain get a filled, owned frame. The output
block states which, so the difference is designed rather than accidental.

## 3. The lookup — from subject to design

`lookup.json` is the machine-readable table. Every row gives: location family
and light, hijab colour and garment, the hand verb and the object, two or three
owned background elements, the accent colour's job, and the exclusions specific
to that subject. `build_prompt.py` turns a row plus the episode's object into
the exact `image.edit` prompt.

| Subject | Place | Hijab + garment | Hand and object | Accent's job |
|---|---|---|---|---|
| price | shop counter, morning side-light | camel hijab, cream blouse, apron | holds a price tag up, flat to lens | want, stated plainly |
| objection | shop counter, same room, later light | burgundy hijab, cream knit | holds a contract, thumb on the clause | pressure |
| call centre | call-centre desk, cool window left | navy hijab, white shirt, headset on | one hand raised mid-sentence, headset boom in frame | authority |
| follow-up | home desk at night, one practical lamp | pink hijab, denim jacket | holds a phone turned three-quarters to lens | doubt |
| guarantee | counter with the receipt book | cream hijab, camel blazer | holds a stamped receipt | relief |
| closing | counter, pen and form | navy hijab, navy blazer | pen in hand, signing | commitment |
| discount | stock room door | green hijab, olive shirt | holds a calculator | caution |
| delivery | shop doorway, street behind | light blue hijab, white shirt | holds a sealed parcel | promise kept |
| stock | back shelf, low light | black hijab, grey shirt | holds a clipboard | control |
| margin | back office, desk lamp | burgundy hijab, cream blouse | holds a cash box, lid open | stakes |
| training | counter with a stool | camel hijab, denim apron | holds a notebook and pen | patience |
| lost customer | empty chair at the counter | cream hijab, camel coat | hand on the chair back | loss |
| complaint | counter, returned bag | patterned hijab, olive jacket | holds a returned item in a bag | repair |
| first impression | shop threshold, morning | light blue hijab, cream blouse | holds the shop keys | welcome |

The table is a starting grid, not a law of nature. Changing a row is a repo
change with a source or a judgment label, not an episode decision.

## 4. The output block (what the renderer consumes)

```yaml
story_craft:
  episode: EP014
  subject: price
  place: {family: shop-counter, time: morning, light: "window at her left, soft key, falloff behind"}
  wardrobe: {hijab: camel, garment: "cream blouse, denim apron", emblem: apron, accent_job: want}
  hands: {verb: holds, object: "price tag", height: chest, facing: flat-to-lens}
  background: ["jar shelf she stocked", "till she owns", "price list she wrote"]
  empty_space: filled
  exclusions: ["no other people", "no readable text or logos", "no bright object behind her head"]
  identity_source: characters/yusra/yusra-ref-face.jpg
  gate: [G1, G2, G3, G4, G5]
```

The renderer builds its `image.edit` prompt from this block with
`build_prompt.py`, which also prints the gate checklist. Nothing about the face
is ever written into the prompt from description: the source is always her crop
(see `characters/yusra/CHARACTER.md`).

## 5. Gates — checkable, not advisory

| Gate | Check | Fail action |
|---|---|---|
| G1 object readable | downscale to 390 px wide; object still identifiable | re-render larger/closer |
| G2 one accent | count distinct hues excluding skin, hair-free hijab and background neutrals; must be ≤ 2 | re-render with one |
| G3 nobody else | no second person, face, or figure anywhere in frame | re-render |
| G4 hands have a verb | the hand is holding, showing, pointing, writing or lifting; empty palms only if the beat is declared as empty | re-render |
| G5 identity | face matches `yusra-ref-face.jpg` at face-crop zoom | re-render |
| G6 place continuity | one location family per episode; a second family only if the script changes room | block, escalate |
| G7 no borrowed objects | every background element answers "she owns this because ..." | remove element |

G1 and G5 are the two that fail most often, and both are cheap to check before
anything is sent.

## 6. Bounded hill-climb contract

Per the repo's rule (`skills/bounded-hill-climbing/SKILL.md`), this skill runs a
micro tournament per hook frame and nothing larger:

- **Candidates:** 3, all from the same crop, differing in one lever each (object
  size, hand height, background density).
- **Frozen objective:** G1, G3, G5 must pass; then pick the frame where the
  object reads at 390 px with the smallest object.
- **Screening:** cheap, at 390 px, before any full-size review.
- **Refinement:** one round, one lever. No second round without a measured gain.
- **Stop:** on a pass, or on two no-gain rounds.
- **Ledger:** append the round to `docs/hill-climb-ledger.md`.

## 7. What this skill does not do

It does not write the hook's words (`docs/HOOK-PIXELS.md` and
`skills/hook-taxonomy-mandatory/SKILL.md` own those), it does not choose the
voice, and it does not generate a new identity. It also does not licence
stock plates: licensing stays with `02-sets`, and an unlicensed plate is a block
there, not a design choice here.

## 8. Sourcing honesty

**12 published sources, 15 named practitioners, all listed with URLs in
`SOURCES.md`** (18 evidence rows, because one designer can carry two rules). Seven costume designers (Ruth E. Carter, Jenny Beavan, Luis
Sequeira, Mark Bridges, Consolata Boyle, Jacqueline Durran, Bina Daigeler),
three production designers (Jade Healy, Barbara Ling, Jessie Chaffin), three
location managers (John Rakich, Rick Schuler, Gareth Skelding), one film graphic
designer (Annie Atkins), one director (Lee Haven Jones, labelled as a director
where used).

Where this file states something no named practitioner said in a source I could
read, it is marked **judgment** in `SOURCES.md`. The judgment list is short and
deliberately visible, because the owner's rule is that a rule without a source
must not pretend to have one. If he wants fifty, the honest route is fifty
sources over time, added to `SOURCES.md` as they are read, not fifty names now.

## Expression is a field, not a house style (added 2026-12-21)

The first version of this skill carried "warm open smile" in the footer, so every
subject got the same face. On EP014 (subject `objection`, accent job "pressure")
that produced stills beaming through a beat about a customer who will not answer,
and the image route follows the reference photograph's smile more strongly than
it follows a sentence asking for the opposite.

So: every subject in `lookup.json` carries an `expression` line, `build_prompt.py`
prints it into the prompt and into the block, and gate **G8** checks it - the face
matches the subject's line, and a pressure or loss beat never beams. Warm and open
is right for `first_impression` and `training`; it is wrong for `objection`,
`lost_customer`, `margin` and `complaint`.

The reference crop is a smiling photograph. When a beat needs a closed mouth,
say so in the expression line and still expect to cull: on EP014 three of eight
generated stills came back smiling anyway and were dropped from the cut.

## Three layers, never blended (v2, 2026-12-21)

Every line in a block belongs to exactly one layer, and the block says which:

1. **What the episode says** - the script's own evidence. Immutable. A line of
   dialogue, a beat, a named object. Nothing is added here by this skill.
2. **What the director decides visually** - the interpretation: where she stands,
   what she wears, which beat the hook frame opens on. Legitimate, and it must be
   *named as an interpretation* so nobody later reads it as something the script
   said.
3. **What the renderer executes** - the instruction: framing, hand verb, object
   size, expression, exclusions. Testable, and graded by the gates below.

The defect this layer exists to stop: on EP014 the script says "a short voice note
with the words he said himself" and never says she holds a phone. The phone is a
directorial decision. Written into the block as a direction, it is honest; written
into the shot list as if the script said it, it is a quiet invention. When a block
element is an interpretation, mark it `interpretation:` and say what it rests on.

## Expression is physical (v2, 2026-12-21)

Warm, serious, confident and nervous are not instructions. Every subject in
`lookup.json` now carries `expression` as five physical fields: **mouth, eyes,
brows, jaw, intensity**. `build_prompt.py` prints them into the prompt and the
block, and G8 grades against them, not against the reference photograph's smile.
A pressure or loss beat never beams. The reference crop is a smiling photograph,
so a closed-mouth beat will still need culling: on EP014 three of eight generated
stills came back smiling anyway and were dropped.

## Gates carry a failure action (v2, 2026-12-21)

| Gate | Test | Failure action |
|---|---|---|
| G1 object readable | identifiable at 390 px wide | regenerate closer or larger |
| G2 one accent | at most 2 distinct hues, skin and neutrals excluded | regenerate |
| G3 nobody else | no second person, face or figure | **reject** (hard) |
| G4 hands have a verb | holding, showing, pointing, writing or lifting | regenerate |
| G5 identity | matches the reference crop at face-crop zoom | **reject** (hard) |
| G6 place continuity | one location family per episode | block and escalate |
| G7 owned background | every object answers "she owns this because ..." | remove the object |
| G8 expression fits the beat | mouth, eyes, brows, jaw match the subject's block | reject |
| G9 costume continuity | hijab, garment, emblem consistent across the film | regenerate |
| G10 story integrity | no invented claim, promise, statistic, result or visual evidence | **reject** (hard) |

Hard failures never ship. A frame is not approved because it looks good: G3, G5
and G10 are the three that would make the channel lie or lose its face.

These gates are graded by a person or by the measured pack gate
(`edit_qa.py`) on the encoded file. A gate the generating model grades about its
own output is not a gate, which is why this skill does not carry one.

## Getting a frame out of Gemini (owner's route, 2026-12-21)

The owner's own account in the cloud browser can generate a still from this
skill's block, and it is good at expression. Getting the file back is the part
that is easy to get wrong, so the whole loop is written down here.

**The route, in one pass:**

1. Generate in Gemini on his account, with the identity crop uploaded first.
2. On the generated image: `...` menu -> **Share** -> it creates a public link.
3. Read the share page HTML and find the one `lh3.googleusercontent.com/gg/...`
   URL inside it. There is no other https image URL on the page - the `<img>`
   element itself is a `blob:` URL and is useless outside the tab.
4. Fetch that lh3 URL **with `=s0` appended**. Without the suffix you get a
   288x512 thumbnail; with it you get the native file. For EP014 that was
   **756x1344 JPEG, ~205 KB**.
5. **Revoke the link immediately** at `gemini.google.com/sharing`, before doing
   anything else with the file. Then verify from outside: the short link must
   stop serving an image asset.

**Rules that go with it:**

- A share link is **public while it lives**. Create, pull, revoke in one pass.
  Never leave one behind, and never create one without the pull happening in the
  same session.
- Revoking kills the public page at once, but the direct lh3 asset can keep
  resolving from Google's CDN cache for a while. Deleting the chat is the only
  way to kill the asset too.
- **Do not upscale a Gemini frame into a master.** Its native 756x1344 is
  smaller than what our own route produces (941x1672 from a 2K generation).
  Gemini contributes the expression and the wardrobe reading; the production
  still is built on our route.
