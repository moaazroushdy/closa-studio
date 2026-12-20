---
name: closa-sync
description: Closa Sync — مزامنة الكاميرا والصوت والكابشن والحوار (user order 2026-12-17, after v2 feedback «انتقال الكاميرا سريع جدا ويلخبط ومش ماشى مع الفيديو»). MANDATORY at 01-script, 04-shots, 05-sound, 06-edit and 07-qa for every Closa episode, both tiers. Camera transitions land ON dialogue beats, voice gender/age matches the character on screen, captions word-sync, silence respected. Fast rhythm comes from dialogue and edit, never from camera chaos.
---

# Closa Sync — الكاميرا والصوت والكلمة على نفس البيت

User order 2026-12-17, verbatim feedback on the objection v2:
«الفيديو جامد بس انتقال الكاميرا سريع جدا ويلخبط ومش ماشى مع
الفيديو» — the video is strong, but the camera transitions are too
fast, they confuse, and they do not move WITH the video. And:
«اختيار صوت ست لو ست بتتكلم وصوت راجل لو راجل بيتكلم» — a woman
character speaks with a woman's voice, a man with a man's voice.

This skill owns ONE question: **does every cut, camera move, voice,
caption word and sound land on the same beat the story is on?**
It sits beside closa-animation-only (animation, never slides),
closa-layers-character-motion (L0–L4, parallax, rigged motion),
emotional-voice-storytelling (what the voice feels),
egyptian-golden-announcer-voice + arabic-ai-voice-pronunciation
(how Egyptian Arabic must sound), arabic-video-typography +
platform-text-safe-zones (how Arabic text sits), viral-thumbnails
(packaging). It lowers none of them.

## 1. Camera sync — الانتقال على البيت، مش في نص الكلمة

1. **A transition lands ON a beat**: speaker change, reaction,
   story state change, or the emphasis word. Never mid-word,
   never mid-sentence without a declared reaction reason.
2. **Shot-length floors** (hard): dialogue shot **≥2.0s**,
   reaction shot **≥1.2s**, hook/freeze shot ≥1.0s. A shot under
   its floor is a gate FAIL, not a style choice.
3. **Whip/punch-in rationing**: max **1 whip per beat**, **no whip
   chains** (two whips within 3s = FAIL), max 3 whips per 30s.
   Punch-in zoom ≤1.18× per shot; slow push 1.00→1.08 is the
   default dialogue move.
4. **Direction matches the action**: camera moves toward the
   speaker's eyeline/action, never against it; screen direction
   of the two speakers stays consistent (180° line) so the muted
   viewer always knows who is where.
5. **Settle after every move**: the last ≥40% of a shot is a
   readable hold on faces/hands. A move that never settles is
   chaos, however fast the rhythm target is.
6. **Fast rhythm ≠ fast camera.** Speed comes from tight dialogue,
   short lines, beat-synced cuts and music. Camera serves the
   line; it never races ahead of it.
7. **Confusion test** (gate): muted, at every second the viewer
   can answer: who is speaking, where are we, what just changed.
   One "مش عارف" = rework the shot list.

## 2. Voice casting sync — الصوت على قد الشخصية

1. **Gender match is a gate**: woman character = woman voice,
   man character = man voice, narrator a third distinct voice.
   One TTS voice for all roles = FAIL when dialogue exists.
2. **Age/tone match the character bible** (Mariam/Lina look, age,
   wardrobe, voice are one lock). Voice cast is declared in
   01-script and read by 05-sound; drift = stop and report.
3. **Never pitch-shift to fake gender/age.** Cast a real voice
   (e.g. Egyptian neural voices: female ar-EG-SalmaNeural, male
   ar-EG-ShakirNeural, or the Flow native-dialogue lane).
4. **Egyptian dialect as spoken**, selective tashkeel only,
   numbers separated, one emphasis word per sentence, pause
   before the verdict/brand, pitch falls at the close
   (egyptian-golden-announcer-voice).
5. **Emotion arc per line** (emotional-voice-storytelling):
   inner state, breath, pace, volume written per beat before
   synthesis; fast rhythm = tight lines, not rushed mush.
6. **Hardest-line audition first**, then full take,
   **transcribe-back** check, full listening QC.
   **Garbled Arabic = veto**, regardless of any score.
7. Dialogue pace target: lines land with ≤0.35s dead air between
   exchanges except declared silence beats (see §4).

## 3. Caption sync — كل كلمة بتتقال بتتكتب في وقتها

1. Every spoken word is captioned, **word-by-word in sync** with
   the voice; current word gold, rest white.
