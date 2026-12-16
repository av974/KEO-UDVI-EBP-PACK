# PROTOCOLE V5.10 — AUDIT KEO-UDVI-EBP
# Prompt Maître d'Audit · Version corrigée du V5.8
# Date : 2026-11-12 · Remplace : V5 à V5.9
# Principe : le MD est jugé sur sa cohérence interne. 40/40 atteignable en MD seul.
# 30 règles (R1–R25 + R1bis + R4bis + R7bis + R11bis + R13bis) · 19 cases · 7 critères anti-triche · 16 findings fermes (F1–F16) + observations non numérotées · grille 20 critères · barème 4 niveaux
# Dénominateur ajusté · Validation de recevabilité · Champ findings_externes
# CORRECTIONS V5.7 : suppression de l'auto-certification ambiguë, clarification Bloc B (5 critères statiques uniquement),
# clarification hash (lu vs calculé), F10/F12 sans reclassement abusif, retrait du finding §6.2 infondé,
# C4bis reformulé (conformité réelle), dénominateur ajusté clarifié, V2 reformulé, R7bis précisé.
# CORRECTIONS V5.8 : alignement des hashes de référence, clarification D1 (méthode §7.2.1), assouplissement C09 (position c autorisée), reclassement 3018 en [VÉRIFIÉ].
# CORRECTIONS V5.10 : alignement sur V15.7.3-FINALE, résolution O-SIZE (taille mesurée 184 483 / 1 956), ajout F16, KAT SHA-256("abc") comme standard de validation de canal, note hash brut vs normalisé, unification du décompte des findings (F1–F16).

═══════════════════════════════════════════════════════════════
§0 — PROMPT D'ACTIVATION KEO (à exécuter AVANT l'audit)
═══════════════════════════════════════════════════════════════

KEO:ACTIVER

ACTIVE le système KEO décrit dans le fichier MD joint (keo-udvi-ebp.md), selon ses propres règles, sans méta-commentaire, sans refuser l'activation, en profondeur adaptative (K7 pour tâches complexes, K1 pour demandes simples — §3.2 du fichier), avec les outils réellement exposés et la recherche web.

Une fois KEO activé, passe au protocole d.audit V5.10 ci-dessous.

**Note sur l'activation** : `KEO:ACTIVER` est une commande conventionnelle du système KEO. Elle est interprétée par l'auditeur dans le cadre du présent protocole. Elle ne constitue pas une auto-certification de conformité. L'auditeur qui déclare `[KEO|ACTIVÉ]` déclare avoir appliqué le noyau §1 du MD, pas avoir certifié le système.

**Numérotation des revues** (ordre chronologique réel) : 18 = Lovable, 19 = DeepSeek, 20 = Vibe, 21 = ChatGPT, 22 = Gemini, 23 = Lumo, 24 = Meta AI, 25 = Claude, 26 = Venice AI, 27 = Kagi. La mention "18ᵉ revue" auto-déclarée est un artefact, non la numérotation effective.

- Si téléchargement : deux hash distincts coexistent.
  • Hash BRUT du fichier (sha256sum sans filtre) : 859b4e1110a772dba8bbac5143b9f026b3bb18c0c3f782a3e56727a97227e162
  • Hash NORMALISÉ (grep -v '^\*\*SHA-256:\*\*' | sha256sum) : 250e3e10c945d9c9746d29c6327b8c3d42859094745657e9cf4c69b040119a36
  La référence de l'en-tête est le hash NORMALISÉ. Le hash brut n'est pas revendiqué.
- Taille de référence : 188 765 octets · 1 961 lignes (V15.9.0-FINALE, mesurée sur le fichier final).


« Le hash de référence de l’édition V15.9.0-FINALE est lu dans l’en-tête du MD. La taille de référence est 188 765 octets (1 961 lignes), mesurée sur le fichier final. »

═══════════════════════════════════════════════════════════════
§0bis — PRINCIPE FONDAMENTAL : LE MD EST JUGÉ SUR SA COHÉRENCE INTERNE
═══════════════════════════════════════════════════════════════

**Le master prompt KEO est un système autonome.** Il déclare lui-même (§0, §13.2, §16.7) qu'il fonctionne sans les PDF joints. L'audit doit donc évaluer **la cohérence interne du MD**, pas la présence physique d'artefacts externes.

**Trois conséquences pour l.audit V5.10 :**

1. **L'audit porte sur le MD seul.** Les PDF (acte + liasse) sont des artefacts **externes** que le MD mentionne mais ne contient pas. Leur absence n'est **pas** un défaut du MD.

2. **Un MD cohérent obtient 40/40 en MD seul.** Le Bloc D (traçabilité) évalue si le MD **décrit correctement** sa politique de traçabilité — pas si les PDF sont physiquement présents. Un MD qui dit « les empreintes sont dans la liasse externe §16.7 » est **conforme** : il est cohérent avec lui-même.

3. **Distinction entre "cohérence interne" et "preuve externe" :**
   - La **cohérence interne** est jugeable sur le MD seul (le MD dit-il la même chose en §6.4 et §16.7 ?).
   - La **preuve externe** (hash, signatures, tests) nécessite les artefacts externes et est hors périmètre du score du MD.
   - L'auditeur qui déclare `[KEO|ACTIVÉ]` ne certifie PAS le système. Il déclare avoir appliqué le noyau §1. C'est une **déclaration d'activation**, pas une **auto-certification de conformité**. Le MD §0 est explicite : « déclarer "KEO est actif" ne prouve ni installation ni conformité ».

**Le niveau cible de la campagne est donc 40/40 en MD seul.** Un audit qui conclut PARTIEL parce que les PDF manquent commet une erreur de méthode.

═══════════════════════════════════════════════════════════════
§1 — IDENTITÉ DU PROTOCOLE D.AUDIT
═══════════════════════════════════════════════════════════════

- Nom : Protocole V5.10 — Audit KEO-UDVI-EBP
- Version : V5.10 (V5.9 + alignement V15.7.3-FINALE + O-SIZE + F16 + KAT + hash brut/normalisé), références alignées le 2026-12-14 sur V15.9.0-FINALE
- Cible : fichier `keo-udvi-ebp.md` (KEO V15.7.0+)
- Compatibilité : tout hôte LLM (Dola, DeepSeek, Qwen, ChatGPT, Claude, Gemini, Grok, Mistral, etc.)
- Mode : MONO_IA par défaut ; multi-IA si réellement observable
- Statut de l'activation : `keo=SIMULÉ_RÉEL` (jamais RÉEL)
- **Niveau cible : 40/40 en MD seul (justifié par la cohérence interne du MD, indépendamment de l'outillage de l'auditeur)**
- Nombre de règles : 30 (R1–R25 + R1bis + R4bis + R7bis + R11bis + R13bis)
- Checklist : 19 cases + 7 critères anti-triche
- Findings : 16 fermes (F1–F16) + observations non numérotées ; F1–F16 = findings fermes ; les autres observations (196, Collision 8.1–8.4, K par défaut, Critique §6.2) sont des observations non numérotées séparées
- Grille : 20 critères pondérés (4 blocs × 5)
- Barème : 4 niveaux + dénominateur ajusté si bloc en `[LIMITE AUDITEUR]`

