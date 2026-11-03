# Sprint 5-03 — CI/CD, monitoring, documentation et démonstration

**Statut documentaire :** `VALIDATED_BY_USER` — validation reçue le 3 novembre 2026.  
**État produit :** P6 `BLOCKED_BY_P5_NOT_ATTESTED`; aucune pipeline, surveillance, mesure ni démonstration n’est réalisée.  
**Portée :** exigences et preuves futures dérivées du cahier des charges; pas d’intégration, de service ou de déploiement.  
**Décision utilisateur :** documentation Sprint 5 validée; documentation Sprint 6 complémentaire autorisée seulement. Aucun mandat produit P5/P6/S6 n’est donné.

## 1. Références officielles et distinctions de portée

Le Tableau 9, p. 14, inclut en P6 la **préparation CI/CD et monitoring**, la documentation et la démonstration; livrables : extensions, pipeline CI-ready, documentation, démonstration. Le Tableau 8, p. 13, indique un fournisseur de pipeline CI « à identifier » et prévoit l’exécution de la CLI sur fixtures, tests et vérification des rapports lorsque dépôt et runner seront disponibles. Le Tableau 10, p. 16, donne des cibles prospectives de performance, de démonstration et de préparation à l’exploitation.

Le PDF précise p. 15 que le **déploiement contrôlé intervient après le planning**. Le présent dossier sépare donc :

| Notion | Sens dans le PDF | Ce que ce Sprint 5 documentaire fait |
|---|---|---|
| Pipeline CI-ready | Livrable P6 et préparation au pipeline; fournisseur et disponibilité dépôt/runner à établir. | Formalise les preuves et décisions futures; ne crée pas de pipeline, workflow ou dépôt. |
| Monitoring | Préparation P6 et dossier vers l’exploitation. | Décrit des questions de conception; n’installe ni n’active de collecte/alerte. |
| Démonstration | Livrable P6; cible d’une session de bout en bout selon Tableau 10. | Décrit un futur support/parcours à décider; ne lance ni ne présente une démo. |
| Déploiement contrôlé / production | Étape ultérieure au planning, p. 15. | Hors périmètre et non autorisé. |

## 2. Pipeline CI-ready — préparation sans exécution

### Éléments officiels

- Le fournisseur CI n’est pas nommé au Tableau 8, p. 13; il reste à identifier.
- L’exécution sur CLI, fixtures, tests et validation de rapports est conditionnée par la disponibilité d’un dépôt et d’un runner.
- Le livrable P6 est une « pipeline CI-ready »; le PDF ne prouve pas qu’un pipeline existe aujourd’hui ni que ses étapes ont été exécutées.

### Informations à décider avant une réalisation future

| Question | Décision/preuve future | État présent |
|---|---|---|
| Dépôt et version de référence | Dépôt réellement autorisé, branche/version et revue des changements. | Aucune opération Git ou mise en place de dépôt effectuée dans ce travail. |
| Fournisseur et runner | Choix autorisé, capacité, identité, permissions, déclenchement et limites. | Fournisseur à identifier selon le PDF; disponibilité non établie ici. |
| Entrées CI | Fixtures synthétiques ou artefacts publics autorisés, versions et périmètre. | Aucun jeu/fixture/code testé ou utilisé. |
| Étapes | Contrôles réellement prévus, ordre, dépendances et critères d’échec. | Pas de workflow ou commande exécutée. |
| Sorties | Rapports attendus, schéma JSON, statut, provenance et minimisation des logs. | Aucun schéma de rapport CI ou résultat généré. |
| Permissions et arrêt | Secrets, accès, actions réseau, limites et arrêt sûr, décidés avant l’exécution. | Aucun secret, service ou accès traité; aucune exécution autorisée. |
| Preuve de résultat | Identifiant/version de run, logs minimisés, rapport, écarts et limites. | Aucun run CI; rien ne peut être marqué `PASS`. |

