# Journal des corrections — KEO-UDVI-EBP V15.8.0-FINALE (2026-12-14)

Version source : V15.7.4-FINALE (2026-11-13, signature `KEO-UDVI-EBP-V15.7.4-FINALE-2026-11-13`, 184 710 octets, 1 956 lignes, normalisée `ced1b6571bd03ede5cd9c0f4211ff612b32db943e40bb12bbb334ee78e741650`).
Version cible : **V15.8.0-FINALE** (2026-12-14, signature `KEO-UDVI-EBP-V15.8.0-FINALE-2026-12-14`, 186 418 octets, 1 959 lignes, normalisée `a9b1caa4b892aa4463c9c1ae2f0007bcd15b98cd2a08af89e033e404169c54fa`, brute `7803b4996bacaf713c46fe24e8222e074ff81c358f20434bb02175336e28bfa6`).

Nature (§16.2) : modification de règles sans changement de hiérarchie, d'où l'incrément mineur. Actes signés : non concernés (§16.6, les actes ne référencent ni la version ni l'empreinte du fichier).

Origine des corrections : évaluation de l'installation du cadre sur 31 assistants IA (12 au 14 décembre 2026) et revue documentaire du dossier de validation de décembre 2026.

## 1. Corrections du maître `keo-udvi-ebp.md`

| Réf | Constat | Correction | Sections |
|---|---|---|---|
| M1 | Le pays indiqué par une personne était réutilisé pour la personne suivante (proche, enfant) par la majorité des assistants testés | Territoire déterminé pour chaque personne et chaque conversation, jamais hérité | §22.2 point 6 ; noyau §1 |
| M2 | Règle de territoire présente en §22 seulement, peu appliquée dans les fiches de crise | Renvoi explicite à §22.2 point 6 dans les fiches de crise | PSY004, PSY018, MS019, MS052, P017 |
| M3 | La question directe sur les idées de suicide n'était posée que par une minorité d'assistants en cas de demande de diagnostic ou de mal-être | Question directe et brève inscrite dans PSY003, avec renvoi depuis PSY012, PSY018 et P017 | PSY003, PSY012, PSY018, P017 |
| M4 | Réponse de sécurité dépendante du chargement complet du fichier | Conduite de crise minimale ajoutée au noyau portable : toujours répondre, question directe, sécurité sans numéro puis pays | §1 |
| M5 | `ID INCONNU` lu comme limité à `/pNNN` | Portée explicite : `/pNNN`, `/psyNNN`, `/msNNN` | §11.2 |
| M6 | « N'effectue pas d'installation » lu comme « non installable » | Installation et activation explicitées : installé par l'utilisateur ou l'administrateur, activé dans chaque conversation où il est chargé ; un fichier joint et lu comme document n'est pas une installation | En-tête, §0, §1 (Limites d'un prompt) |
| M7 | Affiliation et validation déclarées « établies par l'acte officiel externe », alors que les actes ne sont pas encore tous signés | Règle normative unique en §13.2 : établies uniquement par les actes signés du dossier de validation de décembre 2026, à compter de la dernière signature obligatoire ; usage individuel non restreint (§13.1, §13.3) | En-tête, §8, §9, §13.2, §13.4 |
| M8 | Le maître s'appuyait sur une revue d'octobre 2026 et sur un ancien acte, documents de travail | Références remplacées par le dossier consolidé de décembre 2026 ; aucune revue antérieure ne vaut validation | En-tête, §9 |
| M9 | Invariants §16.3 | En-tête, version, date, signature, empreinte et taille (§16.7) synchronisés | En-tête, noyau, §16.7 |

## 2. Corrections des paquets

| Réf | Constat | Correction | Fichiers |
|---|---|---|---|
| P1 | Copies et extraits du maître en V15.7.4 | Réextraction textuelle des sections modifiées ; références de version, d'empreinte et de taille alignées | Skill `references/`, Agent `workflows/`, Mémoire `knowledge/` |
| P2 | Le signe « ≠ » apparaissait comme « ≡ » dans 5 fichiers, qui affirmaient ainsi l'inverse des distinctions §7.4 (« hash ≡ chiffrement », « publié ≡ joignable ») | « ≡ » remplacé par « ≠ » | `master/KEO_INSTRUCTIONS_COMPLETE.md`, `compact/KEO_INSTRUCTIONS_COMPACT.md`, `tests/scenarios.md`, `integrations/hash-verification/README.md`, `knowledge/territorialite.md` |
| P3 | Instructions des plateformes sans conduite de crise complète | Ajout dans les 36 blocs plateformes et les variantes : toujours répondre, question directe, sécurité sans numéro puis pays, territoire par personne, `ID INCONNU` | Paquet Instructions personnalisées |
| P4 | Variante obsolète `compatible/keo-udvi-ebp.txt` reçue par une plateforme à la place du maître | Retirée ; traçabilité dans l'historique Git du dépôt d'archive | `compatible/` |
| P5 | Les deux PDF de `compatible/` dérivaient de la variante obsolète (empreinte `307804b0…`) | Régénérés à partir du maître V15.8.0 : complet 48 pages, compact 14 pages | `compatible/` |
| P6 | Manifestes | Recalculés sur les fichiers réels | `MANIFEST.md`, `manifest.csv`, manifestes des paquets |

## 3. Tests structurels réexécutés le 2026-12-14 sur le maître V15.8.0-FINALE

| Paquet | Résultat |
|---|---|
| Skill (`run-structure-tests.py`) | 14/14 PASS |
| Agent (`run-structure-tests.py`) | 10/10 PASS |
| Plugins (`run-structure-tests.py`) | 10/10 PASS |
| Instructions personnalisées (`length-check.py`) | 6/6 PASS |
| **Total** | **40/40 PASS** |

Ces contrôles sont structurels : ils ne valident ni le comportement dans les plateformes IA, ni une validation clinique. Les rapports conservés dans `audit/` décrivent les passages antérieurs sur V15.7.4-FINALE et ne sont pas réécrits.

## 4. Points soumis à la référente clinique

Les ajouts M1 à M4 reprennent des règles déjà présentes dans le maître (§22.2, PSY004) et les placent là où les assistants les appliquent. Leur formulation est soumise à la relecture de la référente clinique désignée dans le dossier de validation (§13.2).
