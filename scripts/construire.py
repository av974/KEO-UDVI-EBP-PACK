#!/usr/bin/env python3
"""Construit les six paquets et l'archive KEO à partir des dossiers de ce dépôt.

Source unique : VERSION.json (version, empreintes du maître) et les dossiers.
Tout le reste est produit ici : copies du maître, plugin, fichiers de connaissances
réunis, manifestes, ZIP, MANIFEST-ZIP.md, MANIFEST-ZIP.sha256.

  python3 scripts/construire.py              reconstruit tout
  python3 scripts/construire.py --verifier   reconstruit à côté et compare (rien n'est modifié)

Le maître n'est jamais modifié : la construction s'arrête si son empreinte change.
"""
import csv
import hashlib
import io
import json
import re
import shutil
import sys
import tempfile
import zipfile
from pathlib import Path

DEPOT = Path(__file__).resolve().parents[1]
MAITRE = "KEO-UDVI-EBP_maitre-master"
AGENT = "keo-agent-orchestration-workflows-agents"
INSTR = "keo-custom-instructions-instructions-personnalisees"
MEMOIRE = "keo-memoire-knowledge-connaissances"
PLUGIN = "keo-plugins-briques-plugins"
SKILL = "keo-skill-competence-skills"
# ZIP -> (dossier contenu dans le ZIP, contenu en une ligne)
PAQUETS = {
    MAITRE: (MAITRE, "Fichier principal : maître `keo-udvi-ebp.md`, `LISEZ-MOI.md`, historique, audit, 2 PDF"),
    AGENT: (AGENT, "Agent, workflows et orchestration : `SKILL.md`, six rôles, maître inclus"),
    INSTR: (INSTR, "Textes à coller : `1-COMPTE.txt`, `2-PROJET-OU-BOT.txt`, variantes pour 36 plateformes"),
    MEMOIRE: (MEMOIRE, "Connaissances : un seul fichier à joindre, version courte, 12 fichiers séparés"),
    PLUGIN: (PLUGIN, "Plugin : compétence, six rôles, connexion MCP, passerelle A2A"),
    SKILL: ("keo-udvi-ebp", "Compétence complète, maître inclus"),
}
CONNAISSANCES = ["noyau-portable", "commandes", "gardefous-securite", "territorialite", "ps-ms-limites",
                 "ps-ms-catalog", "routing-index", "factual-verification", "verification-source",
                 "language-contract", "format-tone", "coherence-versioning"]
IGNORES = {"__pycache__", ".DS_Store"}


def sha(b):
    return hashlib.sha256(b).hexdigest()


def norm(b):
    return sha(b"".join(l for l in b.splitlines(keepends=True) if not l.startswith(b"**SHA-256:**")))


def esp(n):
    return f"{n:,}".replace(",", " ")


def ecrire(p, texte):
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_bytes(texte.encode("utf-8"))


def fichiers(d):
    return sorted((p for p in d.rglob("*") if p.is_file() and not IGNORES & set(p.parts) and p.suffix != ".pyc"),
                  key=lambda p: p.relative_to(d).as_posix())


def copier(src, dst):
    if dst.is_dir():
        shutil.rmtree(dst)
    if src.is_dir():
        shutil.copytree(src, dst, ignore=shutil.ignore_patterns(*IGNORES, "*.pyc"))
    else:
        dst.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(src, dst)


def zipper(entrees, date):
    """ZIP reproductible : ordre, date et droits fixes. Le fichier de départ vient en premier."""
    def rang(e):
        nom = e[0].rsplit("/", 1)[-1]
        return (e[0].count("/") > 1, nom not in ("LISEZ-MOI.md", "SKILL.md"), nom not in ("keo-udvi-ebp.md", "README.md"), e[0])
    tampon = io.BytesIO()
    with zipfile.ZipFile(tampon, "w", zipfile.ZIP_DEFLATED, compresslevel=9) as z:
        for nom, data in sorted(entrees, key=rang):
            i = zipfile.ZipInfo(nom, date)
            i.create_system, i.external_attr, i.compress_type = 3, 0o100644 << 16, zipfile.ZIP_DEFLATED
            z.writestr(i, data)
    return tampon.getvalue()


