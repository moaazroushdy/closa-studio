> **Status: a record of how the tool behaved, not a description of how it is meant to behave.** Everything below was seen in the Google Flow UI on 8 December 2026. A tool that changes silently is worse than one that fails loudly, so do not trust this file on its own: run the first step against the live UI, confirm the panel, the chips and the credit footer still read what this file says they read, and correct this file in the same session if they do not. When the UI and this document disagree, the UI is right.

> **It names a live account, a saved browser profile and a project URL. This file does not leave the crew; if it ever goes outside, those three are redacted first.**

# Flow handover — Mariam beats, next session

Written 8 Dec 2026, 17:40 EET, by the agent that ran T1 and the البيع fix. Everything below is what was actually done and seen today, so a fresh agent does not have to rediscover it.

## State at handover

- Account: moaazconsultant@gmail.com, signed in on cloud browser config-b. Login is saved in that browser profile; no phone prompt needed.
- Flow credits: 0. Refresh daily at about 4:45 PM EET, 50 credits.
- Project: https://flow.google.com/project/0dea3e79-2705-40c5-82d7-78cc93cf7c71 ("Dec 08 - 16:35").
- Seed still in project media: `1-hij2-bd469c97.png` (Mariam, camel tan hijab). Local copy: `/downloads/hij2-bd469c97.png`.
- Voice preset: Autonoe (Female, bright, mid pitch).
- Proven: talking head with lip movement and Arabic speech works; the vocalized-prompt fix produced البيع correctly 3 times out of 3 at 360p.

## Cost arithmetic

- Omni Flash 1.2, 360p: 1 credit per second. 3 s = 3 credits. 720p: 3 per second, 3 s = 9.
- Veo 3.1 Lite: flat 10 credits per generation (4/6/8 s), Ingredients mode is 8 s only.
- Plan for the session: Mariam Character (cost unknown, likely one generation) + 4 beats at 3 credits = 12 + control 3 = 15 plus the Character.

## Steps that worked

1. Acquire a cloud browser lease on `config-b`, open the project URL.
2. Composer chip ("Video · …") opens the settings panel. Set: **Ingredients**, **9:16**, model **Omni 1.2 Flash**, resolution **360p**, outputs **x1**.
3. **Length slider**: it is an `<input type=range>` with min 0, max 7, step 1, and the label shows value + 3, so 3 s = 0. Setting it by clicking is unreliable; set it directly:
   ```js
   const s=document.querySelector('input[type=range]');
   Object.getOwnPropertyDescriptor(HTMLInputElement.prototype,'value').set.call(s,'0');
   s.dispatchEvent(new Event('input',{bubbles:true}));
   s.dispatchEvent(new Event('change',{bubbles:true}));
   ```
   Confirm the panel footer reads **3 credits** and the chip reads **Video · 360p · 3s**.
4. Ingredients: click "Add ingredients to the prompt box" → the media picker opens with tabs All / Images / Videos / Voices / Characters / Avatars / Uploads. Select `1-hij2-bd469c97.png` → **Add to prompt**. Then open the picker again → **Voices** tab → Autonoe → **Add to prompt**.
   - To upload a new file: click **Upload media**; the file input is created dynamically and is not in the accessibility tree. Patch `HTMLInputElement.prototype.click` to append the input to the body and give it `aria-label="Choose Files"`, click Upload media, then `tools cloud_browser upload-file --ref <that ref> --file-path /downloads/<file>`. Wait for the "Uploading …" option to lose its Uploading label (about 15-25 s).
5. Type the prompt with `cloud_browser form-input --ref <prompt textbox> --value-file /downloads/<prompt>.txt`. The box is a contenteditable div; value mode works.
6. Before generating, check three things: chip reads `Video · 360p · 3s`, exactly **two** elements whose text is "Ingredient" (image + voice), and the prompt text is present. Then click the button whose text is **Start generation** (do not click-at a fixed coordinate — the send arrow moves down as the prompt box grows).
7. Generation takes 20-40 s at 360p. Progress shows as a bare percentage in the page text.
8. Downloading: Flow's own "Download media" saves inside the browser, **not** into our workspace. Reliable path: open the newest item under **Videos**, then in the page read the player's signed URL and pull the bytes:
   ```js
   const url = document.querySelector('video').currentSrc;   // https://flow-content.google/video/...
   const buf = new Uint8Array(await (await fetch(url)).arrayBuffer());
   let s=''; for (let i=0;i<buf.length;i+=0x8000) s+=String.fromCharCode.apply(null,buf.subarray(i,i+0x8000));
   window.__b64 = btoa(s); return {bytes: buf.length};
   ```
   Then slice `window.__b64` in 400 000-character chunks into `/tmp/b64.txt` (tools box), `base64 -d` it, and `tools workspace put --path /tmp/clip.mp4`.
