# Journal des corrections — KEO-UDVI-EBP V15.9.1-FINALE (2026-12-22)

Version source : V15.9.0-FINALE (2026-12-14, 188 765 octets, 1 961 lignes, normalisée `250e3e10c945d9c9746d29c6327b8c3d42859094745657e9cf4c69b040119a36`, brute `859b4e1110a772dba8bbac5143b9f026b3bb18c0c3f782a3e56727a97227e162`).
Version cible : **V15.9.1-FINALE** (2026-12-22, signature `KEO-UDVI-EBP-V15.9.1-FINALE-2026-12-22`, 189 793 octets, 1 961 lignes, normalisée `1d41a2ec61b8387e07d00392e8166fdfc80d077d2f02997796e84a85dcaaf98d`, brute `6ba1368f089900a0b29c188a6ed81290a316c1a5baf641646c2c7215fd822f46`).

Nature (§16.2) : correctif sans changement normatif, d'où l'incrément de patch. Règles, fiches PSY/MS, garde-fous et protocole de crise inchangés. Actes signés non concernés (§16.6).

## 1. Corrections du maître

| Réf | Constat | Correction | Section |
|---|---|---|---|
| U1 | 3919 : divergence d'horaires « documentée sans être tranchée » | 24 h/24 et 7 j/7, confirmé par deux pages officielles | §22.4 |
| U2 | 3020 : « obsolète confirmé », mais source « à vérifier » | Statut `[RECOUPÉ]`, renvoi vers le 3018, date de retrait laissée `[RAPPORTÉ — NON REPRODUIT]` | §22.4 |
| U3 | 196 : page non consultée | Vérifié ; précision littoral / canal 16 en mer | §22.4 |
| U4 | 15, 17, 18, 112, 119 : simple renvoi à un acte externe | Vérifiés sur la page officielle | §22.4 |
| U5 | En-tête, noyau et taille | Synchronisés (§16.3) | En-tête, §1, §16.7 |

Lignes 114, 3114, 3018, 3133 et 3977 inchangées. Joignabilité (appel réel) : `[NON TESTÉ]` pour tous les numéros.

## 2. Sources consultées le 2026-12-22

- https://www.service-public.gouv.fr/particuliers/vosdroits/F33954 (HTTP 200, page « Vérifié le 03 décembre 2026 ») : U1 à U4.
- https://www.service-public.gouv.fr/particuliers/actualites/A16929 (HTTP 200) : U1.
- https://www.mae.fr/scolaire/guides/numeros-cyberharcelement : extrait de résultat de recherche, page non ouverte ; date de retrait du 3020.

## 3. Corrections des paquets

| Paquet | Correction |
|---|---|
| Tous | Version et empreintes alignées ; noms d'archives et chemins corrigés (reprise du pack du 2026-12-16) ; manifestes recalculés |
| Skill | Noyau portable réaligné sur l'en-tête du maître |
| Instructions personnalisées | Date erronée du 2026-11-13 corrigée |
| Plugins | Accès aux serveurs MCP réels et à l'agent A2A pilote |
| Maître | PDF de `compatible/` régénérés |

## 4. Contrôles

Tests structurels des paquets sur le maître V15.9.1-FINALE : 40/40 (Skill 14, Agent 10, Plugins 10, Instructions 6). Ils ne valident ni le comportement dans chaque IA, ni un usage clinique.

## 5. Points toujours soumis à la référente clinique

M1 à M4 (V15.8.0) et T4 à T7 (V15.9.0). Aucun nouveau point clinique dans V15.9.1.