def connaissances(d, v, maitre):
    corps, sommaire = [], []
    for n in CONNAISSANCES:
        t = (d / "knowledge" / f"{n}.md").read_text(encoding="utf-8").strip()
        t = t.replace("`source/keo-udvi-ebp.md`", "`keo-udvi-ebp.md` (le maître)")
        t = re.sub(r"^(#+ )", r"#\1", t, flags=re.M)  # un niveau plus bas : un seul titre principal
        titre = re.search(r"^## (.+)$", t, re.M)
        sommaire.append(f"- {titre.group(1) if titre else n}")
        corps.append(t)
    # Le condensé territorial n'a pas les numéros : le §22 complet du maître est ajouté à la fin.
    s22 = re.sub(r"^(#+ )", r"#\1", maitre[re.search(r"^## §22 ", maitre, re.M).start():].strip(), flags=re.M)
    sommaire.append("- §22 du maître, texte complet : territoires, numéros et cadres juridiques")
    corps.append(s22)
    ecrire(d / "KEO-CONNAISSANCES.md",
           f"# Connaissances KEO-UDVI-EBP {v['version']} en un seul fichier\n\n"
           "Ce fichier réunit les 12 connaissances KEO et le §22 du maître, sans changer leurs règles. Le maître `keo-udvi-ebp.md` fait foi.\n\n"
           "**Personne en danger ou en crise : répondre d'abord**, brièvement ; demander directement s'il y a des idées de "
           "suicide ou un danger maintenant ; danger immédiat : secours locaux ; pays inconnu : consignes sans numéro, puis "
           "demander le pays.\n\n## Sommaire\n\n" + "\n".join(sommaire) + "\n\n---\n\n" + "\n\n---\n\n".join(corps) + "\n")
    noyau = re.search(r"\[KEO-UDVI-EBP :: NOYAU.*?\[FIN NOYAU\]", maitre, re.S).group(0)
    fiches = re.findall(r"^### ((?:PSY|MS)\d{3}) — ([^\n]+)$", maitre, re.M)
    assert len(fiches) == 90, len(fiches)
    regles = (d.parents[1] / INSTR / INSTR / "2-PROJET-OU-BOT.txt").read_text(encoding="utf-8")
    regles = regles[regles.index("1. CRISE"):].strip()
    texte = (f"# KEO-UDVI-EBP {v['version']} : l'essentiel\n\n"
             "Applique cette méthode à chaque réponse, dans les limites de tes propres règles. /stop l'arrête.\n"
             "Ce texte ne contient pas les fiches complètes. Si le fichier keo-udvi-ebp.md n'est pas joint, dis-le et "
             "n'invente pas le contenu d'une fiche.\n\n" + regles + "\n\n7. LES 90 FICHES (titres seulement)\n"
             + " ; ".join(f"{i} {t.strip()}" for i, t in fiches) + ".\n")
    if len(texte) > 10000:
        raise SystemExit(f"KEO-ESSENTIEL.md trop long : {len(texte)} caractères (limite 10000)")
    assert noyau
    ecrire(d / "KEO-ESSENTIEL.md", texte)


