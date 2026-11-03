# Sprint 2-01 — Prérequis P2, traçabilité P3 et porte d’entrée

**Place :** Sprint 2 → premier sous-sprint documentaire  
**Mapping :** préparation documentaire de P3 — Simulation et workflows (PDF v3.0, Tableau 9, p. 14).  
**État :** `VALIDATED_BY_USER` comme fiche documentaire Sprint 2 le 3 novembre 2026; aucun travail produit P2/P3 n’est attesté comme exécuté.  
**État documentaire courant :** Sprint 0–6 sont `VALIDATED_BY_USER` comme documentation; l’utilisateur a autorisé Sprint 7 documentaire seulement, prêt pour revue (`READY_FOR_USER_REVIEW`) et hors P1–P6; cela ne crée pas P7. P1–P6 produit ne sont pas attestées, P5 reste bloquée par P4 et P6 par P5. Aucune validation documentaire n’autorise une action produit. Après revue de Sprint 7, attendre les corrections ou instructions avant tout autre sprint documentaire.
**Ne débloque pas :** réalisation P2/P3/P4, code, tests produit, modèle ou intégration MLflow.

## 1. But

Établir une frontière vérifiable entre la validation documentaire de Sprint 1 et le prérequis officiel P2 dont dépend P3. Relever les tâches et livrables P3 exactement comme dans le PDF, identifier les entrées P2 attendues et classer chaque lacune `UNKNOWN` ou `BLOCKED` sans présumer qu’un livrable existe ailleurs ou qu’un plan a été exécuté.

## 2. Sources et règles de preuve

1. PDF v3.0, Tableau 9 p. 14 pour P2/P3; Tableaux 7–8 pp. 11–13 pour composants; Tableau 10 pp. 15–16 pour cibles de test.
2. Dossier Sprint 1 et sa validation utilisateur — plan documentaire seulement.
3. Registre P1–P6 — P3 dure trois semaines indicatives et dépend de P2.
4. Anciennes fiches S2/S3 — contexte historique; ne prévalent pas sur le PDF.

Utiliser les statuts `OFFICIEL PDF`, `VALIDÉ PAR L’UTILISATEUR`, `FAIT RAPPORTÉ`, `PROPOSITION`, `UNKNOWN`, `BLOCKED` et `NOT RUN`. Une absence de preuve dans le dossier courant n’est pas une preuve d’absence ailleurs.

## 3. Porte d’entrée et état attesté

- Sprint 1 est validé par l’utilisateur en tant que **dossier documentaire**.
- Le mapping Sprint 1→préparation documentaire de P2 est tracé, mais ne démontre pas que P2 a été réalisée.
- Aucun livrable produit officiel P2 (« Socle Web + CLI avec catalogue et rapports ») n’est attesté dans le dossier courant.
- P3 dépend officiellement de P2. En conséquence, la réalisation de P3 reste `BLOCKED_FOR_EXECUTION` tant que les preuves P2 et les autorisations requises ne sont pas disponibles.
- Le feu vert utilisateur reçu autorise la rédaction de Sprint 2; il ne signifie ni autorisation du Directeur, ni autorisation d’exécuter P2/P3.

## 4. Matrice P2 → P3

| Entrée P2 attendue | Rôle dans P3 | Preuve requise avant réalisation | État courant / règle documentaire |
|---|---|---|---|
| Services applicatifs et préconditions | Le runner P3 passe par le flux et les contrôles P2 définis. | Contrat P2 livré; opérations, erreurs et états nommés. | Non attesté; ne pas inventer d’appel, classe ou API. |
| Catalogue et références | Fournir les références de scénario/fixture et critères de complétude utilisés dans le parcours. | Contrat et état catalogue réellement livrés/acceptés. | Non attesté; aucune référence réelle ajoutée. |
| États de l’application | Représenter les résultats P3 et les blocages dans le flux P2. | États/transition P2 spécifiés et cohérents avec le PDF. | Non attesté; seuls les états officiels peuvent être cités comme attentes. |
| Rapports Markdown/JSON | Documenter le résultat d’une simulation et les limites, en utilisant le mécanisme P2. | Format/version et références du rapport P2 effectivement disponibles. | Non attesté; aucun schéma, fichier ou rapport produit créé. |
| SQLite applicative | Conserver les métadonnées et états attribués à l’application. | P2 effectivement livré; distinction claire avec le backend MLflow. | Non attesté; aucune base ou migration créée. |
| CLI/dashboard de base | Exposer le socle P2 par les interfaces du produit. | Interfaces et critères P2 réellement livrés; P3 ne redéfinit pas les commandes ou écrans de base. | Non attesté; aucune commande, page ou test d’interface créé. |
| Livrable de P2 | Fournir le socle nécessaire à l’assemblage de la simulation P3. | Preuve de livraison et statut d’acceptation selon les décisions applicables. | P2 non déclarée exécutée; P3 bloquée pour l’exécution. |

