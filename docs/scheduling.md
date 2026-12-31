# Scheduling calibration

Calibration decays. Habits drift, projects change, and rules that once helped
start to chafe. A small recurring review keeps the contract honest — but a
schedule must never become a license for silent self-modification.

## The cadence

| Cadence | Scope | Output | Saving |
| --- | --- | --- | --- |
| Weekly (5 min) | Past week's friction | At most 3 proposals, or "no proposals" | Never automatic |
| Monthly (15 min) | Full four-step loop | New contract version, retirements, conflicts resolved | After user approval |
| Event-triggered | Same correction 3 times | One-pattern review | After user approval |

## Copy-ready scheduler prompt

Use this as the body of a scheduled task in any assistant that supports one
(Muse scheduled tasks, ChatGPT Tasks, an agent CLI under cron, etc.).
Replace the bracketed parts.

```text
Run a CoCalibrate weekly review for [user] with [assistant].

Scope: exchanges from the past 7 days that you can actually verify.
If you cannot access that history, say so and stop. Do not reconstruct it.

1. Find moments that needed repeated correction or took a long path to done.
2. Separate your mistakes from the user's habits. No names, no verbatim quotes.
3. Compare against the current contract at [contract location].
4. Propose at most 3 changes: add, edit, or retire a rule. Each proposal
   needs trigger, compensation, preserve-list, ask threshold, evidence count.
5. If nothing is worth changing, report exactly: "No proposals this week."
6. Do not save, edit, or delete any rule. Wait for explicit approval.
```

Monthly version: same prompt, with "past 30 days", "run all four CoCalibrate
steps", and "include a retirement list for rules past their review date".

## Cron example (agent CLI)

```cron
# Mondays 09:00 — proposal only; the prompt itself forbids saving
0 9 * * 1  your-agent-cli run --prompt-file ~/.co-calibrate/weekly-review.txt
```

The safety property lives in the prompt, not the scheduler: **propose-only,
evidence-bound, approval-gated.** Any scheduler that can deliver a prompt
and show you the reply is enough. If your platform cannot show you the
proposal before acting, do not schedule the saving step at all — schedule
only the review, and run step 4 by hand.

## Anti-patterns

- Daily reviews. Friction needs a week to form a pattern; daily audits
  manufacture habits out of noise.
- Auto-applying "small" rule edits. Small edits compound into a contract
  nobody approved.
- Reviewing history the assistant cannot actually access. An honest
  "cannot verify" beats a fluent reconstruction.
- Letting the review itself become friction. Cap proposals at 3 and let
  "no proposals" be a complete, successful outcome.
