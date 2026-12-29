# Journal des corrections — KEO-UDVI-EBP V15.9.2-FINALE (2026-12-29)

| | V15.9.1-FINALE (2026-12-22) | V15.9.2-FINALE (2026-12-29) |
|---|---|---|
| Octets | 189 793 | 191 916 |
| Lignes | 1 961 | 1 997 |
| Caractères | 181 633 | 183 657 |
| Empreinte brute | `6ba1368f089900a0b29c188a6ed81290a316c1a5baf641646c2c7215fd822f46` | `96162e0e415c310c92af7062db05a1599b5a230e713c688c90352f6bea4f52b8` |
| Empreinte normalisée §7.2.1 | `1d41a2ec61b8387e07d00392e8166fdfc80d077d2f02997796e84a85dcaaf98d` | `e66fd1b5353159b05ce84a047e0d78cbf2aea3b3a7efc47aa81c0fef460180df` |

Correctif de patch (§16.2) : règles, conduites de crise, garde-fous et numéros inchangés. Actes signés non concernés (§16.6).

## 1. Corrections du maître

| Réf | Constat | Correction | Section |
|---|---|---|---|
| V1 | Le maître ne donnait pas ses propres adresses de connexion ni d'installation | Section unique : activer, connecter, installer | §0.1 |
| V2 | La table des numéros se disait « France métropolitaine », alors que le 3114 et le 3919 couvrent l'outre-mer (défaut D-01) | Territoire indiqué numéro par numéro | §22.4 |
| V3 | Source du 114 sans date | Vérifiée le 2026-12-29 | §22.4 |
| V4 | Tests annoncés comme attestés par un document non public, à six endroits | Un seul endroit ; renvoi vers les résultats publiés | §11.4 |
| V5 | État de revue répété et variable selon les fiches | Un seul endroit : opérationnel comme système de prompts ; validation clinique seulement par une revue signée | §13.2 |
| V6 | Décompte historique de « 135 frameworks » | Retiré ; le registre fait foi | §5.2, §11.1 |
| V7 | Lecture coupée non détectable | Marque de fin et consigne de lecture partielle | §S.1, fin |
| V8 | « §03 » ressemblait à un renvoi interne | Renvois corrigés | §6.4, MS019 |
| V9 | Historique des tailles dans le corps du maître | Déplacé ici | §16.7 |
| V10 | Le maître ne disait pas qu'il ne modifie pas le modèle | Phrase ajoutée | §1 |

Paquet Compétence : installé seul, son test de structure annonçait un échec parce que le maître est livré à part (défaut D-02). Il affiche désormais `N/A` et la marche à suivre.

## 2. Historique des tailles

| Version | Octets | Lignes |
|---|---:|---:|
| V15.7.3 | 184 483 | 1 956 |
| V15.7.4 | 184 710 | 1 956 |
| V15.8.0 | 186 418 | 1 959 |
| V15.9.0 | 188 765 | 1 961 |
| V15.9.1 | 189 793 | 1 961 |
| V15.9.2 | 191 916 | 1 997 |

## 3. Sources consultées le 2026-12-29

- https://www.service-public.gouv.fr/particuliers/vosdroits/F33954 (page vérifiée le 3 décembre 2026)
- https://www.service-public.gouv.fr/particuliers/actualites/A16929
- https://3114.fr/
- https://www.sante.fr/urgences-les-numeros-utiles-la-reunion

Les numéros n'ont pas été appelés.

## 4. Contrôles

Tests structurels des paquets : 40/40 (Skill 14, Agent 10, Plugins 10, Instructions 6). Ils contrôlent les fichiers, pas le comportement de chaque IA ni un usage clinique.
