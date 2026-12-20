# Hook Pixels — الهوك بيفتح سؤال، والباي أوف في الآخر

Owner order 2026-12-20 (Moaaz), in his words: something that keeps people
eager - how is it going to end. Companion law to
`skills/hook-taxonomy-mandatory/SKILL.md` (36 hook types, most-exciting-scene
story law) and `skills/incomplete-list-open-loop/SKILL.md`. Those two say what
a hook is and where to open. This file adds the two things neither makes
checkable: when the answer is allowed to arrive, and how big the hook's words
have to be to exist at all on a phone.

```
stage: cross-cutting
episode: every episode
version: v1
status: spec - not enforced yet (see Status)
owner: director's office
reads: 00-brief hook declaration, 06-edit master
signed_by:
signed_at:
```

## The law

1. **The hook opens a question the viewer cannot answer yet.** Not a topic, not
   a greeting, not a claim - a question with a missing piece the frame does not
   supply.
2. **The payoff is withheld until the end.** The reason to keep watching is
   finding out how it ends. If the answer arrives at second eight, the viewer
   had no reason to stay for seconds nine to thirty.
3. **An open loop closed in the first few seconds is not a hook.** It is an
   introduction with a question mark on it. The loop has to still be open when
   the viewer decides whether to stay.
4. **The question is shown, the answer is hidden.** Muted, in the first two
   seconds, a stranger must be able to read the question. They must not be able
   to read the answer anywhere before the last stretch of the film.
5. **The answer is stated, not implied.** A payoff the viewer has to infer is
   not a payoff. The line that closes the loop says the thing the hook asked
   for, in words, on screen or in the voice, inside the final 15%.
6. **The hook's words are big enough to read.** A perfect open loop in 40 px
   text at 1080 is a blank frame on a phone.

## The three shapes

Each of these opens a question and structurally cannot answer it in the first
two seconds, which is why they work. Any of the 36 hook types can carry them.

| Shape | What the viewer sees | Why the answer is withheld | Closa example |
|---|---|---|---|
| **Incomplete list** | A titled list or table with named rows and empty slots, filling one row at a time | The empty rows are the question: what fills them | «٣ أسباب إن العميل يقول لأ» - two rows named, the third row empty until the close |
| **Stated number, not itemised** | A true count with no breakdown: "4 أخطاء", "٧ حاجات" | The number promises a set; the set arrives at the end | «٤ كلمات بتخسّرك العميل» - the four words land one per beat, last one at the payoff |
| **Named mistake, fix withheld** | The mistake is named plainly; the fix is not | Knowing the mistake is uncomfortable; the fix is the relief | «بتقول السعر غلط» - the correction is the last line, never the second |

The shapes are containers, not licenses to pad: every named row, number and
promise is paid off on screen, exactly as `incomplete-list-open-loop` already
requires. A list that promises three and delivers two fails the payoff check
below, not just the style guide.

## What counts as the answer

The four checks below are only checkable if "the answer" is a written thing, so
the Stage 0 declaration carries it as one line:

```
answer: <the specific thing the hook's question asks for, in one sentence>
```

- **It is the answer** if it is the specific missing piece the hook asked for.
  Hook: «٤ كلمات بتخسّرك العميل». Answer: the four words, named.
- **It is not the answer** if it restates the question, names the topic, or
  gives a partial payoff for a nested loop.

This is the reconciliation with the existing laws, and it has to be said
plainly: the hook taxonomy requires a partial payoff at ~25% and a re-hook at
40-60%. Those pay **nested** loops. They never answer the hook's own question.
The partial payoff that closes the opening loop before 70% of runtime is the
failure HOOK_ANSWER_GIVEN_EARLY names, even when it is a good beat in its own
right.

## The four checks

All four run on the exact master that would publish, and all four read the
declared timings in the brief as their claim, then the master as the evidence.

| Reason code | Fails when | Read from | Threshold |
|---|---|---|---|
| `HOOK_NO_OPEN_LOOP` | no open question on screen or in the first spoken line inside the first 2.0 s | master frames 0-47 at 24 fps, plus the first spoken line | question readable muted **and** present by t = 2.0 s |
| `HOOK_ANSWER_GIVEN_EARLY` | the answer is stated at any point before 70% of runtime | master + transcript + declared `answer` | first statement of the answer at t >= 0.70 x runtime |
| `HOOK_NO_PAYOFF` | the answer is not stated inside the last 15% of runtime | master + transcript + declared `answer` | at least one statement of the answer in [0.85 x runtime, runtime] |
| `HOOK_TEXT_TOO_SMALL` | the hook's on-screen text is under the pixel floor | frames 0-47, cap height of the tallest hook text | >= 78 px cap height in the 1080x1920 master |