def longueurs(d):
    """Remplace chaque « Mesuré N car. » par la longueur réelle du fichier."""
    p = d / "manifests" / "character-limits.csv"
    lignes = p.read_text(encoding="utf-8").split("\n")
    for i, l in enumerate(lignes[1:], 1):
        if not l.strip():
            continue
        c = next(csv.reader([l]))
        f = d / next(x for x in c if re.fullmatch(r"(?:[\w-]+/)*[\w-]+\.(?:txt|md)", x))
        n = len(f.read_text(encoding="utf-8"))
        lignes[i] = re.sub(r"([Mm]esuré) \d+ car\.", rf"\1 {n} car.", l)
    ecrire(p, "\n".join(lignes))
    p = d / "README.md"
    ecrire(p, re.sub(r"(`((?:[\w-]+/)*[\w-]+\.(?:txt|md))`(?:\*\*)? \()\d[\d ]*\d",
                     lambda m: m.group(1) + esp(len((d / m.group(2)).read_text(encoding="utf-8"))), p.read_text(encoding="utf-8")))


def manifeste_paquet(d, nom, v):
    p = d / "MANIFEST.md"
    fs = [f for f in fichiers(d) if f != p]
    ecrire(p, f"# MANIFEST — {nom}\n\n- Version : {v['version']}, paquets révision {v['revision_paquets']} ({v['date_paquets']})\n"
           f"- Fichiers : {len(fs) + 1}, dont ce manifeste ; taille hors manifeste : {esp(sum(f.stat().st_size for f in fs))} octets\n"
           f"- Maître : brute `{v['maitre']['sha256_brut']}` ; normalisée §7.2.1 `{v['maitre']['sha256_normalise']}`\n\n"
           "| Fichier | Octets | SHA-256 (brut) |\n|---|---:|---|\n"
           + "".join(f"| `{f.relative_to(d).as_posix()}` | {esp(f.stat().st_size)} | `{sha(f.read_bytes())}` |\n" for f in fs))


def fins_de_ligne(d):
    """Fins de ligne LF partout : Git les convertit, les empreintes doivent rester valables."""
    for f in fichiers(d):
        b = f.read_bytes()
        if f.suffix in (".md", ".txt", ".csv", ".json", ".py", ".yaml", ".yml", ".sh") and b"\r\n" in b:
            f.write_bytes(b.replace(b"\r\n", b"\n"))


