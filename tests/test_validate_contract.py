import copy
import json
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "scripts"))
from validate_contract import validate  # noqa: E402

EXAMPLE = pathlib.Path(__file__).resolve().parents[1] / "examples" / "example-contract.json"


def load():
    return json.loads(EXAMPLE.read_text(encoding="utf-8"))


def test_example_is_valid():
    assert validate(load()) == []


def test_missing_ask_threshold_fails():
    contract = load()
    del contract["rules"][0]["ask_when"]
    assert any("ask_when" in e for e in validate(contract))


def test_active_rule_without_evidence_must_be_low_confidence():
    contract = load()
    contract["rules"][0]["evidence_count"] = 0
    contract["rules"][0]["confidence"] = "high"
    assert any("zero evidence" in e for e in validate(contract))


def test_retired_rule_needs_reason():
    contract = load()
    contract["rules"][2]["retired_reason"] = ""
    assert any("retired_reason" in e for e in validate(contract))


def test_duplicate_ids_fail():
    contract = copy.deepcopy(load())
    contract["rules"][1]["id"] = contract["rules"][0]["id"]
    assert any("duplicate" in e for e in validate(contract))


if __name__ == "__main__":
    for name, fn in sorted(globals().items()):
        if name.startswith("test_"):
            fn()
            print(f"ok {name}")
