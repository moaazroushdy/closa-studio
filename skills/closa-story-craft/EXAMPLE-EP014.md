# EP014 worked example — how this skill answers for one episode

EP014 has two films. This example is the presenter film, the one Yusra carries.
The brief declares the hook; this skill turns it into the block `02-sets`,
`03-wardrobe` and `04-shots` read, and into the exact prompt the renderer runs.

## What the brief gives

```yaml
episode: EP014
subject: objection          # the customer says "غالي" and walks
object: "rejected form"     # the brief's own words for what her hand holds
hook_line: "العميل اللي بيقول غالي مش بيقولها على السعر — بيقولها على القيمة"
```

Two inputs. Nothing about wardrobe, place or pose. Those are this skill's job.

## What the skill returns

```yaml
story_craft:
  episode: "EP014"
  subject: "objection"
  place:
    family: "shop counter"
    time: "afternoon"
    light: "same window, softer, warmer"
  wardrobe:
    hijab: "burgundy"
    garment: "cream knit"
    emblem: "cream knit"
    accent_job: "pressure"
  hands:
    verb: "holds"
    object: "rejected form"
    height: "chest"
    facing: "three-quarters to lens, thumb on the clause"
  background:
    - "the chair the customer sat in"
    - "the counter edge"
    - "her order book"
  empty_space: "filled"
  exclusions:
    - "no other people"
    - "no readable text, signage or logos"
    - "no brand names"
    - "no bright object directly behind her head"
    - "no second face on a poster or screen"
    - "no hair showing under the hijab band"
    - "no legible contract text"
    - "no customer in frame"
  identity_source: "characters/yusra/yusra-ref-face.jpg"
  gate: [G1, G2, G3, G4, G5, G6, G7]
```

## Why each line is what it is

| Line | Reason | Rule |
|---|---|---|
| place fixed before wardrobe | place, time and light decide mood, silhouette and colour language | A1 (Carter) |
| the counter, not a new room | this beat happens in the seller's own space, the same power as the price beat | A2 (Haven Jones), G6 |
| afternoon, softer light | the scene is the same day after the customer left, so the light moves on | A3 (Rakich) |
| burgundy, not a new colour | pressure is the beat; the episode already spent camel on want | B2 (Sequeira) |
| cream knit, not cream poplin | texture carries pressure inside one colour | B3 (Boyle) |
| the rejected form in her hand | the object is named in the brief, so it is a hero prop | C1 (Atkins) |
| chest height, flat enough to read | the object has to survive a 390 px phone frame | C2 (Atkins), G1 |
| the chair, the counter, the order book | all three are hers; the empty chair carries the loss | D2 (Ling), D3 (Healy) |
| no customer in frame | the customer is the story, not the picture | D1 (Healy), G3 |

## The prompt the renderer runs

Produced by `build_prompt.py --subject objection --object "rejected form"`:

```
Use the woman in the reference image as the character, exactly as she is: same
face shape, same eye shape and spacing, same thick dark brows, same nose, same
wide smile with teeth, same cheek fullness, same skin tone. Do not invent a
face, do not change her age, do not slim or stylise her features.

Wardrobe: a burgundy hijab covering her hair and neck completely with no hair
showing, and her cream knit. The accent colour's job in this beat: pressure. The
emblem garment is the cream knit.

New scene: shop counter, afternoon. Light: same window, softer, warmer.

Hands: she holds the rejected form at chest, three-quarters to lens, thumb on the
clause. One clear verb, the object unmistakable and large enough to read on a
phone.

Behind her: the chair the customer sat in, the counter edge, her order book.
Every one of these is hers. The frame is full behind her.

Not in frame: no other people; no readable text, signage or logos; no brand
names; no bright object directly behind her head; no second face on a poster or
screen; no hair showing under the hijab band; no legible contract text; no
customer in frame.

Framing: vertical 9:16, chest-up, she fills the frame, three-quarter to camera or
facing the lens, mid-sentence or mid-reaction, eyes on the lens, warm open smile.
The setting reads clearly behind her but stays softly blurred so her face is the
sharpest thing in frame. Warm bright light, cheerful warm grade, sharp focus on
the eyes and the object. No text, no watermark, no logos, no other people.
```

## The three candidates, and the pick

Per the hill-climb contract: three candidates from the same crop, one lever each.

| Candidate | Lever | Result |
|---|---|---|
| 1 | object at chest, form turned flat | object reads at 390 px, form edge is a white block with no legible lines |
| 2 | object larger, closer to lens | reads best, but the form crowds her chin |
| 3 | object lower, more background | fails G1 at 390 px |

Pick: candidate 1, unless candidate 2 clears the chin margin on inspection. Log
the round in `docs/hill-climb-ledger.md`.

## What this example deliberately does not do

It does not name the customer, it does not put a person in the empty chair, and
it does not put readable Arabic on the form. The form's illegibility is not a
shortcut: it is G1 plus the no-text exclusion, and it is what keeps the frame
about her face and the fact of the rejection.