9. Verify before reporting: `ffprobe` (expect 360x640, 3.000 s, aac), then extract audio `ffmpeg -i clip.mp4 -ac 1 -ar 16000 clip.wav` and run `tools read --file-path /downloads/clip.wav` — it returns a **transcript**, which is the check the user trusts. Then `silencedetect=noise=-35dB:d=0.12` to report where speech starts and ends. Speech must start at about 0 s; T1's 720p take started at 0.54 s and was unusable as delivered.

## The Mariam Character (do this first)

Vendor-documented steps (support.google.com/flow/answer/16935308). **Not verified in the UI today** — the left nav item "Characters" and a "Characters" tab in the media picker both exist and were seen, but the creation flow itself was not opened.

1. Open the project, left sidebar → **Characters**.
2. If a character already exists, choose **New Character**.
3. Describe her in the prompt box (optional).
4. Upload 1-2 images of her appearance — at minimum `1-hij2-bd469c97.png`. A character needs at least one image.
5. **Generate** — this is the step that may cost credits; check the footer before clicking.
6. Name it **Mariam**.
7. Select a voice → Autonoe → **Add to Character**.
8. Optional character info.
9. In any prompt afterwards, type `@` + the name to reference her (`@Mariam`).

Google's wording on why it matters: the character bundles visual and audio references so "your character's face, clothing, and voice remain strictly consistent across multiple generations without needing to upload the same images every time."

## Prompt block (identical for every beat)

> Photoreal chest-up vertical shot. Mariam, exactly as in the reference still: oval heart-shaped face with a defined jaw, warm tan skin with real texture and pores, hazel-honey eyes, warm amber-brown with a golden catchlight, camel tan hijab worn the Turkish way, a smooth drape over an undercap, no tight wrapping, no exposed neck, the fabric falling over one shoulder in one clean fold, navy blue blazer over a cream high-collar pleated blouse. She stands in a small neighbourhood grocery with jars and produce behind her. Head stays in frame, mouth clearly visible, no turning away from the lens. Natural light, real skin and fabric. No text, no watermark, no logos, no sash, no hair ribbon, no earrings, no visible hair at the front, no extra hands.

Then append the beat line, the Latin transliteration and the voice reference. T1's proven pattern was:

> She says exactly this line in Egyptian Arabic, with every vowel as written: «…» — in Latin letters: …, where BAY rhymes with the English word buy. Voice @Voice: Autonoe.

## The four beats

Each: 360p, 3 s or 4 s, one output, one action only. Add `Voice @Voice: Autonoe.` (or `@Mariam` once the Character exists).

**T2 — 4 s — stem p05 — «الحقيقة إنه مش متردد، هو بيقفل الكلام بأدب»**
Vocalized: «الْحَقِيقَة إِنُّه مِش مُتَرَدِّد، هُوَ بِيقْفِل الْكَلَام بِأَدَب»
Latin: AL-HA-EE-A IN-NU MISH MU-TA-RAD-DID, HU-WA BEE-YIF-FIL EL-KA-LAM BI-A-DAB
Action: one small shrug of one shoulder on "مش متردد", then she holds still.

**T3 — 3 s — stems p06 then p07 — «الرقم مش موعد» / «الموعد هو الوعد»**
Vocalized: «الرَّقَم مِش مَوْعِد» / «الْمَوْعِد هُوَ الْوَعْد»
Latin: ER-RA-AM MISH MAW-ID (sukun on the و, kasra on the ع) / EL-MAW-ID HU-WA EL-WAD
Action: she raises one index finger as she starts and holds it through both lines, small pause between them.

**T4 — 3 s — stem p10 — «اكلمك بكره الصبح ولا بعد الضهر؟»**
Vocalized: «أَكَلْمَك بُكْرَه الصُّبْح وَلَّا بَعْد الضُّهْر؟»
Latin: A-KAL-MAK BUK-RA ES-SOBH WAL-LA BA'D ED-DOHR
Action: she tilts the phone slightly and lifts her eyebrows on the question.

**T5 — 4 s — stem p11 — «وكده كل كلامك يخرج بميعاد ومش هتفضل تستنى»**
Vocalized: «وَكِدَه كُلّ كَلَامَك يِخْرُج بِمِيعَاد وَمِش هَتِفْضَل تِسْتَـنَّى»
Latin: WA-KI-DA KULL KA-LA-MAK YIKH-RUG BI-MEE-AAD WI-MISH HAT-IF-DAL TES-TAN-NA
Action: she lowers the phone to chest height and gives one small nod as she finishes.

Watch-words, from the errors seen so far: البيع must not become البير; موعد must not become ميعاد (in T5 ميعاد is correct); الضهر keeps its ض; تستنى keeps the shadda on the ن.

## Control test (3 credits)

Same character block, same settings, same voice, but the line written plain, no diacritics and no transliteration:

> She says exactly this Arabic line: «أصعب لحظة في البيع مش أول كلام».

If it also comes out as البيع, the vocalization is belt and braces. If it fails, diacritics are mandatory and go into the bible as a rule.

## Reporting each beat

For every beat send: the clip as a file, the transcript from `tools read` on the extracted wav, the measured speech start and end, the credits before and after, and **which take you would ship and why**. Do not send three takes and leave the choice to the parent.
