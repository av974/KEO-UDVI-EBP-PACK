# KEO Guardrail

Application de contrôle documentaire avec Electron et Capacitor. Cette branche autonome ne remplace pas la distribution principale. Les décisions sont des contrôles lexicaux limités, avec faux positifs et faux négatifs possibles. Aucune validation clinique. Ne saisir que des exemples fictifs.

## Utilisation

Le bouton Urgence /505 produit immédiatement une réponse locale. Pour vérifier une réponse, renseigner la situation puis déplier le contrôle et coller le texte fictif. Sans réponse proposée, les commandes /psy001 à /psy030 et /ms001 à /ms060 consultent les fiches. Le journal conserve les 100 dernières décisions sans texte saisi. Son contenu peut révéler le type de contrôle effectué. Effacement depuis le journal.

Le mode réseau nécessite le [déploiement du serveur](DEPLOIEMENT.md) et la variable de construction VITE_BACKEND_URL (origine HTTPS sans chemin). Sans cette variable, le moteur local reste actif. Aucun appel fournisseur lors des urgences. L’autorisation en ligne vaut pour un essai.

## Construction

Avec Node 22 et npm, lancer npm ci, npm test et npm run build. Sur Windows, npm run windows. Sur Android, node scripts/android.mjs puis dans android lancer ./gradlew assembleDebug avec JDK 21 et SDK 35. Voir le [pipeline](.github/workflows/build-and-test.yml) pour les tests natifs et les empreintes. APK signé par une clé de test temporaire, incompatible avec une mise à jour par une autre clé. EXE sans signature éditeur. Réserver ces builds aux essais internes.

## Attribution

Adaptation de [KEO-UDVI-EBP V15.9.0-FINALE](https://github.com/av974/Keo-udvi-ebp), [crédits du projet](https://github.com/av974/Keo-udvi-ebp/blob/main/CITATION.cff), sous [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/). Extraits réorganisés et règles adaptées. Les bibliothèques conservent leurs licences. Vérifier les droits avant toute exploitation commerciale.
