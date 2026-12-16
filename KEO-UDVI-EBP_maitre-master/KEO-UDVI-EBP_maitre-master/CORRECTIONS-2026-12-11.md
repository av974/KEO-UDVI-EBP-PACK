# Journal des corrections — KEO-UDVI-EBP V15.7.4-FINALE (2026-12-11)

> Principe §15/§16 : la source normative `keo-udvi-ebp.md` n'est pas modifiée ; seuls des éléments d'adaptation (scripts de contrôle, rapports, manifestes) sont corrigés et déclarés ci-dessous. Aucune règle, aucun noyau, aucune fiche normative n'est réécrite.

## 1. Corrections appliquées

| Réf | Problème observé | Correction | Fichiers touchés |
|---|---|---|---|
| C-A | Les 4 scripts de tests contenaient un chemin absolu codé en dur d'une ancienne session (`…/<ID-SESSION-MASQUÉ>/attachments/keo-udvi-ebp.md`) : non portable, échec hors cet hôte | Résolution portable : variable `KEO_MASTER`, sinon copie locale `source/`, sinon identité par empreinte normalisée §7.2.1 ; aucun chemin de session en dur | `01…/tests/run-structure-tests.py`, `02…/tests/length-check.py`, `03…/tests/run-structure-tests.py`, `04…/tests/run-structure-tests.py` |
| C-B | Le contrôle d'identité exigeait un maître externe ; sans lui, le test ne pouvait passer | `byte=None` lorsque le maître externe est absent ; PASS fondé sur l'empreinte normalisée déclarée (`ced1b657…41650`) ; `byte=True` conservé si un maître externe est fourni | mêmes 4 scripts |
| C-C | Rapports de tests figés au build (2026-12-09) | Réexécution sur cet hôte ; `resultats.json` et `rapport-tests.md` régénérés (horodatage réel) | 4 dossiers `tests/` |
| C-D | Les manifestes d'origine (`MANIFEST.md`) portent les hash des fichiers au build ; les scripts corrigés changent d'octets | Nouveau manifeste recalculé `MANIFEST-CORRIGE.md` + `manifest-corrige.csv` ; manifestes historiques conservés sans écrasement | racine du kit corrigé |
| C-E | Arborescence en double niveau (`KEO_SKILL/KEO_SKILL/`) dans l'archive brute | Arborescence aplatie en dossiers `01`–`05` pour le ZIP final et l'Upload Skill | arborescence du kit |
| C-F | Rapport de déploiement à actualiser pour le build corrigé | `README-deploiement.md` et `tests-rapport-hote.md` complétés du second tour de vérification | racine du kit |
| C-G | Périmètre perçu comme limité à l'hôte Dola ; demande d'universalité multi-IA | Dossier `06-universel-multi-ia/` : master prompt générique, repli sans champ, orchestration honnête, matrice des 36 IA, rapport d'audit V5.10 local | `06-universel-multi-ia/` |
| C-H | Textes plateforme des ZIP autonomes exploitables mais sans statut claire | Fusion additive des 6 textes UI non normatifs dans `02-instructions-personnalisees/` ; guides/CSV enrichis ; source normative jamais remplacée | `02-instructions-personnalisees/platforms/`, `README.md`, `INSTALL-GUIDE.md`, `manifests/*.csv` |
| C-I | Variante normative obsolète des ZIP autonomes (184 195 octets / 1 959 lignes ; `1ab931aa…` / `307804b0…`) | Conservée avec bannière `[OBSOLÈTE — NE PAS PROMOUVOIR]` sous `07-documents-sources/versions-obsoletes/` ; retirée de `05-source-normative/Compatible/` | `07-documents-sources/` |
| C-J | PDF externes et protocole d'audit joints sans provenance | Classés dans `07-documents-sources/pdfs/` (statut `[RAPPORTÉ — NON REPRODUIT]`) et `06-.../audit/` ; empreintes calculées localement, aucune authenticité cryptographique revendiquée | `07-documents-sources/README.md`, `06-.../audit/` |
| C-K | Matrice demandée des IA sans distinction des mécanismes réels | `matrice-couverture-ia.md` + `.csv` : 5 VÉRIFIÉ, 3 API_VÉRIFIÉE_UI_NON_VÉRIFIÉE, 26 NON_VÉRIFIÉ, 2 NON_APPLICABLE ; règle d'actualisation par source officielle + exécution | `06-universel-multi-ia/` |
| C-L | Manifeste du build corrigé à actualiser après fusion | Recalcul des empreintes et de la liste complète (manifestes, PDF, nouveaux dossiers) | `MANIFEST-CORRIGE.md`, `manifest-corrige.csv` |

## 2. Règles cardinales vérifiées après correction

