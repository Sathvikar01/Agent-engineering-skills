<p align="center"><img src="../assets/logo.svg" alt="Agent Engineering Skills logo" width="72"></p>

# Getting started

This guide explains what the skills do, how your agent uses them, and how to get the most from them. No earlier knowledge of skills is needed.

## 1. What a skill is

A skill is a folder with a `SKILL.md` file. The file starts with a short description: what the skill is for, and when **not** to use it. Your coding agent (Claude Code, Codex, Cursor and others) reads only these descriptions at the start. When your request matches one, the agent loads the full skill and follows it.

```text
agent-evals/
  SKILL.md                 ← the instructions the agent follows
  references/scoring.md    ← extra detail, loaded only when needed
  evals/evals.json         ← behavioral test cases for the skill itself
  evals/trigger-evals.json ← requests that should and should not load it
```

So skills cost almost nothing until they are needed, and you never call them by hand.

## 2. Install

```bash
npx skills add Sathvikar01/Agent-engineering-skills
```

Start a new agent session after you install. To install only some skills, add `--skill <name>` once for each skill. To see the list first, add `--list`.

## 3. The idea behind every skill

> **Models handle uncertainty. Deterministic code handles authority. Evidence decides what survives.**

| Part | Job | Example |
|---|---|---|
| Model | Read, interpret, judge, propose | "This email asks for a refund of order 4412" |
| Trusted code | Check the proposal and decide if it may run | Order exists, amount ≤ paid, user may refund, not refunded before |
| Evidence | Show why, and measure whether a change helps | Cited sources, traces, eval results against a baseline |

A model output is a **proposal**, never a command. If the proposal is wrong, code rejects it with the exact reason. The model can then try again, or the system abstains or asks a human.

## 4. Pick a starting point

| Your situation | Start with |
|---|---|
| "I am building a new agent" | `agent-development-workflow`: it runs the whole build and calls the other skills when needed |
| "Is an agent even the right design?" | `agent-architecture` |
| "How do I know it works?" | `agent-evals` (quality) and `agent-testing` (code and runtime) |
| "It did something it should not do" | `deterministic-authority`, `agent-guardrails`, `agent-security` |
| "It gives answers without support" | `evidence-provenance`, `rag-engineering` |
| "It crashes, loops or retries forever" | `agent-failure-recovery`, `agent-orchestration` |
| "It is too slow or too expensive" | `agent-cost-and-latency` |
| "I cannot tell what happened in a run" | `agent-observability` |

## 5. The build loop the skills teach

```mermaid
flowchart LR
    P[Plan] --> I[Implement the smallest change]
    I --> R[Run checks and evals]
    R --> D{Better than<br/>baseline?}
    D -- "yes, no regressions" --> K[Keep]
    D -- "no or unclear" --> X[Revise or roll back]
    K --> P
    X --> P
```

Key habits from real builds (added in 2.2.0):

1. **Test the scorer first.** If your scorer cannot catch a broken answer, every number it gives is noise.
2. **Ship one complete output early.** Then improve it; never be left with nothing.
3. **Change one thing at a time,** and compare against repeated baseline runs, not one lucky run.
4. **Make every LLM helper beat a plain-code control.** Remove it if it does not.
5. **Abstain narrowly.** Leave one field empty, not the whole record.
6. **Freeze, then only verify.** Record known weaknesses as tests; do not patch at the last minute.

## 6. Example prompts

- *"Plan the build of an invoice-extraction agent. Define the eval set and the output contract first."*
- *"Review this agent design: a keyword router picks one of four prompts. Is the router worth it?"*
- *"Our gate cut false approvals but doubled abstentions. Should we keep it?"*
- *"Design the schema and errors for a `submit_plan` tool that the validator checks."*
- *"Write the release decision for variant B: it scores 2 points higher on one run."*

## 7. Learn more

- [Full catalogue](../AGENT-ENGINEERING-SKILLS.md): triggers, non-triggers and relationships for every skill.
- [Changelog](../CHANGELOG.md): what changed in each version.
- [Validation report](../VALIDATION-REPORT.md): how the skills were tested, and the known limits.
