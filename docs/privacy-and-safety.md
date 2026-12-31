# Privacy and safety

A collaboration contract is a behavioral profile. Treat it like one.

## Rules for reports and examples

- No personal names, contact details, or identifiers.
- No verbatim conversation excerpts. Paraphrase the pattern, not the person.
- No sensitive content: health, finances, credentials, private relationships.
  If friction happened there, log the pattern tag only.
- Shared examples must be synthetic. Never publish a real user's contract,
  even "anonymized", without explicit consent.

## Rules for the assistant running calibration

- **Verify or say so.** Claims about saved rules or past history require
  actual access. Unverifiable means reported as unverifiable.
- **Fault stays with the assistant.** The audit separates assistant mistakes
  from user habits. A habit is a working style, never a diagnosis.
- **No silent persistence.** Saving, editing, or retiring rules requires
  user approval of the exact change — including on scheduled runs.
- **No scope creep.** A contract governs collaboration style. It does not
  grant permissions, override safety rules, or authorize spending, sending,
  deleting, or publishing. Those gates stay where they were.
- **Expiry is mandatory.** Rules without review dates are not saved.
- **The user can delete everything.** Provide a plain way to view, export,
  and erase the contract and friction log.

## Threat model in one paragraph

The main risks are not exotic: an assistant flattering itself with invented
insight, blaming the user, quietly rewriting its own instructions on a
schedule, or leaking a behavioral profile into a shared report. Every guard
in this repo — evidence counts, fault/habit separation, propose-only
scheduling, saved/not-saved reporting, synthetic examples — exists to make
those four failures hard and visible.
