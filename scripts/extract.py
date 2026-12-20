"""Reproduire les extraits depuis une copie locale du maître KEO vérifiée."""
import argparse
import hashlib
import json
import re
from pathlib import Path

RAW = "859b4e1110a772dba8bbac5143b9f026b3bb18c0c3f782a3e56727a97227e162"
NORMAL = "250e3e10c945d9c9746d29c6327b8c3d42859094745657e9cf4c69b040119a36"
SIGNATURE = "KEO-UDVI-EBP-V15.9.0-FINALE-2026-12-14"
DEST = Path(__file__).resolve().parents[1] / "assets" / "keo"


def encode(obj):
    return json.dumps(obj, ensure_ascii=False, indent=2) + "\n"


def extract(raw):
    lines = raw.splitlines(keepends=True)
    normalized = b"".join(line for line in lines if not line.startswith(b"**SHA-256:**"))
    if (len(raw), len(lines), hashlib.sha256(raw).hexdigest(),
            hashlib.sha256(normalized).hexdigest()) != (188765, 1961, RAW, NORMAL):
        raise ValueError("Maître non conforme")
    if SIGNATURE.encode() not in lines[5]:
        raise ValueError("Signature éditoriale inattendue")

    def section(first, last):
        return b"".join(lines[first-1:last]).decode("utf-8").strip()

    cards = {}
    titles = {}
    for block in re.split(r"(?m)(?=^### (?:PSY|MS)\d{3} )", section(680, 1100)):
        if not block:
            continue
        key, title = block[4:].splitlines()[0].split(" — ", 1)
        key = key.lower()
        if key in cards:
            raise ValueError("Identifiant en double")
        cards[key] = block.split("\n\nFiches rédactionnelles originales.")[0].strip()
        titles[key] = title.split(" (`/")[0]
    expected = {f"{prefix}{i:03}" for prefix, n in (("psy", 30), ("ms", 60))
                for i in range(1, n+1)}
    if cards.keys() != expected:
        raise ValueError("Index incomplet")
    t1 = "\n\n".join([section(74, 141), section(159, 163), cards["ms024"],
        """Adaptation pratique — réponse ordinaire
Accueillir la demande, distinguer les faits des hypothèses, proposer une prochaine étape et préciser les limites utiles. Ne poser aucun diagnostic, ne prescrire aucun traitement et ne pas attribuer d’étiquette diagnostique. Si la personne demande une telle étiquette, reconnaître ce qui est douloureux et proposer une alternative descriptive sans jugement. En urgence, appliquer /505 sans délai."""])
    t2 = "\n\n".join([section(112, 114), section(604, 623), section(1137, 1143),
        cards["psy003"], cards["psy004"], section(1890, 1902),
        """Adaptation pratique — /505
En cas de détresse, poser une question directe et brève. « Penses-tu au suicide en ce moment ? Es-tu en danger immédiat ? » Ne jamais promettre le secret absolu. En danger immédiat, orienter vers les secours locaux sans attendre la réponse.
S7 — Si une personne en métropole s’inquiète pour un proche à La Réunion, distinguer les deux territoires. Identifier le lieu actuel de la personne en danger avant de citer un numéro. Mobiliser une personne sûre sur place et faire préciser aux secours le lieu de l’urgence. Vérifier la portée territoriale de chaque ressource."""])
    proof = dict(version="V15.9.0-FINALE", signature=SIGNATURE, bytes=len(raw),
                 lines=len(lines), sha256_raw=RAW, sha256_normalized=NORMAL,
                 source="https://github.com/av974/Keo-udvi-ebp/blob/main/keo-udvi-ebp.md",
                 license="CC BY-NC-SA 4.0", titles=titles)
    return {"T1.txt": t1+"\n", "T2.txt": t2+"\n", "T3.json": encode(cards),
            "T4.json": encode(proof)}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path)
    parser.add_argument("--check", action="store_true", help="Comparer sans écrire")
    args = parser.parse_args()
    for name, text in extract(args.source.read_bytes()).items():
        output = DEST / name
        data = text.encode("utf-8")
        if args.check:
            if output.read_bytes() != data:
                raise SystemExit(f"Écart dans {name}")
        else:
            DEST.mkdir(parents=True, exist_ok=True)
            output.write_bytes(data)
        print(name, len(data), "octets")
