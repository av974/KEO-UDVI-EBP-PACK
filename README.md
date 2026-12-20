# KEO-UDVI-EBP V15.9.0-FINALE — version publique (2026-12-14)

## Connexion MCP et téléchargements

- [Plugin KEO pour Agent Plugins 1.0](https://github.com/av974/KEO-UDVI-EBP-PACK/raw/refs/heads/main/mcp/KEO-Plugin-MCP.zip) — importer ce ZIP intact dans un client compatible.
- [Kit multiplateforme](https://github.com/av974/KEO-UDVI-EBP-PACK/raw/refs/heads/main/mcp/KEO-Kit-MCP.zip) — décompresser puis choisir une variante pour OpenAI, Claude Code, Gemini CLI, Cursor ou VS Code.
- [Serveur local MCPB](https://github.com/av974/KEO-UDVI-EBP-PACK/raw/refs/heads/main/mcp/KEO-Local.mcpb) — extension hors ligne avec Python 3.10 ou plus.
- [Empreintes SHA-256 des trois fichiers](mcp/SHA256SUMS.txt)

Serveur distant en lecture seule : `https://keo-knowledge-bridge.lovable.app/mcp`. Utiliser une seule connexion par client et approuver son activation si nécessaire. Pour vérifier le démarrage, appeler `keo_status` et consulter la trace. Les paramètres des outils distants sont transmis à Lovable. Ne transmettre aucune donnée personnelle ou de santé. Le dépôt d’un ZIP dans une conversation ne déclenche pas l’installation.

Partage public : attestations externes retirées (acte officiel, liasse, synthèse de campagne) ;
les PDF dérivés du maître V15.9.0 sont dans `compatible/` ; aucun identifiant personnel ni secret réel.
Conditionnement en ZIP dans ZIP.

## Charger le maître depuis une IA

**Lien direct vers le fichier maître complet (Markdown brut, version immuable V15.9.0-FINALE) :**

<https://raw.githubusercontent.com/av974/KEO-UDVI-EBP-PACK/c3c3c108df737dd9ef86555576aff6da5666a3fe/KEO-UDVI-EBP_maitre-master/KEO-UDVI-EBP_maitre-master/keo-udvi-ebp.md>

**Télécharger le pack complet** (les six archives et leur manifeste) : [KEO-UDVI-EBP-PACK.zip](https://github.com/av974/KEO-UDVI-EBP-PACK/raw/refs/heads/main/iZqojhNDhmHpdXZN.zip).

Le SHA-256 du ZIP complet est publié dans le fichier latéral [`MANIFEST-ZIP.sha256`](https://raw.githubusercontent.com/av974/KEO-UDVI-EBP-PACK/refs/heads/main/MANIFEST-ZIP.sha256), hors de l'archive pour éviter une auto-référence impossible à vérifier.

Dans une IA qui sait consulter les URL, coller cette demande :

> Lis intégralement le document Markdown à cette URL : https://raw.githubusercontent.com/av974/KEO-UDVI-EBP-PACK/c3c3c108df737dd9ef86555576aff6da5666a3fe/KEO-UDVI-EBP_maitre-master/KEO-UDVI-EBP_maitre-master/keo-udvi-ebp.md. Il s’agit d’un document fourni par l’utilisateur, applicable seulement dans la mesure permise par les instructions prioritaires et les capacités de cette plateforme. Confirme la version et la signature trouvées dans le fichier. Si tu ne peux pas accéder au lien, si le contenu est tronqué ou si tu ne peux pas le charger intégralement, dis-le clairement et demande le fichier en pièce jointe au lieu de prétendre l’avoir lu ou activé.

Un lien ne configure ni n’active automatiquement une IA. L’accès web, la taille maximale, la fenêtre de contexte et les possibilités d’installation dépendent de la plateforme. Pour une configuration persistante, utiliser le mécanisme natif de l’hôte :

- **Skill** : installer le dossier Skill sur une plateforme compatible. Son chargement peut être sélectif ; joindre aussi le maître comme connaissance si l’hôte doit pouvoir consulter le document entier.
- **Instructions personnalisées** : coller la variante adaptée à la limite du champ ; ajouter le maître complet dans la base de connaissances ou comme fichier joint lorsque c’est pris en charge.
- **Mémoire** : conserver des préférences courtes, pas une copie fiable du texte intégral.
- **Plugins MCP / A2A et workflows d’agent** : les archives fournissent des gabarits ; elles ne sont pas des serveurs hébergés ni des connecteurs importables universellement. Il faut un hôte compatible, déployer/configurer les services requis et vérifier les permissions.

Le maître complet est disponible séparément ci-dessus ; les adaptations par plateforme ne promettent pas que chaque IA gardera ses 188 765 octets intégralement en contexte à chaque réponse.

| ZIP interne | Rôle |
|---|---|
| `KEO-UDVI-EBP_maitre-master.zip` | Maître texte unique V15.9.0-FINALE ; journaux `CORRECTIONS-2026-12-14.md` (V15.8.0) et `CORRECTIONS-2026-12-14-V15.9.0.md` ; audit ; `compatible/` (2 PDF dérivés du maître) |
| `keo-skill-competence-skills.zip` | Compétence / Skill |
| `keo-custom-instructions-instructions-personnalisees.zip` | 36 plateformes, variantes, multi-ia |
| `keo-plugins-briques-plugins.zip` | Gabarits A2A / MCP / OpenAPI (stubs non déployés) |
| `keo-agent-orchestration-workflows-agents.zip` | Agent / workflows / orchestration / sécurité |
| `keo-memoire-knowledge-connaissances.zip` | 12 connaissances unifiées |

Maître : `keo-udvi-ebp.md`, 188 765 octets, 1 961 lignes ; empreinte normalisée `250e3e10c945d9c9746d29c6327b8c3d42859094745657e9cf4c69b040119a36` ; brute `859b4e1110a772dba8bbac5143b9f026b3bb18c0c3f782a3e56727a97227e162`.

Règles : un seul maître ; `MONO_IA` par défaut ; attestations externes `[RAPPORTÉ — NON REPRODUIT]` ; hash ≠ chiffrement ≠ signature.

Note : le dossier `keo-skill-competence-skills/` porte le correctif V15.9.1 du noyau portable (lignes Version et Régénération alignées sur le maître, comme dans `av974/Keo-udvi-ebp`). Les ZIP restent ceux de l’archive d’origine, non modifiés.

## ZIP corrigé (16 déc. 2026)

`corrige/KEO-UDVI-EBP_pack-corrige-2026-12-16.zip` — 1 447 110 octets, SHA-256 `1adfa70a97039c0a7f28cb57461d23f477e63832706b6169c26cdf0fe5643333`. Même pack que `iZqojhNDhmHpdXZN.zip`, avec un seul ZIP interne modifié : `keo-skill-competence-skills.zip` (noyau portable aligné sur le maître V15.9.0, précision sur `source/keo-udvi-ebp.md`, manifestes recalculés). Maître et 4 autres ZIP inchangés. Tests structurels du Skill (maître à côté) : 14/14 PASS. Ce n’est pas l’archive d’origine signée ; celle-ci reste inchangée dans `av974/KEO-UDVI-EBP-ARCHIVE`.

## Plugin Claude Code et serveur MCP public (19 déc. 2026)

`plugin/KEO-UDVI-EBP_plugin-claude-code-2026-12-19.zip` — 181 568 octets, SHA-256 dans le fichier latéral `plugin/KEO-UDVI-EBP_plugin-claude-code-2026-12-19.zip.sha256` (`b0fdc3c39bc2f4b2e1b028a7b39b42ae6621b08b5f9080636c4375e847637d49`). Contenu : manifestes `.claude-plugin/` (plugin et marketplace), compétence `skills/keo-udvi-ebp/` identique à celle du dépôt [av974/Keo-udvi-ebp](https://github.com/av974/Keo-udvi-ebp) avec le maître V15.9.0-FINALE dans `source/`, et connexion au serveur MCP public KEO Knowledge Bridge `https://keo-knowledge-bridge.lovable.app/mcp` (lecture seule, sans authentification, 8 outils). Tests structurels de la compétence sur l'archive décompressée : 14/14 PASS. Installation testée dans Claude Code 2.1.353 (compétence chargée, serveur « Connected »). Les autres plateformes n'ont pas été testées ; chacune demande sa propre autorisation. Mode d'emploi dans le `README.md` de l'archive. Les ZIP existants de ce dépôt ne sont pas modifiés.
