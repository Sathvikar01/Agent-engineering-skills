<p align="center"><img src="assets/logo.svg" alt="Agent Engineering Skills logo" width="72"></p>

# Changelog

All notable changes to the collection. Each skill also carries its own `metadata.version`. The format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and versions follow [semantic versioning](https://semver.org/).

## [2.2.1] — 2026-12-21

### Changed
- **prompt-engineering:** verify every revision with paired, repeated runs on the failed cases and on a fixed regression set of cases that already passed.
- **agent-architecture, evidence-provenance, agent-cost-and-latency, agent-development-workflow, agent-evals, tool-design:** each 2.2 rule now states every part explicitly (investigator removal, cutoff visibility, both cost levers first with before/after metrics, replayed baseline, design-set representativeness, why validator fields are nullable). No new behavior.

### Evaluation
- Repeated, blinded, three-way run: 9 targeted and 9 held-out cases, 2.2.1 vs 2.1.1 vs no skill, 3 runs each. Targeted 81/81 vs 37/81 vs 28/81; held-out 80/81 vs 78/81 vs 68/81 ([details](evaluation/v2.2.1/README.md)).

## [2.2.0] — 2026-12-21

Lessons from the build logs, ablation records, audits, red-team and generalization reports of two later HackerRank Orchestrate agent builds (October and December 2026). Each rule comes from a change that was kept or reverted on evidence, or from a defect that the builds found. One build per finding is not statistical evidence. Skill descriptions are unchanged, so triggering is unaffected.

### Added

- **agent-evals:** score a trivial baseline; validate the scorer before the system (perfect self-score, seeded gold mutations lose points, rules satisfiable together); calibrate every evaluator against a blind audit; a checker must not import the code it checks; split before the first full run and check that labelled cases represent real inputs; run a holdout once or use it only as a veto; report abstention cost; compare with repeated baseline reruns; confirm the change fired before reading a metric; reject one-case rules; report null results; test invariance and counterfactual flips; version evaluator changes separately.
- **agent-development-workflow:** replay and hash-check the baseline before each change; classify failures by root cause before adding capability; a keep rule (beats noise, no regression, no new failure class, inside the cost budget); an early contingency output; a live end-to-end run before the freeze; verify-only work after the freeze with expected-failure tests; incremental merges with branch and artifact-hash checks; tooling, pinning and log-fragment hygiene; an independent review.
- **agent-architecture:** do not replace semantic judgment with rigid keyword routing; test every semantic helper against a deterministic or no-helper control; put expensive agentic steps behind a cheap trigger and prove the output does not change.
- **agent-guardrails:** abstain on the smallest unsupported unit; tune gates to the task objective; a model may tighten a decision but never loosen it; replay accepted outputs before adding a hard check; use the smallest fix the evidence supports.
- **tool-design:** require every field the validator needs (nullable when unknown); fix the schema or error content before adding prompt emphasis.
- **evidence-provenance:** bind prose numbers to ledger values; accept only model-visible IDs inside the decision cutoff; run final checks on the serialized artifact.
- **agent-testing:** keep stubs shape-compatible with real objects; add contract tests on real objects; include renamed and opaque IDs in parsing tests.
- **agent-cost-and-latency:** remove rejected resubmissions and no-progress turns first; decide tool candidates by offline trace replay.
- **prompt-engineering:** put computed contrasts in the context; classify request statements as binding, context or hypothetical.
- One behavioral case per revised skill (9 cases, collection total 87). A paired, blinded run scored 26/27 for 2.2.0 vs 8/27 for 2.1.1 ([details](evaluation/v2.2/README.md)).
- Logo, banner, social preview image, a [getting-started guide](docs/GETTING-STARTED.md), this changelog, and a `skills.sh.json` file that groups the skills by build stage on [skills.sh](https://skills.sh/sathvikar01/agent-engineering-skills).

### Changed

- README rewritten for new readers: what a skill is, quick start, how it works, which skill to use, and what changed.

## [2.1.1] — 2026-10-05

### Changed

- Fourteen skills now treat companion skills as optional and carry their own procedure where one is needed.
- agent-evals case 5, expectation 2 now covers the case where no variant is rejected.

### Added

- CI: the Agent Skills reference validator and `scripts/validate_repo.py` run on every push.
- The evaluation evidence archive moved to the [`evidence-v2` release](https://github.com/Sathvikar01/Agent-engineering-skills/releases/tag/evidence-v2), with its checksum in `evaluation/MANIFEST.json`.

## [2.1.0] — 2026-10-05

### Added

- Rules from the earlier Orchestrate builds and interview feedback in seven skills: frozen run commands and output fields, defined behavior for bad inputs, one request traced to every output field, evidence-first debugging, engineer-versus-AI ownership, per-field accuracy, contradiction reconciliation, input-evidence degradation, raw-artifact retention, tool call examples, and separate routing, safety and I/O modules.
- One behavioral case per revised skill (7 cases). A paired, blinded smoke run scored 24/24 against 20/24 for 2.0.0.

## [2.0.0] — 2026-10-05

### Added

- First public release: 19 framework-agnostic skills with behavioral cases and 20 balanced trigger queries each, a validation report and evidence archive.

[2.2.1]: https://github.com/Sathvikar01/Agent-engineering-skills/releases/tag/v2.2.1
[2.2.0]: https://github.com/Sathvikar01/Agent-engineering-skills/releases/tag/v2.2.0
[2.1.1]: https://github.com/Sathvikar01/Agent-engineering-skills/commit/173e60f
[2.1.0]: https://github.com/Sathvikar01/Agent-engineering-skills/commit/a4d4266
[2.0.0]: https://github.com/Sathvikar01/Agent-engineering-skills/commit/afcb896
