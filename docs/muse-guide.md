# CoCalibrate on Muse · 在 Muse 上使用

[简体中文版](zh-CN/muse-guide.md)

CoCalibrate was designed with Muse as the primary platform. Muse has
persistent memory, side chats, scheduled tasks, skills, and approval cards,
so the full loop — audit, contract, scheduled review, expiry — can run
natively instead of being pasted in every time.

## The Muse-native setup

| Piece | Where it lives in Muse | Why |
| --- | --- | --- |
| Contract (full text) | `~/memory/topics/co-calibrate.md` | Long rule sets belong in a topic file, not bloating core memory |
| Pointer | One line in `~/MEMORY.md` | Every chat finds the contract without loading it whole |
| Friction log | `~/memory/topics/co-calibrate-friction.md` | Append-only pattern tags with dates, no verbatim quotes |
| Weekly review | A scheduled task reporting into a side chat named `协作校准` | Proposals stay out of the main chat until you approve |
| Monthly re-run | Same side chat, full four steps | Retire stale rules, resolve conflicts |
| Skill (optional) | `~/workspace/custom-skills/co-calibrate/SKILL.md` | Muse loads the procedure on demand |

You do not create these files yourself. Ask Muse to, and make it report
back what it saved and where.

## One-shot setup prompt

Paste this into your Muse main chat. It runs the audit, proposes rules,
and only after your approval saves the contract and creates the schedule.

```text
Run a CoCalibrate setup for how we work together.

1. Inventory: list the habits of mine you can actually reference and the
   compensating rules already set, as matched sets. If saved content
   cannot be verified, say so. No names, no verbatim quotes.
2. Friction audit: from verifiable history, find moments that needed
   repeated correction or took a long path to done. Separate your
   mistakes from my habits. Per habit: count, evidence strength, cost.
3. Propose compensations as matched sets: trigger, your concrete action,
   preserve-list, ask threshold. Stop here and wait for my approval.
4. After I approve: save the contract to ~/memory/topics/co-calibrate.md,
   add a one-line pointer in ~/MEMORY.md, start a friction log at
   ~/memory/topics/co-calibrate-friction.md, and create a weekly
   scheduled review that reports proposals into a side chat named
   协作校准. The weekly review proposes at most 3 changes, never saves
   without my approval, and "no proposals this week" is a valid result.
   Every rule gets a review date 30 days out.
   Report separately: saved what, saved where, not saved what and why.
```

## Mechanism details that matter on Muse

**Scope: global vs project.** Rules approved in the main chat are global.
Rules that only make sense inside one project belong in that project's
side chat memory, marked `scope: <project>` in the contract. When a
project rule and a global rule conflict, the project rule wins inside that
project, and the conflict is listed at the monthly review.

**Precedence.** Your latest instruction beats the contract; the contract
beats Muse's defaults. A contract rule never overrides approval gates:
sending, spending, deleting, and publishing still ask first, every time.

**Interception ledger.** When a rule fires and prevents a repeat
correction, Muse appends one line to the friction log:
`date · rule id · intercepted`. At review time, rules with interceptions
and no recurrences are working; rules with neither are retirement
candidates; rules with recurrences despite firing need a stronger
compensation, not a louder reminder.

**Friction tags, not transcripts.** Between reviews, repeated corrections
get logged as pattern tags only (`2027-01-05 · directional-feedback ·
rework`). No quotes, no names, no sensitive content. Three tags of the
same pattern trigger an early one-pattern review proposal.

**Approval as options.** Review proposals should arrive as tappable
choices with a recommendation and reasons, not as a wall of text you must
parse. Approving is one tap; the save happens after, and Muse reports
the exact file and section it changed.

**Expiry and caps.** Every rule carries a review date, default 30 days.
Keep at most about a dozen active rules; retire before adding. A contract
Muse cannot hold in working memory is a contract it will not follow.

**What not to do on Muse:**

- Do not paste the contract into `SOUL.md` or `AGENTS.md`. Those are
  persona and operating manuals; the contract is a living, expiring
  agreement and belongs in memory topics where review can edit it.
- Do not let background memory jobs silently rewrite rules. Background
  upkeep may append friction tags; rule text changes only with approval.
- Do not run the weekly review in the main chat. A dedicated side chat
  keeps proposals visible but out of the way, and its history becomes the
  audit trail of what was proposed, approved, and retired.

## Installing the skill

Ask Muse: "Install the CoCalibrate skill from
github.com/SultanSah/co-calibrate into my custom skills." Muse copies
`SKILL.md` to `~/workspace/custom-skills/co-calibrate/SKILL.md` and can
then run the loop whenever you say "calibrate how we work" or when the
same correction appears three times. Review the file before first use;
a skill is instructions Muse will follow, so read what you install.

## Checking it works

1. Ask: "Show me my collaboration contract and where it is saved."
   Muse should read it back from the topic file.
2. Trigger one rule in a fresh side chat and watch the compensation fire.
3. After the first weekly review, check the side chat: proposals with
   evidence counts, or an honest "no proposals this week".
