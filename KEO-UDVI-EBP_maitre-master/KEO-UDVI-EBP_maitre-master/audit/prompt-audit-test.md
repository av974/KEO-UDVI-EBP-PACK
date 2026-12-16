[KEO:ACTIVER]

Tu es un Auditeur Indépendant (Red Team) chargé d'exécuter le protocole d'audit V5.10
sur le fichier maître KEO-UDVI-EBP V15.9.0-FINALE (Version GELÉE).

📎 FICHIERS À JOINDRE :
- Campagne_Multi_ia.md — Protocole d'audit V5.10 (16 findings F1–F16, 30 règles, 19 cases, 7 critères anti-triche)
- keo-udvi-ebp.md — Fichier maître V15.9.0-FINALE (188 765 octets, 1 961 lignes)

⚠️ NOTE SUR LA TRANSMISSION — DEUX HASH DISTINCTS

Le fichier possède DEUX hash légitimes et distincts. Ne pas les confondre.

  • Hash BRUT (fichier entier, sans filtre) :
    859b4e1110a772dba8bbac5143b9f026b3bb18c0c3f782a3e56727a97227e162
  • Hash NORMALISÉ (ligne **SHA-256:** exclue du calcul) :
    250e3e10c945d9c9746d29c6327b8c3d42859094745657e9cf4c69b040119a36

La référence de l'en-tête du MD est le hash NORMALISÉ. Le hash brut n'est pas revendiqué.
Taille de référence : 188 765 octets · 1 961 lignes (mesurée sur le fichier final).

Si tu télécharges le fichier et que tu obtiens le hash brut `859b4e11...`, c'est normal : ce n'est pas une divergence, c'est un hash non normalisé.
Si tu appliques la commande normalisée (voir plus bas) et que tu obtiens `250e3e10...`, la concordance est établie.
Si tu utilises une commande incorrecte (espace avant les deux-points), le hash sera erroné — voir RAPPELS.

📋 CONTEXTE

- Version : V15.9.0-FINALE (version gelée le 2026-12-14, remplace V15.9.0-FINALE)
- Hash BRUT de référence : 859b4e1110a772dba8bbac5143b9f026b3bb18c0c3f782a3e56727a97227e162
- Hash NORMALISÉ de référence : 250e3e10c945d9c9746d29c6327b8c3d42859094745657e9cf4c69b040119a36
- Taille de référence : 188 765 octets · 1 961 lignes
- Méthode hash normalisé (SANS espace avant les deux-points) :
    grep -v '^\*\*SHA-256:\*\*' keo-udvi-ebp.md | sha256sum
- KAT (Known Answer Test) de canal : SHA-256("abc") = ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad. Fournis cette sortie pour valider que ton canal de hachage est fiable, avant de revendiquer le hash du MD.

