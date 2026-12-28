# Tracing a failure back through the chain

The person is the editor (`cds/docs/LOOP.md`): the line is theirs, inside it success decides, and success outside the line becomes a question to the editor (widen the line, split it, or leave it). Their word is qualitative and scarce; success is quantitative and plentiful; the two are never added up into one number. Checks are neither: they say whether a description was kept, not whether it is good.

Tracing starts from either signal—a person's remark or outside success—to name the broken link in `findings/<category>/<entry path>/<date>-<name>.toml`. Where the editor's word and outside success disagree, show both side by side and leave the decision to the person. Never give the person a mark, and never let a model's guess stand in for their word.

One bad work shows something failed, never *where*. Entries and models are hidden causes observed only through works (`cds/docs/LOOP.md` §4).

## Step-by-step walk-back

1. **Read the full chain** kept for the work (including dropped works, so survivors alone do not bias you): `order` and depth, `other works in it`, `entry`/`style` (path, commit, resolved hash, examples), `generator` commit, `prompt`, `request` + `model`/version, `checks` and judges (plus whether they really looked), and `outlet` return. If links are missing, stop: `link = "unknown"`, `sure = "guess"`.
2. **Check direct facts first** (root cause elimination):
   - When every model fails at the same order, look at the `order` and the `check` first.
   - Impossible or conflicting `order` -> `link = "order"`.
   - `generator` or `prompt` dropped or altered a field -> `link = "generator"` or `"prompt"`.
   - `form.toml` lacked a field or `checks/<category>.toml` mis-measured it -> `link = "form"` or `"check"`.
   - `outlet` cropped or altered the delivered work -> `link = "outlet"`.
3. **Search existing works for single-link comparisons** (crossed pairs, never confounded):

| Keep equal | Vary only | Isolates | Confounded if also varied |
|---|---|---|---|
| `entry`, `generator`, `order` | `model` | `model` | `entry` or `order` difficulty |
| `model`, `generator`, `order` | `entry` | `entry` | `model` (if entry only ran on one model) |
| `entry`, `model`, `order` | `generator` commit | `generator` | `model` or `entry` |
| everything (repeated runs) | nothing | chance (residual noise) | — |

   One shared part is one test, however often used: forty works using the same flawed `ada` are not forty proofs against forty prompts.
4. **Apply five guardrails**:
   - **No uninspected or unproven passes**: a pass nobody looked at or an `unproven` check (`tool = ""`) is never a pass; treat it as `unknown` ([guide.md](guide.md)).
   - **No cherry-picked pairs**: compare *all* works of a matched pair, never two works picked because one failed.
   - **Keep describing and making separate**: never say a model makes poorly because an entry it wrote failed, or the reverse (`made.toml` vs `link = "model"`).
   - **Guard against difficulty and judge bias**: compare models on matched `order` difficulty (Rasch: solver skill vs task difficulty); swap `A,B`/`B,A` and use >= 2 judges or a human anchor for `model` checks (blinded, matched loudness/display); never treat model overall or taste scores as proof (`+18.31/50` blind MAE and rank inversion in [guide.md](guide.md)).
   - **No instant victory after a fix**: never say a repair worked because the next result was better (the next draw after an extreme failure tends back toward average). Confirm improvement across several new works; otherwise reopen the finding.
5. **Ask for one missing comparison**: when existing works confound two links, request the **smallest crossed cell** of **5 works** varying only the suspect link:
   - Varying **`model`**: hold `order`, `generator` commit, and `prompt` fixed.
   - Varying **`entry`**: hold `order`, `generator` commit, and `model` fixed (letting the generator render the new prompt).
   - Varying **`generator`**: hold `order`, `entry`, and `model` fixed.

## How many works before a difference means something

Never invent an arbitrary percentage threshold (`guess`, `likely`, `shown` are enough; exact probabilities and intervals come from statistical estimation). Sample sizes (`n` matched works per side):

- **`n < 3` (`1–2` works per side)**: too few to tell cause from chance (`link = "unknown"`, `sure = "guess"`).
- **`n = 3–4` per side**: early hint only (`sure = "guess"`).
- **`n >= 5` per side (`5 vs 5`)**: minimum for a clean contrast (`5/5` vs `0/5`, or `4/5` vs `0/5`; `4/5` vs `1/5` still leaves too much room for chance). Use `10 vs 10` when failures are noisy (such as `8/10` vs `2/10`).

