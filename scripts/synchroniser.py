#!/usr/bin/env python3
"""Garde les trois dépôts KEO et les services en ligne sur la même version.

  python3 scripts/synchroniser.py --canonique CHEMIN --archive CHEMIN              recopie depuis ce dépôt
  python3 scripts/synchroniser.py --canonique CHEMIN --archive CHEMIN --verifier   compare sans rien écrire
  python3 scripts/synchroniser.py --en-ligne                                       compare ce qui est publié

Référence unique : VERSION.json de ce dépôt. Aucune publication : la commande modifie
des dossiers locaux, une personne relit puis fusionne.
"""
import argparse
import hashlib
import json
import shutil
import sys
import urllib.request
from pathlib import Path

from construire import AGENT, DEPOT, IGNORES, PLUGIN, SKILL, esp, fichiers

BRUT = "https://raw.githubusercontent.com/av974/"
MCP = "https://keo-knowledge-bridge.lovable.app/mcp"
A2A = ("https://keo-udvi-ebp-a2a.onrender.com", "https://kintsugiethosomni-keo-udvi-ebp-a2a.hf.space")
P = DEPOT / PLUGIN / PLUGIN
VERS_CANONIQUE = [  # (source, destination)
    (DEPOT / SKILL / "keo-udvi-ebp", ".agents/skills/keo-udvi-ebp"),
    (P / "skills" / "keo-orchestration", ".agents/skills/keo-orchestration"),
    (DEPOT / AGENT / AGENT / "agents", "agents"),
    (P / "hooks", "hooks"),
    (P / "connexions" / "keo_a2a_mcp.py", "connexions/keo_a2a_mcp.py"),
    (DEPOT / "VERSION.json", "VERSION.json"),
]
VERS_ARCHIVE = [(DEPOT / n, n) for n in ("iZqojhNDhmHpdXZN.zip", "MANIFEST-ZIP.md", "VERSION.json")]


def sha(b):
    return hashlib.sha256(b).hexdigest()


def arbre(p):
    if p.is_file():
        return {"": sha(p.read_bytes())}
    return {f.relative_to(p).as_posix(): sha(f.read_bytes()) for f in fichiers(p)} if p.is_dir() else {}


def recopier(cible, plan, verifier):
    ecarts = []
    for src, rel in plan:
        dst = cible / rel
        if arbre(src) == arbre(dst):
            continue
        ecarts.append(rel)
        if not verifier:
            if src.is_dir():
                if dst.is_dir():
                    shutil.rmtree(dst)
                shutil.copytree(src, dst, ignore=shutil.ignore_patterns(*IGNORES, "*.pyc"))
            else:
                dst.parent.mkdir(parents=True, exist_ok=True)
                shutil.copyfile(src, dst)
    return ecarts


def empreintes_canonique(cible):
    """documents.sha256 : garde la liste des autres documents, recalcule celle de la compétence."""
    p = cible / "documents.sha256"
    noms = [l.split("  ", 1)[1] for l in p.read_text(encoding="utf-8").splitlines()]
    gere = [rel for _, rel in VERS_CANONIQUE]
    noms = [n for n in noms if not any(n == g or n.startswith(g + "/") for g in gere)]
    for g in gere:
        q = cible / g
        noms += [g] if q.is_file() else [f"{g}/{f.relative_to(q).as_posix()}" for f in fichiers(q)]
    p.write_text("".join(f"{sha((cible / n).read_bytes())}  {n}\n" for n in sorted(noms)), encoding="utf-8")


def lire(url, corps=None):
    e = {"User-Agent": "KEO-Client/1.0", "Cache-Control": "no-cache"}
    if corps is not None:
        e.update({"Content-Type": "application/json", "Accept": "application/json, text/event-stream"})
        corps = json.dumps(corps).encode()
    with urllib.request.urlopen(urllib.request.Request(url, corps, e), timeout=60) as r:
        return r.read(20_000_000)


def en_ligne(v):
    m, a = v["maitre"], v["archive"]
    tests = [("Maître, dépôt canonique", BRUT + "keo-udvi-ebp/main/keo-udvi-ebp.md", lambda b: sha(b) == m["sha256_brut"])]
    for d in ("KEO-UDVI-EBP-PACK", "KEO-UDVI-EBP-ARCHIVE"):
        tests.append((f"Archive, {d}", f"{BRUT}{d}/main/{a['fichier']}", lambda b: sha(b) == a["sha256"]))
    for d in ("KEO-UDVI-EBP-PACK", "KEO-UDVI-EBP-ARCHIVE", "keo-udvi-ebp"):
        tests.append((f"VERSION.json, {d}", f"{BRUT}{d}/main/VERSION.json", lambda b: json.loads(b) == v))
    for h in A2A:
        tests.append((f"Agent A2A, {h}", h + "/health", lambda b: json.loads(b).get("maitre_conforme") is True))
    ok = True
    for nom, url, controle in tests:
        try:
            bon, detail = controle(lire(url)), ""
        except (OSError, ValueError) as e:
            bon, detail = False, f" ({type(e).__name__} {getattr(e, 'code', '')})"
        ok &= bon
        print(("Conforme   " if bon else "À corriger ") + nom + detail)
    try:
        r = lire(MCP, {"jsonrpc": "2.0", "id": 1, "method": "tools/call", "params": {"name": "keo_status", "arguments": {}}}).decode()
        bon = m["sha256_normalise"] in r and v["version"] in r
    except OSError as e:
        bon, r = False, type(e).__name__
    print(("Conforme   " if bon else "À corriger ") + "Serveur MCP, keo_status")
    return 0 if ok and bon else 1


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--canonique", type=Path)
    ap.add_argument("--archive", type=Path)
    ap.add_argument("--verifier", action="store_true")
    ap.add_argument("--en-ligne", action="store_true")
    o = ap.parse_args()
    v = json.loads((DEPOT / "VERSION.json").read_text(encoding="utf-8"))
    if o.en_ligne:
        return en_ligne(v)
    if not (o.canonique or o.archive):
        ap.error("indiquer --canonique, --archive ou --en-ligne")
    ecarts = []
    if o.canonique:
        if sha((o.canonique / "keo-udvi-ebp.md").read_bytes()) != v["maitre"]["sha256_brut"]:
            sys.exit("Le maître du dépôt canonique est différent : rien n'est recopié.")
        ecarts += recopier(o.canonique, VERS_CANONIQUE, o.verifier)
        if not o.verifier:
            empreintes_canonique(o.canonique)
    if o.archive:
        ancien = o.archive / "VERSION.json"
        avant = json.loads(ancien.read_text(encoding="utf-8"))["archive"] if ancien.is_file() else None
        ecarts += recopier(o.archive, VERS_ARCHIVE, o.verifier)
        guide = o.archive / "livrables_finaux" / "PROMPTS_INSTALLATION_GITHUB.md"
        if avant and avant != v["archive"] and not o.verifier and guide.is_file():
            t = guide.read_text(encoding="utf-8").replace(avant["sha256"], v["archive"]["sha256"])
            t = t.replace(f"{esp(avant['octets'])} octets", f"{esp(v['archive']['octets'])} octets")
            guide.write_text(t, encoding="utf-8")
    if o.verifier:
        print("\n".join(f"À recopier : {e}" for e in ecarts) or "Les dépôts sont identiques.")
        return 1 if ecarts else 0
    print("Recopié : " + (", ".join(ecarts) or "rien, tout est déjà à jour"))
    return 0


if __name__ == "__main__":
    sys.exit(main())
