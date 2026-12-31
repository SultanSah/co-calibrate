# Contributing

CoCalibrate stays small on purpose. Contributions that keep it small are
welcome; contributions that add dashboards, accounts, or telemetry are not.

Good contributions:

- Prompt translations. Keep the four steps and the hard rules intact:
  evidence-only, fault/habit separation, preserve approved work,
  ask threshold, consent before saving, saved/not-saved report.
- Scheduler recipes for specific platforms, with the propose-only and
  approval-gated properties preserved and stated.
- Synthetic examples of new friction patterns. Never real user data,
  never verbatim conversations, even anonymized.
- Validator improvements with tests.

Before opening a pull request, run:

```bash
python3 scripts/validate_contract.py examples/example-contract.json
python3 tests/test_validate_contract.py
```