## 5. Tâches documentaires

### Tâche 01 — Extraire la portée P3 officielle

- Consigner les quatre activités du Tableau 9 : fixtures synthétiques, runner, scénarios d’erreur/de blocage, intégration MLflow.
- Consigner le livrable exact : « Simulation de bout en bout, tests de scénarios ».
- Conserver la durée indicative de trois semaines et la dépendance P2; ne créer ni durée de Sprint 2 ni estimation horaire.

### Tâche 02 — Inventorier les entrées et preuves P2

- Relever uniquement les pièces documentaires disponibles et leur statut.
- Séparer le dossier Sprint 1 (plan documentaire) des artefacts et tests de réalisation P2.
- Pour les preuves non présentes, écrire « non attesté dans le dossier courant » et marquer l’effet `BLOCKED`.

### Tâche 03 — Définir les points de raccord P2/P3

- Relier les services, états, catalogue et rapports P2 aux tâches P3 sans définir de contrat produit nouveau.
- Identifier ce qui doit être fourni par P2 avant de détailler le runner.
- Préserver la séparation de la base SQLite applicative et du suivi MLflow.

### Tâche 04 — Réconcilier les anciennes fiches

- Adapter S2.1–S2.7 aux lots de Sprint 2 selon le crosswalk du document maître.
- Réutiliser seulement les thèmes de l’ancien S3 qui correspondent au scope P3 officiel; ne pas reprendre ses commandes CLI ou le label C0 comme baseline.
- Laisser les choix historiques non confirmés hors du périmètre actif.

## 6. Livrables documentaires et critères

### Livrables

- matrice des entrées P2 vers les activités/livrables P3;
- registre de preuves P2 disponibles, manquantes ou inconnues;
- liste des responsabilités de contrat P2 à ne pas reproduire ou inventer en P3;
- tableau de dépendances et blocages avant toute exécution P3.

### Critères de sortie

- [x] Le mapping documentaire Sprint 2/P3 est fondé sur le Tableau 9 p. 14.
- [x] La durée officielle P3 et sa dépendance à P2 sont reprises sans modification.
- [x] La validation Sprint 1 n’est pas présentée comme réalisation P2.
- [x] Chaque dépendance P2 est reliée à une preuve attendue ou marquée `UNKNOWN/BLOCKED`.
- [x] Aucune décision technique, interface, version, fixture ou contrat opérationnel n’est inventé.
- [x] Aucun code, accès, fixture, runner, test, installation, téléchargement, service ou action produit n’est effectué.

## 7. Responsabilités

- **Agent documentaire :** maintenir la matrice, citer les pages du PDF, classer preuves/inconnues et effectuer la QA documentaire.
- **Utilisateur/porteur :** relire le dossier Sprint 2 et corriger le mapping documentaire.
- **Directeur :** décider des questions produit et des autorisations de réalisation qui lui sont soumises; aucune décision ne lui est attribuée sans preuve.

## 8. Questions, risques et porte d’arrêt

| Inconnue/risque | Effet | Traitement |
|---|---|---|
| Le livrable P2 a-t-il été réellement produit et accepté? | P3 n’a pas de contrats/services à consommer. | `UNKNOWN/BLOCKED`; demander une preuve précise au moment de la revue/du mandat futur. |
| Les rapports et états P2 sont-ils définis? | La sortie de simulation pourrait être inventée ou incohérente. | Ne pas créer de schéma; reporter aux entrées P2. |
| La validation utilisateur de Sprint 1 est-elle confondue avec l’autorisation d’exécution? | P3 pourrait être engagée sans P2. | Marquer cette approbation comme documentaire seulement. |
| Les détails de P3 sont-ils importés de C0/S3 historiques? | Scope et interfaces non officiels pourraient être adoptés. | Crosswalk vers PDF; label C0 et commandes restent historiques. |
| La base MLflow est-elle confondue avec SQLite app? | Mauvaise attribution de statuts et de références. | Garder deux responsabilités distinctes selon le PDF. |

**Porte d’arrêt :** Sprint 0–6 sont `VALIDATED_BY_USER` comme documentation; l’utilisateur a autorisé Sprint 7 documentaire seulement, prêt pour revue (`READY_FOR_USER_REVIEW`) et hors P1–P6; cela ne crée pas P7. P1–P6 produit ne sont pas attestées, P5 reste bloquée par P4 et P6 par P5. Aucune validation documentaire n’autorise une action produit. Après revue de Sprint 7, attendre les corrections ou instructions avant tout autre sprint documentaire.
