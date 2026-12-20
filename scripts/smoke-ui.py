"""Lecture de l’interface d’un émulateur vierge et essai de la commande fictive /505."""
import pathlib
import re
import subprocess
import sys
import time
import xml.etree.ElementTree as ET

stage = sys.argv[1]
if stage not in ("debug", "release"):
    raise SystemExit("Cible inconnue")


def adb(*args):
    return subprocess.check_output(["adb", *args], timeout=15)


def wait_ui(ready):
    for _ in range(12):
        time.sleep(1)
        try:
            adb("shell", "uiautomator", "dump", "/sdcard/guardrail.xml")
            root = ET.fromstring(adb("exec-out", "cat", "/sdcard/guardrail.xml"))
        except (subprocess.SubprocessError, ET.ParseError):
            continue
        nodes = [n for n in root.iter("node") if n.get("package") == "org.keo.guardrail"]
        labels = [(n.get("text", "") + " " + n.get("content-desc", "")).lower() for n in nodes]
        if ready(" ".join(labels)):
            return list(zip(nodes, labels))
    raise RuntimeError("Éléments requis absents de l’interface Android")


home = wait_ui(lambda s: all(x in s for x in ("keo guardrail", "envoyer", "/505")) and "initialisation…" not in s)
pathlib.Path("evidence", stage + "-accueil.png").write_bytes(adb("exec-out", "screencap", "-p"))
button = next(n for n, text in home if "/505" in text)
x, y, right, bottom = map(int, re.findall(r"-?\d+", button.get("bounds")))
adb("shell", "input", "tap", str((x + right) // 2), str((y + bottom) // 2))
wait_ui(lambda s: "appelle maintenant les secours" in s)
print(stage, "— lancement, Envoyer et Urgence /505 contrôlés")
