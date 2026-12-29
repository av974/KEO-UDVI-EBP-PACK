# Plugin KEO-UDVI-EBP V15.9.2-FINALE

Un seul plugin installe la compétence KEO complète, les six rôles d'orchestration et les connexions KEO. Aucun secret n'est inclus.

| Élément | Rôle |
|---|---|
| `skills/keo-udvi-ebp/` | Compétence complète, maître inclus |
| `skills/keo-orchestration/`, `agents/` | Orchestration et six rôles |
| `.mcp.json`, `mcp.json`, `gemini-extension.json` | Connexion au serveur MCP public KEO (lecture seule, sans clé) |
| `hooks/` | Règle de crise donnée à l'IA au début de chaque conversation ; affiche seulement `demarrage.txt`, n'envoie rien |
| `connexions/keo_a2a_mcp.py` | Passerelle vers l'agent A2A KEO, pour ordinateur avec Python 3 |
| `connexions/projet/` | Fichiers de connexion pour Cursor, VS Code et autres |
| `integrations/`, `schemas/`, `openapi/`, `platform-adapters/` | Documentation technique et modèles |

## Installer

- **Claude (chat ou Cowork)** : page **Customize → Plugins**, **Add → Upload plugin**, déposer `keo-plugins-briques-plugins.zip`. Puis ouvrir la page du plugin : si le connecteur n'est pas déjà connecté, l'ajouter dans **Connectors**.
- **Claude Code** : `claude plugin marketplace add av974/Keo-udvi-ebp`, puis `claude plugin install keo-udvi-ebp@keo-udvi-ebp`. La connexion MCP démarre avec le plugin.
- **Autres outils** : voir `INSTALL.md`.

## Ce qui est automatique, ce qui ne l'est pas

| Outil | Connexion MCP |
|---|---|
| Claude Code | Automatique dès que le plugin est activé |
| Claude, chat et Cowork | Le connecteur est livré avec le plugin ; l'utilisateur doit parfois l'ajouter lui-même |
| Autre IA avec « connecteur MCP personnalisé » | Coller une fois l'adresse `https://keo-knowledge-bridge.lovable.app/mcp`, sans authentification |
| IA sans MCP ni plugin | Pas de connexion ; la compétence ou le maître joint suffit |

Déposer un ZIP dans une conversation ne connecte rien : aucune IA ne le permet, pour des raisons de sécurité.

**A2A** : l'agent KEO demande une clé remise par son opérateur. Sur ordinateur, la mettre dans la variable d'environnement `KEO_A2A_CLE`, jamais dans une conversation. Sans clé, l'état de l'agent reste consultable.

## Données

Les recherches envoyées au serveur MCP passent par Lovable. Les messages envoyés à l'agent A2A passent par Render ou Hugging Face. Ne transmettre aucune donnée personnelle ou de santé. Ce ne sont pas des services d'urgence. KEO ne remplace ni un professionnel, ni un bénévole, ni les secours.
