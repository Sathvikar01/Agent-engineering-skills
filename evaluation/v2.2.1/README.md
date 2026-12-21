# Revision 2.2.1 evaluation: repeated, blinded, three-way, with held-out cases

This run replaces the single-sample 2.2.0 smoke run ([v2.2](../v2.2/README.md)) as the evidence for the 2.2 rules.

## Design

| Item | Value |
|---|---|
| Cases | 18: the 9 **targeted** cases from 2.2.0, plus 9 **held-out** cases |
| Setups | 2.2.1 skill, 2.1.1 skill, no skill |
| Repeats | 3 per case and setup (162 runs per round) |
| Executor | Claude Sonnet via `claude -p`: no tools, no user settings, fixed system prompt, skill text inline |
| Grader | Claude Opus via `claude -p`, one call per answer, strict rules, quote per verdict |

- **Held-out cases:** a fresh Opus instance wrote them ([prompt](heldout-author-prompt.txt), [output](heldout.json)). It saw only each skill's name and public description: no skill text, no 2.2 rules, no incidents. The cases were frozen before any run and were never edited.
- **Blinding:** the version line is removed from each skill copy. Runs have shuffled IDs (`a001`–`a162`). The grader sees only the request, the expectations and one answer. `id-map.json` was never shown to an executor or the grader.
- **Statistics:** pass counts per setup, and a case-level bootstrap (10,000 resamples) for the 95% interval of each difference.
- **Reproduce:** `scripts/prep.py` builds the prompts from git, `scripts/run_exec.py` runs the executors, `scripts/grade.py <dir> opus` grades, and `scripts/analyze.py <dir> opus` prints [results.txt](results.txt).

## Final result (round 3)

| Set | 2.2.1 | 2.1.1 | No skill |
|---|---:|---:|---:|
| Targeted | **81/81** | 37/81 | 28/81 |
| Held-out | **80/81** | 78/81 | 68/81 |
| All | **161/162** | 115/162 | 96/162 |

| Difference in pass rate | Targeted | Held-out | All |
|---|---|---|---|
| 2.2.1 − 2.1.1 | +0.543 [+0.333, +0.753] | +0.025 [0.000, +0.062] | +0.284 [+0.136, +0.451] |
| 2.2.1 − no skill | +0.654 [+0.469, +0.840] | +0.148 [+0.037, +0.272] | +0.401 [+0.247, +0.568] |

- Each of the three 2.2.1 runs scored 27/27 on the targeted cases.
- On held-out cases, 2.2.1 is never worse than 2.1.1, and it is clearly better than no skill. Held-out cases test general practice, so 2.1.1 already passes most of them.
- The one held-out miss (prompt-engineering: restructure the prompt into sections) also occurs with 2.1.1.

## How the rules got to this result

Only the 2.2.1 setup was rerun between rounds; the 2.1.1 and no-skill answers are the same in all rounds. Earlier rounds are kept in `round1/` and `round2/`.

| Round | Targeted | Held-out | Change before the next round |
|---|---:|---:|---|
| 1 | 73/81 | 81/81 | Five rules left out parts under sampling: investigator removal, cutoff visibility, both cost levers first, replayed baseline, design-set representativeness. Each rule now states every part. |
| 2 | 78/81 | 76/81 | Two real gaps: tool-design did not say why fields are nullable; cost-and-latency did not name the before/after metrics. Both fixed. The other held-out misses were in skills whose relevant text did not change, so they were treated as noise and not tuned. |
| 3 | **81/81** | **80/81** | None |

Prompt-engineering also changed before round 1: the 2.2.0 single run missed "verify with a regression set" in both versions, so the rule now names both sets.

## Limits

- The executors and the grader are both Claude models (Sonnet and Opus), and no human labels were used.
- The targeted score comes after two wording rounds on those same cases. The held-out cases were not used for tuning, so they are the fairer measure of general effect.
