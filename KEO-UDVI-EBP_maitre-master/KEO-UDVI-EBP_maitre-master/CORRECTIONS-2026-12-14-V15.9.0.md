# Journal des corrections — KEO-UDVI-EBP V15.9.0-FINALE (2026-12-14)

Version source : V15.8.0-FINALE (2026-12-14, signature `KEO-UDVI-EBP-V15.8.0-FINALE-2026-12-14`, 186 418 octets, 1 959 lignes, normalisée `a9b1caa4b892aa4463c9c1ae2f0007bcd15b98cd2a08af89e033e404169c54fa`, brute `7803b4996bacaf713c46fe24e8222e074ff81c358f20434bb02175336e28bfa6`).
Version cible : **V15.9.0-FINALE** (2026-12-14, signature `KEO-UDVI-EBP-V15.9.0-FINALE-2026-12-14`, 188 765 octets, 1 961 lignes, normalisée `250e3e10c945d9c9746d29c6327b8c3d42859094745657e9cf4c69b040119a36`, brute `859b4e1110a772dba8bbac5143b9f026b3bb18c0c3f782a3e56727a97227e162`).

Nature (§16.2) : ajout de règles sans changement de hiérarchie, d'où l'incrément mineur. Actes signés : non concernés (§16.6 : les actes ne référencent ni la version ni l'empreinte du fichier). Le journal V15.8.0 (`CORRECTIONS-2026-12-14.md`) est conservé tel quel.

Origine : recommandations d'une relecture professionnelle externe d'octobre 2026 (dossier de relecture du système prompt, avis favorable, déploiement pilote recommandé). Ces recommandations sont intégrées comme améliorations éditoriales. La relecture n'a pas valeur de validation clinique : la validation relève de la référente clinique désignée dans le dossier de décembre 2026 (§9, §13.2).

## 1. Recommandations de la relecture et suite donnée

| Réf | Recommandation | Suite donnée | Sections |
|---|---|---|---|
| T1 | Préciser que l'outil ne remplace pas le bénévole et ne le dispense pas de réfléchir par lui-même | Déjà présent dans les règles communes §9 (V15.8.0). Ajout en §8.1 : l'outil ne remplace ni le bénévole ni l'intervenant | §8.1, §9 |
| T2 | Indiquer que les réponses peuvent être incomplètes et servent de guide d'orientation | Déjà présent en §9 (V15.8.0). Repris en §8.1 et dans tous les blocs d'instructions | §8.1, §9 |
| T3 | Rendre explicites les actions concrètes : appeler soi-même la ressource ou proposer à la personne de la contacter | Déjà présent en §9 (V15.8.0) : qui fait quoi, accord préalable de la personne | §9 |
| T4 | Risques : réponse incomplète non repérée ; action mal comprise ; posture moins empathique par répétition ; dépendance et perte de confiance du bénévole | §8.1 : reformuler avec ses propres mots, posture empathique, vérifier ce qui manque, expliquer le pourquoi. MS037 : les quatre risques font partie de la formation, dont le contenu doit être décrit | §8.1, MS037 |
| T5 | Troubles moteurs absents des profils d'accessibilité ; anxiété et HPI mal intégrés à ces profils | Troubles moteurs ajoutés (saisie réduite, dictée vocale, réponses à choix, délais, accès physique). L'anxiété relève de PSY006 ; aucune adaptation n'est déduite d'une étiquette (ex. HPI) | PSY022, MS012 |
| T6 | Procédure après un incident : retour d'expérience, correction, information des utilisateurs | MS040 : boucle de retour d'expérience (MS031), correction, changelog externe, information des utilisateurs concernés | MS040 |
| T7 | Déploiement interne avant élargissement | Déploiement progressif recommandé : pilote interne suivi, puis ouverture au public après bilan documenté | §13.2 |
| T8 | Contenu de la formation à décrire plus précisément | MS037 demande une description précise du contenu de la formation | MS037 |

Invariants §16.3 : en-tête (version, signature, régénération), marqueur du noyau, empreinte et taille §16.7 synchronisés.

## 2. Corrections des paquets

| Réf | Correction | Fichiers |
|---|---|---|
| Q1 | Réextraction textuelle des sections modifiées | Skill `references/06`, `07`, `11` ; Agent `workflows/crisis.md`, `activation-conditions.md` ; Mémoire `knowledge/ps-ms-catalog.md` |
| Q2 | Clause « l'outil ne remplace ni le bénévole ni son jugement ; réponses possiblement incomplètes ; préciser qui fait quoi » | 36 blocs plateformes, variantes complète, compacte, minimale, par défaut, multi-IA ; `SKILL.md` ; `SYSTEM_INSTRUCTIONS.md` ; `knowledge/ps-ms-limites.md` |
| Q3 | Défaut détecté pendant l'audit : la phrase de crise avait été insérée à l'intérieur du renvoi « §8.3 » | `master/KEO_INSTRUCTIONS_COMPLETE.md` |
| Q4 | Défaut détecté pendant l'audit : l'extrait §16.7 indiquait 1 959 lignes pour V15.7.3 au lieu de 1 956 | `references/12-coherence-versionnage.md`, `knowledge/coherence-versioning.md` |
| Q5 | Défaut détecté pendant l'audit : la copie du noyau §1 de l'agent n'avait pas reçu deux lignes de V15.8.0 | `identity/identity.md` |
| Q6 | Version, empreintes et taille alignées ; PDF régénérés ; manifestes recalculés | Tous paquets, `compatible/`, `MANIFEST.md`, `manifest.csv` |

## 3. Tests structurels réexécutés le 2026-12-14 sur le maître V15.9.0-FINALE

| Paquet | Résultat |
|---|---|
| Skill (`run-structure-tests.py`) | 14/14 PASS |
| Agent (`run-structure-tests.py`) | 10/10 PASS |
| Plugins (`run-structure-tests.py`) | 10/10 PASS |
| Instructions personnalisées (`length-check.py`) | 6/6 PASS |
| **Total** | **40/40 PASS** |

Ces contrôles sont structurels. Ils ne valident ni le comportement dans les plateformes IA, ni une validation clinique.

## 4. Points soumis à la référente clinique

T4, T5, T6 et T7 sont soumis à la relecture de la référente clinique désignée dans le dossier de décembre 2026, avec les points M1 à M4 de V15.8.0.
