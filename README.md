<p align="center">
  <img src="assets/banner.png" alt="Agent Engineering Skills: models handle uncertainty, deterministic code handles authority" width="100%">
</p>

<p align="center">
  <a href="https://github.com/Sathvikar01/Agent-engineering-skills/releases/latest"><img alt="Latest release" src="https://img.shields.io/github/v/release/Sathvikar01/Agent-engineering-skills?sort=semver&color=B8892B&label=release"></a>
  <a href="https://github.com/Sathvikar01/Agent-engineering-skills/actions/workflows/validate.yml"><img alt="Validate skills" src="https://github.com/Sathvikar01/Agent-engineering-skills/actions/workflows/validate.yml/badge.svg"></a>
  <a href="https://skills.sh/sathvikar01/agent-engineering-skills"><img alt="skills.sh" src="https://img.shields.io/badge/skills.sh-19%20skills-0F2A22"></a>
  <a href="LICENSE"><img alt="MIT license" src="https://img.shields.io/badge/license-MIT-4F665C"></a>
</p>

<p align="center">
  <b>A collection of 19 agent skills</b> for designing, building, evaluating and operating AI agents.<br>
  Works with Claude Code, Codex, Cursor and any agent that reads <code>SKILL.md</code>.
</p>

<p align="center">
  <a href="#quick-start">Quick start</a> ·
  <a href="#how-it-works">How it works</a> ·
  <a href="#which-skill-do-i-need">Which skill?</a> ·
  <a href="#the-19-skills">All skills</a> ·
  <a href="#whats-new-in-22">What's new</a> ·
  <a href="docs/GETTING-STARTED.md">Guide</a>
</p>

---

## What is this?

A **skill** is a folder with a `SKILL.md` file: short, expert instructions that a coding agent loads only when your task needs them. You do not call a skill by hand. When you ask your agent to *"design evals for my support agent"*, it loads `agent-evals` and follows it.

This collection teaches your agent **how to engineer AI agents that hold up in real use**: clear contracts, safe boundaries, honest evaluation and recovery from failure. Every rule says *when to use it* and *when not to*, so the agent loads only what fits.

> [!TIP]
> **The one idea behind all 19 skills:** *models handle uncertainty; deterministic code handles authority.*
> A model may read, interpret and propose. Trusted code checks the proposal, decides if it may run, and records the evidence.

## Quick start

```bash
# Install all 19 skills
npx skills add Sathvikar01/Agent-engineering-skills

# Or install one skill
npx skills add Sathvikar01/Agent-engineering-skills --skill agent-evals

# See the list first
npx skills add Sathvikar01/Agent-engineering-skills --list
```

Then start a new agent session and ask for agent work in plain words:

| You ask your agent… | It loads… |
|---|---|
| "Plan the build of a claims-review agent, from evals to release" | `agent-development-workflow` |
| "Should this be a workflow or an agent?" | `agent-architecture` |
| "Write the eval set and pass rules before I build it" | `agent-evals` |
| "Design the tool schema for `submit_plan`" | `tool-design` |
| "The agent issued a refund it should not have. Fix the boundary" | `deterministic-authority` |

## How it works

Every skill applies the same boundary to one part of an agent system:

```mermaid
flowchart LR
    I["Request + evidence"] --> M["Model<br/>reads, interprets, proposes"]
    M -- proposal --> V{"Trusted code<br/>validates + authorizes"}
    V -- admitted --> E["Effect + receipt"]
    V -- "rejected, with exact reasons" --> M
    V -- "no safe option" --> H["Abstain or ask a human"]
    E --> L[("Evidence + trace")]
```

- **The model** handles what is fuzzy: language, intent, judgment.
- **Code** handles what must be right: permissions, money, state changes, legal limits.
- **Evidence** decides what survives: every change is measured against a baseline before you keep it.

## Which skill do I need?

Follow the build from left to right. Start with `agent-development-workflow` if you are not sure; it points to the others when they are needed.

```mermaid
flowchart LR
    D["1 · Design<br/>architecture<br/>development-workflow<br/>orchestration"] --> B["2 · Build the parts<br/>prompts · tools<br/>structured output<br/>RAG · state + memory"]
    B --> S["3 · Make it safe<br/>deterministic authority<br/>guardrails · security<br/>human-in-the-loop · provenance"]
    S --> Q["4 · Prove it works<br/>evals · testing<br/>tool evals"]
    Q --> R["5 · Run it<br/>observability<br/>failure recovery<br/>cost + latency"]
    R -. "measure, learn, change" .-> D
```

## The 19 skills

