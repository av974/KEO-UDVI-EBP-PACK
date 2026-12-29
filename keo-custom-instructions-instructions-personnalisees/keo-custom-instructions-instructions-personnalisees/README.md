# Instructions personnalisées KEO-UDVI-EBP V15.9.2-FINALE

## Quel texte coller ? Deux choix, un seul à utiliser

| Où collez-vous le texte ? | Fichier | Longueur |
|---|---|---:|
| Réglages du compte (« instructions personnalisées », « personnalisation ») | `1-COMPTE.txt` | 1 264 caractères |
| Instructions d'un projet, d'un bot, d'un agent ou d'un assistant | `2-PROJET-OU-BOT.txt`, plus le fichier `keo-udvi-ebp.md` joint | 2 651 caractères |

- Copier le texte, pas le ZIP.
- Ne pas coller les deux dans le même champ.
- Compte + bot ensemble : cela marche, mais c'est inutile.
- Le fichier `keo-udvi-ebp.md` est dans `KEO-UDVI-EBP_maitre-master.zip`.

Vérifier dans une nouvelle conversation : `KEO:STATUT`.

**Le reste du paquet est facultatif** : textes adaptés à 36 plateformes, variantes longues et messages système pour les API.

## Texte générique long

- **`INSTRUCTIONS_PAR_DEFAUT.txt`** (3 649 caractères mesurés) : texte générique plus détaillé, pour un champ « Instructions personnalisées ». Vérifier la limite du champ de la plateforme avant collage.

## Variantes par plateforme (champ réel)

| Plateforme | Champ réel (Paramètres) | Fichier | Seuil | Statut |
|---|---|---|---|---|
| ChatGPT Free/Go | Settings → Personalization → Custom instructions (mobile : Settings → Customize ChatGPT) | `platforms/chatgpt/instructions-free.txt` (1 374) | 1 500 car. | VÉRIFIÉ (OpenAI) |
| ChatGPT payants | même champ | `platforms/chatgpt/instructions-paid.txt` (3 267) | 5 000 car. | VÉRIFIÉ (OpenAI) |
| Claude | Settings → Your Claude → Instructions | `platforms/claude/instructions-for-claude.txt` (2 984) | non publié | VÉRIFIÉ (Claude Academy) |
| Gemini | Settings → Personal context → Your instructions for Gemini → Add + | `platforms/gemini/personal-context.txt` (2 140, une entrée par règle) | non publié | VÉRIFIÉ (Google Support) |
| Mistral | Context → Instructions | `platforms/mistral/instructions-courtes.md` (1 587) | non publié ; concis ; secrets interdits | VÉRIFIÉ (Mistral) |
| Grok | Settings → Customize Grok → Custom instructions | `platforms/grok/custom-instructions.txt` (2 341) | ~4 000 car. (source tierce) | NON OFFICIEL (UI) |
| Qwen | Settings → Personalization → Customize Qwen → Custom instruction | `platforms/qwen/custom-instruction.txt` (2 174) | non publié ; UI NON VÉRIFIÉE | NON OFFICIEL (UI) |
| DeepSeek | Settings → Personalization / Behavior Customization | `platforms/deepseek/personalization.txt` (642) | rôle ~240 car. (source tierce) | PARTIEL (UI) |

## Variantes longues et API

- `master/KEO_INSTRUCTIONS_COMPLETE.md` (8 516 caractères mesurés) : fichier joint / API longue.
- `compact/KEO_INSTRUCTIONS_COMPACT.md` (3 502) et `minimal/KEO_INSTRUCTIONS_MINIMAL.md` (2 164) : champs larges ou contraints.
- `platforms/<plateforme>/` : fichiers `system-message` / `system-prompt` pour l'**API** (champ `system`), marqués `API_VÉRIFIÉE` quand la documentation officielle existe.
- Les fichiers de connaissance complémentaires sont dans `keo-memoire-knowledge-connaissances.zip`, à extraire avant de les joindre.

## Fidélité et contrôles

- `source/README.md` est un pointeur anti-doublon. Le maître normatif V15.9.2-FINALE est dans `KEO-UDVI-EBP_maitre-master.zip`, archive distincte du pack.
- Empreinte du maître (191 917 octets ; 1 997 lignes) : brut `65e67e76a59fe92ed54729ffcf44d0b4c254bfe28fe0f14fc4a9f76e73fc7ee3` ; normalisée §7.2.1 `781d7e204effcbec62d11e503abd666915a54918d70b7200ce3913dcc6b16f90`.
- `manifests/coverage-matrix.csv` : les 25 entrées (§S, §S.1, §0–§22) sont couvertes ; aucune règle normative supprimée.
- `tests/length-check.py` : mesures de longueur, seuils configurés, présence de garde-fous et recherche de motifs ressemblant à des secrets. Exécution structurelle vérifiable dans `tests/rapport-tests.md` et `tests/resultats.json` ; elle ne vérifie ni l'installation ni le comportement d'une IA.
- Les tests comportementaux sur chaque hôte restent `NON TESTÉ` hors environnement hôte (§6.2) : à vérifier par `KEO:ACTIVER` après collage.
