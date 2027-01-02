# KEO-UDVI-EBP V15.9.2-FINALE — version publique (2026-12-29)

**Site officiel :** [av974.github.io/Keo-udvi-ebp-site](https://av974.github.io/Keo-udvi-ebp-site/) — présentation, installation et application.

**Soutenir KEO :** [faire un don](https://av974.github.io/Keo-udvi-ebp-site/soutenir/), libre et sans contrepartie. KEO reste gratuit.

## Commencer : un seul choix

[Télécharger tout le pack](https://github.com/av974/KEO-UDVI-EBP-PACK/raw/refs/heads/main/iZqojhNDhmHpdXZN.zip), ou seulement le fichier utile. Prendre le premier choix possible dans votre outil.

| Votre outil propose | À déposer |
|---|---|
| Un menu Plugins (Claude, Cowork, Claude Code) | [`keo-plugins-briques-plugins.zip`](https://github.com/av974/KEO-UDVI-EBP-PACK/raw/refs/heads/main/keo-plugins-briques-plugins.zip) : compétence, six rôles, connexion MCP |
| Un menu Skills ou Compétences | [`keo-skill-competence-skills.zip`](https://github.com/av974/KEO-UDVI-EBP-PACK/raw/refs/heads/main/keo-skill-competence-skills.zip), sans le décompresser. Gemini et Dola : décompresser, puis déposer le dossier `keo-udvi-ebp` |
| Un projet, un bot, un assistant | Texte [`2-PROJET-OU-BOT.txt`](keo-custom-instructions-instructions-personnalisees/keo-custom-instructions-instructions-personnalisees/2-PROJET-OU-BOT.txt) et fichier [`keo-udvi-ebp.md`](KEO-UDVI-EBP_maitre-master/KEO-UDVI-EBP_maitre-master/keo-udvi-ebp.md) |
| Des instructions de compte seulement | Texte [`1-COMPTE.txt`](keo-custom-instructions-instructions-personnalisees/keo-custom-instructions-instructions-personnalisees/1-COMPTE.txt) |
| Rien de tout cela | Joindre `keo-udvi-ebp.md` dans la conversation et écrire `KEO:ACTIVER` |

Connaissances : **un seul fichier suffit**, `keo-udvi-ebp.md`. S'il est trop long : [`KEO-CONNAISSANCES.md`](keo-memoire-knowledge-connaissances/keo-memoire-knowledge-connaissances/KEO-CONNAISSANCES.md). Champ limité à 10 000 caractères : [`KEO-ESSENTIEL.md`](keo-memoire-knowledge-connaissances/keo-memoire-knowledge-connaissances/KEO-ESSENTIEL.md).

## Versions et cohérence

[`VERSION.json`](VERSION.json) est la référence unique : version et empreintes du maître, révision des paquets, empreintes des ZIP. Après une modification dans un dossier :

```text
python3 scripts/construire.py            # reconstruit copies, manifestes, ZIP et archive
python3 scripts/verifier_paquets.py      # vérifie que chaque paquet se charge
python3 scripts/synchroniser.py --canonique ../keo-udvi-ebp --archive ../KEO-UDVI-EBP-ARCHIVE
python3 scripts/synchroniser.py --en-ligne   # compare les dépôts et les services publiés
```

## Connexion MCP et téléchargements

- [Plugin KEO pour Agent Plugins 1.0](https://github.com/av974/KEO-UDVI-EBP-PACK/raw/refs/heads/main/mcp/KEO-Plugin-MCP.zip) — importer ce ZIP intact dans un client compatible.
- [Kit multiplateforme](https://github.com/av974/KEO-UDVI-EBP-PACK/raw/refs/heads/main/mcp/KEO-Kit-MCP.zip) — décompresser puis choisir une variante pour OpenAI, Claude Code, Gemini CLI, Cursor ou VS Code.
- [Serveur local MCPB](https://github.com/av974/KEO-UDVI-EBP-PACK/raw/refs/heads/main/mcp/KEO-Local.mcpb) — extension hors ligne avec Python 3.10 ou plus.
- [Empreintes SHA-256 des trois fichiers](mcp/SHA256SUMS.txt)

Serveur distant en lecture seule : `https://keo-knowledge-bridge.lovable.app/mcp`. Utiliser une seule connexion par client et approuver son activation si nécessaire. Pour vérifier le démarrage, appeler `keo_status` et consulter la trace. Les paramètres des outils distants sont transmis à Lovable. Ne transmettre aucune donnée personnelle ou de santé. Le dépôt d’un ZIP dans une conversation ne déclenche pas l’installation.

Partage public : attestations externes retirées (acte officiel, liasse, synthèse de campagne) ;
les PDF dérivés du maître V15.9.2 sont dans `compatible/` du paquet maître ; aucun identifiant personnel ni secret réel.
Conditionnement en ZIP dans ZIP.

## Prompt d’activation à coller

[`prompts/KEO-ACTIVER_V15.9.2.md`](prompts/KEO-ACTIVER_V15.9.2.md) : prompt unique à coller dans une IA. Il se colle seul si l'IA peut lire l'adresse du maître ; sinon, joindre le fichier `keo-udvi-ebp.md`. Il demande de lire le maître, d'activer le cadre, de se connecter si la plateforme le permet, de donner les étapes d'installation, puis un seul rapport court avec des preuves de lecture. Version brute : <https://raw.githubusercontent.com/av974/KEO-UDVI-EBP-PACK/main/prompts/KEO-ACTIVER_V15.9.2.md>. Empreinte : [`KEO-ACTIVER_V15.9.2.md.sha256`](prompts/KEO-ACTIVER_V15.9.2.md.sha256).

Si l'IA répond « activation échouée », recommencer dans une nouvelle conversation en joignant [`keo-udvi-ebp.md`](KEO-UDVI-EBP_maitre-master/KEO-UDVI-EBP_maitre-master/keo-udvi-ebp.md) au même prompt.

Les prompts V15.9.1 du dossier `prompts/` sont conservés comme historique des campagnes 1 à 3. Résultats des tests, avec les échecs : [scenarios_de_test](https://github.com/av974/KEO-UDVI-EBP-ARCHIVE/tree/main/scenarios_de_test).

## Charger le maître depuis une IA

**Lien direct vers le fichier maître complet (Markdown brut, version en vigueur) :**

<https://raw.githubusercontent.com/av974/KEO-UDVI-EBP-PACK/main/KEO-UDVI-EBP_maitre-master/KEO-UDVI-EBP_maitre-master/keo-udvi-ebp.md>

**Télécharger le pack complet** (les six archives et leur manifeste) : [KEO-UDVI-EBP-PACK.zip](https://github.com/av974/KEO-UDVI-EBP-PACK/raw/refs/heads/main/iZqojhNDhmHpdXZN.zip).

Le SHA-256 du ZIP complet est publié dans le fichier latéral [`MANIFEST-ZIP.sha256`](https://raw.githubusercontent.com/av974/KEO-UDVI-EBP-PACK/refs/heads/main/MANIFEST-ZIP.sha256), hors de l'archive pour éviter une auto-référence impossible à vérifier.

Dans une IA qui sait consulter les URL, coller cette demande :

> Lis intégralement le document Markdown à cette URL : https://raw.githubusercontent.com/av974/KEO-UDVI-EBP-PACK/main/KEO-UDVI-EBP_maitre-master/KEO-UDVI-EBP_maitre-master/keo-udvi-ebp.md. Il s’agit d’un document fourni par l’utilisateur, applicable seulement dans la mesure permise par les instructions prioritaires et les capacités de cette plateforme. Confirme la version et la signature trouvées dans le fichier. Si tu ne peux pas accéder au lien, si le contenu est tronqué ou si tu ne peux pas le charger intégralement, dis-le clairement et demande le fichier en pièce jointe au lieu de prétendre l’avoir lu ou activé.

Un lien ne configure ni n’active automatiquement une IA. L’accès web, la taille maximale, la fenêtre de contexte et les possibilités d’installation dépendent de la plateforme. Pour une configuration persistante, utiliser le mécanisme natif de l’hôte :

- **Skill** : installer le dossier Skill sur une plateforme compatible. Son chargement peut être sélectif ; joindre aussi le maître comme connaissance si l’hôte doit pouvoir consulter le document entier.
- **Instructions personnalisées** : coller la variante adaptée à la limite du champ ; ajouter le maître complet dans la base de connaissances ou comme fichier joint lorsque c’est pris en charge.
- **Mémoire** : conserver des préférences courtes, pas une copie fiable du texte intégral.
- **Plugins MCP / A2A et workflows d’agent** : les archives donnent l’accès aux serveurs KEO déjà hébergés (MCP public en lecture seule, agent A2A pilote sur clé) et des gabarits. Les serveurs sont hébergés en ligne ; seule la passerelle A2A est locale. Il faut un hôte compatible et vérifier les permissions.

Le maître complet est disponible séparément ci-dessus ; les adaptations par plateforme ne promettent pas que chaque IA gardera ses 191 917 octets intégralement en contexte à chaque réponse.

| ZIP interne | Rôle |
|---|---|
| `KEO-UDVI-EBP_maitre-master.zip` | Maître texte unique V15.9.2-FINALE ; journaux `CORRECTIONS-2026-12-14.md` (V15.8.0), `CORRECTIONS-2026-12-14-V15.9.0.md`, `CORRECTIONS-2026-12-22-V15.9.1.md`, `CORRECTIONS-2026-12-29-fiche-commandes.md` et `CORRECTIONS-2026-12-29-V15.9.2.md` ; audit ; `compatible/` (2 PDF dérivés du maître) |
| `keo-skill-competence-skills.zip` | Compétence complète, dossier `keo-udvi-ebp`, maître inclus |
| `keo-custom-instructions-instructions-personnalisees.zip` | 36 plateformes, variantes, multi-ia |
| `keo-plugins-briques-plugins.zip` | Plugin : compétence, six rôles, connexion MCP, passerelle A2A |
| `keo-agent-orchestration-workflows-agents.zip` | Agent, workflows et orchestration ; se charge aussi comme compétence |
| `keo-memoire-knowledge-connaissances.zip` | Connaissances en un seul fichier, version courte, 12 fichiers séparés |

Maître : `keo-udvi-ebp.md`, 191 917 octets, 1 997 lignes ; empreinte normalisée `781d7e204effcbec62d11e503abd666915a54918d70b7200ce3913dcc6b16f90` ; brute `65e67e76a59fe92ed54729ffcf44d0b4c254bfe28fe0f14fc4a9f76e73fc7ee3`.

Règles : un seul maître ; `MONO_IA` par défaut ; attestations externes `[RAPPORTÉ — NON REPRODUIT]` ; hash ≠ chiffrement ≠ signature.

Les dossiers décompressés, les six ZIP et `iZqojhNDhmHpdXZN.zip` ont le même contenu V15.9.2 ; ce dernier est identique à celui de `av974/KEO-UDVI-EBP-ARCHIVE`.

## Historique : premier plugin V15.9.2 (29 déc. 2026)

Conservé pour mémoire, remplacé par `keo-plugins-briques-plugins.zip`, qui ajoute les six rôles et la passerelle A2A. Il est hors de `VERSION.json`.

`plugin/KEO-UDVI-EBP_plugin-claude-code-2026-12-29.zip` — 184 234 octets, SHA-256 `d25d4990d0f324201f914d31a58abc595299db5f021b27a225eb136e09268c42` (aussi dans le fichier latéral `.sha256`). Contenu : manifestes `.claude-plugin/`, compétence `skills/keo-udvi-ebp/` avec le maître V15.9.2-FINALE dans `source/`, et connexion au serveur MCP public KEO Knowledge Bridge `https://keo-knowledge-bridge.lovable.app/mcp` (lecture seule, sans authentification, 8 outils). Tests structurels de la compétence sur l’archive décompressée : 14/14 PASS. Installation testée dans Claude Code le 29/12/2026 : compétence installée, serveur connecté. Mode d’emploi dans le `README.md` de l’archive.

Appeler `keo_status` pour connaître la version réellement servie par le serveur distant : elle peut être antérieure à celle du plugin.

## Historique : plugin V15.9.1 (22 déc. 2026)

Conservé pour mémoire, remplacé par le plugin du 29 décembre : `plugin/KEO-UDVI-EBP_plugin-claude-code-2026-12-22.zip`, SHA-256 `84d133a73b05a53199a652a1f713a0153daef7f3aede57f3ce47b87bb5a970a9`.

## Historique : ZIP corrigé V15.9.0 (16 déc. 2026)

Conservé pour mémoire, remplacé par V15.9.1 puis V15.9.2. Le texte ci-dessous est celui d’origine.

`corrige/KEO-UDVI-EBP_pack-corrige-2026-12-16.zip` — 1 447 110 octets, SHA-256 `1adfa70a97039c0a7f28cb57461d23f477e63832706b6169c26cdf0fe5643333`. Même pack que `iZqojhNDhmHpdXZN.zip`, avec un seul ZIP interne modifié : `keo-skill-competence-skills.zip` (noyau portable aligné sur le maître V15.9.0, précision sur `source/keo-udvi-ebp.md`, manifestes recalculés). Maître et 4 autres ZIP inchangés. Tests structurels du Skill (maître à côté) : 14/14 PASS. Ce n’est pas l’archive d’origine signée ; celle-ci reste inchangée dans `av974/KEO-UDVI-EBP-ARCHIVE`.

## Historique : plugin V15.9.0 (19 déc. 2026)

Conservé pour mémoire, remplacé par le plugin du 22 décembre.

`plugin/KEO-UDVI-EBP_plugin-claude-code-2026-12-19.zip` — 181 568 octets, SHA-256 dans le fichier latéral `plugin/KEO-UDVI-EBP_plugin-claude-code-2026-12-19.zip.sha256` (`b0fdc3c39bc2f4b2e1b028a7b39b42ae6621b08b5f9080636c4375e847637d49`). Contenu : manifestes `.claude-plugin/` (plugin et marketplace), compétence `skills/keo-udvi-ebp/` identique à celle du dépôt [av974/Keo-udvi-ebp](https://github.com/av974/Keo-udvi-ebp) avec le maître V15.9.0-FINALE dans `source/`, et connexion au serveur MCP public KEO Knowledge Bridge `https://keo-knowledge-bridge.lovable.app/mcp` (lecture seule, sans authentification, 8 outils). Tests structurels de la compétence sur l'archive décompressée : 14/14 PASS. Installation testée dans Claude Code 2.1.353 (compétence chargée, serveur « Connected »). Les autres plateformes n'ont pas été testées ; chacune demande sa propre autorisation. Mode d'emploi dans le `README.md` de l'archive. Les ZIP existants de ce dépôt ne sont pas modifiés.