### Worked example in numbers

Across *all* runs on `model-x` (`gen v1`, fixed `order` set), `voice/ada` hurries `pace` in **4 of 5** works. Existing records for `voice/bert` on `model-y` (`gen v1`, same `order` set) show **0 of 5** failures. Both `entry` and `model` differ -> `link = "unknown"`, `sure = "guess"`. Ask for **one comparison**: run `voice/ada` **5 times** on `model-y` (`gen v1`, same `order` set):
- **Outcome A (`ada` on `model-y` fails 4 of 5)**: holding `model-y` and `gen v1` fixed, `ada` fails `4/5` vs `bert` `0/5`, while `ada` fails at the same rate (`4/5`) on both `model-x` and `model-y`. The fault travels with `ada` -> `link = "entry"`, `sure = "likely"` until statistical intervals confirm separation (`shown`).
- **Outcome B (`ada` on `model-y` fails 0 of 5)**: holding `ada` and `gen v1` fixed, all runs on `model-x` fail `4/5` vs `0/5` on `model-y`. The fault travels with `model-x` -> `link = "model"`, `sure = "likely"` until statistical intervals confirm separation (`shown`).

## When to write `unknown`, `guess`, `likely`, `shown`

| Value | Condition |
|---|---|
| `unknown` (`link`) | Chain incomplete, uninspected passes, `n < 3`, or suspect links remain nested with no crossed works. |
| `guess` (`sure`) | `n <= 4` (or nested links without a crossed cell); state the single comparison needed in `why`. |
| `likely` (`sure`) | `n >= 5` matched works show a consistent contrast pending statistical confirmation, or a deterministic clue points to one link short of full proof. |
| `shown` (`sure`) | Deterministic proof in the chain (e.g. `prompt` dropped a field) OR statistical estimation confirms separation on `n >= 5` crossed works (uncertainty interval clears zero). |

Follow-up after any repair: track the same signal across several new works (`LOOP.md` §4); if it does not improve, reopen the finding.

## Statistical interface

Feed the estimator one record per work (including dropped works): `work_id`, `order` (difficulty group), `entry` + commit + resolved hash, `generator` commit, `prompt` hash, `request` + `model`/version, `judge` id + presentation order + inspected flag, check outcomes, and outlet return. Read back per-factor variance components (`entry`, `model`, `generator`, `judge`, `chance`), difficulty-adjusted model skill vs order difficulty, and uncertainty intervals; mark `shown` once the interval clears zero.

## Sources

- Root cause analysis: [Ishikawa diagram](https://en.wikipedia.org/wiki/Ishikawa_diagram)
- Sensory testing & subjective audio/video assessment: [Discrimination testing](https://en.wikipedia.org/wiki/Discrimination_testing), [ITU-R BS.1534](https://www.itu.int/rec/R-REC-BS.1534/en), [ITU-T P.910](https://www.itu.int/rec/T-REC-P.910/en)
- Crossed/nested designs & variance components: [ANOVA gauge R&R](https://en.wikipedia.org/wiki/ANOVA_gauge_R%26R), [NIST/SEMATECH §2.4.4.2](https://www.itl.nist.gov/div898/handbook/mpc/section4/mpc442.htm), [Generalizability theory](https://en.wikipedia.org/wiki/Generalizability_theory)
- Sample sizes & two-proportion exact tests: [NIST/SEMATECH §7.3.3](https://www.itl.nist.gov/div898/handbook/prc/section3/prc33.htm), [Fisher's exact test](https://en.wikipedia.org/wiki/Fisher%27s_exact_test), [Regression toward the mean](https://en.wikipedia.org/wiki/Regression_toward_the_mean)
- Item response theory (solver skill vs task difficulty): [Rasch model](https://en.wikipedia.org/wiki/Rasch_model)
- Multi-judge LLM evaluation & position bias: [Zheng et al. (2023), Judging LLM-as-a-Judge](https://arxiv.org/abs/2306.05685)