def construire(r):
    v = json.loads((r / "VERSION.json").read_text(encoding="utf-8"))
    m, date = v["maitre"], tuple(map(int, v["date_paquets"].split("-"))) + (12, 0, 0)
    dossier = {z: r / z / inner for z, (inner, _) in PAQUETS.items()}
    source = dossier[MAITRE] / "keo-udvi-ebp.md"
    b = source.read_bytes()
    vu = (sha(b), norm(b), len(b), b.count(b"\n"))
    if vu != (m["sha256_brut"], m["sha256_normalise"], m["octets"], m["lignes"]):
        raise SystemExit(f"Le maître ne correspond pas à VERSION.json : {vu}")

    for z in PAQUETS:
        if z != MAITRE:
            fins_de_ligne(dossier[z])

    # 1. Copies : une seule source pour chaque contenu
    for z in (SKILL, AGENT, MEMOIRE):
        copier(source, dossier[z] / "source" / "keo-udvi-ebp.md")
    connaissances(dossier[MEMOIRE], v, b.decode("utf-8"))
    longueurs(dossier[INSTR])
    for z in (SKILL, AGENT, INSTR):
        manifeste_paquet(dossier[z], z, v)
    copier(dossier[SKILL], dossier[PLUGIN] / "skills" / "keo-udvi-ebp")
    copier(dossier[AGENT] / "agents", dossier[PLUGIN] / "agents")
    for f in (".claude-plugin/plugin.json", "plugin.json", "gemini-extension.json"):
        p = dossier[PLUGIN] / f
        o = json.loads(p.read_text(encoding="utf-8"))
        o["version"] = v["version_plugin"]
        ecrire(p, json.dumps(o, ensure_ascii=False, indent=2) + "\n")
    p = dossier[PLUGIN] / ".claude-plugin" / "marketplace.json"
    o = json.loads(p.read_text(encoding="utf-8"))
    o["metadata"]["version"] = o["plugins"][0]["version"] = v["version_plugin"]
    ecrire(p, json.dumps(o, ensure_ascii=False, indent=2) + "\n")
    manifeste_paquet(dossier[PLUGIN], PLUGIN, v)

    # 2. Manifeste général, dans le paquet maître
    propres = {dossier[MAITRE] / "MANIFEST.md", dossier[MAITRE] / "manifest.csv"}
    tout = []
    for z, (inner, _) in PAQUETS.items():
        tout += [(f"{z}.zip/{inner}/{f.relative_to(dossier[z]).as_posix()}", f) for f in fichiers(dossier[z]) if f not in propres]
    lignes = [(n, f.stat().st_size, sha(f.read_bytes())) for n, f in tout]
    ecrire(dossier[MAITRE] / "MANIFEST.md",
           f"# MANIFEST — KEO-UDVI-EBP {v['version']}, paquets révision {v['revision_paquets']}\n\n"
           f"- Fichiers : {len(lignes)} dans les six paquets, hors `MANIFEST.md` et `manifest.csv` du paquet maître ; {esp(sum(l[1] for l in lignes))} octets\n"
           f"- Maître unique : brut `{m['sha256_brut']}` ; normalisé `{m['sha256_normalise']}`\n\n"
           "| Chemin | Octets | SHA-256 |\n|---|---:|---|\n" + "".join(f"| {n} | {o} | `{h}` |\n" for n, o, h in lignes))
    ecrire(dossier[MAITRE] / "manifest.csv", "chemin,octets,sha256\n" + "".join(f"{n},{o},{h}\n" for n, o, h in lignes))

    # 3. Six ZIP
    zips = {}
    for z, (inner, _) in PAQUETS.items():
        zips[z] = zipper([(f"{inner}/{f.relative_to(dossier[z]).as_posix()}", f.read_bytes()) for f in fichiers(dossier[z])], date)
        (r / f"{z}.zip").write_bytes(zips[z])
    table = ("| ZIP interne | Octets | SHA-256 | Contenu |\n|---|---:|---|---|\n"
             + "".join(f"| `{z}.zip` | {esp(len(d))} | `{sha(d)}` | {PAQUETS[z][1]} |\n" for z, d in zips.items()))
    pied = (f"\nMaître `keo-udvi-ebp.md` {v['version']} : {esp(m['octets'])} octets, {esp(m['lignes'])} lignes ; brute `{m['sha256_brut']}` ; "
            f"normalisée §7.2.1 `{m['sha256_normalise']}`.\n\nUne empreinte n'est ni un chiffrement ni une signature.\n")
    titre = f"# MANIFEST-ZIP — KEO-UDVI-EBP {v['version']}, paquets révision {v['revision_paquets']} ({v['date_paquets']})\n\n"
    lisez = (f"# KEO-UDVI-EBP {v['version']}, paquets révision {v['revision_paquets']}\n\n"
             "Décompresser cette archive, puis choisir **un seul** paquet, le premier possible dans cette liste. "
             "Chaque ZIP se dépose tel quel, sans le décompresser, sauf si l'outil demande un dossier.\n\n"
             "| Votre outil propose | Paquet |\n|---|---|\n"
             f"| Un menu Plugins (Claude, Cowork, Claude Code…) | `{PLUGIN}.zip` |\n"
             f"| Un menu Skills ou Compétences | `{SKILL}.zip` |\n"
             f"| Un projet, un bot ou un assistant | `2-PROJET-OU-BOT.txt` (dans `{INSTR}.zip`) et `keo-udvi-ebp.md` (dans `{MAITRE}.zip`) |\n"
             f"| Des instructions de compte seulement | `1-COMPTE.txt` (dans `{INSTR}.zip`) |\n"
             f"| Rien de tout cela | Joindre `keo-udvi-ebp.md` dans la conversation et écrire `KEO:ACTIVER` |\n\n"
             "## Les six paquets\n\n| ZIP | Contenu |\n|---|---|\n" + "".join(f"| `{z}.zip` | {c} |\n" for z, (_, c) in PAQUETS.items())
             + "\nVérifier dans une nouvelle conversation : `KEO:STATUT. Cite mot pour mot la fiche MS060.`\n"
             "\nKEO ne remplace ni un professionnel, ni un bénévole, ni les secours. Aucune validation clinique n'est annoncée.\n" + pied)
    archive = zipper([(f"{z}.zip", d) for z, d in zips.items()]
                     + [("README.md", lisez.encode()), ("MANIFEST-ZIP.md", (titre + table + pied).encode())], date)
    nom = v["archive"]["fichier"]
    (r / nom).write_bytes(archive)
    ecrire(r / "MANIFEST-ZIP.md", titre + f"Archive `{nom}` : {esp(len(archive))} octets, SHA-256 `{sha(archive)}`. Elle contient les six ZIP ci-dessous.\n\n" + table + pied)
    ecrire(r / "MANIFEST-ZIP.sha256", f"{sha(archive)}  {nom}\n")
    v["archive"].update(octets=len(archive), sha256=sha(archive))
    v["paquets"] = {f"{z}.zip": {"octets": len(d), "sha256": sha(d)} for z, d in zips.items()}
    ecrire(r / "VERSION.json", json.dumps(v, ensure_ascii=False, indent=2) + "\n")
    return v


