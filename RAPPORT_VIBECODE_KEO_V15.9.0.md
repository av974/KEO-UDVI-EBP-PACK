# Rapport final — audit et finalisation KEO-UDVI-EBP V15.9.0

- Date : 2026-12-20
- Dépôt de travail : `av974/KEO-UDVI-EBP-PACK`
- Branche locale : `vibe/audit-keo-v15-9-0-finalisation-9595d3`
- Nom de branche demandé : `audit/keo-v15.9.0-finalisation` ; le préfixe `vibe/` est imposé par l’environnement d’exécution.
- Livraison : commits locaux uniquement. Aucun push, aucune PR, aucun déploiement.

## 1. Inventaire des dépôts et état Git

Les dépôts ont été clonés en lecture seule, avec un historique superficiel. Les clones étaient propres sur `main` avant la création de la branche de travail.

| Dépôt | Visibilité | HEAD audité |
|---|---|---|
| `av974/KEO-UDVI-EBP-PACK` | public | `9e4dd847c953417378661d3d582c0bd58f097f82` |
| `av974/KEO-UDVI-EBP-ARCHIVE` | public | `21e24dbb8f50996e876d43311b2da3dbbace6fcc` |
| `av974/Keo-udvi-ebp` | public | `6f6558dfaab5c74ebec2e7288ea582ef0a424054` |
| `av974/Keo-udvi-ebp-site` | public | `46acd1d36cdaf084ba637f1dd37bfdf8ff44555b` |
| `av974/keo-gentle-support-guide` | privé | `181f204dd59d9dbc63e10d1e0b63ead60377af87` |

Commits locaux créés dans PACK avant ce rapport :

- `1ef6658f341353b9842be991f12e03e4a9b97fee` — scripts et workflows ;
- `1cba3a4041f004b16ae332f6839a51f51695d4dc` — brouillons de démarches.

Le présent rapport constitue un troisième commit local.

## 2. Vérifications locales

| Élément | Attendu ou référence | Observé | Verdict |
|---|---|---|---|
| Maître `keo-udvi-ebp.md` | 188 765 octets, 1 961 lignes | 188 765 octets, 1 961 lignes | conforme |
| SHA-256 brut | `859b4e1110a772dba8bbac5143b9f026b3bb18c0c3f782a3e56727a97227e162` | identique | conforme |
| SHA-256 normalisé | `250e3e10c945d9c9746d29c6327b8c3d42859094745657e9cf4c69b040119a36` | identique | conforme |
| Normalisation | exclusion de la ligne commençant par `**SHA-256:**` | `grep -v '^\*\*SHA-256:\*\*' … \| sha256sum` reproduit la valeur attendue | conforme |
| Maîtres dans PACK, `Keo-udvi-ebp` et assistant | identiques au maître de référence | identiques | conforme |
| Archive de référence désignée | `av974/KEO-UDVI-EBP-ARCHIVE/iZqojhNDhmHpdXZN.zip` | 1 446 496 octets ; `85f9ce812388e1007f6c6178e2c864e4fe2646d4a786fba64eda0aa9920e5e4b` | conforme au manifeste ARCHIVE |
| Archive alternative PACK | ne pas la présenter comme identique | 1 369 166 octets ; `18e5fa676f892e4939c5026009a58c8a1247f55215e86ce7e07867403eba5bf9` | divergente, documentée |
| Six ZIP internes | taille et SHA-256 selon le manifeste du dépôt concerné | conformes dans ARCHIVE et dans PACK | conforme |
| Maître embarqué dans les ZIP | identique au maître de référence | identique dans les deux conteneurs | conforme |
| Pack corrigé du 16 décembre | archive non modifiée | 1 447 110 octets ; `1adfa70a97039c0a7f28cb57461d23f477e63832706b6169c26cdf0fe5643333` | empreinte vérifiée |

### Skill

- Le dossier Skill décompressé de PACK et son ZIP contiennent chacun 34 fichiers, dont 17 références Markdown ; leurs manifestes sont cohérents individuellement.
- Le dossier décompressé et le ZIP de PACK diffèrent sur `MANIFEST.md` et `references/00-noyau-portable.md`. La copie du ZIP porte un en-tête `Version`/`Régénération` plus ancien que le maître.
- Le pack corrigé contient 34 fichiers et 17 références. Sa `references/00-noyau-portable.md` est identique au dossier PACK, mais son `SKILL.md` diffère : 8 024 octets contre 7 910 octets. Cette divergence reste à harmoniser si une version candidate est produite.
- La copie Skill d’ARCHIVE reste intacte, comme demandé. Les divergences entre les variantes sont documentées plutôt que corrigées dans les archives signées.

## 3. Vérifications en ligne

| Service | Code ou résultat | Preuve |
|---|---|---|
| Pages GitHub PACK, ARCHIVE, `Keo-udvi-ebp`, `Keo-udvi-ebp-site` | HTTP 200 | requêtes GET |
| `keo-gentle-support-guide` | dépôt privé | API GitHub authentifiée réussie |
| Maître immuable et maître canonique | HTTP 200 | 188 765 octets et SHA-256 brut conforme |
| `MANIFEST-ZIP.sha256` de PACK | HTTP 200 | valeur `18e5fa…` |
| MCP `keo_status` | réussi | version V15.9.0-FINALE, empreintes et limites retournées |
| MCP `keo_read` | 4 tranches | `0–60000`, `60000–120000`, `120000–180000`, `180000–180648`, puis `nextCursor=null` |
| MCP `keo_list` | 262 fichiers | lecture native |
| Knowledge Bridge | HTTP 200 | version et empreintes visibles |
| Assistant KEO | HTTP 200 | `V15.9.0-FINALE` visible |
| Assistant chatgpt.site | HTTP 200 | version non repérée dans le HTML récupéré |
| A2A Agent Card | HTTP 200 | version `0.2.0`, schéma Bearer |
| A2A `/health` | HTTP 200 | `statut=ok`, MCP `15.9.0-1`, 8 outils, LLM désactivé |
| A2A `/status` | HTTP 404 | absence documentée ; `/health` suffit pour l’état minimal |

