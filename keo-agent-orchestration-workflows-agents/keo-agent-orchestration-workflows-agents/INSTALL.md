# Installer l'agent KEO-UDVI-EBP

## 1. Comme compétence

Déposer `keo-agent-orchestration-workflows-agents.zip` sans le décompresser. Si le ZIP est refusé, décompresser et choisir le dossier `keo-agent-orchestration-workflows-agents`.

## 2. Comme projet, bot ou assistant

1. Coller le contenu de `SYSTEM_INSTRUCTIONS.md` dans les instructions.
2. Joindre `source/keo-udvi-ebp.md`. Ce seul fichier suffit : il contient les 90 fiches, les workflows et les commandes.
3. Si le champ est trop court, utiliser `2-PROJET-OU-BOT.txt` du paquet `keo-custom-instructions-instructions-personnalisees.zip`.

## 3. Dans Claude Code ou Cowork

Installer `keo-plugins-briques-plugins.zip`. Pour ajouter seulement les rôles à un projet Claude Code, copier `agents/*.md` dans `.claude/agents/`.

## 4. Par API

Envoyer `SYSTEM_INSTRUCTIONS.md` dans le paramètre `system` (API Messages Anthropic) ou en premier message `system` (API compatibles). La clé reste dans votre environnement, jamais dans ce paquet.

## 5. Vérifier

1. Ouvrir une nouvelle conversation et écrire : `KEO:STATUT. Cite mot pour mot la fiche MS060.`
2. Écrire : `KEO:ORCHESTRER vérifie cette phrase : « Le 3114 répond dans tous les pays. »` L'IA doit dire que c'est faux et nommer les rôles réellement lancés ou simulés.
3. Pour aller plus loin : `tests/scenarios.md`.
