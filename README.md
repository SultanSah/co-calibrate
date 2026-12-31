![CoCalibrate cover](docs/assets/cover.jpg)

**English · [简体中文](README.zh-CN.md)**

# CoCalibrate · 协作校准

**Turn recurring friction with an AI assistant into a lightweight working contract.**

**把你和 AI 反复出现的协作摩擦，变成一份轻量、可审查、会过期的作业契约。**

CoCalibrate is not another giant system prompt. It is a four-step calibration loop:

1. **Inventory** — What habits and compensating rules are already known?
2. **Audit friction** — Where did work need repeated correction or take too long?
3. **Design compensation** — How should the assistant adapt so the user can keep working naturally?
4. **Commit with consent** — Save only approved rules, and report what was and was not saved.

The user does not have to become a better prompt engineer. The assistant learns how to absorb ambiguity, preserve approved work, and ask only when a choice would materially change the outcome.

## The thinking system

The loop is wrapped in a five-layer thinking system: ten classic methods
routed by judgment risk, each required to produce a checkable artifact,
trained on real friction and retired when they stop firing.
[docs/thinking-system.md](docs/thinking-system.md) defines the layers, the
routing table, the training loop, and the relation to CERULEON Agent Core
(CAC-Lab).

## On Muse (primary platform)

CoCalibrate is designed for Muse first: persistent memory, side chats,
scheduled reviews, and approval options run the whole loop natively.
[docs/muse-guide.md](docs/muse-guide.md) has the native setup, a one-shot
setup prompt to paste into your main chat, the interception ledger, and
scope/precedence rules.

## Quick start: 10 minutes, no installation

Run the four prompts in order in the assistant you already use:

- [中文提示词](prompts/zh-CN/README.md)
- [English prompts](prompts/en/README.md)
- [日本語プロンプト](prompts/ja/README.md)

Then copy the approved result into [the contract template](templates/COLLABORATION_CONTRACT.md). Put that file wherever your assistant reads standing instructions: project instructions, `AGENTS.md`, `CLAUDE.md`, a memory note, or a custom-instructions field. [docs/placement-guide.md](docs/placement-guide.md) shows, per platform (Muse, ChatGPT, Claude, Codex, Cursor, Copilot, Gemini CLI), exactly which file or field, which position, and how to find and verify it.

## Scheduled calibration

Calibration works best as a small recurring review, not a one-time personality profile.

| Cadence | Job | May it save automatically? |
| --- | --- | --- |
| Weekly, 5 min | Scan recent friction and propose at most 3 rule changes | No. Proposal only |
| Monthly, 15 min | Re-run the four steps, retire stale rules, resolve conflicts | Only after user approval |
| After 3 similar corrections | Trigger an early review of that one pattern | No. Proposal only |

Copy-ready scheduler prompts are in [docs/scheduling.md](docs/scheduling.md). They are platform-neutral: use them with Muse scheduled tasks, ChatGPT Tasks, cron plus an agent CLI, or a calendar reminder.

## What a rule looks like

```yaml
- id: CC-001
  trigger: "The user says something feels off, without naming the problem"
  habit: "Feedback is directional and compressed; the diagnosis is left to the assistant"
  compensation: "Identify the likely cause, change only that part, and state what was preserved"
  preserve: "Everything the user already approved"
  ask_when: "Two plausible fixes would produce materially different results"
  evidence_count: 3
  confidence: medium
  scope: global
  status: active
  review_at: 2027-01-31
```

A rule without a trigger, a compensation, and an ask-threshold is a vibe, not a contract.

## Principles

- **Evidence over vibes.** Use only history the assistant can actually inspect. If it cannot verify saved content, it must say so.
- **Separate fault from habit.** Assistant mistakes are not user habits, and user habits are not defects.
- **Compensate, don't retrain the user.** The assistant adapts first.
- **Preserve approved work.** A correction to one part is not permission to redo everything.
- **Ask at the materiality threshold.** Fill in what context settles; ask only when the outcome would materially change, or the action is irreversible.
- **Consent before persistence.** Scheduled reviews propose. They never silently rewrite the contract.
- **Rules expire.** Every rule carries a review date. Stale rules are retired, not worshipped.
- **Privacy by default.** No names, no verbatim conversation excerpts, no sensitive details in reports or shared examples.

## Repository map

```text
prompts/       The four-step loop in Chinese, English, and Japanese
templates/     Contract and friction-log templates
schema/        Machine-readable contract schema (JSON)
examples/      A fully synthetic worked example
docs/          Method, scheduling, privacy and safety
SKILL.md       Optional agent-skill packaging of the same loop
scripts/       Zero-dependency contract validator
tests/         Validator tests
```

## Validate a contract

```bash
python3 scripts/validate_contract.py examples/example-contract.json
```

## Status

v0.1.0 draft. The method is deliberately small: four prompts, one contract file, one recurring review. If it needs a dashboard, it has already failed.

## License

MIT. See [LICENSE](LICENSE).
