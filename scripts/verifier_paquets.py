#!/usr/bin/env python3
"""Vérifie que chaque paquet KEO se charge : structure, noms, liens, tableaux, tailles, maître identique.

  python3 scripts/verifier_paquets.py [archive.zip]
"""
import ast
import csv
import hashlib
import io
import json
import re
import sys
import zipfile
from pathlib import Path

DEPOT = Path(__file__).resolve().parents[1]
COMPETENCES = {"keo-skill-competence-skills.zip": "keo-udvi-ebp",
               "keo-agent-orchestration-workflows-agents.zip": "keo-agent-orchestration-workflows-agents",
               "keo-memoire-knowledge-connaissances.zip": "keo-memoire-knowledge-connaissances"}
PLUGIN = "keo-plugins-briques-plugins.zip"
MCP = "https://keo-knowledge-bridge.lovable.app/mcp"
erreurs = []


def test(ok, message):
    if not ok:
        erreurs.append(message)


def entete(texte):
    m = re.match(r"---\n(.*?)\n---\n", texte, re.S)
    d = dict(re.findall(r"^([\w-]+): (.*)$", m.group(1), re.M)) if m else {}
    return {k: v.strip().strip('"') for k, v in d.items()}


def competence(f, racine, nom_zip):
    e = entete(f.get(f"{racine}/SKILL.md", b"").decode())
    nom = racine.rsplit("/", 1)[-1]
    test(e.get("name") == nom and re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", nom) and len(nom) <= 64,
         f"{nom_zip} : name « {e.get('name')} » différent du dossier « {nom} »")
    test(0 < len(e.get("description", "")) <= 200, f"{nom_zip} : description de {len(e.get('description', ''))} caractères")
    test(set(e) <= {"name", "description"}, f"{nom_zip} : champs d'en-tête en trop")
    t = f[f"{racine}/SKILL.md"].decode() if f"{racine}/SKILL.md" in f else ""
    test("idées de suicide" in t[:2500], f"{nom_zip} : consignes de crise absentes du début de {racine}/SKILL.md")