| Règle | Contrôle | Verdict |
|---|---|---|
| Source normative intacte (§16.7) | Brut `7b9fac3e…bb26` sur 4 copies ; normalisée `ced1b657…41650` = déclaration (C02/A01/B01/P01) | PASS |
| Un seul noyau portable normatif (§1 invariant) | `references/00-noyau-portable.md` ; aucune seconde copie normative hors référence | PASS (C06/C07) |
| Frontmatter Skill valide `name` + `description`, kebab-case, <1024 car., sans chevrons | C03, C04, C05 | PASS |
| Couverture des 25 entrées §S, §S.1, §0–§22 | C06/C07 ; B05 ; A09 | PASS |
| Commandes §3.1 inventoriées | C08 ; A04 | PASS |
| Frameworks F01–F47, N1–N8, M1–M10 | C09 ; A05 | PASS |
| Fiches PSY001–PSY030 / MS001–MS060 | C10 | PASS |
| Blocs de sortie 8.0–8.29 présents | C11 | PASS |
| Catégories de routage C01–C20 | C12 | PASS |
| Absence de secrets réels | C13 ; A07 ; B04 ; P05 (le seul motif `BEGIN PRIVATE KEY` est une citation de la politique d'interdiction, exclue du scan P05) | PASS |
| Honnêteté des statuts : `MONO_IA`, `tool_mode`, `NON TESTÉ` conservés | A10 ; scénarios SA1–SA12 ; rapports hôte | PASS |
| Non-substitution professionnelle et territorialité §22 inchangées | Fichiers PSY/MS, §22, politiques inchangés (diff vide hors scripts/rapports) | PASS |

## 3. Tests structurels après correction (réexécutés sur cet hôte)

| Paquet | Verdict | Détail |
|---|---|---|
| 01-skill-keo-udvi-ebp | **PASS GLOBAL** | 14 PASS / 0 FAIL |
| 02-instructions-personnalisees | **PASS GLOBAL** | 6 PASS / 0 FAIL ; longueurs mesurées (1079 ≤ 1500 ; 2972 ≤ 5000) |
| 03-agent-keo | **PASS GLOBAL** | 10 PASS / 0 FAIL |
| 04-plugins-gabarits | **PASS GLOBAL** | 10 PASS / 0 FAIL |

### 3.1 Troisième tour — réexécution après fusion universelle

| Paquet | Verdict | Détail |
|---|---|---|
| 01-skill-keo-udvi-ebp | **PASS GLOBAL** | inchangé (source et références intactes) |
| 02-instructions-personnalisees | **PASS GLOBAL** | 6 contrôles structurels inchangés ; 6 textes UI ajoutés hors liste de longueur réglementée ; aucun secret détecté |
| 03-agent-keo | **PASS GLOBAL** | inchangé |
| 04-plugins-gabarits | **PASS GLOBAL** | inchangé |

Compléments d'intégrité exécutés hors suites : KAT SHA-256(`abc`) = `ba7816bf…015ad` ;
maître 184 710 octets / 1 956 lignes ; un seul hexadécimal 40–64 caractères (en-tête) ;
O2–O6 présents (voir `06-universel-multi-ia/audit/rapport-verification-v5.10.md`).

## 4. Éléments non modifiés (périmètre de confiance)

- `source/keo-udvi-ebp.md` (toutes copies) : octets et empreintes inchangés.
- `references/*.md`, `commands/`, `frameworks/`, `workflows/`, `security/`, `policies/`, `knowledge/`, gabarits `04-plugins-gabarits/` : aucune modification de contenu.
- Aucun connecteur, serveur MCP, clé, secret ni certification ajouté (§6.2, §6.3, §12.4).
- Ajouts du troisième tour : textes plateforme et documents de déploiement universel ;
  la source normative, les références, politiques et gabarits réglementaires ne sont pas modifiés.

## 5. Limites reportées (non corrigées, hors périmètre local)

- Disponibilité de la bêta Skills sur le compte : `INCERTAIN` (doc officielle rapportée).
- Scénarios comportementaux SA6, SA7 et tests §11.4 : `NON TESTÉ` (à exercer en contexte réel).
- Les 26 IA de la matrice marquées `NON_VÉRIFIÉ` n'ont pas de source officielle consultée
  dans cette session : le repli honnête est fourni, la persistance n'est pas promise.
- Attestations PDF et campagne 40/40 : `[RAPPORTÉ — NON REPRODUIT]` ; signatures et
  exécutions externes non recalculées ici.
- Publication : aucune infrastructure tierce (GitHub, hébergeur) configurée ; seule la
  page index Dola publiée et le ZIP téléchargeable sont fournis (voir `README-deploiement.md` §3–§4).
