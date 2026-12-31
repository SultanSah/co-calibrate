# The CHAOS Calibration Thinking System

[简体中文版](zh-CN/thinking-system.md)

CoCalibrate began as a four-step collaboration loop. This document upgrades
it into a thinking system: the ten classic thinking methods, routed by
judgment risk, wrapped in the calibration loop so they are trained on real
friction instead of memorized as slogans.

Lineage, stated plainly: the four-step loop comes from a Japanese prompt
chain about teaching an assistant your habits. The ten methods are classic
tools (first principles, inversion, second-order thinking, Occam's and
Hanlon's razors, Bayesian updating, bias audit, ladder of inference,
thought experiments, systems thinking, epistemic humility), popularized in
many training manuals. The decision protocol layer aligns with
[CERULEON Agent Core](https://github.com/SultanSah/ceruleon-agent-core)
(CAC-Lab), whose three directives — set principles, set standards, run
empirical checks — this system adopts as its action layer. What is original
here is the routing, the contract, and the training loop.

## Five layers

```text
Map layer        Inventory · epistemic humility (map ≠ territory)
Judgment layer   First principles · razors · ladder of inference
Evidence layer   Bayesian updating · bias audit · thought experiments
Action layer     Inversion · second-order thinking · systems thinking
Contract layer   Compensation rules · interception ledger · expiry
```

The contract layer is what makes this a training system rather than a
poster: every method that proves useful in a real task becomes a rule with
a trigger; every rule that stops firing retires.

## Routing: risk → method → artifact

Pick only the check that could change the decision. Each method must
produce an observable artifact, or it did not happen.

| Judgment risk | Method | Artifact |
| --- | --- | --- |
| Habit mistaken for a hard constraint | First principles | The irreducible facts, listed |
| Motive guessed from a failure | Hanlon's razor | A non-malice explanation that fits |
| Explanation needs many assumptions | Occam's razor | The simplest explanation still standing |
| Success conditions too optimistic | Inversion | Failure modes and pre-built defenses |
| Short-term win, long-term cost | Second-order thinking | "And then what?" chain, 1 month / 1 year / 5 years |
| Only supporting evidence collected | Bias audit | The strongest counter-evidence, steelmanned |
| Confidence frozen despite new data | Bayesian updating | Prior, likelihood, posterior — never 0% or 100% |
| Leap from one case to a universal claim | Ladder of inference | Which rung was jumped: data → meaning → assumption → conclusion |
| Claim cannot be tested directly | Thought experiment | The limit case that breaks or confirms it |
| Local fix, system pushes back | Systems thinking | Feedback loops, delays, and where the leverage is |
| Model treated as reality | Epistemic humility | The map's known blind spots and review date |

## The training loop

1. **Notice friction.** A repeated correction, a wrong call, a slow path.
   Log the pattern tag, not the transcript.
2. **Route to a method.** Use the table. One method per incident.
3. **Produce the artifact.** Facts list, failure modes, posterior, ladder
   audit — something checkable, attached to the task record.
4. **Decide with the CAC directives.** Set the principle that separates
   options, set the standard that defines improvement, run the smallest
   empirical check that could overturn the choice.
5. **Contract it.** If the same risk recurs three times, propose a
   compensation rule: trigger, action, preserve-list, ask threshold,
   review date. Approval before saving, always.
6. **Review the ledger.** Weekly: interceptions vs recurrences. Monthly:
   retire rules that neither fire nor protect; strengthen rules that fire
   but fail.

## Decision record (one screen)

```text
Decision: <what is being decided>
Principle: <the rule that separates options, plus one exception>
Standard: <baseline, target, cost cap, stop line>
Method used: <from the routing table> → artifact: <link or summary>
Overturn condition: <the observation that would change this decision>
Review at: <date>
```

## Relation to CAC-Lab

CERULEON Agent Core asks: *when should an agent change its mind given new
evidence?* CoCalibrate asks the complementary question: *how does an
agent learn one person's working style without being retrained?*
Agent Core is the decision protocol; CoCalibrate is the collaboration
contract and thinking training loop around it. They share the three
directives and the same evidence discipline: same-source repetition counts
once, unverifiable means reported as unverifiable, and no silent
self-modification.

Proposed joint experiment (CAC-E02): replicate the Agent Core paired
design on a second host (Muse), add an equal-length neutral-prompt control
arm, and add open-ended tasks where the agent must identify the goal and
the missing evidence itself. CoCalibrate contributes the longitudinal arm:
does a contract trained on week-one friction reduce week-four corrections
versus a fresh assistant? That is the claim this system must earn.
