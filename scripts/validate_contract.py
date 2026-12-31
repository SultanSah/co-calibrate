#!/usr/bin/env python3
"""Validate a CoCalibrate contract JSON file. Zero dependencies.

Usage: python3 scripts/validate_contract.py <contract.json> [...]

Checks structure plus the method's hard rules: every rule has a trigger,
compensation, preserve-list, ask threshold, evidence, and a review date;
retired rules carry a reason; active rules need at least one piece of
evidence or low confidence explicitly marked.
"""

import json
import re
import sys
from datetime import date

REQUIRED = [
    "id", "trigger", "habit", "compensation", "preserve", "ask_when",
    "evidence_count", "confidence", "scope", "status", "review_at",
]
ID_RE = re.compile(r"^CC-[0-9]{3,}$")
VERSION_RE = re.compile(r"^[0-9]+\.[0-9]+\.[0-9]+$")


def check_date(value, field, errors):
    try:
        date.fromisoformat(value)
    except (ValueError, TypeError):
        errors.append(f"{field}: not an ISO date: {value!r}")


def validate(contract):
    errors = []
    if not isinstance(contract, dict):
        return ["contract must be a JSON object"]
    if not VERSION_RE.match(str(contract.get("version", ""))):
        errors.append("version: must look like 0.1.0")
    rules = contract.get("rules")
    if not isinstance(rules, list) or not rules:
        errors.append("rules: must be a non-empty list")
        return errors

    seen_ids = set()
    for i, rule in enumerate(rules):
        where = f"rules[{i}]"
        if not isinstance(rule, dict):
            errors.append(f"{where}: must be an object")
            continue
        for field in REQUIRED:
            if field not in rule:
                errors.append(f"{where}: missing {field}")
        rid = rule.get("id", "")
        if not ID_RE.match(str(rid)):
            errors.append(f"{where}: id must look like CC-001, got {rid!r}")
        if rid in seen_ids:
            errors.append(f"{where}: duplicate id {rid}")
        seen_ids.add(rid)
        for field in ("trigger", "habit", "compensation", "preserve", "ask_when", "scope"):
            if field in rule and not str(rule[field]).strip():
                errors.append(f"{where}: {field} must not be empty")
        if rule.get("confidence") not in ("high", "medium", "low"):
            errors.append(f"{where}: confidence must be high|medium|low")
        if rule.get("status") not in ("proposed", "active", "retired"):
            errors.append(f"{where}: status must be proposed|active|retired")
        count = rule.get("evidence_count")
        if not isinstance(count, int) or count < 0:
            errors.append(f"{where}: evidence_count must be an integer >= 0")
        elif rule.get("status") == "active" and count == 0 and rule.get("confidence") != "low":
            errors.append(
                f"{where}: active rule with zero evidence must be marked low confidence"
            )
        if "review_at" in rule:
            check_date(rule["review_at"], f"{where}.review_at", errors)
        if rule.get("status") == "retired" and not str(rule.get("retired_reason", "")).strip():
            errors.append(f"{where}: retired rule needs retired_reason")
    return errors


def main(argv):
    if len(argv) < 2:
        print(__doc__)
        return 2
    failed = False
    for path in argv[1:]:
        try:
            with open(path, encoding="utf-8") as fh:
                contract = json.load(fh)
        except (OSError, json.JSONDecodeError) as exc:
            print(f"FAIL {path}: {exc}")
            failed = True
            continue
        errors = validate(contract)
        if errors:
            failed = True
            print(f"FAIL {path}")
            for err in errors:
                print(f"  - {err}")
        else:
            active = sum(1 for r in contract["rules"] if r["status"] == "active")
            print(f"OK   {path} ({len(contract['rules'])} rules, {active} active)")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
