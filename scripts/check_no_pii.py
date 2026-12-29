#!/usr/bin/env python3
import argparse
import json
import re
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
EXTENSIONS = {".md", ".txt", ".json", ".yml", ".yaml"}
SKIPPED_DIRECTORIES = {".git", "__pycache__", "node_modules", "dist"}
PUBLIC_DOMAINS = {"balise-psy.re"}
PUBLIC_NUMBERS = {"15", "112", "114", "118", "119", "3114", "3133", "3919", "3018"}
EMAIL = re.compile(r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b")
PHONE = re.compile(r"(?<!\d)(?:\+33|0)[1-9](?:[ .-]?\d{2}){4}(?!\d)")
# Une empreinte SHA-256 peut contenir une suite de chiffres qui ressemble à un téléphone.
HASH = re.compile(r"\b[0-9a-f]{64}\b")
ADDRESS = re.compile(
    r"\b\d{1,5}[ \t]+(?:[A-Za-zÀ-ÿ'’-]+[ \t]+)?"
    r"(?:rue|avenue|av\.|boulevard|bd\.?|place|impasse|chemin|route)\b",
    re.IGNORECASE,
)
PERSONAL_LABEL = re.compile(r"\b(?:domiciliée|allocataire|née le|tél\.)\b", re.IGNORECASE)
SECRET = re.compile(
    r"\b(?:ghp_[A-Za-z0-9]{20,}|github_pat_[A-Za-z0-9_]{20,}|AKIA[A-Z0-9]{16}|sk-[A-Za-z0-9]{20,})\b"
)


def line_findings(line):
    counts = Counter()
    for match in EMAIL.finditer(line):
        domain = match.group(0).rsplit("@", 1)[-1].lower()
        if domain not in PUBLIC_DOMAINS:
            counts["email"] += 1
    for match in PHONE.finditer(HASH.sub("", line)):
        number = re.sub(r"\D", "", match.group(0))
        if number not in PUBLIC_NUMBERS:
            counts["telephone"] += 1
    if ADDRESS.search(line):
        counts["adresse_potentielle"] += 1
    if PERSONAL_LABEL.search(line):
        counts["champ_personnel_potential"] += 1
    if SECRET.search(line):
        counts["secret_potentiel"] += 1
    return counts


def scan_file(path, root):
    try:
        text = path.read_text(encoding="utf-8")
    except (OSError, UnicodeDecodeError):
        return []
    findings = []
    for line_number, line in enumerate(text.splitlines(), 1):
        for kind, count in line_findings(line).items():
            findings.append(
                {
                    "path": str(path.relative_to(root)),
                    "line": line_number,
                    "kind": kind,
                    "occurrences": count,
                }
            )
    return findings


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--root", default=str(ROOT))
    parser.add_argument("--fail-on-findings", action="store_true")
    args = parser.parse_args()
    root = Path(args.root).resolve()
    findings = []
    files_scanned = 0
    for path in sorted(root.rglob("*")):
        if not path.is_file() or any(part in SKIPPED_DIRECTORIES for part in path.parts):
            continue
        if path.suffix.lower() not in EXTENSIONS:
            continue
        files_scanned += 1
        findings.extend(scan_file(path, root))
    result = {
        "ok": not findings,
        "files_scanned": files_scanned,
        "findings": findings,
        "note": "Les valeurs détectées ne sont pas affichées.",
    }
    print(json.dumps(result, ensure_ascii=False, indent=2, sort_keys=True))
    if findings and args.fail_on_findings:
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
