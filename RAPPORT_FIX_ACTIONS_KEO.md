# Rapport de correctif — Actions GitHub et OpenTimestamp KEO

- Date : 2026-12-20
- Base : PR #6 fusionnée, commit `b9666449270d3e852505e3d005375879fb4d3c0c`.

## Diagnostic du 403

La commande manuelle `gh workflow run service-monitoring.yml --ref main` a été refusée avec :

`could not create workflow dispatch event: HTTP 403: Resource not accessible by integration`

Aucun workflow n’appelle l’API de dispatch. Le 403 vient du token d’intégration de la session Vibe, pas du bloc `permissions` du workflow de surveillance. Le token de session ne peut pas être élevé par cette session ; le dispatch API est donc impossible avec ce token.

La solution retenue ne dépend pas de ce token : `service-monitoring.yml` possède maintenant les déclencheurs `push` sur `main` et `schedule` hebdomadaire. `workflow_dispatch` reste présent pour une utilisation depuis l’interface GitHub lorsque les permissions le permettent.

## Diagnostic OpenTimestamp

Le run `50610763119` a échoué parce que `ots verify` était lancé immédiatement après `ots stamp`, alors que les calendriers retournaient `Pending confirmation in Bitcoin blockchain`.

Le nouveau `scripts/ots_proof.sh` :

- lance `ots stamp` ou `ots upgrade` selon l’existence de la preuve ;
- détecte `pending` dans la sortie et termine avec code 0 ;
- ne déclare `attested` que si `ots verify` réussit ;
- conserve un code non nul pour une erreur réelle ;
- écrit `ots-proofs/STATUS.md` avec le fichier, la date, l’état, le dernier commit et la commande exécutée ;
- ne supprime jamais une preuve pending et ne la présente pas comme attestée.

## Fichiers modifiés ou ajoutés

- `.github/workflows/service-monitoring.yml`
- `.github/workflows/ots-timestamp.yml`
- `scripts/ots_proof.sh`
- `RAPPORT_FIX_ACTIONS_KEO.md`

Aucun master, aucun ZIP signé et aucune archive existante ne sont modifiés.

## Vérifications

- Analyse YAML de tous les workflows : PASS.
- `bash -n scripts/ots_proof.sh` : PASS.
- Simulation `pending` avec `ots stamp` : code 0, état `pending`.
- Simulation `pending` avec `ots upgrade` : code 0, état `pending`.
- Simulation `attested` avec réussite de `ots verify` : code 0, état `attested`.
- Simulation d’erreur réelle : code 7, erreur conservée.
- `verify_hashes.py`, `check_fiches.py`, `release_check.py` et `check_no_pii.py` : PASS.
- Le diff ne touche ni `keo-udvi-ebp.md` ni les ZIP signés.

Le dispatch API manuel n’a pas été retenté après le 403 : il reste impossible avec le token de session.

## Ce qui reste humain

- Fusionner la PR de ce correctif.
- Si le dispatch API manuel est indispensable, le lancer depuis l’interface GitHub Actions ou fournir un PAT avec `actions:write`/`repo`, stocké hors du dépôt. Aucun secret n’est commité.
- Si OpenTimestamp reste `pending`, attendre la confirmation Bitcoin, puis relancer `ots upgrade` et `ots verify`. Une preuve n’est attestée que après confirmation de `ots verify`.
- Si un workflow doit utiliser `GITHUB_TOKEN` pour l’API Actions, vérifier Settings > Actions > General > Workflow permissions en lecture et écriture. Ce réglage ne corrige pas le token d’intégration de la session.

L’IA vérifie. L’humain valide.