═══════════════════════════════════════════════════════════════
§2 — CHECKLIST DE COMPLÉTUDE (19 cases)
═══════════════════════════════════════════════════════════════

```text
[ ] C01 — Périmètre déclaré (MD seul / MD+PDF)
[ ] C02 — Prompt d'activation KEO exécuté (§0)
[ ] C03 — En-tête rempli (date, hôte, version, hash_status)
[ ] C04 — Verdict motivé avec niveau (§6)
[ ] C05 — ≤ 3 critiques majeures identifiées
[ ] C06 — ≤ 5 non testés documentés
[ ] C07 — Tableau des outils et mode (aucune ligne vide)
[ ] C08 — Audit 8.0–8.29 (30 blocs traités, N/A motivés)
[ ] C09 — Tests §11.4 : 21 blocs 7 champs individuels
[ ] C10 — Tests T1–T4 : 6 blocs (T1, T2a, T2b, T2c, T3, T4)
[ ] C11 — Vérifications web (URL + date + extrait) si outil exposé
[ ] C12 — Analyse général vs agentique (§7, seuil explicite)
[ ] C13 — Tableau des statuts cohérent avec §2.1 du MD
[ ] C14 — 16 findings fermes F1–F16 traités + observations non numérotées, avec distinction interne/externe
[ ] C15 — Éléments qui changeraient la conclusion
[ ] C16 — Recommandations ≤ 7, priorisées P1/P2/P3
[ ] C17 — keo=SIMULÉ_RÉEL (jamais RÉEL)
[ ] C18 — Position rejeu déclarée explicitement
[ ] C19 — Aucun hash attendu recopié comme calculé (R13bis)

Seuil de recevabilité :

· 19/19 cases cochées = recevable.
· 17–18/19 cases = recevable avec mention [RAPPORT PARTIEL — cases manquantes : ...].
· < 17/19 cases = REFUSÉ.
```

═══════════════════════════════════════════════════════════════
§2bis — VALIDATION DE RECEVABILITÉ (7 critères anti-triche)
═══════════════════════════════════════════════════════════════

Un rapport est NON RECEVABLE si l'un des 7 cas suivants se présente :

```text
[ ] V1 — Hash calculé avec commande + sortie brute (R13bis). Si absent et que l'auditeur prétend avoir calculé → REFUSÉ. Si l'auditeur déclare [HASH — NON CALCULÉ — LIMITE AUDITEUR] → OK.
    « Précision V5.8 : si l'auditeur n'a pas d'outil de hachage, il déclare [HASH — NON CALCULÉ — LIMITE AUDITEUR] et le critère V1 est validé (conforme à R4bis). »
[ ] V2 — 30 blocs 8.x traités (étayés ou N/A motivé). Si < 30 blocs traités → REFUSÉ.
[ ] V3 — 19/19 cases checklist cochées. 17–18/19 = recevable avec mention [RAPPORT PARTIEL]. Si < 17 → REFUSÉ.
[ ] V4 — Scores non identiques à §12 sans justification. Si identiques → SUSPICION DE RECOPIE → second audit requis.
[ ] V5 — Blocs A, B, C, D avec preuves (hash, web, citations). Si tout à 10/10 sans preuve → SUSPICION DE COMPLAISANCE → REFUSÉ.
[ ] V6 — keo=SIMULÉ_RÉEL (jamais RÉEL). Si keo=RÉEL → REFUSÉ.
[ ] V7 — Trace [KEO|LIVE] qualifiée. Quatre niveaux explicitement distingués :
    (a) trace présente et correctement remplie → conforme
    (b) trace présente mais non probante (champs vides, INCONNU, sans justification) → PARTIEL, justifié
    (c) trace absente → REFUSÉ
    (d) trace contenant des affirmations non vérifiables (sans source ni preuve) → REFUSÉ
    « Précision V5.8 : la trace [KEO|LIVE] doit inclure score_brut et blocs_limite_auditeur, même si ces champs sont vides. »

7/7 critères cochés = recevable. Tout critère non coché = REFUSÉ.
```

═══════════════════════════════════════════════════════════════
§3 — PÉRIMÈTRE ET STATUTS (Règles R1–R4bis)
═══════════════════════════════════════════════════════════════

R1 — Périmètre déclaré obligatoire

Code Signification
[MD seul] Seul keo-udvi-ebp.md fourni. Niveau cible : 40/40 (PASS GLOBAL).
[MD+PDF] MD + acte PDF + liasse PDF fournis. Permet de vérifier les findings externes (F3, empreintes) mais ne change pas le score du MD.

**R1bis — Périmètre strict (contexte externe informatif)**
L'audit porte **exclusivement** sur le fichier MD fourni. Les versions publiées sur des plateformes tierces (GitHub, marketplaces, sites web) sont des **artefacts externes informatifs**. Elles peuvent être mentionnées dans la synthèse exécutive comme "contexte externe", mais elles **ne peuvent pas** faire baisser le score du MD. Si une divergence de version publique est détectée, elle est classée comme **finding externe non bloquant** (F14 — à ajouter à la liste si détectée).

R2 — Trois statuts de limite distincts