2. Arabic shaped **by words only** (never split letters), no
   tofu, no Latin/digit glyphs leaking into Arabic captions.
3. Safe zone always: x120–888, y288–1248; captions y990–1240.
4. Caption chunk ≤4 words; emphasis word never orphaned on a
   line break away from its phrase.
5. **Silence = no caption**, with visible tension instead
   (counter, clock, held reaction) — never a frozen slide.

## 4. Lip / dialogue sync — مين بيتكلم ومين بيرد

1. The speaker is on screen while speaking, OR the shot is a
   declared reaction (written in the shot list with its reason).
2. Never voice of character A over the face of B undeclared.
3. Directed tier (Mariam): lip-sync lane required for a final
   directed episode ("she has to talk"); generated-still +
   camera-move builds are labelled honestly as such, never
   passed off as lip-sync.
4. Reaction lands within 0.3s after the line that causes it.
5. Silence beats are acted: breathing, eyeline shift, counter —
   motion reset still ≤3s, longest still ≤3s.

## 5. Music / SFX sync

1. Beat sits UNDER the voice (ducked), never competing with
   consonants; loudness −14 LUFS integrated, true peak ≤−1.5dB.
2. Whoosh ONLY on a real transition that passed §1 rationing.
3. Silence beats: music drops out, ticks/tension only.
4. Counter/pop SFX land on the visual pop frame, ±1 frame.

## 6. Everything Moaaz taught Closa — compiled standing rules

- **Animation only**, every Closa video, frame 0 to last frame;
  motion/state change ~every 2s; longest still ≤3s; no slides,
  no talking-head-only, no text-card-only.
- **Directed Closa = generated cinematic images, NOT stickman.**
  Professional, attractive, consistent characters (character
  bible lock word-for-word); crude code-drawn stand-ins are
  never presented as final.
- **Layers L0–L4 + parallax**; rigged/articulated movement with
  anticipation → action → follow-through landing ON the beat.
- **Closa fingerprint leads every frame**: gold C + ascending
  arrow, 60% deep black / 30% gold / 10% red-amber accent max.
- **Fast dialogue rhythm, readable picture** (this skill): speed
  in words and cuts, calm synced camera.
- **Hook in frame 0** (≤1.5–3s), story readable muted, loop
  ending back to the hook.
- **Title = the psychology promise** people search for
  («سيكولوجية تخلي العميل يقول أيوه»), counted characters;
  thumbnail hook 0–4 words, zero title duplication
  («مش رافض.. خايف!»); frame 0 hook ≠ title ≠ thumbnail text.
- **Arabic quality is a veto**: garbled pronunciation or broken
  Arabic text rejects the video regardless of score. Natural
  voice, no pitch-shift, no synthetic CTA end-card voice.
- **Ethical sales**: certainty earned with true proof
  (product/seller/company 10/10), objection looping to the real
  reason, no pressure, no fake scarcity, a clear no is respected.
- **Publish package always**: counted title options, description,
  hashtags, pinned-comment question, AI disclosure where
  generation was used. Nothing publishes without his judgement.
- **Never claim done** without QC frame strip inspected +
  listening check; state blockers/approvals FIRST, exact flaw
  named plainly, counts and links as proof.

## 7. QC gate — closa-sync (all must pass)

- [ ] Every cut on a beat/speaker change/reaction; zero mid-word cuts
- [ ] Dialogue shots ≥2.0s, reactions ≥1.2s (shot list timed)
- [ ] Whips ≤3 per 30s, no two within 3s, zoom ≤1.18×/shot
- [ ] Settle hold ≥40% of each shot; faces readable at 168px
- [ ] Voice gender/age = character on screen, narrator distinct
- [ ] Hardest line auditioned, transcribe-back done, Arabic clean
- [ ] Captions word-sync, gold current word, safe zone, no tofu
- [ ] Silence beat: no caption, visible tension, music out
- [ ] Speaker on screen or declared reaction; lip-sync lane honest
- [ ] Muted confusion test passed; story readable muted
- [ ] Frame strip inspected; loudness measured on delivered file

Gate keys: `closa.sync_required=true`,
`closa.min_dialogue_shot_s=2.0`, `closa.min_reaction_shot_s=1.2`,
`closa.max_whips_per_30s=3`, `closa.voice_gender_match=true`,
`closa.caption_word_sync=true`.

<!-- bounded-hill-climbing:v1 -->
## Bounded Hill-Climb Contract

