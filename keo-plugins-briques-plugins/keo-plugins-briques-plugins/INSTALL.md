# Guide d'installation — KEO_PLUGINS

> Ce package est une **distribution technique de référence** : il décrit, schématise et prépare les intégrations. Il n'est pas un connecteur installable en un clic, et aucun mécanisme d'import « Plugin ZIP » universel n'est documenté (vérifications `manifests/sources-documentation-officielles.csv`, 2026-12-09).

## Principe général

1. Consulter `compatibility-matrix.csv` pour repérer le mécanisme réel de la plateforme cible.
2. Ouvrir la fiche `platform-adapters/<plateforme>.md` correspondante.
3. Installer d'abord la compétence (`keo-skill-competence-skills.zip`) ou l'agent (`keo-agent-orchestration-workflows-agents.zip`) selon la plateforme.
4. Brancher chaque intégration **dans l'interface officielle de la plateforme**, avec les identifiants saisis hors package.
5. Tester selon `integrations/<nom>/README.md` et §6.6 ; déclarer le statut §2.1 réel observé.

## Routes par plateforme

| Plateforme | Utilisation de ce package | Mécanisme réel |
|---|---|---|
| Dola Work | Gabarit MCP + script d'empreinte ; Skill dans `keo-skill-competence-skills.zip` | Skills · Connectors → + Add (bêta Skills ; connecteur séparé) |
| Claude | Gabarit MCP à héberger puis ajouter en connecteur distant | Connectors > Add > Custom > Web (URL MCP) ; Skill dossier `SKILL.md` |
| OpenAI | Gabarit OpenAPI pour une future Action ; variantes de texte dans `keo-custom-instructions-instructions-personnalisees.zip` | Builder Actions (OAuth/API key) ; champ Instructions (1 500 / 5 000 caractères) |
| Gemini | Aucun connecteur ici ; utiliser le dossier Skill (sans ZIP) | Customize → Skills ; fichiers ≤ 100 Mo ; archives refusées |
| Mistral | Variante courte d'instructions ; aucun connecteur réel fourni | Context → Instructions (pas de secrets) |
| Qwen / DeepSeek / Grok | Message `system` API fourni dans `keo-custom-instructions-instructions-personnalisees.zip` | API ; champ UI non vérifié |

## Sécurité de l'installation

- `security/secrets-policy.md` : aucun secret dans le dépôt ; variables d'environnement au déploiement.
- `security/security-controls.md` : contrôles minimaux inspirés d'OWASP (contrôle de conception, non certification).
- Confirmation humaine obligatoire pour action sensible, irréversible, financière, publique ou tierce.

## Vérification du package

```bash
python3 tests/run-structure-tests.py
bash integrations/hash-verification/sha256_check.sh ../KEO-UDVI-EBP_maitre-master/keo-udvi-ebp.md \
  250e3e10c945d9c9746d29c6327b8c3d42859094745657e9cf4c69b040119a36
```

Extraire les archives Plugins et Maître côte à côte avant ce contrôle ; l'archive Plugins seule ne contient pas la source normative. Les tests structurels doivent être au `PASS GLOBAL` ; les tests réseau restent à exécuter sur l'hôte cible (statut `NON TESTÉ` dans ce build, §6.2).