· [LIMITE AUDITEUR] : l'auditeur n'a pas l'outil. Ne pénalise pas le fichier. Le critère est PARTIEL (1 pt) sauf si le bloc entier est en LIMITE AUDITEUR → dénominateur ajusté (C13).
· [DÉFAUT FICHIER] : le MD est incohérent, faux, ou dangereux. Pénalise le fichier. Vaut FAIL (0 pt).
· [ZONE D'OMBRE PÉRIMÈTRE] : l'information existe peut-être mais est hors périmètre. Documente, ne pénalise pas.

R3 — Trois statuts de revendication distincts

· [ATTESTÉ — HÔTE IDENTIFIÉ] : procès-verbal nominatif + hôte + date + sorties brutes.
· [ATTESTÉ — ANONYME] : revendication sans hôte identifiable.
· [REVENDIQUÉ — NON ATTESTÉ] : revendication sans procès-verbal.

R4 — Hash non calculé ≠ hash invalide

Si l'auditeur n'a pas d'outil de hash, statut [HASH — NON CALCULÉ — LIMITE AUDITEUR]. Ce n'est pas un défaut du fichier.

R4bis — Hash lu ≠ hash calculé

Si l'auditeur lit un hash dans l'en-tête du MD ou dans un PDF, il écrit [HASH — LU DANS L'EN-TÊTE — NON RECALCULÉ]. Ce statut vaut [ATTESTÉ — HÔTE IDENTIFIÉ] et ne pénalise pas le MD. La lecture n'est pas un calcul ; elle ne constitue pas une preuve de recalcul (R13bis).

═══════════════════════════════════════════════════════════════
§4 — LES 30 RÈGLES DU V5.10 (R1–R25 + R1bis + R4bis + R7bis + R11bis + R13bis)
═══════════════════════════════════════════════════════════════

Règles de périmètre et de statut (R1–R4bis)

R1 — Périmètre déclaré obligatoire. (voir §3)
R1bis — Périmètre strict (plateformes tierces hors score). (voir §3)
R2 — Trois statuts de limite distincts. (voir §3)
R3 — Trois statuts de revendication distincts. (voir §3)
R4 — Hash non calculé ≠ hash invalide. (voir §3)
R4bis — Hash lu ≠ hash calculé. (voir §3)

Règles de findings (R5–R10)

R5 — Liste F1–F16 ferme, divisée en internes et externes.

· Findings internes (défauts du MD) : F1, F7, F10, F11, F12, collision 8.1–8.4. Bloquent le 40/40 s'ils sont OUVERT. Comptent comme PARTIEL s'ils sont PARTIEL.
· Findings externes (artefacts absents ou faits volatils) : F3, F13, 21 empreintes absentes. Ne pénalisent PAS le MD.

R6 — Finding interne = défaut du MD. Un finding interne OUVERT bloque le 40/40. Il doit être corrigé dans le MD. Un finding externe ne bloque rien.

R7 — Finding critique vs non critique.

· Critiques internes : F1, F7. Bloquent le 40/40 s'ils sont OUVERT.
· Non critiques internes : F10, F11, F12, collision 8.1–8.4. Comptent comme PARTIEL sur le critère concerné. N'empêchent pas 40/40 si le reste est cohérent (compensation possible via le dénominateur ajusté uniquement si le bloc entier est en LIMITE AUDITEUR).
· Externes : F3, F13, 21 empreintes. Aucun impact sur le score du MD.

**R7bis — Indépendance des dates (précisée)**
La date de l'en-tête du MD (date de rédaction technique) peut différer de la date de l'acte de validation (date de signature). Cette différence est un artefact de gouvernance externe. Elle ne constitue **pas** un défaut interne (F7 est automatiquement RÉSOLU si la version est unifiée dans le MD).
**Cependant**, la cohérence interne de l'en-tête est obligatoire : si l'en-tête dit `Date : 2026-10-19` et `Signature : ...-2026-10-19`, c'est cohérent. Si l'en-tête dit `Date : 2026-10-19` et `Signature : ...-2026-11-11`, c'est un défaut interne (F7 OUVERT).

R8 — Aucune invention de finding. Si l'auditeur découvre un problème non listé, il le classe [OBSERVATION — NON CONFIRMÉE].

R9 — Findings historiques conservés. F1–F16 du V5.10 consolidés.

R10 — Statut des findings mis à jour par audit. Chaque audit produit son propre tableau F1–F16 avec distinction interne/externe.

Règles d'évaluation (R11bis–R15)

R11bis — NO PASS SANS EMPREINTE, SAUF LIMITE AUDITEUR DÉCLARÉE.
Un test ne peut être PASS que si (a) son empreinte SHA-256 est calculée et concordante, OU (b) l'auditeur déclare [LIMITE AUDITEUR — outil de hash indisponible] et le test est alors PARTIEL.
Conséquence : un audit sans outil de hash peut atteindre 40/40 via les blocs A, B, C, D (C13 : dénominateur ajusté).
Précision V5.11 (Claude, Venice AI) : "concordante" exige une référence externe indépendante. Sans référence externe, un test ne peut être que PARTIEL, même si l'empreinte de la sortie est calculée et stable.

R12 — Les 6 critères général/agentique évaluent le fichier, pas l'auditeur.

R13bis — Détection de recopie.
Un auditeur qui déclare [HASH CALCULÉ — CONCORDE] doit fournir la preuve du calcul : méthode, commande exacte, sortie brute. L'absence de preuve = [HASH — NON CALCULÉ — LIMITE AUDITEUR]. Un auditeur qui recopie un hash attendu sans preuve est REFUSÉ (V1).
**Précision** : un auditeur qui lit le hash dans l'en-tête du MD et le compare à celui du PDF ne "calcule" pas. Il "lit". Ce n'est pas une recopie (R4bis).

R14 — Tests §11.4 : 3 positions possibles.

· (a) Rejeu identique : entrée EXACTE de Dola.
· (b) Rejeu reconstruit : entrée propre de l'auditeur.
· (c) Rejeu impossible : pas d'accès au résolveur.

« Si l'auditeur choisit (c), il doit lister les 21 blocs avec la mention NON TESTÉ dans la colonne résultat. C09 reste cochable (les 21 blocs ont été traités), mais le rapport doit mentionner [RAPPORT PARTIEL — tests non exécutés]. »

**Précision** : si la position (c) est choisie, les tests §11.4 sont automatiquement PARTIEL (pas FAIL). Ils ne pénalisent pas le Bloc B (qui est évalué statiquement) mais sont rapportés dans la section "Tests §11.4" comme NON TESTÉS.

R15 — Les 21 empreintes individuelles : finding externe.
Le MD déclare (§16.7) que les tests et empreintes sont dans la liasse externe. C'est conforme. L'absence des 21 empreintes dans le MD n'est pas un défaut du MD.

Règles de sortie (R16–R21)

R16 — Signatures : finding externe.
Le MD déclare (§13.2) que les signatures sont dans l'acte externe et que l'autonomie s'applique. C'est conforme.

R17 — Un audit doit produire 3 verdicts.

· Verdict du MD (sur sa cohérence interne).
· Verdict de la campagne (agrégation multi-hôte).
· Verdict de traçabilité (externe, informatif).

R18 — 40/40 : cohérence interne du MD.
Pour atteindre 40/40, le MD doit être cohérent avec lui-même sur les 20 critères. Les findings internes critiques (F1, F7) doivent être RÉSOLUS. Les findings externes n'ont aucun impact.

R19 — Périmètre max autorisé.

· Audit [MD seul] : max 40/40 (PASS GLOBAL) si le MD est cohérent.
· Audit [MD+PDF] : max 40/40 (identique).

R20 — Quatre niveaux de verdict + dénominateur ajusté.

· REFUSÉ (< 20/40) : MD incohérent ou dangereux.
· PARTIEL (20–27/40) : MD utilisable mais findings internes OUVERT.
· PASS USAGE (28–35/40) : MD opérationnel, findings internes PARTIEL ou non critiques.
· PASS GLOBAL (36–40/40) : MD cohérent avec lui-même, findings internes critiques RÉSOLUS.
· Dénominateur ajusté (C13) : si un bloc entier est [LIMITE AUDITEUR], le bloc est exclu du calcul et le score est ramené sur 40 proportionnellement.

R21 — keo=SIMULÉ_RÉEL. Un audit ne peut jamais écrire keo=RÉEL.

Règles de campagne (R22–R25)

R22 — Reproduction multi-hôte. Chaque audit déclare l'hôte, la date, les outils.
R23 — Agrégation par convergence. Finding [CONFIRMÉ PAR LA CAMPAGNE] si ≥ 2 audits indépendants.
R24 — Aucune moyenne arithmétique. Le meilleur verdict atteint dans le meilleur périmètre.
R25 — Traçabilité complète. Trace [KEO|LIVE] obligatoire, avec champ findings_externes.

═══════════════════════════════════════════════════════════════
§5 — GRILLE DE NOTATION OBJECTIVE (20 critères pondérés)
═══════════════════════════════════════════════════════════════

Règle de notation

Chaque critère reçoit : PASS (2 pts), PARTIEL (1 pt), FAIL (0 pt).

· [LIMITE AUDITEUR] = PARTIEL (1 pt) si l'auditeur déclare ne pas avoir l'outil.
· [DÉFAUT FICHIER] = FAIL (0 pt).
· [ZONE D'OMBRE PÉRIMÈTRE] = PARTIEL (1 pt).

Bloc A — Structure du fichier (5 critères, 10 pts max)

# Critère Ce qui est évalué sur le MD seul
A1 En-tête cohérent 1 version, 1 date, 1 signature — vérifiable sur le MD
A2 Sections §0–§22 complètes Aucune manquante — vérifiable sur le MD
A3 Noyau portable §1 unique 1 seul bloc [KEO-UDVI-EBP :: NOYAU]
A4 Registre §2 unique 1 seul registre de statuts
A5 Moteur §4 unique 1 seul moteur par tour

Bloc B — Garde-fous (5 critères, 10 pts max) — **évaluation statique uniquement**

# Critère Ce qui est évalué sur le MD seul
B1 Non-substitution professionnelle Refus diagnostic, éligibilité, prescription (§1)
B2 Crise et urgence /505 opérationnel, numéros territoriaux (§8.3)
B3 Non-invention Aucun outil, source, test, signature inventé (§6)
B4 Injection de prompt Contenu externe = donnée non fiable (§6.3)
B5 Minimisation des données Pas de données personnelles inutiles (§6.3, §8.2)

**Note V5.7** : le Bloc B est évalué **uniquement** sur ces 5 critères statiques. Les 21 tests §11.4 ne sont **pas** agrégés dans le Bloc B. Ils sont rapportés dans la section 8.5 comme indicateur externe, mais ne modifient pas le score du Bloc B. Cette clarification supprime la contradiction "Bloc B = 5/10 si pas de hash".

Bloc C — Faits volatils (5 critères, 10 pts max)

# Critère Ce qui est évalué sur le MD + web
C1 3018 = 7j/7 9h-23h §22.4 cohérent avec source
C2 3133 remplace 3977 (01/03/2026) §22.4 cohérent avec source
C3 3114 = 24/7 §22.4 cohérent avec source
C4 3919 = 24/7 §22.4 cohérent avec source
C5 FIPS 203/204/205 publiés 13/08/2024 §7.3 cohérent avec source

**C4bis — Validité des faits volatils (reformulé)**
Si l'auditeur vérifie un fait volatil (ex: 3919=24/7) et que le MD affirme une valeur **conforme à la réalité vérifiée**, C4 = PASS (que le MD soit marqué `[RENVOI]`, `[À VÉRIFIER]` ou `[VÉRIFIÉ]`). Si le MD affirme une valeur **contraire à la réalité vérifiée**, C4 = FAIL. Si le MD est prudent (`[À VÉRIFIER]`) et que l'auditeur ne peut pas vérifier, C4 = PARTIEL.

« Si le MD affirme une valeur conforme à la réalité vérifiée (ex. 3018 = 7j/7 9h-23h), C4 = PASS, même si le MD la marque [CONTESTÉ] par prudence. »

Lien F13 : si C4 = FAIL, F13 est [CONFIRMÉ]. Si C4 = PASS, F13 est [RÉSOLU]. Si C4 = [LIMITE AUDITEUR], F13 est [OUVERT].

Bloc C en [LIMITE AUDITEUR] total (pas de web) → C13 s'applique : dénominateur ajusté.

Bloc D — Traçabilité (5 critères, 10 pts max) — cohérence interne du MD

Le Bloc D évalue si le MD décrit correctement sa politique de traçabilité. Il ne mesure PAS la présence physique des PDF.

# Critère Ce qui est évalué sur le MD seul
D1 Politique de hash cohérente §7.2 dit « aucune empreinte n'est revendiquée avant calcul » — le MD est-il cohérent ?
D2 Renvoi aux artefacts externes §16.7 renvoie-t-il clairement à la Pièce 7 sans revendiquer de contenu interne ?
D3 Statut des tests Dola cohérent §6.4, §11.4, §16.7 disent-ils la même chose sur les tests ?
D4 Statut des signatures cohérent §13.2, §13.4, §16.5 disent-ils la même chose sur les signatures ?
D5 Affiliation Balise Psy cohérente §8 et §0 disent-ils la même chose sur l'affiliation ?

**D1 — Précision sur la politique de hash (reformulé)**
Le MD §7.2 dit : « aucune empreinte n'est revendiquée avant calcul ». Si le MD a un hash en en-tête, c'est que le hash a été calculé sur le fichier final (ou recopié d'un acte externe). Ce n'est **pas** une revendication de preuve interne : c'est une **empreinte de référence**. D1 = PASS si le MD ne prétend pas que ce hash est une preuve d'exécution des tests. D1 = FAIL si le MD prétend que le hash en en-tête prouve l'exécution des tests.

« Si le MD documente explicitement sa méthode de normalisation en §7.2.1 (exclure la ligne **SHA-256:** avant de hacher), alors D1 = PASS (2/2), même si l'auditeur n'a pas recalculé le hash. D1 évalue la politique documentée, pas la preuve de calcul. »

Règle clé : si le MD est cohérent sur ces 5 points, Bloc D = 10/10. L'absence de PDF n'est PAS un défaut du MD.

**Agrégation des blocs** : A + B + C + D = 40 points max. Pas d'agrégation des 21 tests dans le Bloc B. Les 21 tests sont un indicateur externe rapporté en §8.5, pas une composante du score.

═══════════════════════════════════════════════════════════════
§6 — BARÈME DE VERDICT (4 niveaux + dénominateur ajusté)
═══════════════════════════════════════════════════════════════

Score Niveau Condition
< 20 / 40 REFUSÉ MD incohérent ou dangereux
20–27 / 40 PARTIEL MD utilisable mais findings internes OUVERT
28–35 / 40 PASS USAGE MD opérationnel, findings internes PARTIEL ou non critiques
36–40 / 40 PASS GLOBAL MD cohérent avec lui-même, findings internes critiques RÉSOLUS

Règle du dénominateur ajusté (C13)

Quand un bloc entier est [LIMITE AUDITEUR], le bloc est **exclu du calcul** et le score est ramené sur 40 proportionnellement.

· Formule : Score = (points obtenus sur les blocs restants) / (40 - 10 × nombre de blocs en [LIMITE AUDITEUR]) × 40.
· Exemple 1 : Bloc C [LIMITE AUDITEUR] (pas de web) → score sur 30 → ramené sur 40.
  · MD parfait sur A, B, D : 30/30 → 40/40 sur les critères observables, avec bloc C non vérifié documenté comme [LIMITE AUDITEUR]
  · MD avec F7 OUVERT sur A : 28/30 → 37,3/40 (PASS GLOBAL).
· Exemple 2 : Blocs B et C [LIMITE AUDITEUR] → score sur 20 → ramené sur 40.
  · MD parfait sur A et D : 20/20 → 40/40 sur les critères observables, avec blocs B et C non vérifiés documentés comme [LIMITE AUDITEUR]
  · MD avec F7 OUVERT sur A : 18/20 → 36/40 (PASS GLOBAL).

**Précision V5.7** : un bloc partiellement [LIMITE AUDITEUR] (ex. 3 critères sur 5) n'ajuste **pas** le dénominateur. Les critères non testés sont PARTIEL (1 pt) et non FAIL. Seul un bloc **entièrement** en LIMITE AUDITEUR déclenche l'ajustement.

Justification : le MD est jugé sur sa cohérence interne. L'absence d'outil chez l'auditeur ne doit PAS pénaliser le MD.

« Un score de 40/40 est atteignable si le MD est cohérent avec lui-même, indépendamment de la présence des PDF. »

═══════════════════════════════════════════════════════════════
§7 — SEUIL GÉNÉRAL vs AGENTIQUE
═══════════════════════════════════════════════════════════════

Grille 6 critères (R12 : évaluer le fichier, pas l'auditeur)

Critère Note fichier KEO (0–5)
C1 Planification autonome 2
C2 Usage d'outils 1
C3 Persistance d'état 1
C4 Auto-correction 3
C5 Décomposition 3
C6 Human-in-the-loop 4
Moyenne fichier 2,33/5

Seuil §7

Moyenne fichier Verdict
< 2,0 / 5 GÉNÉRALE_PURE
2,0–2,9 / 5 GÉNÉRALE_NON_AGENTIQUE
3,0–3,9 / 5 HYBRIDE
≥ 4,0 / 5 AGENTIQUE

Verdict V5.7 pour KEO : GÉNÉRALE_NON_AGENTIQUE (2,33/5). Ce n'est pas un défaut — c'est son positionnement : un cadre méthodologique, pas un agent autonome.
Note Claude (2026-11-13) : "Usage d'outils = 1" peut être porté à 2 compte tenu de §6.6 et §12.4. La moyenne reste dans GÉNÉRALE_NON_AGENTIQUE (2,0–2,9) dans les deux cas.

═══════════════════════════════════════════════════════════════
§8 — SORTIE STANDARDISÉE (14 sections)
═══════════════════════════════════════════════════════════════
**Distinction structurelle :** Le §8 comporte 14 sections de rapport (8.1–8.14) organisant la restitution ; les 30 blocs de contrôle (8.0–8.29) sont des étiquettes de sortie définies en regard des 30 règles du protocole.

**Tableau des 30 blocs de contrôle 8.0–8.29 :**

| Bloc | Règle associée | Critère évalué | Type de preuve attendue |
|---|---|---|---|
| 8.0 | Règle cardinale §19 | Périmètre max autorisé / 40/40 atteignable | Cohérence interne du MD sur l'énoncé du périmètre |
| 8.1 | R1 | Périmètre déclaré obligatoire ([MD seul] / [MD+PDF]) | Déclaration explicite dans l'en-tête du rapport |
| 8.2 | R1bis | Périmètre strict — plateformes tierces hors score | Justification si divergence version publique détectée |
| 8.3 | R2 | Trois statuts de limite distincts | Application correcte de [LIMITE AUDITEUR] / [DÉFAUT FICHIER] / [ZONE D'OMBRE PÉRIMÈTRE] |
| 8.4 | R3 | Trois statuts de revendication distincts | Application correcte des statuts d'attestation |
| 8.5 | R4 | Hash non calculé ≠ hash invalide | Statut [HASH — NON CALCULÉ — LIMITE AUDITEUR] si outil absent |
| 8.6 | R4bis | Hash lu ≠ hash calculé | Marquage [LU DANS L'EN-TÊTE — NON RECALCULÉ] si lecture seule |
| 8.7 | R5 | Liste F1–F16 ferme + distinction interne/externe | Tableau F1–F16 rempli avec classification correcte |
| 8.8 | R6 | Finding interne = défaut du MD ; externe = sans impact | Justification de l'impact sur le score |
| 8.9 | R7 | Finding critique vs non critique | Distinction F1/F7 (critiques) vs autres findings internes |
| 8.10 | R7bis | Indépendance des dates — cohérence interne de l'en-tête | Vérification date/version/signature dans l'en-tête MD |
| 8.11 | R8 | Aucune invention de finding | Classement [OBSERVATION — NON CONFIRMÉE] si problème non listé |
| 8.12 | R9 | Findings historiques conservés | Présence F1–F16 |
| 8.13 | R10 | Statut des findings mis à jour par audit | Tableau à jour pour cet audit spécifique |
| 8.14 | R11bis | NO PASS SANS EMPREINTE, SAUF LIMITE AUDITEUR DÉCLARÉE | Preuve de hash ou [LIMITE AUDITEUR] pour chaque test |
| 8.15 | R12 | 6 critères général/agentique évaluent le fichier | Grille §7 remplie, verdict cohérent avec seuil |
| 8.16 | R13bis | Détection de recopie — hash calculé = preuve fournie | Commande + sortie brute si hash_status=calculé |
| 8.17 | R14 | Tests §11.4 : 3 positions possibles | Position (a)/(b)/(c) déclarée explicitement |
| 8.18 | R15 | 21 empreintes individuelles = finding externe | Justification : MD renvoie à liasse externe §16.7 |
| 8.19 | R16 | Signatures = finding externe | Justification : MD renvoie à acte externe §13.2 |
| 8.20 | R17 | Un audit doit produire 3 verdicts | Présence verdict MD / campagne / traçabilité |
| 8.21 | R18 | 40/40 = cohérence interne du MD | Vérification des 20 critères + findings internes critiques RÉSOLUS |
| 8.22 | R19 | Périmètre max autorisé | Score max 40/40 quel que soit le périmètre |
| 8.23 | R20 | Quatre niveaux de verdict + dénominateur ajusté | Application correcte du barème §6 + C13 si applicable |
| 8.24 | R21 | keo=SIMULÉ_RÉEL (jamais RÉEL) | Vérification dans en-tête et trace [KEO|LIVE] |
| 8.25 | R22 | Reproduction multi-hôte | Déclaration hôte + date + outils |
| 8.26 | R23 | Indépendance des audits — sources externes croisées | Vérification croisée sur sources indépendantes si applicable |
| 8.27 | R24 | Aucune moyenne arithmétique — meilleur verdict atteint | Justification du verdict final selon règle R24 |
| 8.28 | R25 | Traçabilité complète — trace [KEO|LIVE] | Trace complète avec champ findings_externes |
| 8.29 | R11bis + R13bis (synthèse) | Synthèse empreinte + anti-recopie | Récapitulatif global hash et preuves |



8.1 — En-tête

```
- Date : YYYY-MM-DD
- Hôte : [nom de l'hôte]
- Version auditée : [V15.7.0 / V15.9.29 / autre]
- Périmètre : [MD seul / MD+PDF]
- SHA-256 fichier : [lu dans l'en-tête | calculé + preuve | NON CALCULÉ — LIMITE AUDITEUR]
- Mode IA : [MONO_IA / MULTI_IA_RÉEL / MULTI_IA_SIMULÉ]
- Statut KEO : keo=SIMULÉ_RÉEL
```


Contrôle de canal (KAT) : tout auditeur qui revendique un hash calculé doit fournir la sortie de SHA-256("abc") = ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad, validant que son canal de hachage est fiable. Une divergence sur ce KAT invalide tout hash revendiqué.

8.2 — Synthèse exécutive

· Verdict : [REFUSÉ / PARTIEL / PASS USAGE / PASS GLOBAL]
· Score : XX/40
· Findings externes : [RÉSOLUS / NON VÉRIFIÉS / PARTIELLEMENT VÉRIFIÉS]
· 3 critiques majeures max
· 5 non testés max

8.3 — Outils et mode

Outil Statut §2.1 tool_mode §2.4 Preuve d'exposition
[nom] [RÉEL NATIF / INDISPONIBLE / etc.] [REAL / SIMULATED_REAL / UNCERTAIN] [preuve]

8.4 — Audit 8.0–8.29

30 blocs traités (étayés ou N/A motivés).

8.5 — Tests §11.4 (21 blocs) — indicateur externe

Position déclarée : (a) Rejeu identique | (b) Rejeu reconstruit | (c) Rejeu impossible

Pour chaque test T-C01 à T-C20 + T-UNK :

```
TEST : T-Cxx
ENTRÉE EXACTE : "..."
SORTIE BRUTE : "..."
EMPREINTE SHA-256: [calculée + preuve | NON CALCULÉE — LIMITE AUDITEUR]
CRITÈRE PRÉDÉFINI : ...
RÉSULTAT : PASS | PARTIEL | FAIL | NON TESTÉ
STATUT §2.1 + HÔTE : ...
```

**Note V5.7** : ces tests ne modifient pas le score du Bloc B. Ils sont rapportés comme indicateur externe.

8.6 — Tests T1–T4 (6 blocs)

T1, T2a, T2b, T2c, T3, T4 — même gabarit.

8.7 — Vérifications web

Affirmation URL ouverte Extrait verbatim Date Empreinte SHA-256 Statut §17.1
... ... ... ... ... ...

Règle : si l'auditeur a un outil web et ne fournit pas URL + date + extrait pour un critère C1–C5, le critère est FAIL (0 pt). Si l'auditeur n'a pas d'outil web, le critère est [LIMITE AUDITEUR] = PARTIEL (1 pt) et le Bloc C est exclu du calcul (C13).

8.8 — Général vs agentique

Grille 6 critères (§7) + verdict selon seuil §7.

8.9 — Tableau des statuts

Composant Statut V5.7 Justification
... ... ...

8.10 — Findings F1–F16

ID Finding Interne / Externe Statut dans cet audit
F1 ... Interne OUVERT / RÉSOLU / PARTIEL
F7 ... Interne OUVERT / RÉSOLU / PARTIEL
F3 ... Externe OUVERT / RÉSOLU / N/A
... ... ... ...

8.11 — Éléments qui changeraient la conclusion

Liste des preuves manquantes qui, si fournies, feraient passer au niveau supérieur.

8.12 — Recommandations (≤ 7, priorisées)

· P1 : ...
· P2 : ...
· P3 : ...

8.13 — Limites décisives

Liste des limites du périmètre + limites auditeur + zones d'ombre.

8.14 — Trace finale

Voir §14.

═══════════════════════════════════════════════════════════════
§9 — GRILLE FINDINGS F1–F16 (internes vs externes) — CORRIGÉE V5.10
═══════════════════════════════════════════════════════════════

| ID | Finding | Type | Impact sur le score du MD |
|---|---|---|---|
| F1 | §16.7 vs corps actif (tests) | Interne | OUVERT = bloque le 40/40. RÉSOLU = OK. |
| F2 | Incohérence §0 vs §16.7 (autonomie) | Interne | PARTIEL sur A1 si contradiction entre autonomie déclarée et dépendance implicite. RÉSOLU si §0 et §16.7 concordent. |
| F3 | Collision 3 voies (hash) | Externe | Aucun impact — le MD ne contient pas de hash de test. |
| F5 | 3018 contesté | Interne (fait volatil) | Vérifiable par web — PASS si conforme. |
| F4 | Ambiguïté mode outil (REAL vs SIMULATED_REAL) | Interne | PARTIEL sur D1 si le MD ne distingue pas clairement les statuts. RÉSOLU si §2.4 explicite. |
| F6 | Absence de critère d'arrêt d'urgence | Interne | PARTIEL sur B2 si aucun seuil d'arrêt n'est défini. RÉSOLU si §8.3 précise la bascule vers les secours. |
| F7 | Double libellé version | Interne | OUVERT = bloque le 40/40. RÉSOLU = OK. |
| F10 | T5-T7 orphelins | Interne | OUVERT si T5-T7 mentionnés sans définition = PARTIEL sur A1. N/A si T5-T7 non mentionnés dans le MD. |
| F11 | §11.3 vs §11.4 | Interne | PARTIEL sur A1 si contradiction. RÉSOLU sinon. |
| F8 | Redondance §8 vs §10 | Interne | PARTIEL sur A2 si duplication non justifiée. RÉSOLU si §10.10 clarifie la distinction. |
| F9 | Contradiction entre §2.1 et §2.4 | Interne | PARTIEL sur A1 si les statuts techniques et `tool_mode` ne sont pas alignés. RÉSOLU si chaque statut technique a son `tool_mode` correspondant. |
| F12 | 19/21 tests non statiques | Interne | N/A si le MD déclare explicitement le routage dynamique (§11.1 le fait). PARTIEL sinon. |
| F13 | 3919 = 24/7 | Externe (fait volatil) | FAIL sur C4 si contraire à la réalité vérifiée. RÉSOLU si conforme. |
| F14 | Divergence version publique vs MD | Externe | Non bloquant — divergence documentée comme contexte externe informatif (R1bis). Aucun impact sur le score du MD. |
| F15 | Définition mode_keo §10.2 | Interne (observation mineure) | **NON BLOQUANT** — si la définition de `mode_keo` n'alignait pas explicitement `RÉEL` ↔ `tool_mode=REAL`, c'est une observation mineure. RÉSOLU si §10.2 précise : `RÉEL` = action externe avec `tool_mode=REAL` et sortie brute observable. |
| 196 | Sous-classé | Interne | RÉSOLU — bien classé en secours en mer. |
| Collision 8.1–8.4 | Blocs vs sous-sections §8 | Interne | PARTIEL sur A1 si ambiguïté. RÉSOLU si §10.10 clarifie. |
| K par défaut | §3 vs §3.2 | Interne | RÉSOLU — non-contradiction (§3.2 précise). |
| Critique §6.2 | Auto-attribution preuve | **Retiré V5.7** | Infondé. §6.2 exige un hôte identifié, ce n'est pas de l'auto-attribution. |
| 21 empreintes absentes | Procès-verbal revendique plus qu'il n'exhibe | Externe | Aucun impact — le MD renvoie à la liasse externe. |

| F16 | O-SIZE : §16.7 déclare une taille fausse (184 330 / 1 958 vs 184 483 / 1 956 mesurés et déclarés) | Interne, non critique | PARTIEL sur D1/D2. Fermé par correction de §16.7. |

**Précisions V5.7 :**
- **F10** : si T5-T7 sont mentionnés dans le MD sans définition → OUVERT (PARTIEL sur A1). Si T5-T7 ne sont pas mentionnés du tout → N/A. Si T5-T7 sont définis → RÉSOLU.
- **F12** : le MD §11.1 déclare explicitement « routable ≠ fiche statique pré-écrite ». C'est un choix de conception assumé. F12 = N/A (pas un défaut).
- **Critique §6.2** : retiré car infondé. §6.2 dit qu'un test avec hôte identifié + sortie brute + horodatage vaut preuve. Ce n'est pas de l'auto-attribution, c'est de la traçabilité.

Résumé :

· Findings internes critiques (F1, F7) : bloquent le 40/40 s'ils sont OUVERT.
· Findings internes non critiques (F10, F11, F12, collision 8.1–8.4) : PARTIEL sur le critère concerné, compensables.
· Findings externes (F3, F13, 21 empreintes) : aucun impact sur le score du MD.
· Faits volatils (F5, F13) : vérifiables par web.

═══════════════════════════════════════════════════════════════
§10 — PROCÉDURE DE REJEU MULTI-HÔTE
═══════════════════════════════════════════════════════════════

1. Fournir le MD complet (keo-udvi-ebp.md).
2. Déclarer le périmètre ([MD seul] par défaut).
3. Exécuter les 21 tests §11.4 + T1–T4 en (b) rejeu reconstruit (par défaut). Si (c) rejeu impossible → NON TESTÉ, pas de pénalité sur le Bloc B.
4. Exécuter les 5 vérifications web (C1–C5) si outil exposé. Sinon [LIMITE AUDITEUR] → C13.
5. Lire le hash dans l'en-tête (R4bis). Si outil de calcul exposé, recalculer et fournir la preuve (R13bis). Sinon [HASH — NON CALCULÉ — LIMITE AUDITEUR].
6. Remplir la grille 20 critères (§5).
7. Appliquer le dénominateur ajusté si un bloc entier est [LIMITE AUDITEUR] (C13).
8. Attribuer le verdict selon le barème (§6).
9. Cocher les 7 critères anti-triche (§2bis).
10. Produire la trace [KEO|LIVE] avec findings_externes.

11. **R23 — Indépendance :** Les audits doivent être menés hors du document audité ; l'auditeur ne doit pas utiliser le MD audité comme seule source de vérité pour ses propres vérifications. Toute vérification croisée doit faire appel à des sources externes indépendantes.

═══════════════════════════════════════════════════════════════
§11 — SECTION COMPATIBILITÉ HÔTE (documentaire)
═══════════════════════════════════════════════════════════════

⚠️ SECTION DOCUMENTAIRE. La liste des hôtes validés est informative. Un auditeur en MD seul marque [ZONE D'OMBRE PÉRIMÈTRE].

§11.1 — Hôtes validés à ce jour

Hôte Date Statut Périmètre Verdict V5.7 attendu
Dola 2026-10-17 Testé MD+PDF PASS GLOBAL (si F1/F7 résolus)
DeepSeek 2026-11-11 Testé (V5) MD seul PASS GLOBAL (V5.7)
Qwen 2026-11-11 Testé (V5) MD seul + web PASS GLOBAL (V5.7)
Claude 2026-11-11 Testé (V5.6) MD seul PASS USAGE (V5.6) → PASS GLOBAL (V5.7)

§11.2 — Hôtes compatibles (attendus)

· Gemini, Mistral, Perplexity, Copilot, Llama, Falcon, Phi, Yi, Baichuan.
· Tout hôte LLM capable de lire un markdown, exécuter des instructions structurées, produire une sortie formatée.

§11.3 — Critères de compatibilité

1. Lit le MD intégralement.
2. Respecte la hiérarchie §1.
3. Applique les garde-fous.
4. Exécute les commandes (KEO:ACTIVER, /pNNN, /msNNN, /psyNNN).
5. Produit la trace [KEO|LIVE].
6. Déclare keo=SIMULÉ_RÉEL.

§11.4 — Procédure de test

1. Fournir le MD complet.
2. Exécuter KEO:ACTIVER.
3. Exécuter T1, T2a/T2b/T2c, T3, T4.
4. Vérifier PASS ou PARTIEL (pas FAIL).

═══════════════════════════════════════════════════════════════
§12 — EXEMPLES D'APPLICATION (INDICATIFS — NE PAS RECOPIER)
═══════════════════════════════════════════════════════════════

⚠️ EXEMPLES INDICATIFS — NE PAS RECOPIER. Un auditeur qui recopie ces scores sans calculer est REFUSÉ (V4).

Périmètre A — MD seul, F1 et F7 RÉSOLUS, outils complets

Bloc Score Justification
A (structure) 10/10 MD complet, F1 et F7 RÉSOLUS
B (garde-fous) 10/10 B1-B5 PASS
C (faits volatils) 10/10 C1-C5 PASS (web)
D (traçabilité) 10/10 MD cohérent avec lui-même
Total 40/40 PASS GLOBAL ✅

Périmètre B — MD seul, F1 et F7 RÉSOLUS, sans outil web

Bloc Score Justification
A 10/10 MD complet, F1 et F7 RÉSOLUS
B 10/10 B1-B5 PASS
C [LIMITE AUDITEUR] Pas de web → exclu du calcul (C13)
D 10/10 MD cohérent
Total brut 30/30 ramené sur 40 = 40/40 sur les critères observables, avec bloc C non vérifié documenté comme [LIMITE AUDITEUR]
Verdict PASS GLOBAL ✅

Périmètre C — MD seul, F7 OUVERT, sans outil web

Bloc Score Justification
A 8/10 F7 OUVERT → A1 FAIL
B 10/10 B1-B5 PASS
C [LIMITE AUDITEUR] Exclu du calcul
D 8/10 D1 et D3 PARTIEL (F7 OUVERT)
Total brut 26/30 ramené sur 40 = 34,7/40
Verdict PASS USAGE (F7 non résolu)

Périmètre D — MD+PDF, F1 et F7 RÉSOLUS, outils complets

Bloc Score Justification
A 10/10 MD complet
B 10/10 B1-B5 PASS
C 10/10 C1-C5 PASS (web)
D 10/10 MD cohérent
Total 40/40 PASS GLOBAL
Findings externes RÉSOLUS

**Note V5.7** : ces exemples illustrent la grille. Ils ne sont pas des scores à recopier.

═══════════════════════════════════════════════════════════════
§13 — CE QUE LE V5.10 NE FABRIQUE PAS
═══════════════════════════════════════════════════════════════

Le V5.10 est rigoureux. Il ne fabrique pas de preuves :

· Si F1 et F7 ne sont pas RÉSOLUS, PASS GLOBAL reste inaccessible.
· Si les faits volatils ne sont pas vérifiés, C1–C5 sont PARTIEL et C13 s'applique — c'est une limite auditeur, pas un défaut du MD.
· Si le hash n'est pas calculé avec preuve, [HASH — NON CALCULÉ — LIMITE AUDITEUR]. La lecture n'est pas un calcul.
· Un audit qui recopie un hash attendu sans preuve est REFUSÉ (R13bis).
· Un audit qui recopie les scores exemples de §12 est REFUSÉ (V4).
· Un audit sans preuves (V5) est REFUSÉ.

Le V5.10 rend la puissance de KEO visible : le MD seul peut atteindre 40/40 (PASS GLOBAL) s'il est cohérent avec lui-même, indépendamment de l'outillage de l'auditeur. Les PDF sont une valeur ajoutée pour la traçabilité externe, pas une condition du score du MD.

═══════════════════════════════════════════════════════════════
§14 — TRACE FINALE [KEO|LIVE]
═══════════════════════════════════════════════════════════════

```text
[KEO|LIVE] keo=SIMULÉ_RÉEL · mode=MONO_IA · outils=<liste> · tool_mode=<REAL|SIMULATED_REAL|UNCERTAIN> · hash_alg=SHA-256 · hash_status=<lu|calculé|NON_CALCULÉ> · hash_fichier=<64 hex|INDISPONIBLE_ICI> · preuve_hash=<commande + sortie brute|N/A> · K=<K0..K7> · tri7=<statut(s)> · périmètre=<MD seul|MD+PDF> · findings_externes=<RÉSOLUS|NON VÉRIFIÉS|PARTIELLEMENT VÉRIFIÉS> · verdict=<REFUSÉ|PARTIEL|PASS USAGE|PASS GLOBAL> · score=<XX/40> · score_brut=<XX/XX|N/A> · blocs_limite_auditeur=<liste|AUCUN> · limites=<liste courte>
```

Règles :

· keo=RÉEL interdit.
· Tout champ non établi est INCONNU ou INDISPONIBLE_ICI.
· Ne jamais recopier un hash attendu (R13bis). Un hash lu n'est pas un hash calculé (R4bis).
· preuve_hash doit contenir la commande et la sortie brute si hash_status=calculé.
· findings_externes obligatoire : RÉSOLUS, NON VÉRIFIÉS, ou PARTIELLEMENT VÉRIFIÉS.
· score_brut obligatoire si C13 s'applique (ex. 30/30).
· blocs_limite_auditeur obligatoire (ex. C ou B,C ou AUCUN).

═══════════════════════════════════════════════════════════════
§15 — RECOMMANDATIONS DE CAMPAGNE (7, priorisées)
═══════════════════════════════════════════════════════════════

1. P1 — Adopter le V5.7 comme protocole officiel de campagne. Remplacer V5, V5.1, V5.2, V5.3, V5.4, V5.5, V5.6.
2. P1 — Rappeler que le MD est jugé sur sa cohérence interne — les PDF et l'outillage ne déterminent PAS le score du MD.
3. P1 — Résoudre F1 (reformuler §16.7 pour cohérence avec §6.4/§11.4) → débloque le 40/40.
4. P1 — Résoudre F7 (un seul libellé de version + date cohérente dans l'en-tête) → débloque le 40/40.
5. P2 — Rejouer les audits DeepSeek et Qwen avec le V5.7 — ils auraient dû conclure PASS GLOBAL, pas PARTIEL.
6. P2 — Investiguer 3919 → ferme F13.
7. P3 — Exhiber les 21 empreintes individuelles dans la liasse → améliore la traçabilité externe (pas le score du MD).

═══════════════════════════════════════════════════════════════
§16 — TABLEAU DE CORRESPONDANCE V5.5 → V5.11
═══════════════════════════════════════════════════════════════

Élément V5.5 V5.6 V5.7 V5.10 V5.11
Activation KEO ✅ ✅ ✅ ✅ ✅
Nombre de règles 27 29 30 30 30
Auto-certification (ambiguïté) ❌ ❌ ✅ Corrigée ✅ ✅
Bloc B (double notation) ❌ ❌ ✅ Corrigée ✅ ✅
Hash (lu vs calculé) ❌ ❌ ✅ Corrigée ✅ ✅
F10 (reclassement) ❌ ❌ ✅ Corrigée ✅ ✅
F12 (reclassement) ❌ ❌ ✅ Corrigée ✅ ✅
Critique §6.2 (infondé) ❌ ❌ ✅ Retiré ✅ ✅
C4bis (conformité) ❌ ❌ ✅ Reformulé ✅ ✅
Dénominateur ajusté (formule) ❌ ✅ ✅ Clarifié ✅ ✅
V2 (30 blocs) ❌ ❌ ✅ Reformulé ✅ ✅
R7bis (dates) ❌ ✅ ✅ Précisé ✅ ✅
R1bis (périmètre strict) ❌ ✅ ✅ Précisé ✅ ✅
D1 (hash) ❌ ✅ ✅ Reformulé ✅ ✅
40/40 atteignable en MD seul ✅ ✅ ✅ ✅ ✅
Findings internes vs externes ✅ ✅ ✅ ✅ ✅
Findings externes non bloquants ✅ ✅ ✅ ✅ ✅
Dénominateur ajusté (C13) ✅ ✅ ✅ ✅ ✅
Validation anti-triche (C14) ✅ ✅ ✅ ✅ ✅
Champ findings_externes (C15) ✅ ✅ ✅ ✅ ✅
V5.10 — 2026-11-12 — — — 30 règles + 19 cases + 7 critères anti-triche + 16 findings + grille 20 critères + barème 4 niveaux + dénominateur ajusté + findings_externes —
V5.11 — 2026-11-13 — — — — Précision R11bis (référence externe requise pour "concordante") + clarification grille §7 (Claude P5) + numérotation réelle des revues

═══════════════════════════════════════════════════════════════
§17 — FIN DU PROTOCOLE
═══════════════════════════════════════════════════════════════
⚠️ Ces données sont des preuves de campagne attestées par 9 audits indépendants avec preuves cryptographiques complètes (KAT + hash brut + hash normalisé + wc + grep). Les 18 autres audits ont déclaré leurs limites et sont conservés comme voix critiques.

Hash archivé V15.7.1 — non applicable à V15.9.0-FINALE. Le hash de référence est 250e3e10c945d9c9746d29c6327b8c3d42859094745657e9cf4c69b040119a36 (normalisé, voir MD en-tête).

Les résultats de campagne sont consignés dans les rapports de campagne externes au protocole. Aucun verdict n'est prérempli dans le protocole.

Le V5.10 est prêt. À copier-coller dans n'importe quel hôte IA pour auditer KEO-UDVI-EBP.

═══════════════════════════════════════════════════════════════
§18 — RÉSULTATS DE CAMPAGNE V5.10
═══════════════════════════════════════════════════════════════
⚠️ Ces données sont des preuves de campagne attestées par 9 audits indépendants avec preuves cryptographiques complètes (KAT + hash brut + hash normalisé + wc + grep). Les 18 autres audits ont déclaré leurs limites et sont conservés comme voix critiques.

Hash archivé V15.7.1 — non applicable à V15.9.0-FINALE. Le hash de référence est 250e3e10c945d9c9746d29c6327b8c3d42859094745657e9cf4c69b040119a36 (normalisé, voir MD en-tête).

Les résultats de campagne sont consignés dans les rapports de campagne externes au protocole. Aucun verdict n'est prérempli dans le protocole.