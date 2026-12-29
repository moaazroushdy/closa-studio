# 04-shots - how it is framed and cut into beats

**Artifacts:** `EP0NN-beats.md` (the shot list), and the frame manifest for QA.

## It must contain

Per beat: time in and out in frames, the source (bank clip, stock plate, generated still, generated clip), the action, the framing, the camera move, and the caption line it carries.

Plus one line per beat that says why this shot sits here. A beat without an edit reason is a clip that happened to be next.

Plus the QA frame times: the strip the gate reads (for a 30 s episode, 0/5/10/15/20/25 s or the shot midpoints).

## What the next stage needs from it

Sound needs the beat boundaries. The editor needs the timeline. QA needs the frame times and the frame manifest.

## Signed, not draft

Signed when every beat maps to a script line, no two consecutive beats share the same setup and framing (that is the jump cut he complained about), the caption safe box is respected, the QA frame times are named, and the beat lengths sum to the target duration in whole frames.

## Blocked

A beat the material cannot carry is recorded here before it is rendered. Say what exists, what it can reach, and what it cannot.

## Closa Sync (2026-12-17, mandatory)
`skills/closa-sync/SKILL.md` — camera transitions land ON dialogue
beats/speaker changes, never mid-word; dialogue shot >=2.0s,
reaction >=1.2s; whips <=3 per 30s, no whip chains; settle hold
>=40% of each shot. Fast rhythm from dialogue/edit, not camera
chaos (user feedback on objection v2: transitions too fast and
confusing). No shot list is signed without the sync timing table.

<!-- kienobi-content-system:v1 -->
## Kienobi duty — 04-shots (owner order 2026-12-26)
Hook stacking + `opening_move:`; B-roll bank coverage Wide/Medium/Tight with declared jobs; intentional B-roll guides attention (S5). Load `../skills/kienobi-content-system/SKILL.md`. Never lowers Arabic veto, music-only-when-ordered, safe zones, beauty gate.


<!-- abdulrhman-cinematic-system -->
## AbdUlrh Man Cinematic System (2026-12-26)
Skill: `skills/abdulrhman-cinematic-system/SKILL.md`. Routed here: Presenter/ads/images §5, B-roll §5.23, clothing AI §5.24, lip-sync §3.15. Owner laws win conflicts; measure one variable 24/48h.

<!-- closa-motion-explainer:v1 -->
## Closa Motion Explainer — مستوى Bardy (owner 2026-12-29)
Mandatory: load `skills/closa-motion-explainer/SKILL.md`. NO static image scenes:
continuous motion every scene, still >1.0s = QC FAIL, motion-strip frame-diff proof.
Grammar: vanity-hook contrast -> dialogue dashboard -> mechanism chain -> leak ->
comparison bars -> rule-of-3 checklist -> single CTA. Real-example animated numbers
on every claim. Components only from `tools/motion_explainer/render.py`.