### Recommandations de préparation (non imposées par le PDF)

Avant d’écrire un pipeline, préciser ce qui relève de tests sur fixtures synthétiques, de contrôles de schéma/rapport et de tâches exigeant des données ou modèles. Définir les dépendances/versionnements, les limites réseau et les règles d’échec explicite. Une réussite de pipeline ne constitue ni une validation du modèle, ni l’approbation d’une donnée, ni une autorisation de déploiement.

## 3. Monitoring — dossier préalable, pas surveillance active

Le Tableau 9 prévoit la préparation du monitoring. Le Tableau 10, p. 16, requiert un dossier complet de préparation vers l’exploitation comprenant CI/CD, monitoring, rétention et retour arrière. Il ne désigne pas ici de fournisseur, d’architecture, de seuils, de destinataire ou de service actif.

| Domaine à couvrir dans un futur dossier | Contenu à faire décider | État actuel |
|---|---|---|
| Santé des tâches/chaînes | État, échec, durée, version et source d’un run; signalement des blocages. | Aucun run ni signal observé. |
| Qualité des données | Fraîcheur/provenance, schéma, valeurs manquantes, distributions et changements de labels. | Aucun dataset inspecté; pas de seuil défini. |
| Qualité des évaluations | Version du protocole, supports, métriques, écarts et limites. | Aucun rapport/score P6. |
| Ressources techniques | Temps, mémoire, CPU et stockage mesurés sur machine identifiée. | Aucune machine inspectée ni mesure prise. |
| Rétention et minimisation | Éléments à conserver, durée, accès, suppression et contenu exclu des logs. | Aucune politique ou destination choisie. |
| Alerte et réponse | Conditions, destinataires/roles, action et arrêt, uniquement si mandatés. | Aucun owner, canal, seuil ou système supposé. |
| Retour arrière | Conditions de déclenchement, version de retour, responsabilités et preuves. | Aucune procédure opérationnelle ni test de rollback. |

Cette matrice est une structure de préparation documentaire. Les signaux, fréquences, seuils, owners, technologies et SLO restent à confirmer; aucune collecte, alerte ou action corrective n’est lancée. Une présentation au titre de P6 ne vaut pas surveillance en production.

## 4. Mesures de performance — cible prospective

Le Tableau 10, p. 16, prévoit de consigner démarrage, durée d’un run, mémoire, CPU et stockage sur une machine identifiée; les seuils doivent être définis **après une première mesure**. Le présent dossier ne constitue pas cette mesure et n’inspecte aucune machine.

Un protocole futur, autorisé séparément, devra identifier la tâche/version, le mode, l’environnement, le jeu autorisé, la méthode de mesure, la répétabilité, les unités et les limites. Les conditions devraient être comparables entre mesures et les observations distinguées des seuils métier. Aucun seuil numérique n’est inventé, aucun matériel n’est supposé et aucune valeur n’est disponible.

## 5. Documentation technique et fonctionnelle

La section 8.5, p. 14, demande une documentation mise à jour à chaque cycle : spécifications, journal des changements, fiches de sources et guide d’utilisation CLI/dashboard. Le livrable général no 6, p. 15, est la documentation technique/fonctionnelle et le guide d’utilisation.

| Support futur | Informations à maintenir si elles sont réellement vérifiées | Garde-fou |
|---|---|---|
| Spécifications/contrats | Adaptateurs, unités de données/labels, entrées, sorties, erreurs et modes. | Marquer les hypothèses et champs inconnus; ne pas inventer d’API. |
| Fiches de sources | Version, provenance, licence, schéma, attribution et limites. | Une mention du PDF ne valide pas un artefact précis. |
| Guide CLI/dashboard | Commandes et écrans réellement disponibles, prérequis, statuts et erreurs. | Ne pas documenter une commande comme exécutée si elle n’existe pas ou n’a pas été testée. |
| Rapport et schéma JSON | Format, version de schéma, données obligatoires et statut des mesures. | Formats généraux attendus par le PDF; schéma concret à décider/tester plus tard. |
| Changelog | Changements réellement décidés/réalisés, auteur/date et liens de preuve pertinents. | Séparer plan, documentation, exécution et décisions. |