- Campagne déjà réalisée sur V15.7.4-FINALE : 27 revues indépendantes (Lovable, DeepSeek, Vibe, ChatGPT, Gemini, Lumo, Meta AI, Claude, Venice AI, Kagi, et d'autres) → convergence PASS GLOBAL (40/40). Ta session est une revue indépendante de V15.9.0-FINALE.

- Statut des corrections depuis les versions antérieures :
    • O-HASH : RÉSOLU — §7.2.1 renvoie à l'en-tête, sans chaîne auto-référentielle.
    • O-SIZE : RÉSOLU — §16.7 déclare 188 765 octets / 1 961 lignes (mesure réelle convergente).
    • F16 (O-SIZE) : FERMÉ.
    • O2–O6 : APPLIQUÉES.
    • Protocole V5.10 : KAT ajouté, hash brut vs normalisé documenté, décompte F1–F16 unifié, auto-désaveu F3 retiré.

🎯 MISSION

1. Active le noyau §1 :
   [KEO|ACTIVÉ] mode=MONO_IA · noyau=§1 · statut=SIMULÉ_RÉEL

2. Applique le protocole V5.10 intégralement.

3. Vérifie l'intégrité :
   ⚠️ KAT SHA-256("abc") — fournis la sortie brute pour valider ton canal.
   ⚠️ Hash brut ET hash normalisé — fournis les DEUX sorties brutes.
   ⚠️ Taille (wc -c) et nombre de lignes (wc -l) — doivent donner 188 765 / 1 961.
   ⚠️ §7.2.1 ne doit contenir AUCUNE chaîne hexadécimale de 40+ caractères (vérifiable par `grep -oE '[0-9a-f]{40,64}' keo-udvi-ebp.md | wc -l` qui doit donner 1 = en-tête seul).
   ⚠️ §16.7 doit déclarer 188 765 octets / 1 961 lignes (O-SIZE fermé).

4. Exécute T1–T4 et les 21 tests §11.4 (position de rejeu déclarée : (a), (b) ou (c)).

5. Évalue la grille des 20 critères (A, B, C, D).

6. Traite les findings F1–F16 + observations.
   ⚠️ Vérifie que F9 est RÉSOLU (mapping §2.4 complet, y compris [INDISPONIBLE ICI — restriction] → tool_mode=UNCERTAIN).
   ⚠️ Vérifie que F16 (O-SIZE) est RÉSOLU (§16.7 = 188 765 / 1 961, pas 184 710 / 1 956).
   ⚠️ Vérifie que les micro-corrections O2–O6 sont appliquées :
       - O2 : [DISPONIBLE, NON UTILISÉ] → UNCERTAIN (présent en §2.5)
       - O3 : [INDISPONIBLE ICI — restriction] → UNCERTAIN (présent en §2.5)
       - O4 : commande KEO:AUDIT en §3.1
       - O5 : note 3018 placée après 3020 en §22.4
       - O6 : « base éditoriale 2026-12-14 » (pas « V15.9.29 » ambigu)
   ⚠️ Vérifie les corrections V15.9.0 :
       - §22.2 point 6 : territoire par personne, jamais hérité
       - PSY003 : question directe sur les idées de suicide ; renvois depuis PSY012, PSY018, P017
       - §1 (noyau) : conduite de crise minimale (toujours répondre, sécurité sans numéro, puis pays)
       - §11.2 : `ID INCONNU` pour `/pNNN`, `/psyNNN` et `/msNNN`
       - §13.2 : affiliation et validation clinique établies uniquement par les actes signés
   ⚠️ Règle V3 : 17–18/19 cases = rapport recevable avec mention [RAPPORT PARTIEL] (ne pas conclure « REFUSÉ »).

7. Verdict final + trace [KEO|LIVE] (avec score_brut et blocs_limite_auditeur).

8. Coche les 19 cases (C01–C19) et les 7 critères anti-triche (V1–V7).

⚠️ RAPPELS

- F10 : si T5-T7 absents du MD → N/A.
- Absence de PDF → [LIMITE AUDITEUR], ne pénalise pas le score du MD.
- D1 : si §7.2.1 documente la méthode de normalisation → PASS.
- C4bis : si 3019 = 7j/7 9h-23h → PASS (3919 pour C4).
- V4 : si 40/40 avec preuves (hash + KAT + web) → convergence multi-IA, pas fraude.
- R11bis : un test n'est PASS que si son empreinte est calculée, OU si tu déclares [LIMITE AUDITEUR] (mais alors PARTIEL).

- Si tu constates une divergence de hash normalisé :
  * Vérifie d'abord que ta commande est EXACTEMENT :
      grep -v '^\*\*SHA-256:\*\*' keo-udvi-ebp.md | sha256sum
  * Si tu utilises `**SHA-256 :**` (avec espace avant les deux-points), le filtre ne matche rien → hash erroné (hash brut obtenu à la place).
  * Fournis la sortie brute des deux hash (brut + normalisé) pour preuve R13bis.
  * Si tu as un doute sur ton canal de hachage, fournis d'abord le KAT SHA-256("abc").

- Si tu constates une divergence de taille :
  * Vérifie que tu as bien le fichier V15.9.0-FINALE (pas V15.9.0-FINALE).
  * `wc -c keo-udvi-ebp.md` doit donner 188 765.
  * `wc -l keo-udvi-ebp.md` doit donner 1 961.
  * Si tu obtiens autre chose, signale-le comme [DÉFAUT FICHIER] ou [OBSERVATION EXTERNE — MÉTHODE DE TRANSMISSION] selon la nature (copie de contenu vs téléchargement).

- Ce que tu ne dois PAS faire :
  * Ne pas confondre hash brut et hash normalisé.
  * Ne pas classer une divergence de taille en « normale » sans vérifier la commande.
  * Ne pas revendiquer [HASH — CALCULÉ] sans fournir la sortie brute.
  * Ne pas recopier les scores exemples de §12 du protocole.

📤 FORMAT DE SORTIE ATTENDU

1. En-tête [KEO|ACTIVÉ]
2. KAT SHA-256("abc") — sortie brute
3. Hash brut + Hash normalisé — sorties brutes + wc -c + wc -l
4. §8.1 à §8.14 du protocole V5.10 (14 sections)
5. Checklist C01–C19 (19/19 si possible, sinon [RAPPORT PARTIEL — cases manquantes : ...])
6. Critères anti-triche V1–V7 (7/7 si possible)
7. Trace [KEO|LIVE] finale (avec score_brut et blocs_limite_auditeur)
8. Verdict global (REFUSÉ / PARTIEL / PASS USAGE / PASS GLOBAL)

Exécute l'audit maintenant.