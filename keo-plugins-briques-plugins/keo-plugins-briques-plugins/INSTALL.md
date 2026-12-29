# Installer et connecter KEO-UDVI-EBP

Adresse du serveur MCP KEO : `https://keo-knowledge-bridge.lovable.app/mcp` (HTTP, lecture seule, sans authentification).

## Par outil

| Outil | Procédure |
|---|---|
| Claude, chat ou Cowork | **Customize → Plugins → Add → Upload plugin**, puis `keo-plugins-briques-plugins.zip` |
| Claude Code | `claude plugin marketplace add av974/Keo-udvi-ebp` puis `claude plugin install keo-udvi-ebp@keo-udvi-ebp` |
| Claude Code, essai sans installation | `claude --plugin-dir keo-plugins-briques-plugins.zip` |
| Outil compatible Agent Plugins 1.0 | Importer le ZIP ; il lit `plugin.json`, `mcp.json` et `skills/` |
| Gemini CLI | Décompresser, puis `gemini extensions install CHEMIN/keo-plugins-briques-plugins` |
| Cursor | Copier `connexions/projet/cursor-mcp.json` dans `.cursor/mcp.json` |
| VS Code | Copier `connexions/projet/vscode-mcp.json` dans `.vscode/mcp.json` |
| ChatGPT, Mistral, Perplexity, Grok, Manus, Lovable | Dans les connecteurs, ajouter un serveur MCP personnalisé et coller l'adresse. L'option dépend de l'offre du compte |

Si un fichier de configuration existe déjà, y ajouter seulement l'entrée `keo-knowledge-bridge`.

## Agent A2A

1. Demander une clé à l'opérateur de l'agent KEO.
2. La mettre dans la variable d'environnement `KEO_A2A_CLE` de l'ordinateur.
3. Relancer l'outil. La passerelle propose `keo_a2a_statut` et `keo_a2a_demander`. Elle demande Python 3.

Une IA qui parle A2A directement peut lire la carte de l'agent : `https://keo-udvi-ebp-a2a.onrender.com/.well-known/agent-card.json`. Sur téléphone et dans un chat web, la passerelle locale ne démarre pas.

## Vérifier

Écrire `KEO:CONNECTER` dans une nouvelle conversation. L'IA doit appeler `keo_status` et rapporter V15.9.2-FINALE avec l'empreinte `781d7e204effcbec62d11e503abd666915a54918d70b7200ce3913dcc6b16f90`. Une autre version peut être servie en ligne : l'IA doit alors rapporter celle qu'elle reçoit. Sans appel visible, ne pas la croire connectée.
