# Guide historique — collecte locale du poste Windows

**Script associé :** [`EM_MLOPS_COLLECTE_SYSTEME_WINDOWS.ps1`](EM_MLOPS_COLLECTE_SYSTEME_WINDOWS.ps1)  
**État :** cette version du script a été utilisée par l’utilisateur; un rapport JSON a été reçu le 3 novembre 2026. Ce guide d’exécution est désormais **retiré**. **Ne relancez pas l’ancienne version du script et ne réutilisez pas les commandes historiques.**

## Portée prévue

Le script avait pour objectif de collecter localement, sans élévation, des informations sur l’édition/build Windows, le matériel, la RAM, l’espace des volumes, les interpréteurs Python détectés, PowerShell, Git et VS Code. Il était conçu pour écrire un rapport JSON local sans télécharger de dépendances, lancer l’application ou modifier les réglages persistants.

Ces descriptions représentent la portée prévue du script et ne constituent pas une validation technique indépendante de son code. Le rapport transmis par l’utilisateur indique notamment des sondes Python limitées et un texte français partiellement mal encodé. Les résultats sont résumés avec leurs limites dans [`Documentation/04-ETAT-INITIAL-ENVIRONNEMENT.md`](../Documentation/04-ETAT-INITIAL-ENVIRONNEMENT.md) et [`Documentation/05-RECHERCHE-TECHNIQUE-ET-RECOMMANDATIONS.md`](../Documentation/05-RECHERCHE-TECHNIQUE-ET-RECOMMANDATIONS.md).

## Rapport reçu et confidentialité

- Fichier transmis : `EM_MLOPS_DIAGNOSTIC_20261103_111832.json`.
- Le rapport brut demeure hors du dossier `Blueprint/`; il n’est pas recopié, versionné ou publié par ce guide.
- Le rapport déclare que les noms d’ordinateur et d’utilisateur, numéros de série, secrets, inventaire des paquets et dépôt/configuration Git n’ont pas été collectés; cette déclaration n’a pas fait l’objet d’un audit indépendant du script.
- Les données techniques rapportées doivent être traitées comme des valeurs fournies par l’utilisateur, non comme une mesure certifiée ou un audit de sécurité.

## Si une nouvelle mesure devient nécessaire

Ne pas réutiliser ce script ni les anciennes commandes, notamment une commande utilisant `ExecutionPolicy Bypass`. Une nouvelle collecte ne sera proposée que si une décision de P1 en dépend et après instruction explicite. Toute procédure remise à l’utilisateur devra être revue, non destructive et inclure la commande exacte, l’emplacement d’exécution, la portée, les données produites et les précautions de confidentialité. Aucune commande nouvelle n’est proposée dans ce guide.

## Limites

- Le rapport décrit la machine au moment de sa génération; il ne mesure ni la vitesse d’entraînement ni les performances de l’application.
- L’agent n’a pas exécuté le script sur le PC et ne l’a pas validé par un parseur PowerShell; l’utilisateur a transmis le rapport de son exécution locale.
- La version exacte et l’architecture des interpréteurs Python ne sont pas entièrement établies par les sondes du rapport; aucun inventaire de paquets n’est disponible.
- Le rapport ne suffit pas à confirmer le canal Windows, les droits d’installation, l’existence d’un disque externe, un dépôt Git local ou la compatibilité complète de la pile proposée.
- Aucun test produit, installation ou déploiement n’a été exécuté dans le cadre de cette collecte.
