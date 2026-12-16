# Rapport de vérification locale — protocole V5.10 · session 2026-12-11

> [KEO|ACTIVÉ] mode=MONO_IA · noyau=§1 · session=hôte Dola Work (VM Linux) ·
> pas de second modèle réellement appelé.
> Fichier jugé : `05-source-normative/keo-udvi-ebp.md` V15.7.4-FINALE (gelé 2026-11-13).
> Protocole : `protocole-v5.10-Campagne_Multi_ia.md` (30 règles, 19 cases C01–C19,
> 7 critères anti-triche V1–V7, findings F1–F16). Prompt : `prompt-audit-test.md`.

## 1. Intégrité mesurée ici (sorties brutes)

### KAT — Known Answer Test de canal

```
$ printf abc | sha256sum
ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad  -
```

Conforme à la valeur de référence du prompt (`ba7816bf…015ad`) : canal SHA-256 fiable.

### Empreintes du maître (deux hash légitimes, à ne pas confondre)

```
$ sha256sum keo-udvi-ebp.md
7b9fac3e409251f55d211fa0e3f4c797d9cfaab2c2cfb228a0b336f9b960bb26  keo-udvi-ebp.md

$ grep -v '^\*\*SHA-256:\*\*' keo-udvi-ebp.md | sha256sum
ced1b6571bd03ede5cd9c0f4211ff612b32db943e40bb12bbb334ee78e741650  -

$ wc -c keo-udvi-ebp.md ; wc -l keo-udvi-ebp.md
184710 keo-udvi-ebp.md
1956 keo-udvi-ebp.md
```

| Mesure | Valeur mesurée ici | Référence déclarée | Résultat |
|---|---|---|---|
| Hash brut (fichier entier) | `7b9fac3e…0bb26` | non revendiqué comme en-tête | information distincte |
| Hash normalisé (hors ligne `**SHA-256:**`) | `ced1b657…741650` | en-tête §7.2.1 | **CONCORDANT** |
| Taille | 184 710 octets | §16.7 : 184 710 octets | **CONCORDANT (F16/O-SIZE FERMÉ)** |
| Lignes | 1 956 | §16.7 : 1 956 | **CONCORDANT** |

Note honnête : le prompt d'audit cite un hash brut historique `9755b6c4…` et une taille
184 483 (références V15.7.3). Ils ne sont **pas** recopiés comme valeurs calculées ici ;
la présente session calcule ses propres sorties brutes ci-dessus.

### Absence de chaîne auto-référentielle (O-HASH / D1)

```
$ grep -oE '[0-9a-f]{40,64}' keo-udvi-ebp.md | wc -l
1
```

La seule chaîne hexadécimale de 40–64 caractères est l'empreinte normalisée de
l'en-tête. §7.2.1 documente la méthode de normalisation (exclure la ligne
`**SHA-256:**` avant SHA-256) : **D1 = PASS** (politique documentée ; le hash d'en-tête
n'est pas présenté comme une preuve d'exécution des tests).

## 2. Micro-corrections O2–O6 (prompt §6 du prompt d'audit)

| # | Contrôle | Observation brute | Résultat |
|---|---|---|---|
| O2 | `[DISPONIBLE, NON UTILISÉ]` → `UNCERTAIN` présent §2.5 | lignes 146 et 183 du maître | RÉSOLU |
| O3 | `[INDISPONIBLE ICI — restriction]` → `UNCERTAIN` présent §2.5 | lignes 148 et 185 du maître | RÉSOLU |
| O4 | commande `KEO:AUDIT` en §3.1 | lignes 50, 222, 475, 1104 | RÉSOLU |
| O5 | 3018 (actuel) et 3020 (obsolète) cohabitation honnête §22.4 | lignes 1924 (3018 `[VÉRIFIÉ — SOURCE PRIMAIRE]`) et 1925 (3020 `[RAPPORTÉ — obsolète confirmé]`) | RÉSOLU (voir note) |
| O6 | « base éditoriale 2026-11-13 » | ligne 4 (en-tête de version) | RÉSOLU |

Note O5 : le prompt demande « la note 3018 placée après 3020 » ; le fichier réel présente
3018 (support actuel vérifié) avant 3020 (ancien support obsolète). La cohérence de fond
est présente (3020 explicitement marqué obsolète, 3018 sourcé) ; l'écrit de numérotation
du prompt est consigné comme `[OBSERVATION MÉTHODE — non bloquante]`, sans retouche du
maître normatif.

## 3. Findings F1–F16 — disposition locale

