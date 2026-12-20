# Tableau de bord de maintenance KEO-UDVI-EBP

- Date du contrôle : 2026-12-20
- Périmètre : préparation locale dans `av974/KEO-UDVI-EBP-PACK`.

## Indicateurs

| Indicateur | État observé | Automatisation |
|---|---|---|
| Master Prompt — intégrité | PASS local : 188 765 octets, 1 961 lignes, empreintes conformes | `verify_hashes.py`, `release_check.py` |
| Fiches PSY | 30/30, aucune fiche manquante, doublon ou fiche inattendue | `check_fiches.py` ; test des 90 fiches également présent dans ARCHIVE |
| Fiches MS | 60/60, aucune fiche manquante, doublon ou fiche inattendue | `check_fiches.py` ; test des 90 fiches également présent dans ARCHIVE |
| Serveur MCP | `keo_status` réussi ; `/health` HTTP 200 | `monitor_services.py` et workflow de surveillance préparé localement |
| GitHub | Quatre dépôts publics inventoriés | Workflows existants documentés ci-dessous |
| Plugins et archives | Empreintes des archives principales vérifiées | `release_check.py` ; OpenTimestamp préparé mais non testé |
| Sites internet | Trois services testés en GET : HTTP 200 | `monitor_services.py` |
| Sécurité | CodeQL et Dependabot présents dans ARCHIVE | Dependabot GitHub Actions ajouté localement dans PACK |
| Documentation | Rapport final présent ; README du site encore vide | Rapport `RAPPORT_VIBECODE_KEO_V15.9.0.md` |

## Inventaire des automatisations existantes

| Dépôt | Automatisations relevées |
|---|---|
| `KEO-UDVI-EBP-PACK` | Intégrité, release check, OpenTimestamp, vérifications d’empreintes |
| `KEO-UDVI-EBP-ARCHIVE` | CodeQL, Dependabot, vérifications KEO/MCP/A2A, sources web manuelles |
| `Keo-udvi-ebp` | Contrôle documentaire, compilation, tests stdio, maintenance hebdomadaire |
| `Keo-udvi-ebp-site` | Déploiement GitHub Pages et IndexNow |

## Automatisations préparées localement

- `scripts/check_fiches.py` : contrôle des 30 fiches PSY et 60 fiches MS dans le maître.
- `scripts/monitor_services.py` : une requête GET par URL fixe, sans nouvelle tentative, avec rapport JSON.
- `.github/workflows/service-monitoring.yml` : surveillance quotidienne préparée, non activée.
- `.github/dependabot.yml` : mises à jour mensuelles des GitHub Actions préparées, non activées.
- `MAINTENANCE_KEO.md` : tableau de bord central.

## Limites et validations humaines

- Aucun workflow nouveau n’est actif tant que la branche locale n’est pas publiée et que l’activation distante n’est pas explicitement autorisée.
- La surveillance proposée est quotidienne et non à 30 minutes ; elle n’effectue aucune requête POST et aucun test de charge.
- Aucun ZIP signé n’est régénéré automatiquement et aucun Master Prompt n’est modifié.
- La validation clinique, institutionnelle et la compatibilité de chaque plateforme restent humaines.
- Aucun agent ou sous-agent ne fonctionne en continu sans intégration dédiée.
