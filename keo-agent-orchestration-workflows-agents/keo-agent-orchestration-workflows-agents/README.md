# Agent, workflows et orchestration KEO-UDVI-EBP V15.9.2-FINALE

`SKILL.md` est le fichier de départ. Le maître complet est inclus dans `source/keo-udvi-ebp.md`.

## Utiliser

| Votre outil | Quoi faire |
|---|---|
| Menu Skills ou Compétences | Déposer `keo-agent-orchestration-workflows-agents.zip`, ou le dossier du même nom si le ZIP est refusé |
| Projet, bot, agent ou assistant | Coller `SYSTEM_INSTRUCTIONS.md` dans les instructions, puis joindre `source/keo-udvi-ebp.md` |
| Claude Code ou Cowork | Préférer `keo-plugins-briques-plugins.zip` : il installe la compétence, les six rôles et la connexion MCP |
| API | Envoyer `SYSTEM_INSTRUCTIONS.md` comme message système |

Pour lancer l'orchestration : `KEO:ORCHESTRER`, suivi de la demande.

## Contenu

| Élément | Rôle |
|---|---|
| `SKILL.md` | Départ : crise d'abord, puis démarrage et orchestration |
| `SYSTEM_INSTRUCTIONS.md` | Instructions à coller |
| `agents/` | Six rôles prêts pour des sous-agents |
| `workflows/`, `commands/`, `frameworks/` | Procédures |
| `security/`, `policies/`, `identity/` | Garde-fous et noyau |
| `orchestration/` | Contrat et gabarit §12 |
| `source/keo-udvi-ebp.md` | Maître complet, qui fait foi |
| `agent.yaml`, `manifests/`, `tests/` | Description et contrôles pour la maintenance |

Les six rôles sont réellement séparés seulement si l'outil sait lancer des sous-agents. Sinon l'IA les joue l'un après l'autre et doit écrire `MULTI_IA_SIMULÉ`.