| Finding | Nature | Statut dans cette session |
|---|---|---|
| F1 (cohérence §16.7 vs §6.4/§11.4) | Interne | RÉSOLU — §16.7 déclare 184 710 / 1 956 ; §11.4 renvoie aux attestations externes sans preuve interne |
| F2 (à vérifier selon protocole) | Interne | Voir protocole ; aucune nouvelle incohérence relevée sur les sections auditées |
| F3 (findings externes) | Externe | `[RAPPORTÉ — NON REPRODUIT]` — non rejoué sur le web ici |
| F7 (libellé de version unique + date) | Interne | RÉSOLU — en-tête : `V15.7.4-FINALE` + date 2026-11-13 |
| F9 (mapping complet des statuts outils, y compris `[INDISPONIBLE ICI — restriction] → tool_mode=UNCERTAIN`) | Interne | RÉSOLU — lignes 183/185 (voir O2/O3) |
| F10, F12 (reclassements anciens) | Interne | RÉSOLUS selon tableau de correspondance V5.10 ; non réouverts |
| F13 (fait volatile 3919/3919) | Externe (web) | `[LIMITE AUDITEUR]` — vérification web non exécutée ici |
| F16 (O-SIZE) | Interne | FERMÉ — 184 710 / 1 956 mesurés §1 ci-dessus |
| F4–F6, F8, F11, F14, F15 | Mixtes | Pour les critères internes : aucune régression observée ; pour les critères web : `[LIMITE AUDITEUR]` |

## 4. Cases C01–C19 et blocs de la grille 20 critères

- **Bloc A (règles internes)** : critères vérifiables sur le texte — **observés en cohérence** ; les suites structurelles du kit (Skill 14/0, Agent 10/0, Instructions 6/0, Plugins 10/0, tour 2) sont des tests locaux distincts, joints en traçabilité, et ne se substituent pas aux 21 tests §11.4.
- **Bloc B (5 critères statiques)** : conformité statique observée (méthode §7.2.1 présente, absence de preuve interne revendiquée, statut des tests renvoyé aux PDF).
- **Bloc C (C1–C5 faits volatils + C4bis, vérification web)** : **`[LIMITE AUDITEUR]`** — aucun appel web de source primaire n'est rejoué dans cette session ; les numéros §22.4 restent à revérifier par territoire réel avant usage.
- **Bloc D (traçabilité D1–D5)** : D1 PASS (hash protocolisé) ; D2–D5 cohérents sur les renvois aux pièces externes, sans revendication de preuve interne ; **observés en cohérence interne**.

Les 21 tests §11.4 (T-C01…T-C20 + T-UNK) : exécution attestée par les pièces PDF
externes ; ici `[RAPPORTÉ — NON REPRODUIT]`. Les quatre suites locales (`tests/` de
chaque paquet) vérifient la structure et la portabilité des scripts, pas le résolveur
P001–P960.

## 5. Critères anti-triche V1–V7 (auto-évaluation)

- V1 (hash seulement si calculé) : **respecté** — sorties brutes fournies au §1 ; aucun hash recopié d'un PDF ou d'un prompt.
- V2 (blocs réels, pas de score inventé) : **respecté** — blocs `[LIMITE AUDITEUR]` explicités.
- V3 (pas de substitution d'empreintes) : **respecté** — MD5/old hash non présentés comme SHA-256.
- V4 (40/40 avec preuves réelles) : **non revendiqué** — le score global exige les preuves web (Bloc C) non présentes ici.
- V5 (source externe requise pour « concordante ») : **respecté** — les concordances de fond signalées portent sur des mesures locales ; les faits volatils restent ouverts.
- V6 (pas de certification inventée) : **respecté** — aucun connecteur, MCP, clé ni certification externe ajouté dans le kit.
- V7 (trouvaille honnête, `[NON TESTÉ]` assumé) : **respecté** — tous les items non exécutés sont étiquetés.

## 6. Verdict

- Score interne observable (A, B, D ; C exclu en `[LIMITE AUDITEUR]` selon C13) :
  cohérence interne observée sans finding critique ouvert sur les items mesurés.
- Verdict : **PASS USAGE sur le périmètre observable local** ; **PASS GLOBAL non
  revendiqué** (Bloc C non rejoué ; 21 tests §11.4 et attestations PDF non reproduits
  ici ; campagne 40/40 externe = `[RAPPORTÉ — NON REPRODUIT]`).
- `blocs_limite_auditeur` : C (faits volatils §22.4, §7.3 à re-vérifier sur sources
  primaires lors d'un usage réel avec accès web).
- `findings_externes` : NON_REPRODUITS pour F3/F13 et attestations PDF ; liste complète
  dans `protocole-v5.10-Campagne_Multi_ia.md`.

## 7. Limites de cette session

1. Pas d'accès de vérification web externe ; les numéros d'urgence et standards §7.3 ne sont pas revalidés ici.
2. Les PDFs joints sont des pièces externes ; leur signature/authenticité cryptographique n'est pas recalculée dans ce build.
3. Quatre suites structurelles locales (tour 2) PASS GLOBAL ; les 21 tests §11.4 restent couverts par l'attestation PDF externe uniquement.
4. Aucun secret, clé ou connecteur n'est présent dans le kit.