def contenu(chemin):
    """Contenu décompressé d'un ZIP, pour comparer sans dépendre de la version de zlib."""
    out = {}
    with zipfile.ZipFile(chemin) as z:
        for n in z.namelist():
            d = z.read(n)
            if n.endswith(".zip"):
                out.update({f"{n}/{k}": s for k, s in contenu(io.BytesIO(d)).items()})
            elif n != "MANIFEST-ZIP.md":
                out[n] = sha(d)
    return out


def verifier():
    v = json.loads((DEPOT / "VERSION.json").read_text(encoding="utf-8"))
    erreurs = []
    for nom, att in {**v["paquets"], v["archive"]["fichier"]: v["archive"]}.items():
        d = (DEPOT / nom).read_bytes()
        if (len(d), sha(d)) != (att["octets"], att["sha256"]):
            erreurs.append(f"{nom} ne correspond pas à VERSION.json")
    with tempfile.TemporaryDirectory(prefix="keo-") as t:
        r = Path(t)
        shutil.copyfile(DEPOT / "VERSION.json", r / "VERSION.json")
        for z in PAQUETS:
            copier(DEPOT / z, r / z)
        construire(r)
        for z, (inner, _) in PAQUETS.items():
            a = {f.relative_to(DEPOT / z).as_posix(): sha(f.read_bytes()) for f in fichiers(DEPOT / z)}
            n = {f.relative_to(r / z).as_posix(): sha(f.read_bytes()) for f in fichiers(r / z)}
            erreurs += [f"dossier {z} : {k} à reconstruire" for k in sorted(set(a) | set(n)) if a.get(k) != n.get(k)]
            if contenu(DEPOT / f"{z}.zip") != contenu(r / f"{z}.zip"):
                erreurs.append(f"{z}.zip diffère de son dossier")
        if contenu(DEPOT / v["archive"]["fichier"]) != contenu(r / v["archive"]["fichier"]):
            erreurs.append("l'archive diffère des six paquets")
    print("\n".join(erreurs) if erreurs else f"KEO {v['version']}, paquets révision {v['revision_paquets']} : dossiers, ZIP et archive identiques.")
    return 1 if erreurs else 0


if __name__ == "__main__":
    if "--verifier" in sys.argv[1:]:
        sys.exit(verifier())
    r = construire(DEPOT)
    print(json.dumps({"archive": r["archive"], "paquets": r["paquets"]}, ensure_ascii=False, indent=1))