Ce dossier décrit les besoins futurs; il ne met pas à jour un guide produit, qui n’a pas été créé ou examiné ici.

## 6. Support de démonstration — cible future

Le livrable général no 7 du PDF, p. 15, est le support de démonstration. Le Tableau 10, p. 16, vise une démonstration de bout en bout en une session, sans intervention en dehors des commandes prévues.

Pour rendre ce critère vérifiable ultérieurement, le support devra nommer la version présentée, l’objectif, le mode, l’ordre des étapes, les commandes prévues, les entrées autorisées, les sorties/rapports attendus, les conditions d’échec et les limites. La disponibilité des résultats P5/P6, des versions de données et des droits devra être confirmée avant toute présentation. L’absence d’intervention imprévue est une cible à tester lors d’une démonstration réellement autorisée, pas une assertion actuelle.

Le document ne propose pas d’URL publique, de service, de compte, d’infrastructure ou de données internes. La possibilité d’une démonstration sur fixtures synthétiques ne rendrait pas ces fixtures opérationnelles et ne validerait pas la qualité d’un modèle.

## 7. Porte documentaire vers les opérations

Le critère « Évolution vers l’exploitation » du Tableau 10, p. 16, vise un dossier complet sur CI/CD, monitoring, rétention et retour arrière, avec revue documentaire. Pour qu’une revue future puisse déterminer sa complétude, le dossier devra au minimum distinguer :

- périmètre et environnement visés, encore à décider;
- prérequis CI/CD et runner, fournisseurs/permissions inconnus;
- signaux et sources de monitoring, avec seuils justifiés seulement après mesure;
- données/logs conservés ou exclus, accès, durée et suppression;
- version de référence, décision de retour arrière, conditions d’arrêt et limites;
- preuves documentaires disponibles et questions non résolues.

**La cible de complétude est prospective.** Aucun pipeline, monitoring, politique de rétention ou rollback opérationnel n’a été créé/testé. Le dossier ne vaut ni autorisation de mise en service, ni déploiement réel, ni exercice de restauration.

## 8. Non-réalisations et crosswalk historique

Aucune configuration CI, test, runner, monitoring, mesure de ressources, guide produit, support de démonstration ou service n’a été créé/exécuté. Aucun dépôt n’a été modifié; aucune action Git n’a eu lieu. Aucun dataset/modèle ou artefact R5 non-Markdown n’a été consulté. Aucun code, dépendance, installation, compte, achat, transfert ou déploiement.

L’ancienne fiche [Sprint 6 — démo batch/observabilité/sécurité](../SPRINT_6_DEMO_BATCH_NON_PROD_SECURITE.md) et les anciennes fiches S5/S7 restent historiques. Leur proximité thématique ne les transforme pas en spécifications P6. La portée active de P6 est fondée sur le PDF officiel et ce dossier documentaire.

## Références

- [Cahier des charges officiel v3.0](../../Documentation/CAHIER_DES_CHARGES_OFFICIEL_EM_MLOPS_DEPLOY.pdf) — Tableau 8, p. 13; section 8.5 et Tableau 9, p. 14; sections 10 et Tableau 10, pp. 15–16.
- [Document maître Sprint 5](SPRINT_5.md).
- [Dossier Sprint 5-01 — prérequis et sources](SPRINT_5-01_PREQUIS_P5_AUDIT_SOURCES.md).
- [Dossier Sprint 5-02 — adaptateurs et évaluation](SPRINT_5-02_ADAPTATEURS_EVALUATION_ANOMALIES_ALERTES.md).