def verifier(chemin):
    v = json.loads((DEPOT / "VERSION.json").read_text(encoding="utf-8"))
    m, copies = v["maitre"], 0
    with zipfile.ZipFile(chemin) as a:
        test(a.testzip() is None, "archive abîmée")
        zips = {n: a.read(n) for n in a.namelist() if n.endswith(".zip")}
        test(sorted(set(a.namelist()) - set(zips)) == ["MANIFEST-ZIP.md", "README.md"], "contenu inattendu dans l'archive")
    test(set(zips) == set(v["paquets"]), "les six paquets ne correspondent pas à VERSION.json")
    for nom, data in zips.items():
        test(hashlib.sha256(data).hexdigest() == v["paquets"].get(nom, {}).get("sha256"), f"{nom} : empreinte différente")
        with zipfile.ZipFile(io.BytesIO(data)) as z:
            test(z.testzip() is None, f"{nom} abîmé")
            f = {n: z.read(n) for n in z.namelist()}
            test(len(f) == len(z.namelist()), f"{nom} : fichiers en double")
        racines = {n.split("/")[0] for n in f}
        test(len(racines) == 1, f"{nom} : un seul dossier attendu, trouvé {sorted(racines)}")
        racine = next(iter(racines))
        for n, b in f.items():
            test(".." not in n.split("/") and not n.startswith("/") and "\\" not in n, f"{nom} : chemin dangereux {n}")
            test(not n.endswith(".zip"), f"{nom} : ZIP imbriqué {n}")
            if n.endswith("/keo-udvi-ebp.md"):
                copies += 1
                test(hashlib.sha256(b).hexdigest() == m["sha256_brut"], f"{nom} : maître différent, {n}")
            if n.endswith((".md", ".txt", ".csv", ".json", ".yaml", ".yml", ".py", ".sh")):
                try:
                    t = b.decode("utf-8")
                except UnicodeDecodeError:
                    erreurs.append(f"{nom} : {n} n'est pas en UTF-8")
                    continue
                if n.endswith(".json"):
                    try:
                        json.loads(t)
                    except ValueError:
                        erreurs.append(f"{nom} : JSON invalide, {n}")
                elif n.endswith(".py"):
                    try:
                        ast.parse(t)
                    except SyntaxError:
                        erreurs.append(f"{nom} : Python invalide, {n}")
                elif n.endswith(".csv"):
                    lignes = [l for l in csv.reader(io.StringIO(t)) if l]
                    mauvaises = [i + 1 for i, l in enumerate(lignes) if len(l) != len(lignes[0])]
                    test(not mauvaises, f"{nom} : colonnes incorrectes, {n}, lignes {mauvaises[:5]}")
                elif n.endswith(".md"):
                    for lien in re.findall(r"\]\((?!https?:|mailto:|#)([^)\s#]+)", re.sub(r"```.*?```", "", t, flags=re.S)):
                        base = n.rsplit("/", 1)[0].split("/")
                        for p in lien.split("/"):
                            base = base[:-1] if p == ".." else base if p in (".", "") else base + [p]
                        cible = "/".join(base)
                        test(cible in f or any(k.startswith(cible + "/") for k in f), f"{nom} : lien cassé {lien} dans {n}")
                # une mention du maître inclus doit pointer vers un fichier réellement présent
                if "source/keo-udvi-ebp.md" in t and "CHANGELOG" not in n and (nom in COMPETENCES or nom == PLUGIN):
                    haut = f"{racine}/skills/keo-udvi-ebp" if "/skills/keo-udvi-ebp/" in n or nom == PLUGIN else racine
                    test(f"{haut}/source/keo-udvi-ebp.md" in f, f"{nom} : {n} cite source/keo-udvi-ebp.md, absent")
        if nom in COMPETENCES:
            test(racine == COMPETENCES[nom], f"{nom} : dossier {racine} inattendu")
            competence(f, racine, nom)
            test(len(f) <= 100, f"{nom} : {len(f)} fichiers (limite 100)")
            test(max(map(len, f.values())) < 1_000_000, f"{nom} : un fichier dépasse 1 Mo")
            test(sum(n.rsplit("/", 1)[-1].upper() == "SKILL.MD" for n in f) == 1, f"{nom} : un seul SKILL.md attendu")
        if nom == PLUGIN:
            for s in ("keo-udvi-ebp", "keo-orchestration"):
                competence(f, f"{racine}/skills/{s}", nom)
            for c in (".claude-plugin/plugin.json", "plugin.json"):
                o = json.loads(f.get(f"{racine}/{c}", b"{}"))
                test((o.get("name"), o.get("version")) == ("keo-udvi-ebp", v["version_plugin"]), f"{nom} : {c} incorrect")
            for c, cle in ((".mcp.json", "url"), ("mcp.json", "url"), ("gemini-extension.json", "httpUrl")):
                o = json.loads(f.get(f"{racine}/{c}", b"{}"))
                test(o.get("mcpServers", {}).get("keo-knowledge-bridge", {}).get(cle) == MCP, f"{nom} : {c} sans adresse MCP")
            h = json.loads(f.get(f"{racine}/hooks/hooks.json", b"{}")).get("hooks", {}).get("SessionStart", [{}])
            test("hooks/demarrage.txt" in json.dumps(h), f"{nom} : règle de crise non chargée au démarrage")
            t = f.get(f"{racine}/hooks/demarrage.txt", b"").decode()
            test("idées de suicide" in t and "aucun numéro" in t and "demander le pays" in t, f"{nom} : hooks/demarrage.txt incomplet")
            roles = [n for n in f if re.fullmatch(rf"{re.escape(racine)}/agents/keo-[a-z-]+\.md", n)]
            test(len(roles) == 6 and all(entete(f[n].decode()).get("name") == n.rsplit("/", 1)[-1][:-3] for n in roles),
                 f"{nom} : six rôles attendus")
            test(not any(n.startswith(f"{racine}/bin/") for n in f), f"{nom} : dossier bin/ refusé par Claude")
        if nom.startswith("keo-custom"):
            for n, limite in (("1-COMPTE.txt", 1500), ("2-PROJET-OU-BOT.txt", 4000)):
                t = f.get(f"{racine}/{n}", b"").decode()
                test(0 < len(t) <= limite and "suicide" in t, f"{nom} : {n}, longueur {len(t)}")
        if nom.startswith("keo-memoire"):
            t = f.get(f"{racine}/KEO-ESSENTIEL.md", b"").decode()
            test(0 < len(t) <= 10000 and all(f"{p}{i:03d}" in t for p, k in (("PSY", 30), ("MS", 60)) for i in range(1, k + 1)),
                 f"{nom} : KEO-ESSENTIEL.md incomplet ou trop long")
            t = f.get(f"{racine}/KEO-CONNAISSANCES.md", b"").decode()
            test(all(re.search(rf"^#+ {p}{i:03d} — ", t, re.M) for p, k in (("PSY", 30), ("MS", 60)) for i in range(1, k + 1)),
                 f"{nom} : KEO-CONNAISSANCES.md ne contient pas les 90 fiches")
            test("§22.4" in t and "3114" in t, f"{nom} : KEO-CONNAISSANCES.md sans les numéros du §22")
    test(copies == 5, f"5 copies du maître attendues, {copies} trouvées")
    return v


if __name__ == "__main__":
    v = verifier(sys.argv[1] if len(sys.argv) > 1 else DEPOT / "iZqojhNDhmHpdXZN.zip")
    print("\n".join(erreurs) if erreurs else f"KEO {v['version']}, paquets révision {v['revision_paquets']} : six paquets chargeables, contrôles réussis.")
    sys.exit(1 if erreurs else 0)
