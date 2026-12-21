# Text zones for 1080x1920 - the channel's measured box, not a derivation

**These numbers come from the gate, not from a derivation.** `edit_qa.py` (sha256
9416b95f...) carries `MEASURED_SAFE = (48, 288, 888, 1248)`: the channel box this pipeline is
actually judged against is x 48-888, y 288-1248 - a 840x960 stage inside a 1080x1920 frame.

The earlier version of this file derived the zones from Skill 10's landscape rules at a 5% safe
margin and put the caption at y 1360-1600. That file contradicted the gate, which is worse than
having no zones file: every layout looks correct until the gate disagrees, and then the fail reads
as a rendering bug instead of a specification bug. It is kept only as history. Do not lay out to it.

| Zone | x | y | Rules |
|---|---|---|---|
| Channel box | 48-888 | 288-1248 | every text block and label lives inside this |
| Title / badge | 48-888 | 288-430 | one or two lines, RTL |
| Face band | - | ~470-800 | **no text** - the gate fails text over the head band and over the mouth |
| Stage | 48-888 | 800-1050 | overlay events; one legible element at a time where possible |
| Caption | 48-888 | 1050-1248 | gate floor 78 px, two lines max, scrim at text width + padding |
| Outside the box | - | 0-288, 1248-1920 | nothing critical: the platform draws its own UI there |

## The budget that does not fit

960 px of box against ~320 px of face band, ~330 px for a legible overlay event and ~190 px for a
caption at the 78 px floor. It does not fit without stacking the caption over her chest and the
overlays over her mouth - which the gate then fails. The way out is to **reframe the plate** so her
face sits in the top third: a crop of the native plate, never an upscale, which frees y 800-1248
for the stage and the caption together.

## Checks before render
- no text block outside 48-888 / 288-1248;
- nothing in the face band;
- caption at or above 78 px, two lines max;
- the gate is the authority. If this file and the gate disagree, the gate is right.
