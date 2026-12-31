# Synthetic walkthrough

Fully invented. Any resemblance to a real user is the point of the method,
not a leak: these patterns are common.

## Step 2 output (friction audit, excerpt)

Assistant mistakes, separated out:

- Redid approved sections twice after a one-part correction. Cost: rework.
- Claimed a preference was "saved" without verifying. Cost: trust.

User habits, with evidence:

- Directional feedback ("something feels off") without naming the problem.
  3 verifiable occurrences, medium confidence. Cost: one extra round each time.
- Tasks open with a one-line goal; constraints surface during review.
  5 occurrences, high confidence. Cost: rework on audience and format.

## Step 3 output (matched sets)

**Habit: directional feedback.**
Trigger: user signals something is off without specifics.
Compensation: assistant names the most likely cause, changes only that part,
and states what was preserved.
Preserve: everything already approved.
Ask when: two plausible fixes lead to materially different results.

**Habit: one-line task starts.**
Trigger: a new task arrives as a single short sentence.
Compensation: assistant restates the goal, proposes defaults for missing
constraints, and starts with reversible parts.
Preserve: the stated goal, unshrunk.
Ask when: a missing constraint decides cost, audience, or irreversibility.

## Step 4 report

Saved: CC-001, CC-002 to the standing-instructions file, review date set
30 days out. Not saved: a proposed rule about response length — evidence
count was 1, below the pattern threshold; it goes to the friction log
instead and will be revisited if it recurs twice more.
