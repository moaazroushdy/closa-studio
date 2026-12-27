# ACE Music Production — إنتاج أغاني ACE بأقوى برومبتات الصوت

Owner order 2026-12-27. Tool: ACE Music V1 Flash (fork moaazroushdy/ACE-Music-V1-Flash), code Apache-2.0, weights Community License — commercial free under $500K annual revenue, licence check before monetised release. 48kHz stereo, up to 10min, 30 languages, min 8GB VRAM INT4, Colab T4 supported.

## Hard laws (owner, above tool)
- Music ONLY when owner explicitly orders it for that film; never default bed under videos.
- NEVER music with/under Quran recitation; Alafasy recitation untouched; no generated singing of Quran text.
- Arabic pronunciation veto: garbled Egyptian = reject regardless of melody. Owner ear is final gate.
- Original lyrics only; no imitating named living singers; no copyrighted lyrics/melodies.

## Pipeline (best output)
1. **Brief**: purpose, audience persona, emotion arc (emotional-voice-storytelling: one feeling per section, peak timestamp), hook line first (hook-taxonomy: curiosity/contrast in line 1).
2. **Lyrics (Egyptian) + TASHKEEL GATE (mandatory, owner rejection 2026-12-27 «التشكيل مش عجبني خالص»)**: NO Arabic generation without `arabic-tashkeel-for-ace` (in ACE fork `skills/arabic-tashkeel-for-ace/`): FULL diacritization of every sung letter (singing ≠ speech; selective tashkeel is for dialogue/TTS only), Egyptian colloquial qaf written as hamza (ئ) except religious/fusha words with explicit qaf, ة = هاء ساكنة, sukun pause at line ends, shadda with its vowel, one breath per line 3-6 words, chorus repeated verbatim with identical tashkeel, numbers spelled as sung, no ellipsis. Lint before generation: `tashkeel_ace_lint.py lyrics.txt` must PASS (≥95% diacritized). Dual script: fully-diacritized for model, clean spelling for captions.
3. **Style prompt formula**: `genre + vocal type/age/emotion + 2-3 instruments + mood + tempo bpm + production (warm/live/clean)`. One genre, no contradictions. Golden-announcer control for spoken intros: authority, pauses, pitch falls at close.
4. **ABC first when control matters**: `--abc` write score, edit melody/chords/transpose for voice range, then generate.
5. **Generate tournament (bounded hill-climbing)**: 3 seeds same prompt → blind listen score (pronunciation, emotion, hook, mix) → refine ONE lever (lyrics OR style OR seed) → max 2 rounds. `acemusic retake --at N` / `replace --from --to` fix sections instead of full regen.
6. **QC gates**: transcribe-back lyrics check MANDATORY after every generation (Whisper `--language ar`, word-by-word vs intended lyrics; wrong word/dialect drift/swallowed or wrongly-stretched vowel = FAIL → fix that word's tashkeel only or retake section, re-check; owner ear final, garbled Arabic = absolute veto); loudness -14 LUFS / ≤-1.5 dBTP (sound-library-sfx); stems via `acemusic separate` if voice must sit under dialogue (ducking); captions word-sync (captions-artistry) when in video; raw-to-edited layers proof.
7. **Export**: FLAC master + MP3 delivery; licence + prompt + seed logged with file.

## Runbook
- Colab T4: fork `colab/ACE_Music_Colab_T4.ipynb` (GPU check → official installer → generate → listen/download → 3-seed variants).
- Local tiers: 8GB INT4 / 10-20GB INT8 / RTX40 FP8 / RTX50 MXFP8 / Apple MLX 4-bit; ~13GB disk.
- CLI: `acemusic run "STYLE" --lyrics-file lyrics.txt --duration 60 --seed 42 -o song.flac`
