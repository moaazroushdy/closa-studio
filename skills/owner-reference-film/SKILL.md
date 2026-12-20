---
name: owner-reference-film
description: The owner's own published Closa film as the format bar for character films — two characters in a sales scene, Arabic skill cards, percentages that land on the words, ~50s, voiced, no music. Use whenever a Closa character film is requested at "the new standard", and as the reference any new format is measured against.
---

# Owner Reference Film — the bar the owner set himself

Standing order 2026-12-20 (owner, after rejecting single-character 24s
scoreboard films as "a step, not the level"): every new Closa character film is
built on the shape of the film the owner published himself.

**Reference:** «5 مهارات أساسية تخلي العميل يشتري منك بنفسه» — 0:50, portrait 9:16,
https://www.youtube.com/watch?v=lXRE0rWaMMw (published 2026-12-20 16:39).
Frames analysed from the YouTube storyboard (51 frames, 1s apart) stored beside
this file: `reference-storyboard.png`.

## What the film actually is (decoded from the frames)

- **Two real characters in one sales scene, not one presenter.** A woman in a
  light-blue hijab seated across a desk from a bearded man in a dark shirt.
  They talk to each other; the camera stays on the two-shot. No talking head
  addressing the lens.
- **One continuous set** (warm office, desk, laptop, boxes on the desk). The
  scene holds; the information changes on top of it.
- **Persistent corner brand label** top-left for the whole film.
- **Skill badge top-right that counts up** — «المهارة ١» … «المهارة ٥» — one
  skill per ~10s block. The badge is the chapter marker.
- **Bottom Arabic subtitle line with one highlighted keyword** (العميل /
  المشكلة / السعر / الاعتراض). The highlight moves the eye to the word that
  carries the lesson.
- **Skill cards on the screen in Arabic**, phrased as instructions to the rep
  («تالت مهارة: وريه الدليل قدم عينه»), plus percentage proof cards
  («إثبات الدليل ٧٥٪», «حل الاعتراض ٨٩٪») and comparison cards
  («قارن السعر بتكلفة المشكلة»).
- **Numbers land on the spoken words**, as cards in the scene — there is no
  scoreboard strip and no counter row at the bottom.
- **Ending cards** over the same scene: «آخر مهارة: هات التمن» / «أقوى مهارة»,
  i.e. the film closes on the strongest skill and a call.
- **Duration ~50s**, voiced Arabic, no music.

## الهوك — بند إجباري قبل أي سكربت (أمر صاحب الحساب، 20 ديسمبر 2026)

كل هوك في هذا الفورمات لازم يجاوب على تلات أسئلة قبل ما يتكتب. هوك مش
مجاوب على التلاتة = مرفوض، ومفيش سكربت ولا رندر:

1. **بتكلم مين بالظبط؟** شريحة واحدة بقيودها — «راجل فوق الخمسين ووقته
   ضيق»، مش «أي حد».
2. **هيستفيد إيه؟** الفايدة في أول جملة، مش بعدها.
3. **ليه يثق فيك؟** دليل أو خبرة محددة.

«البيع مش حظ» مرفوض: عام، مفيش فيه مين، ومفيش فيه ليه يثق. الهوك المعتمد
يتكتب في إعلان الهوك في البريف (00-brief) بحقول التصنيف الكاملة
(`hook: {types, segment, gain_in_first_line, trust, source_scene, frame0_visual,
onscreen_text_0_4_words, first_line, first_sound, open_question, stakes,
partial_payoff_at, full_payoff_at, rehook_at}`) — راجع
`skills/hook-taxonomy-mandatory/SKILL.md` للتصنيف والقانون الكامل، و
`00-brief/EP014-brief.md` لمثالين مجاوبين على التلاتة.

## Hard rules that follow from it

1. Two characters minimum, in a scene, facing each other. A single character
   talking to camera is not this format.
2. 45–55s. A 24s film is a different product.
3. The bottom scoreboard strip (DAYS / SESSIONS / RESULTS) is **not** part of
   this format. Numbers appear as in-scene cards tied to the line being spoken.
4. Every number on screen is spoken at the moment it appears.
5. Arabic cards, Arabic subtitles, Arabic voice. English on screen only where
   it is a brand mark.
6. No music. Voice only.
7. The set and the two-shot stay stable; change the information, not the scene.

## Timing map (target, 50s)

| time | what is on screen |
|---|---|
| 0.0–2.0 | two-shot establishes, corner brand, first skill badge appears |
| 2.0–10 | skill 1 spoken + bottom subtitle, one keyword highlighted |
| 10–20 | skill 2, one card with the instruction, one number card |
| 20–30 | skill 3, proof card with percentage |
| 30–40 | skill 4, comparison card |
| 40–48 | skill 5 (strongest), number lands |
| 48–50 | closing card + call |

## Production route in this repo

- Scene plates: image-to-video clips of the two characters in the fixed set
  (Kling 4.0 Flash, 5s, adaptive 9:16, first-frame reference). Generate one
  clip per skill beat so the motion differs between sections; never loop one
  clip for the whole film.
- Overlay: `film_build.py`-style PIL compositor at 1080x1920/30fps — corner
  brand, skill badge, bottom subtitle with keyword highlight, in-scene cards.
  Watermark bands from the generator are cropped out before the overlay.
- Voice: one Arabic VO pass, split on natural silences, each segment placed on
  its skill block; the closing line lands on the closing card.
- QC: watch the whole film muted first (must read as a two-person scene with
  changing cards), then with voice (every card spoken, nothing on a face).

## Glyph gate (mandatory, before export)

Every rendered font must be checked against every character in the copy
*before* the frames are built, not after:

- No symbols in on-screen Arabic: `:` `-` `—` `=` `/` are replaced with
  Arabic words («يعني»، «مش»، ...). A missing glyph renders as an empty box
  (▯) and the owner rejects the film for it.
- The pipeline runs a pre-flight that reads the font's own cmap and walks every
  text field of the film config; if any character is not in the font it stops
  the build and names the field, character and string (`GLYPH GATE`).
- Reference implementation: `filmcheck.py` (fontTools cmap scan over the config
  dict) called at the top of `film_build.py`/`filmD.py` before any PNG is drawn.
- A film is not sent until the gate passes *and* a rendered frame containing
  each card has been inspected as pixels.

## Anti-patterns (all rejected by the owner)

- A still image with animated numbers.
- One character narrating to camera.
- A scoreboard strip carrying the numbers.
- One 5s clip looped 4–5 times as the whole film.
- Music bed.
- Any symbol in an on-screen Arabic card (box glyph).
