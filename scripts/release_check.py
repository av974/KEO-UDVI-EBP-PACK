#!/usr/bin/env python3
import argparse
import hashlib
import io
import json
import re
import zipfile
from pathlib import Path

from verify_hashes import (
    DEFAULT_MASTER,
    EXPECTED_NORMALIZED,
    EXPECTED_RAW,
    ROOT,
    inspect_master,
    normalized_bytes,
    sha256,
)

ROW = re.compile(r"^\| `([^`]+\.zip)` \| ([\d, ]+) \| `([0-9a-f]{64})` \|", re.MULTILINE)


def manifest_rows(path):
    rows = {}
    for match in ROW.finditer(path.read_text(encoding="utf-8")):
        rows[match.group(1)] = (
            int(match.group(2).replace(",", "").replace(" ", "")),
            match.group(3),
        )
    return rows


def check(condition, name, details=None):
    item = {"name": name, "ok": bool(condition)}
    if details is not None:
        item["details"] = details
    return item


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--master", default=DEFAULT_MASTER)
    parser.add_argument("--zip", default="iZqojhNDhmHpdXZN.zip")
    parser.add_argument("--manifest", default="MANIFEST-ZIP.md")
    parser.add_argument("--sidecar", default="MANIFEST-ZIP.sha256")
    args = parser.parse_args()
    master_path = Path(args.master)
    zip_path = Path(args.zip)
    manifest_path = Path(args.manifest)
    sidecar_path = Path(args.sidecar)
    for name in ("master", "zip", "manifest", "sidecar"):
        value = locals()[name + "_path"]
        if not value.is_absolute():
            value = ROOT / value
            if name == "master":
                master_path = value
            elif name == "zip":
                zip_path = value
            elif name == "manifest":
                manifest_path = value
            else:
                sidecar_path = value
    checks = []
    try:
        master = inspect_master(master_path)
        text = master_path.read_text(encoding="utf-8")
        checks.extend(
            [
                check(master["bytes"] == 189793, "maître_taille", master["bytes"]),
                check(master["lines"] == 1961, "maître_lignes", master["lines"]),
                check(master["sha256_raw"] == EXPECTED_RAW, "maître_sha256_brut", master["sha256_raw"]),
                check(
                    master["sha256_normalized"] == EXPECTED_NORMALIZED,
                    "maître_sha256_normalisé",
                    master["sha256_normalized"],
                ),
                check("**Version:** V15.9.1-FINALE" in text, "version"),
                check(
                    "**Signature:** KEO-UDVI-EBP-V15.9.1-FINALE-2026-12-22" in text,
                    "signature",
                ),
                check(
                    f"**SHA-256:** `{EXPECTED_NORMALIZED}`" in text,
                    "empreinte_dans_en_tête",
                ),
            ]
        )
        rows = manifest_rows(manifest_path)
        checks.append(check(bool(rows), "manifest_six_archives", len(rows)))
        archive_data = zip_path.read_bytes()
        archive_hash = sha256(archive_data)
        sidecar_match = re.search(r"([0-9a-f]{64})\s+([^\s]+)", sidecar_path.read_text(encoding="utf-8"))
        checks.append(check(bool(sidecar_match), "sidecar_présent"))
        if sidecar_match:
            checks.append(
                check(
                    sidecar_match.group(1) == archive_hash,
                    "archive_sha256",
                    {"observed": archive_hash, "expected": sidecar_match.group(1)},
                )
            )
        expected_entries = set(rows) | {"README.md", "MANIFEST-ZIP.md"}
        with zipfile.ZipFile(io.BytesIO(archive_data)) as archive:
            names = {info.filename for info in archive.infolist() if not info.is_dir()}
            unexpected = sorted(names - expected_entries)
            missing = sorted(expected_entries - names)
            checks.append(check(not unexpected, "aucun_fichier_non_listé", unexpected))
            checks.append(check(not missing, "aucun_fichier_manquant", missing))
            for name, (expected_size, expected_hash) in sorted(rows.items()):
                if name not in names:
                    continue
                data = archive.read(name)
                checks.append(
                    check(
                        len(data) == expected_size and sha256(data) == expected_hash,
                        "zip_" + name,
                        {"bytes": len(data), "sha256": sha256(data)},
                    )
                )
            nested_name = "KEO-UDVI-EBP_maitre-master.zip"
            if nested_name in names:
                with zipfile.ZipFile(io.BytesIO(archive.read(nested_name))) as nested:
                    master_names = [name for name in nested.namelist() if name.endswith("keo-udvi-ebp.md")]
                    nested_ok = False
                    nested_hash = None
                    for name in master_names:
                        data = nested.read(name)
                        nested_hash = sha256(data)
                        nested_ok = nested_hash == EXPECTED_RAW and len(data) == 189793
                    checks.append(check(nested_ok, "maître_dans_archive", nested_hash))
    except (OSError, KeyError, zipfile.BadZipFile, UnicodeDecodeError) as exc:
        checks.append(check(False, "erreur", str(exc)))
    result = {"ok": all(item["ok"] for item in checks), "checks": checks}
    print(json.dumps(result, ensure_ascii=False, indent=2, sort_keys=True))
    return 0 if result["ok"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
