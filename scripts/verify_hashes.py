#!/usr/bin/env python3
import argparse
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DEFAULT_MASTER = "KEO-UDVI-EBP_maitre-master/KEO-UDVI-EBP_maitre-master/keo-udvi-ebp.md"
EXPECTED_RAW = "65e67e76a59fe92ed54729ffcf44d0b4c254bfe28fe0f14fc4a9f76e73fc7ee3"
EXPECTED_NORMALIZED = "781d7e204effcbec62d11e503abd666915a54918d70b7200ce3913dcc6b16f90"
EXPECTED_BYTES = 191917
EXPECTED_LINES = 1997


def sha256(data):
    return hashlib.sha256(data).hexdigest()


def normalized_bytes(data):
    return b"".join(
        line
        for line in data.splitlines(keepends=True)
        if not line.startswith(b"**SHA-256:**")
    )


def inspect_master(path):
    data = path.read_bytes()
    try:
        data.decode("utf-8")
        utf8_valid = True
    except UnicodeDecodeError:
        utf8_valid = False
    return {
        "path": str(path),
        "bytes": len(data),
        "lines": len(data.splitlines()),
        "newline_count": data.count(b"\n"),
        "utf8_valid": utf8_valid,
        "sha256_raw": sha256(data),
        "sha256_normalized": sha256(normalized_bytes(data)),
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--master", default=DEFAULT_MASTER)
    parser.add_argument("--expected-raw", default=EXPECTED_RAW)
    parser.add_argument("--expected-normalized", default=EXPECTED_NORMALIZED)
    parser.add_argument("--expected-bytes", type=int, default=EXPECTED_BYTES)
    parser.add_argument("--expected-lines", type=int, default=EXPECTED_LINES)
    args = parser.parse_args()
    path = Path(args.master)
    if not path.is_absolute():
        path = ROOT / path
    try:
        result = inspect_master(path)
    except OSError as exc:
        print(json.dumps({"ok": False, "error": str(exc)}, ensure_ascii=False))
        return 1
    checks = {
        "utf8": result["utf8_valid"],
        "bytes": result["bytes"] == args.expected_bytes,
        "lines": result["lines"] == args.expected_lines,
        "sha256_raw": result["sha256_raw"] == args.expected_raw,
        "sha256_normalized": result["sha256_normalized"] == args.expected_normalized,
    }
    result["checks"] = checks
    result["ok"] = all(checks.values())
    print(json.dumps(result, ensure_ascii=False, indent=2, sort_keys=True))
    return 0 if result["ok"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