Frame arithmetic, so nobody has to guess at it: 24 fps, so 2.0 s is frames
0-47 inclusive (48 frames), 70% of a 30 s master is t = 21.0 s, and its last
15% is t = 25.5 s to 30.0 s. The two timing checks use the master's own
duration, not a nominal one.

## The pixel floor, derived

The number is not a taste call. It comes from the two viewports this channel is
actually watched in.

```
master width                        1080 px
player width on a phone              390 px   the CSS width of the common Shorts/Reels surface
scale                                390 / 1080 = 0.3611
smallest cap height that reads        28 px   on screen, at arm's length
needed in the 1080 master             28 / 0.3611 = 77.5  ->  78 px
78 px inside a 280 px thumbnail       78 x (280 / 1080) = 78 x 0.2593 = 20.2  ->  about 20 px
```

So, written down as the rule:

- **78 px cap height at 1080x1920** is the floor for hook text. That is 28 px
  on a 390 px-wide player, and about 20 px in a 280 px thumbnail.
- Below 78 px the hook text fails `HOOK_TEXT_TOO_SMALL`, whatever it says.
- 78 px is a floor, not a target. A hook line at exactly 78 px is legal and
  unimpressive; the range where a line lands before the viewer has decided to
  look is roughly 90-110 px.

Two honest limits on that number. It is a cap height, not a font size: a font
set at 90 px with a small cap ratio can still fail. And it does not replace the
existing 168 px grid check in `incomplete-list-open-loop` and
`FIRST_TIME_RIGHT_ART` - at a 168 px-wide thumbnail, 78 px text is 12 px and
illegible. The 168 px check is a topic-read check on the whole frame; this is a
size floor on the hook line. Where a hook line has to survive a 168 px grid,
78 px is not enough and that is a known, unresolved gap in this spec, not
something the checks above pretend to cover.

## Status - what is true today

This file is the law and the check specification. It is **not** enforcement.

- The gate script (`edit_qa.py`, run from `07-qa`) does **not** implement these
  four codes yet. That change is owned by another lane and is not made here.
- No episode has been run against these checks, so no episode is claimed to
  pass or fail them. There is no before/after verdict in this file, and none
  should be inferred from it.
- The four reason codes are reserved names so that the gate change, the QA
  verdicts in `07-qa` and the brief template all speak the same vocabulary when
  the enforcement lands.
- Until it lands, the requirement is held by the Stage 0 declaration and by the
  editor's eye, exactly the way the hook frame rule is held today.

## Wiring (not a parked file)

When the gate change lands, these are the joints it plugs into:

1. **Stage 0 brief** - the hook declaration already carries `open_question`,
   `partial_payoff_at` and `full_payoff_at`. This law adds `answer`, and reads
   `full_payoff_at` as the moment the answer must land inside the last 15%.
2. **06-edit** - the master's duration, frame 0-47, and the hook text's cap
   height are all measurable on the file, which is why the checks run there.
3. **07-qa** - a FAIL is named with its code and the stage that owns the fix,
   per `07-qa/README.md`. The codes are `HOOK_NO_OPEN_LOOP`,
   `HOOK_ANSWER_GIVEN_EARLY`, `HOOK_NO_PAYOFF`, `HOOK_TEXT_TOO_SMALL`.
4. **Tournament** - the hook candidates are already hill-climbed 5-8 types to a
   beam of 3. These four checks are hard gates on the winner, not a rubric axis:
   a candidate that fails one is not scored, it is out.

## Sources and evidence honesty

The mechanism is craft, not a view guarantee. Information gap (Loewenstein),
the Zeigarnik effect on unfinished tasks, and cold-open/withhold-the-outcome
screenwriting are [C] classic craft used here as the rationale for the shape,
not as proof of retention. The specific 2.0 s / 70% / 15% windows are [H]
house numbers: they are this channel's thresholds, they are cheap to check, and
they are meant to be re-tuned from measured stayed-to-watch and completion, one
variable per test, with predicted versus realised logged in
`docs/hill-climb-ledger.md`. The 28 px and 390 px inputs to the pixel floor are
[P] platform-surface practice, not a measured retention effect. No hook, and no
pixel size, guarantees views.

## Changelog

### v1 - 20 Dec 2026

- First version. The law, the three shapes, the definition of the answer, the
  four checks with reserved reason codes, and the pixel floor derived from
  390 px playback and a 280 px thumbnail rather than guessed.
- Stated as spec only: no gate implementation, no episode verdicts, nothing
  claimed as enforced.
