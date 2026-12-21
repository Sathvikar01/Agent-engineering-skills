# Revision 2.2 paired smoke evaluation

This folder holds the paired runs of the nine behavioral cases added in 2.2.0. Each case was answered once with the 2.2.0 skill and once with its 2.1.1 predecessor.

## Method

- **Executors:** one fresh agent per run (18 runs). Each read only its copy of `SKILL.md` and `references/`. It did not see `evals/`, the expectations or other runs, and it did not use installed skills.
- **Blinding:** the version line was removed from each `SKILL.md` copy. Runs were saved under shuffled IDs (`q01`–`q18`). The grader got `cases.json`, the answers and the answer-to-case map, but not `id-map.json`.
- **Grading:** one fresh grader agent, strict. An expectation passes only when the answer meets it explicitly, and every part of a multi-part expectation must be present. Each verdict cites a quote from the answer (`grades.json`).
- **Unblinding:** `id-map.json` was added to this folder after grading was complete.

## Result

| Case | Skill | 2.2.0 | 2.1.1 | 2.1.1 misses |
|---|---|---:|---:|---|
| ev | agent-evals | **3/3** | 0/3 | scorer validation and blind audit; baseline reruns and proof the change fired; case representativeness and abstention cost |
| wf | agent-development-workflow | **3/3** | 0/3 | one complete output first; hash-checked baseline and root-cause target; live run and incremental merges before the freeze |
| ar | agent-architecture | **3/3** | 0/3 | each helper against a plain-code control; replace the keyword router; cheap investigator trigger with an equivalence check |
| gr | agent-guardrails | **3/3** | 1/3 | smallest-unit abstention; replay accepted plans before a new hard check |
| td | tool-design | **3/3** | 2/3 | schema must require every field the validator needs |
| pv | evidence-provenance | **3/3** | 1/3 | only model-visible IDs inside the cutoff; checks on the serialized CSV |
| te | agent-testing | **3/3** | 1/3 | stubs that match real types plus a contract test; leak regression test and opaque-ID inputs |
| cl | agent-cost-and-latency | **3/3** | 1/3 | remove rejected resubmissions first and measure; offline trace replay for new tools |
| pe | prompt-engineering | 2/3 | 2/3 | both miss: no regression set in the verification step |
| **Total** | | **26/27** | **8/27** | |

- **Improved:** eight skills. One tie: both prompt-engineering answers named paired repeated runs but no regression set.
- **The one 2.2.0 miss** is the same expectation the 2.1.1 answer missed. The 2.2.0 text does not change this behavior.

## Limits

- One sample per case and configuration: smoke evidence, not reliability.
- The cases were written together with the 2.2.0 rules, so they test the new rules directly. A large gap is expected, and it shows that the rules take effect, not that they are the best rules.
- Executors (Claude Sonnet) and the grader (Claude Opus) are from the same model family. No human labels were used.
- The comparison is 2.2.0 against 2.1.1, not skill against no skill.
