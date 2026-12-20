#!/usr/bin/env python3
import argparse
import json
import re
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DEFAULT_MASTER = "KEO-UDVI-EBP_maitre-master/KEO-UDVI-EBP_maitre-master/keo-udvi-ebp.md"
HEADING = re.compile(r"^### (PSY|MS)(\d{3}) —", re.MULTILINE)
EXPECTED = {"PSY": set(range(1, 31)), "MS": set(range(1, 61))}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--master", default=DEFAULT_MASTER)
    args = parser.parse_args()
    path = Path(args.master)
    if not path.is_absolute():
        path = ROOT / path
    try:
        text = path.read_text(encoding="utf-8")
    except OSError as exc:
        print(json.dumps({"ok": False, "error": str(exc)}, ensure_ascii=False))
        return 1
    found = {"PSY": Counter(), "MS": Counter()}
    for kind, number in HEADING.findall(text):
        found[kind][int(number)] += 1
    result = {"ok": True, "master": str(path)}
    for kind in ("PSY", "MS"):
        expected = EXPECTED[kind]
        actual = set(found[kind])
        missing = sorted(expected - actual)
        unexpected = sorted(actual - expected)
        duplicates = sorted(number for number, count in found[kind].items() if count > 1)
        result[kind.lower()] = {
            "expected": len(expected),
            "observed": len(actual),
            "missing": [f"{kind}{number:03d}" for number in missing],
            "unexpected": [f"{kind}{number:03d}" for number in unexpected],
            "duplicates": [f"{kind}{number:03d}" for number in duplicates],
        }
        if missing or unexpected or duplicates or len(actual) != len(expected):
            result["ok"] = False
    print(json.dumps(result, ensure_ascii=False, indent=2, sort_keys=True))
    return 0 if result["ok"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
