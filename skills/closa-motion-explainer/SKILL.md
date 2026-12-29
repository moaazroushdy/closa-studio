# Closa Motion Explainer — مستوى Bardy (owner order 2026-12-29)

Reference studied: Bardy.studio reel 1189266417020892 (2026-12-28), 5,055 likes / 29 comments at read.
Topic: vanity metrics poison — 500k views, 50k EGP spend, 10k likes, 2 sales, 0.0004% conversion,
120 price messages, slow reply >2 days, comparison 5k views = 20 sales, 3 numbers to check
(conversion rate, real CAC, retention), free 3-day audit CTA. Grammar extracted, content originalised.

## HARD LAW — NO STATIC IMAGES (owner: «الصور الثابتة شكلها وحش جدا»)
- Every scene continuous motion: camera drift/zoom + parallax layers + element animation
  (slide/scale/count-up/bar-grow/morph) + kinetic type. A still frame >1.0s = QC FAIL.
- Motion strip verification mandatory: extract frames every 0.5s, adjacent-frame diff must
  show movement in every pair; report max still-run. Static-image templates are banned;
  only animated components from tools/motion_explainer/ may render explainer scenes.

## Explanation grammar (the Bardy level)
1. HOOK = celebration of a vanity number, immediately undercut by the real number (contrast Frame 0-3s).
2. Two-character dialogue: excited owner (emotion) vs calm analyst (mechanism). Viewer = owner.
3. Every claim gets a REAL-EXAMPLE number on screen, counted up animated: views/spend/likes/sales.
4. Dashboard reveal: the metric nobody looked at, big, red, pulsing.
5. Mechanism chain, one cause per beat: wrong audience -> algorithm poisoned -> CAC triples -> budget burns.
6. Hidden leak beat: messages waiting, clock ticking, buyer leaves to competitor.
7. Comparison split-screen: big-vanity vs small-targeted, bars race.
8. Rule of 3 numbers checklist, each card stamps in with sound.
9. CTA = free audit / send to your media buyer. One keyword, no logo-first, no end-card lecture.

## Motion graphics specs (measured-style, mandatory)
- Canvas 1080x1920, 30fps, scene 4-6s, cut on voice beat, transition wipe/zoom 250ms.
- Palette: deep navy bg #0E1B33, card white, accent yellow #FFC531 (owner), teal #19C2B8 (analyst),
  danger red #FF3B30, success green #22C55E. Gradient bg + moving glow blobs + parallax dots always.
- Type: Noto Kufi Arabic Bold hook 92px pill x140-760 y300-420; numbers 120-160px count-up;
  captions lower-middle x140-760 y990-1240, 1-3 word groups, word pop scale 1.0->1.12, RTL words-only.
- Characters: flat vector, bob 6px/0.8s, arm gestures on emphasis words, blink, eye-line y~640.
- Cards: rounded 36px, slide+overshoot ease-out-back 400ms, shadow, stamp scale for verdicts.
- Bars/charts grow with ease-out cubic 800ms; counter numbers ease-out; red pulse on danger metric.
- SFX every transition/number/stamp (pop, whoosh, cash, alarm tick, stamp) + ducked bed; music only if ordered.
- Voice: Egyptian Arabic dialogue, two distinct voices, analyst calm authority, owner excited;
  selective tashkeel, transcribe-back gate, owner ear final. Captions never cover faces/numbers.

## QC gates (07-qa)
G1 still-run <=1.0s by frame-diff strip. G2 hook contrast readable muted Frame 0.
G3 every claim has animated real-example number. G4 comparison beat present.
G5 rule-of-3 checklist + single CTA. G6 safe zones + Arabic shaping proof frame zoom.
G7 voice intelligible, captions word-synced, loudness -14 LUFS target.

## Components (tools/motion_explainer/render.py)
Scene types: hook_contrast, dialogue_dashboard, mechanism_chain, leak_clock,
comparison_bars, checklist3, cta_audit. Spec JSON in, mp4 out. Reuse, never static slides.

## Reference exact (parent browser study 2026-12-29)
Bardy.studio reel 1189266417020892, 1:27, 5.1K reactions / 38 comments / 250 shares.
2D animated skit, Egyptian Arabic, dark-blue night office, excited marketer Karim (yellow
hoodie) vs calm advisor (teal), large synced Arabic captions, animated laptop dashboards.
Argument: celebration -> reality numbers (500k views / 120 clicks / 2 paid = 0.0004%) ->
objection "brand awareness" answered -> cost 1 algorithm poisoning, lookalikes, CPA 3x ->
cost 2 sales burnout, 118/120 «بكام؟» then silence -> comparison targeted 5k views /
20 clients / 10x ROI -> follow CTA mid -> 3 metrics (paid per 1000, fully-loaded client
cost, repeat purchase) -> share CTA loops back to hook. Closa copies grammar, never script/art.