Aucun `POST /execute`, aucun test de charge et aucune provocation de `429` n’ont été effectués.

## 4. Corrections et préparations effectuées

- Ajout de `scripts/verify_hashes.py` : calcul des empreintes brutes et normalisées, contrôle de taille, lignes et code de sortie JSON.
- Ajout de `scripts/check_no_pii.py` : recherche d’e-mails, téléphones, adresses potentielles et motifs de secrets, sans afficher les valeurs détectées ; exclusion des numéros de services publics.
- Ajout de `scripts/release_check.py` : contrôle de version, signature, empreintes, manifeste, entrées du ZIP et maître embarqué.
- Ajout des workflows `verify-hashes.yml`, `release-check.yml` et `ots-timestamp.yml`.
- Ajout des brouillons de mails et checklists dans `brouillons/demarches/`.
- Ajout d’un bandeau fictif prêt à être utilisé dans une version candidate.
- Documentation de l’absence de `/status` A2A ; aucun serveur A2A n’a été modifié.
- Aucun fichier existant du maître, des archives signées ou des autres dépôts n’a été modifié.

## 5. Fichiers ajoutés ou modifiés

Fichiers ajoutés :

- `scripts/verify_hashes.py`
- `scripts/check_no_pii.py`
- `scripts/release_check.py`
- `.github/workflows/verify-hashes.yml`
- `.github/workflows/release-check.yml`
- `.github/workflows/ots-timestamp.yml`
- `brouillons/demarches/mail_APP.txt`
- `brouillons/demarches/mail_CPI_marque.txt`
- `brouillons/demarches/mail_assureur_RC.txt`
- `brouillons/demarches/mail_BalisePsy_AIPD.txt`
- `brouillons/demarches/checklist_eSoleau.md`
- `brouillons/demarches/checklist_marque_INPI.md`
- `brouillons/demarches/checklist_pilote_BalisePsy.md`
- `brouillons/demarches/bandeau_donnees_fictives.txt`
- `RAPPORT_VIBECODE_KEO_V15.9.0.md`

Fichiers modifiés : aucun fichier existant.

## 6. Tests et workflows

| Commande ou contrôle | Résultat |
|---|---|
| `python3 scripts/verify_hashes.py` | code 0, tous les contrôles PASS |
| Test négatif avec une empreinte attendue fictive | code 1, contrôle normalisé correctement en échec |
| `python3 scripts/release_check.py` | code 0, aucun contrôle en échec |
| `python3 scripts/check_no_pii.py --fail-on-findings` sur PACK | code 0, 252 fichiers analysés, aucune occurrence |
| Même scan sur ARCHIVE | code 1, occurrences masquées dans `scenarios_de_test/test_05_anonymisation.md`, exemple fictif à traiter en candidate |
| Analyse YAML des quatre workflows | PASS avec PyYAML |
| `git diff --cached --check` avant les commits | PASS |
| Nouveaux workflows GitHub Actions | NON TESTÉ hors GitHub Actions |
| OpenTimestamp | NON TESTÉ ; `ots verify` reste une action humaine |

Le diff est exportable localement avec `git format-patch --stdout origin/main..HEAD` depuis PACK.

## 7. Anomalies restantes

### Bloquantes pour une publication non révisée

- Deux archives `iZqojhNDhmHpdXZN.zip` divergent. La version ARCHIVE fait foi pour V15.9.0 ; la version PACK est une alternative documentée et ne doit pas être écrasée.
- Les variantes du Skill ne sont pas toutes identiques. Une reconstruction propre appartient à une candidate V15.9.1 distincte.

### À corriger dans une candidate

- `/status` A2A est absent ; `/health` reste suffisant pour l’état minimal, ou un endpoint devra être ajouté.
- `Keo-udvi-ebp-site/README.md` est vide et devra être rempli dans son dépôt candidate.
- Le fichier de test fictif d’ARCHIVE devra recevoir le bandeau et des marqueurs neutres pour les champs ambigus dans la candidate ; l’archive signée ne sera pas modifiée.
- Les renvois `source/keo-udvi-ebp.md` des variantes alternatives devront être revus si ces variantes sont réutilisées.

### Cosmétique

- Le README vide du site est également un défaut de documentation, sans effet sur les empreintes du maître.

## 8. Actions humaines restantes

- **e-Soleau** : paiement manuel, récupération du code de restitution et conservation du récépissé.
- **APP** : envoi du mail de demande de devis.
- **INPI / CPI** : recherche d’antériorité, puis dépôt de marque si pertinent.
- **Balise Psy** : signature de la convention d’expérimentation, AIPD et assurances.
- **OpenTimestamp** : vérification `ots verify` des preuves.
- **Publications externes** : prompts.chat, OpenSmartRoute et Render.
- **Candidate V15.9.1** : harmonisation du Skill, `/status` si souhaité, README du site, bandeau et neutralisation du fichier de test, revue des renvois source.

Aucune de ces actions payantes, publiques ou engageantes n’a été effectuée par l’agent.

## 9. Verdict

**Prêt avec réserves.**

Les livrables locaux demandés sont préparés et les contrôles automatisés passent sur PACK. La publication reste conditionnée à l’arbitrage des variantes d’archive et de Skill, aux corrections de candidate V15.9.1 et aux actions humaines listées ci-dessus.
