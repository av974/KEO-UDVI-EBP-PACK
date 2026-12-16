# Note de masquage — 2026-12-12

Dans `CORRECTIONS-2026-12-11.md`, l'identifiant de session de l'ancien chemin d'hôte a été remplacé par `<ID-SESSION-MASQUÉ>`.
`keo-udvi-ebp.md` (maître normatif, §16.7), ses PDF dérivés, les références, politiques et gabarits sont inchangés (octets identiques).

| Fichier | Avant (sha256) | Après (sha256) |
|---|---|---|
| CORRECTIONS-2026-12-11.md | `6b4b1f38c5b1a02f4e090e2eaacb624758ec83ef7d657092f331eb9a7b21b8fb` | `9054754076ff5cbeec175242b6d239832f9e13b9804e5c18a597ca956183d91f` |

## Manifestes recalculés (copie du 2026-12-12)

- `MANIFEST.md` et `manifest.csv` ont été recalculés sur le contenu réel de cette copie (taille et SHA-256 de chaque fichier listé).
- Lignes déjà inexactes dans le ZIP du 2026-12-11, corrigées au passage : les `tests/rapport-tests.md` et `tests/resultats.json`
  des 4 paquets (instructions, agent, skill, plugins), régénérés après la rédaction des manifestes d'origine.
- Un fichier ne peut pas contenir sa propre empreinte : `MANIFEST.md` et `manifest.csv` sont marqués `AUTO-RÉFÉRENCE` dans
  `MANIFEST.md` ; `manifest.csv` porte l'empreinte réelle de `MANIFEST.md` et marque sa propre ligne `AUTO-RÉFÉRENCE`.
- L'en-tête de `MANIFEST.md` compte désormais les octets hors ces deux manifestes.
- `MANIFEST-ZIP.md` (racine) est mis à jour avec la taille et l'empreinte du ZIP du maître.