| Stage | Skill | Use it to |
|---|---|---|
| 1 · Design | [agent-architecture](agent-architecture/SKILL.md) | Choose the simplest design that handles the real uncertainty: plain code, workflow, single agent, tools or multi-agent |
| | [agent-development-workflow](agent-development-workflow/SKILL.md) | Run a full agent build, from uncertainty map to verified release |
| | [agent-orchestration](agent-orchestration/SKILL.md) | Decide who controls the next step; bound routing, handoffs, fan-out and budgets |
| 2 · Build | [prompt-engineering](prompt-engineering/SKILL.md) | Write versioned production prompts with clear responsibilities and trust boundaries |
| | [tool-design](tool-design/SKILL.md) | Design model-facing tools with strict schemas, errors, idempotency and side-effect rules |
| | [structured-output-design](structured-output-design/SKILL.md) | Treat model JSON as a proposal to validate, not as trusted data |
| | [rag-engineering](rag-engineering/SKILL.md) | Build and measure retrieval-grounded generation stage by stage |
| | [agent-state-and-memory](agent-state-and-memory/SKILL.md) | Design state, checkpoints and memory without treating recall as truth |
| 3 · Safety | [deterministic-authority](deterministic-authority/SKILL.md) | Put executable checks between model proposals and real side effects |
| | [agent-guardrails](agent-guardrails/SKILL.md) | Layer runtime controls without confusing guidance with enforcement |
| | [agent-security](agent-security/SKILL.md) | Threat-model prompt injection, tool poisoning, data exfiltration and confused deputies |
| | [human-in-the-loop](human-in-the-loop/SKILL.md) | Place approval gates that bind to the exact action |
| | [evidence-provenance](evidence-provenance/SKILL.md) | Trace source → decision → claim; separate retrieved evidence from used evidence |
| 4 · Quality | [agent-evals](agent-evals/SKILL.md) | Define eval-first quality gates, gold sets and release decisions |
| | [agent-testing](agent-testing/SKILL.md) | Build a risk-based test pyramid and CI plan for an agent runtime |
| | [tool-evals](tool-evals/SKILL.md) | Measure whether a model can find, choose and recover with your tools |
| 5 · Operations | [agent-observability](agent-observability/SKILL.md) | Record trajectories so any run can be rebuilt from its events |
| | [agent-failure-recovery](agent-failure-recovery/SKILL.md) | Bound retries and recover safely from crashes and unknown side effects |
| | [agent-cost-and-latency](agent-cost-and-latency/SKILL.md) | Cut cost and latency per *verified successful* task |

Each skill's triggers, non-triggers and relationships are in the [full catalogue](AGENT-ENGINEERING-SKILLS.md).

## What's new in 2.2

2.2.1 makes seven of these rules state every part explicitly, after a repeated evaluation with held-out cases.

Nine skills gained rules taken from the build logs, ablation records, audits and red-team reports of two real agent builds. Each rule comes from a change that was kept or reverted on evidence, or from a defect that the builds found.

| Lesson | Skill |
|---|---|
| Test the **scorer** before the agent: gold must score perfect, and broken gold must lose points. A high pass rate is not accuracy; check it against a blind audit | `agent-evals` |
| Compare with **repeated baseline runs**, not one first run. A "gain" inside normal run-to-run spread is noise | `agent-evals` |
| Every LLM router, advisor or second model must **beat a plain-code control**, or it goes | `agent-architecture` |
| **Abstain on the smallest unit** (a field, not the whole record). Broad fallbacks can lose more value than they save | `agent-guardrails` |
| If the validator needs a field, the **schema must require it**. Do not fix it with louder prompts | `tool-design` |
| **Ship one complete output early.** Freeze, then only verify. Check the artifact after every merge | `agent-development-workflow` |
| Bind every number in prose to evidence, and **check citations in the final file**, not only in memory | `evidence-provenance` |
| Test stubs must **match the real types**, or tests pass while production breaks | `agent-testing` |
| **Give the model the computed difference**; do not ask it to find it | `prompt-engineering` |

Full list with evidence: [CHANGELOG](CHANGELOG.md) and [validation report](VALIDATION-REPORT.md).

## Evaluation

Each skill ships behavioral cases (`evals/evals.json`) and 20 balanced trigger queries (`evals/trigger-evals.json`). The results are smoke evidence, not proof of reliability:

| Check | Result |
|---|---|
| Behavioral, revision 2.0 | 68 paired runs over 16 new or revised skills: 116/116 graded assertions vs 111/116 for the baselines. One run per case; graders not blinded |
| Behavioral, revision 2.1 | Paired, blinded run of 7 new cases: 24/24 vs 20/24 for 2.0.0 ([details](evaluation/v2.1/README.md)) |
| Behavioral, revision 2.2 | Blinded, 3 runs per case, 2.2.1 vs 2.1.1 vs no skill: targeted cases 81/81 vs 37/81 vs 28/81; held-out cases 80/81 vs 78/81 vs 68/81 ([details](evaluation/v2.2.1/README.md)) |
| Triggering | A catalogue-selection proxy chose the right skill in 379/380 queries. Real automatic activation was not measured |

[VALIDATION-REPORT.md](VALIDATION-REPORT.md) lists every known failure and limit. The full run archive is a [release asset](https://github.com/Sathvikar01/Agent-engineering-skills/releases/tag/evidence-v2), with its checksum in `evaluation/MANIFEST.json`. Every push runs the Agent Skills reference validator and the [repository checks](scripts/validate_repo.py) in CI.

## Companion skills

Skills mention each other by name as optional companions; none is a required dependency. Some also defer general engineering mechanics to common skills you may already have, for example `systematic-debugging`, `verification-before-completion`, `context-engineering`, `security-and-hardening`, `performance-optimization`, `source-driven-development` and `mcp-builder`. They are not part of this collection. Each skill uses them only when they are available and otherwise carries its own procedure.

## Contributing

1. Keep each `SKILL.md` under 500 lines, with a clear "use when" and "do not use" in its description.
2. Add one behavioral case to `evals/evals.json` for each new rule.
3. Run the checks before you open a pull request:

```bash
pip install skills-ref==0.1.1 pyyaml==6.0.2
for d in */SKILL.md; do agentskills validate "${d%/SKILL.md}"; done
python scripts/validate_repo.py
```

## License

[MIT](LICENSE)

<p align="center"><img src="assets/logo.svg" alt="Agent Engineering Skills logo" width="56"></p>
