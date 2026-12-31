# Method: why four steps, in this order

CoCalibrate is a prompt chain whose final product is a rule contract.
It is not model training: no weights change. What changes is the standing
context the assistant reads next time — memory plus explicit rules.

## The loop

```text
Inventory ──► Friction audit ──► Compensation design ──► Commit with consent
    ▲                                                            │
    └──────────── weekly / monthly scheduled review ◄────────────┘
```

1. **Inventory first.** Asking what is already known prevents duplicate rules
   and exposes a common failure: the assistant claiming to remember things
   it cannot actually verify. "I cannot verify that" is a valid answer.
2. **Audit friction, not personality.** The evidence base is moments that
   cost rework, waiting, misunderstanding, or money — not trait labels.
   Assistant mistakes and user habits are recorded in separate columns.
3. **Design compensation, not user reform.** Every habit gets a matched
   assistant-side adaptation with a trigger, a preserve-list, and an
   ask-threshold. The user keeps working the way they work.
4. **Commit only with consent.** Persistence is a state change. The user
   approves the exact rules; the assistant reports what was saved, where,
   and what was not saved. Unverifiable saves are reported as such.

## What makes a rule valid

- **Trigger** — observable signal, not a mood.
- **Compensation** — concrete assistant behavior, testable in the next task.
- **Preserve** — approved work a correction must not overturn.
- **Ask threshold** — the materiality line. Below it, the assistant fills in
  from context; above it, or when irreversible, it asks.
- **Evidence** — verifiable occurrence count and confidence. One incident is
  an anecdote; three similar incidents are a pattern worth a rule.
- **Expiry** — a review date. Habits change; contracts that never expire
  become superstition.

## Failure modes this method guards against

| Failure | Guard |
| --- | --- |
| Assistant invents habits to look insightful | Evidence count + "no proposals" is a valid outcome |
| Assistant blames the user for its own errors | Separate fault/habit columns in the audit |
| Correction triggers a full redo | Preserve-list on every rule |
| Endless clarifying questions | Ask threshold; defaults proposed, not interrogated |
| Silent self-modification on a schedule | Scheduled reviews propose only; saving needs approval |
| Rule bloat | One-screen contract; retire before adding; monthly review |
| Privacy leakage into reports | No names, no verbatim quotes, synthetic examples only |
| False memory claims | Saved / not-saved report with location |

## Relationship to skills and system prompts

- A **prompt** is the carrier: each step is one.
- A **skill** packages a reusable task procedure. `SKILL.md` in this repo
  packages this loop for agent runtimes that support skills.
- A **rule contract** is the product: user-specific, cross-chat, expiring.
- A **system prompt** is where a contract may live, but it is not the method.
  Pasting a huge personality profile is the thing CoCalibrate replaces.
