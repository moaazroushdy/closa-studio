# Yusra - manifest

What is committed here, what is not, and where the rest lives.

## Committed in this folder

| File | Bytes | md5 |
|---|---:|---|
| `yusra-ref-face.jpg` | 31472 | `409ad3cc1ef95aee4a4728bcc2311ef2` |
| `yusra-identity-lock.png` | 2728391 | `8c48d8b75fe9ff13296235db911d9071` |
| `yusra-sheet-01-kitchen-market-callcentre.png` | 5556818 | `86d2c615cbd1eff823b5403f22631939` |
| `yusra-sheet-02-pyramids-mall-sea-cafe.png` | 5738300 | `df0cfd650bce2d1f79f653a073a4e72f` |
| `yusra-sheet-03-street-office-event.png` | 3963585 | `a4a9b7c154522e502d955ac741793c44` |

`yusra-ref-face.jpg` is the identity itself: 220x300, cut at native resolution
from the hero panel of the client's catalogue card, her face and hijab wrap, no
text. Every frame of the 42 was made by editing this file, and every future
frame starts from it. It is committed because the pipeline lane cannot cut a
clean face out of a montage.

The three sheets are 9:16 contact sheets built for phone reading. They are
committed as the fixed / may-change / fails panels and as the 42-shot proof that
one crop carries 42 frames.

## Not committed - the 42 individual frames

The 42 frames exist as individual 9:16 stills in the production workspace, not
in this repo. The repo's media rule applies to them: stage manifests carry the
file path, size and md5, and the bytes stay out of git. The shot IDs below are
the index; a production that uses one names the ID in its beat list.

**Sheet 01 - kitchen, market, call centre (15)**

| ID | Setting | Beat |
|---|---|---|
| K1 | kitchen | chopping vegetables, salad bowl, wooden spoon |
| K2 | kitchen | tasting from a spoon at the stove |
| K3 | kitchen | holding a spice jar, pointing at it |
| K4 | kitchen | cutting parsley on a board |
| K5 | kitchen | looking back over her shoulder, fridge open behind |
| M1 | market | holding an orange up |
| M2 | market | handing over money at a stall |
| M3 | market | carrying a bag of vegetables |
| M4 | market | pointing at a price, spice stall behind |
| M5 | market | holding a glass of tea |
| C1 | call centre | headset on, hand raised, explaining |
| C2 | call centre | headset on, pointing at the screen |
| C3 | call centre | headset on, thumbs up |
| C4 | call centre | headset on, pen in hand, whiteboard behind |
| C5 | call centre | headset on, hand out, mid-explanation |

**Sheet 02 - pyramids, mall, sea, cafe (16)**

| ID | Setting | Beat |
|---|---|---|
| PY1 | pyramids | camera in hand |
| PY2 | pyramids | pointing ahead at the site |
| PY3 | pyramids | sitting on a bag, phone in hand |
| PY4 | pyramids | sunglasses pushed up, hand raised to shade |
| ML1 | mall | shopping bags in both hands |
| ML2 | mall | phone up in front of a shop window |
| ML3 | mall | walking, looking back over her shoulder |
| ML4 | mall | holding a shoebox |
| SE1 | sea | hand shading her eyes, looking out |
| SE2 | sea | pointing out over the water |
| SE3 | sea | drink in hand, beach chair behind |
| SE4 | sea | walking on the sand |
| CF1 | cafe | glass of juice in hand |
| CF2 | cafe | cup of coffee, chin resting on her hand |
| CF3 | cafe | talking across the table, hands out |
| CF4 | cafe | phone in hand at the counter |

**Sheet 03 - street, office, event (11)**

| ID | Setting | Beat |
|---|---|---|
| ST1 | street | sunglasses on the hijab, coat, hand out |
| ST2 | street | coffee cup in hand, crossing |
| ST3 | street | pointing up at a sign |
| ST4 | street | looking back, hands up mid-laugh |
| OF1 | office | at the laptop, explaining |
| OF2 | office | both hands open, making a point |
| OF3 | office | pointing at the laptop screen |
| OF4 | office | file held against her chest |
| EV1 | event | evening lights, black embellished hijab |
| EV2 | event | glass in hand, warm bokeh behind |
| EV3 | event | holding a microphone, stage lights |

Total: 15 + 16 + 11 = 42.

## The hook frame is not in this library

The library is body shots. The first frame of every episode is generated per
episode: Yusra holding or doing the thing the episode is about, in a setting
that follows the subject. See the hook frame rule in `CHARACTER.md`, and build
it with `skills/closa-story-craft/` (subject plus object in, block and
`image.edit` prompt out).

## Provenance

The four sheets were produced from one face crop as edits of that crop, per the
identity rule in `CHARACTER.md`. They were supplied by the director's office on
20 Dec 2026 and committed unmodified; the md5s above are of the exact bytes
committed.
