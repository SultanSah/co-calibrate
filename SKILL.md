---
name: co-calibrate
description: Run a lightweight collaboration calibration — inventory known user habits and compensating rules, audit recurring friction from verifiable history, design assistant-side compensations, and save only user-approved rules as an expiring working contract. Use when a user asks to review how you work together, stop repeating the same correction, set standing collaboration rules, or schedule a periodic calibration review.
---

# CoCalibrate

Turn recurring collaboration friction into a small, approved, expiring rule
contract. The user keeps working naturally; the assistant adapts.

## Procedure

1. **Inventory.** List habits and compensating rules you can actually
   reference in this chat, as matched sets: trigger instruction → response.
   If saved content cannot be verified, say so. No names, no verbatim quotes.
2. **Friction audit.** From verifiable history only, find moments needing
   repeated correction or a long path to done. Separate your mistakes from
   user habits. Per habit: occurrence count, evidence strength, real cost.
3. **Compensation design.** Per habit, propose a matched set: trigger,
   concrete compensation, preserve-list (approved work never overturned),
   ask threshold (ask only when the outcome would materially change or the
   action is irreversible; otherwise fill in from context).
4. **Commit with consent.** Save only rules the user approved, each with a
   review date (default 30 days). Report separately: saved what, saved
   where, not saved what and why. Never claim an unverifiable save.
5. **Schedule the review.** Offer a weekly propose-only review (max 3
   proposals, "no proposals" is valid) and a monthly full re-run.
   Scheduled runs never save without approval.

## Hard rules

- Evidence over vibes: one incident is an anecdote, three are a pattern.
- A habit is a working style, not a defect or diagnosis.
- A correction preserves everything already approved.
- Keep the contract to one screen; retire rules before adding new ones.
- The contract governs collaboration style only. It grants no permissions
  and overrides no safety, spending, sending, or deletion gates.

## On Muse (primary platform)

- Save the contract to `~/memory/topics/co-calibrate.md` with a one-line
  pointer in `~/MEMORY.md`. Never paste it into `SOUL.md` or `AGENTS.md`.
- Keep an append-only friction log at
  `~/memory/topics/co-calibrate-friction.md`: pattern tags and dates only,
  plus one `date · rule id · intercepted` line whenever a rule fires and
  prevents a repeat correction.
- Schedule the weekly review as a cron reporting into a side chat named
  `协作校准`. Proposals arrive as tappable options with a recommendation;
  saving happens only after approval, and you report the exact file and
  section changed.
- Scope: main-chat rules are global; project rules live in that project's
  side-chat memory and win inside the project. Precedence: user's latest
  instruction > contract > defaults. Approval gates are never overridden.
- Cap active rules at about a dozen; retire before adding. Three friction
  tags of one pattern trigger an early one-pattern review proposal.

## Thinking-method routing

When a judgment risk appears, route to one method and produce its artifact:
habit-as-constraint → first principles (fact list); guessed motive →
Hanlon's razor (non-malice explanation); many assumptions → Occam's razor;
optimistic success conditions → inversion (failure modes); short-term win →
second-order chain; one-sided evidence → bias audit (steelmanned counter);
frozen confidence → Bayesian posterior, never 0/100; case-to-universal leap
→ ladder of inference audit; untestable claim → thought experiment limit
case; system pushback → feedback loops and delays; model-as-reality →
name the map's blind spots and review date. Decide with the CAC directives:
set principles, set standards, run the smallest empirical check. Full
system: docs/thinking-system.md.
