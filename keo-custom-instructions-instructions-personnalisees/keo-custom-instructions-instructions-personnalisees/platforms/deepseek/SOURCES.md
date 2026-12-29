# Sources — deepseek

- Statut honnête : **API_VÉRIFIÉE_UI_NON_VÉRIFIÉE**
- Mécanique réelle : API system ; UI personalization observée (secondaire).
- Seuils publiés : API system ; seuil UI non officiel
- Recherche web : 2026-12-11 (consultation directe des pages listées ; sources secondaires explicitement marquées).

| Source | Type | URL |
|---|---|---|
| https://api-docs.deepseek.com/ | secondaire | DeepSeek API docs (officiel) |

## Règle de statut
- `VÉRIFIÉ` : champ persistant documenté par une source officielle.
- `VÉRIFIÉ_FORMAT` : champ/personnalisation existante (officielle), seuil non publié.
- `API_VÉRIFIÉE_UI_NON_VÉRIFIÉE` : API documentée officiellement ; UI non documentée.
- `PARTIEL` : mécanique officielle sur un volet, incertaine/absente sur l'autre.
- `NON_VÉRIFIÉ` : aucune source officielle trouvée ; repli par conversation.
- `NON_APPLICABLE` : pas de personnalisation persistante de ce type.

## Emplacement et statut

> Statut : **API_VÉRIFIÉE_UI_NON_VÉRIFIÉE**.
> API : déposer le bloc en message `system` à chaque appel.
> UI : aucune persistance documentée ; repli par conversation.
## Message system (API)

## Réglages de l'interface

- DeepSeek — réglages consommateur (interface web/app)
- Sources: deepseek.international (guide marketing, 2025-10) signale Settings → Personalization (tone, themes, language) et Settings → Behavior Customization (tone, length, bias);
- champ « Sa rolle / Custom role » ~240 caractères d'après une source tierce russe (deepseek-ai.ru, 2026-10): NON OFFICIEL, à vérifier dans l'application.
- API officielle: platforms/deepseek/system-message.md (documenté api-docs.deepseek.com).
- Rôle court (champ « Custom role », environ 240 caractères, seuil non officiel) : `role-court.txt`.
