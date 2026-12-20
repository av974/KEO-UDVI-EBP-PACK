# Déploiement de l’API KEO

Ce serveur est destiné aux essais fictifs. Les règles locales filtrent des motifs connus. Elles ne garantissent aucune anonymisation. Ne saisissez aucune situation personnelle, donnée médicale réelle, coordonnée ou clé. Privilégiez le traitement local. Le service externe ne doit jamais retarder les secours.

## Configuration Vercel

1. Importer la racine du projet dans Vercel. Choisir Node.js 22 ou 24, la construction Vite et le répertoire de sortie `dist`. Les fonctions Node se trouvent dans `api/`. Prévoir au moins 30 secondes pour `api/chat.js` et inclure `assets/keo/**` dans les fichiers de cette fonction.
2. Générer une valeur avec `openssl rand -hex 32` dans un terminal privé. La conserver sous `KEO_TOKEN_SECRET` dans les variables secrètes de Vercel. Utiliser un secret distinct par environnement. Son remplacement invalide tous les jetons à la prochaine mise en service.
3. Ajouter les clés serveur de [.env.example](.env.example) selon les comptes disponibles. Ne jamais mettre ces variables dans le client, dans Git ou sous un nom commençant par `VITE_`. Sans secret de signature, le service refuse les inscriptions. Sans clé fournisseur, seul le dernier recours sera tenté.
4. Exécuter `node --test tests/backend.test.js`, déployer et tester le domaine HTTPS depuis une installation de démonstration. Les tests locaux simulent les fournisseurs et ne vérifient ni leur disponibilité ni les quotas des comptes.
5. Avant une ouverture au public, configurer les quotas et le pare-feu Vercel, limiter les dépenses des fournisseurs et examiner leurs conditions de traitement et de conservation. Respecter les conditions de redistribution du corpus.

## Appels

Utiliser POST JSON avec `Content-Type: application/json`.

- `/api/register` reçoit `{"installationId":"<UUID aléatoire>"}`. Générer l’identifiant avec `crypto.randomUUID()`. La réponse contient `token` et `expiresIn` en secondes. Conserver le jeton en mémoire pendant dix minutes au maximum.
- `/api/chat` reçoit `{"message":"Exemple fictif sur le sommeil"}` et l’en-tête `Authorization: Bearer <token>`. Transmettre uniquement le tour courant, limité à 3 000 caractères. La réponse contient `text`, `model`, `degraded`, `verdict` et `rule`. Sur 401, renouveler une fois le jeton. Sur 422, retirer les éléments identifiants. Sur 429, patienter une minute. Sur 503, rester en mode local.

## Limites opérationnelles

Les jetons HMAC protègent leur intégrité. L’inscription est publique. Elle n’atteste ni l’identité ni l’intégrité du client. Les origines CORS autorisées sont `https://localhost` et `null` pour Electron. D’autres documents locaux ou isolés peuvent aussi avoir l’origine `null`. Ce filtre ne protège pas contre les appels hors navigateur. Les quotas par minute et par instance sont de 10 inscriptions par IP, 30 demandes par IP et 10 demandes par installation. Ils se réinitialisent au redémarrage et ne sont pas partagés entre instances.

Le serveur assemble T1, puis T2 ou les fiches T3 sélectionnées. Le message et ces extraits peuvent être transmis successivement à Gemini Flash-Lite, Groq, OpenRouter puis Pollinations sans clé en mode dégradé. Un délai de 6,5 secondes s’applique par tentative. L’accès gratuit ou sans clé peut évoluer. Aucun historique, identifiant d’installation ou jeton client n’est envoyé au fournisseur. Le code ne journalise aucun corps de requête. Les hébergeurs peuvent conserver des traces. Les règles de sortie s’appliquent avant renvoi au client.
