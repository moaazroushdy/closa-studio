# سر الإشراق — where the channel's contract and pipeline live

Owner order 2026-12-21: the dawah channel gets its own pipeline, and it is put on Closa studio too.

**This repo does not hold a copy.** The contract, the 13-stage pipeline, the gate and the 24 rules
live in one place, and this page is the pointer to it:

- **Repo:** `moaazroushdy/studio-stick-man-wow`
- **Contract:** `skills/sir-al-ishraq/SKILL.md` (282 lines) - the four vetoes, each stage's owner,
  which repo it comes from, what was taken and what changed.
- **Pipeline:** `workflows/sir-al-ishraq-pipeline/pipeline.json` - 13 stages IS-0..IS-12, 13 gates.
- **Gate:** `workflows/sir-al-ishraq-pipeline/ishraq_gate.py`; the definition is in
  `workflows/sir-al-ishraq-pipeline/GATES.md`.
- **Checker:** `python3 workflows/studio-pipeline/check_pipeline.py --pipeline workflows/sir-al-ishraq-pipeline/pipeline.json`
  -> PASS, 13 stages, 13 gates. CI runs it on every push.
- **Rules:** 24 `ishraq.*` rules in `skills/gate_rules.src.json`.

## Why a pointer and not a copy

Two reasons, both about this repo's own shape:

1. **Nothing here could run it.** closa-studio has no `workflows/` directory, no `check_pipeline.py`,
   no `build/regen.py` and no `rules.json`. A copied `pipeline.json` would be a second definition
   that no check in this repo validates - the first edit here and the two copies disagree.
2. **The contract references files this repo does not have:** `skills/quran-and-hadith/`,
   `skills/search-demand/`, `skills/rules.json`, and the pipeline templates. A copy would ship
   dangling paths, and a dangling path in a contract reads as if the thing exists.

The owner's order is met by the thing being findable from here, not by a second copy of it. If the
dawah channel ever needs to run from this repo, the move is to bring the whole pipeline and its
checker over as one unit - not the JSON alone.

## The four vetoes, in one line each

The full text is in the contract; this is so nobody has to open another repo to know what the
channel refuses:

1. **The verse is the mushaf text**, character for character (`==`, no normalising, no approximating),
   and the recitation is Alafasy from a sha256-verified file. No credit line without the audio.
2. **No sung voice under recitation.**
3. **No tofu**: every Arabic line checked against the face it renders in, before the render.
4. **Hijab in every frame that carries a woman.**

## The honest limit

The pipeline is defined and checked; it has **not** been run on a real dawah film yet. Definition is
not evidence. The first film that walks IS-0..IS-12 is what turns this page from a contract into a
record, and until then nothing here claims a film passed it.
