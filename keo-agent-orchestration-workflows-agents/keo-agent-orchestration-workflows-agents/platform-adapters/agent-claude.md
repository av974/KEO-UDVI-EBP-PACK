# Adaptateur agent — Claude (Anthropic)

## Mécanismes réels (DOC-03 à DOC-06, 2026-12-09)

- Skill : dossier + `SKILL.md` frontmatter ; connaissances et scripts chargés à la demande.
- API : champ de système (`system`) ; ce package fournit `SYSTEM_INSTRUCTIONS.md`.
- Connecteurs MCP distants : configuration Organisation > Connectors (OAuth ou en-tête) ; non créés ici.

## Déploiement recommandé

1. Application Claude : déposer ce ZIP comme compétence, ou installer le plugin (`keo-plugins-briques-plugins.zip`), qui ajoute les six rôles et la connexion MCP.
2. Pour un usage API : transmettre `SYSTEM_INSTRUCTIONS.md` comme `system` message ; joindre `workflows/output-contract.md` et, selon le contexte, `source/keo-udvi-ebp.md`.
3. Connecteur MCP KEO : `https://keo-knowledge-bridge.lovable.app/mcp`, sans authentification.

## Limites

Dans Claude Code et Cowork, les six rôles de `agents/` se lancent comme sous-agents. Dans un hôte sans sous-agents, ils restent `MULTI_IA_SIMULÉ`.