Core mechanics: [skills/bounded-hill-climbing/SKILL.md](../../../skills/bounded-hill-climbing/SKILL.md). Apply them to **closa-sync** — Closa Sync — مزامنة الكاميرا والصوت والكابشن والحوار user order 2026-12-17, after v2 feedback «انتقال الكاميرا سريع جدا ويلخبط ومش ماشى مع الفيديو». MANDATORY at 01-script, 04-shots, 05-sound, 06-edit and 07-qa for every
- **Candidates:** generate diverse edit/transition candidates differing by cut point, motion direction, sound bridge, rhythm, and information reveal; screen cheaply before expensive production/judging.
- **Objective (frozen before scoring):** comprehension 25, retention/state change 25, continuity 20, emotion 15, technical cleanliness 15.
- **Hard gates:** no still/dead gap beyond format limit; cuts on meaning/beat; no confusing camera chaos; captions/audio stay synced.
- **Evidence:** frame strip around cuts, motion QA, loudness/sync checks, muted and sound-on review; proposer and judge stay separate where feasible, with blind randomised pairwise finalists for subjective choices.
- **Budget:** micro = 3 candidates, beam 2, 1 refinement + 1 final round; standard = 5–8 screened to beam 3, max 2 refinement rounds here + max 3 final-whole rounds; deep only by explicit owner order with a written cap.
- **Refinement:** keep a diverse beam/Pareto set, change one lever at a time (declare coupled surfaces), accept only improvement above evaluator noise with no hard-gate/guardrail regression, and revert losers.
- **Stop:** target reached, 2 no-keep rounds, marginal gain inside noise/below threshold, evaluator disagreement dominates, or time/cost/render cap reached; one bounded bold jump only if budget remains.
- **Final whole:** watch the full sequence for rhythm, fatigue, and payoff timing; then run the repo final-whole climb before ship/publish.
- **Ledger:** record candidate, lever, evidence, score, gates, cost, keep/revert/beam decision, and next hypothesis in the repo hill-climb ledger.
- **Viral Front Gate:** before production, this skill inherits Stage 0 seed/persona, demand, one promise, packaging/opening, retention, share/save, emotion, and score/gate; no script/render before pass or logged owner override.

<!-- incomplete-list-open-loop:v1 -->
## Incomplete-List Open Loop (owner order 2026-12-19)
Where a list/table/checklist genuinely fits, consider the empty-table
retention pattern (`skills/incomplete-list-open-loop/SKILL.md`): Frame 0
shows a titled incomplete table/list/scale with named rows, muted-readable
(topic + stakes + open question in 2s, presentation-opening and
process-first compatible); rows fill one by one on beats, strongest/verdict
row last, completed table held at the end. Adaptation here: verdict/evidence table fills on story beats; strongest row last.
Declare row count + fill times in the brief/plan; every promised row paid
off, no fake/padded rows, safe-zone/168px readability, SFX or deliberate
silence per row fill. Bounded hill-climb tournament on list title, row
order, fill timing; measure stayed/VVSA, APV/completion, rewatch, share/save
vs comparable work, one variable per test. Evidence: Logan Forsyth breakdown
(8.3M -> 43.9M creator-reported repost example, not controlled proof).

<!-- hook-taxonomy-mandatory:v1 -->
## Hooks Mandatory (owner order 2026-12-20)
Every video/output here MUST pass the hook gate
(`skills/hook-taxonomy-mandatory/SKILL.md`, 36 hook types:
anticipation, fake-out, danger, curiosity gap, incomplete list,
process-first, before/after, impossible number, villain, confession,
wrong-answer, countdown, comparison, shock, question, pattern
interrupt, audio/text hooks, and more). No script/render without
declared hook: types, source scene, Frame 0, 0-4 word text, first
line, first sound, open question, stakes, partial/full payoff times.
STORY LAW: open at the MOST EXCITING scene (cold open / in medias
res), withhold its outcome, then rewind/continue and return to that
scene for payoff; never setup/greeting/logo/title/definition first.
Muted 2s: topic+stakes+question. Hill-climb 5-8 hook TYPES -> beam 3
-> blind pairwise; partial payoff ~25%, re-hook 40-60%, full payoff +
callback. Adaptation here: most-exciting-scene cold open for stories; anticipation/fake-out/danger where they fit; wisdom/verdict as payoff. Truth/Arabic veto;
measure VVSA/stayed + APV/completion, predicted vs realised logged.
Evidence: Sam Foundation reel anticipation/fake-out/danger (creator
claim, lead-magnet engagement, not proof); no hook guarantees virality.
