# Sprint 1-03 — Conception documentaire du socle P2, tests et backlog

**Place :** Sprint 1 → troisième sous-sprint documentaire  
**Mapping :** préparation de P2 — Socle applicatif (PDF v3.0, p. 14; architecture pp. 11–13).  
**État :** `VALIDATED_BY_USER` le 3 novembre 2026 pour cette fiche documentaire; aucune spécification P2 finale, aucun code ou test produit n’est attesté comme réalisé.  
**Dépendances :** Sprint 1-01 (P1→P2 et prérequis) et Sprint 1-02 (baseline technique et versions candidates).

## 1. But

Décrire comment préparer la conception et les critères de travail pour le socle P2 prescrit par le PDF : services applicatifs, base SQLite, catalogue, états, génération de rapports, CLI de base et dashboard de base. Ce sous-sprint réutilise les livrables P1 lorsqu’ils existeront et ne doit pas figer de champ, d’écran ou de règle qui en dépend avant leur production et revue.

## 2. Entrées et règles de blocage

### Entrées prévues

- PDF officiel v3.0, Tableau 9 p. 14, Tableaux 2/7/8, pp. 6 et 11–13;
- livrables P1 effectivement exécutés : spécification technique, maquettes, backlog, plan de tests et préparation locale, avec statut et approbation documentés;
- matrices Sprint 1-01/02, uniquement pour la conception documentaire;
- décisions et critères du Directeur, si communiqués explicitement.

### Si un livrable P1 manque

- garder le contrat dépendant `BLOCKED/À VALIDER`;
- poursuivre seulement la description de l’objectif P2 et des preuves attendues;
- ne pas définir un schéma physique, une migration, des champs finaux, une UI finale, ou des états alternatifs;
- ne pas avancer les tâches de P3 à P6 « pour combler » le manque;
- ne pas déclarer le backlog P2 `READY_FOR_IMPLEMENTATION`.

La validation du dossier Sprint 0 ne change pas cette règle : elle valide une planification documentaire, pas les livrables d’exécution P1.

## 3. Contrats du socle P2 à préparer

### 3.1 Services applicatifs

**Source :** architecture du PDF pp. 11–12 et P2 p. 14. Les services portent les règles métier communes, les contrôles de préconditions, identifiants/références, états et génération des rapports. La CLI et le dashboard appellent la même logique de services.

**Documentation future à préparer :**

- responsabilité de chaque service métier et frontières avec le catalogue, les runs, l’évaluation et les rapports;
- opérations appelées depuis Web/CLI, entrées, sorties, erreurs et préconditions;
- comportement si une référence, version ou donnée exigée manque;
- relation avec SQLite applicative et statut de données persistées;
- politiques d’identifiants, d’état et de rapport déjà définies en P1;
- erreurs présentées à l’utilisateur, sans exposition d’URL complète/contenu de page dans les traces par défaut selon le PDF;
- cohérence de comportement entre les deux interfaces.

**Limite :** aucun service, interface Python, route HTTP, schéma, module ou API réelle n’est créé. Toute opération ou propriété non fixée par le PDF ou P1 reste proposition/inconnue.

### 3.2 SQLite de l’application

**Source :** le PDF prescrit SQLite pour les métadonnées de l’application (Tableaux 7–8, pp. 11–12); catalogue, références, statuts et décisions de revue y sont associés. Le tracking d’expériences MLflow dispose d’une base distincte plus tard dans le cycle.

**Conception documentaire à préparer, après P1 :**

- données appartenant à l’application, données référencées seulement, responsabilités de stockage;
- objets et relations logiques issus du domaine P1;
- contraintes d’intégrité et règles de complétude;
- identifiants et versionnement, pour éviter les références ambiguës;
- gestion des opérations concurrentes et transitions, seulement si le parcours le requiert;
- sauvegarde/restauration et emplacement des fichiers à documenter si requis; ne pas choisir un support/externe/cloud;
- distinction de la base applicative SQLite et du backend de tracking MLflow prévu à P3;
- contraintes de test des migrations à écrire avant le code futur.

**Pas de décision physique dans Sprint 1 :** pas de tables définitives, ORM, fichier `.db`, migration, outil de migration ou configuration. Ces éléments dépendent de la spécification P1 et du futur mandat de réalisation.

### 3.3 Catalogue

**Source :** le PDF p. 6/Tableau 2 décrit les sources de données et modèles avec version, licence déclarée, attribution, schéma, mapping des labels et limites; P2 inclut le catalogue.

**À préciser dans les futurs contrats P1/P2 :**

- quelles catégories d’entrées du catalogue sont présentes dans la version initiale;
- métadonnées requises pour identifier source, version, provenance, licence/attribution, schéma, mapping, limites et statut;
- différence entre une référence documentaire et un artefact présent localement;
- validation, état absent/incomplet/invalide et erreur lisible;
- version, provenance et liens vers les runs/rapports lorsqu’ils existent;
- données affichées sur le dashboard et réponse de la commande `emmlops catalog list`.

Ne pas charger, copier ou référencer des fichiers de données/modèles réels dans Sprint 1. Le catalogue est spécifié à partir du PDF; les items réels n’entrent qu’aux phases prévues, sous leurs autorisations.

### 3.4 États et préconditions

**Source :** le PDF décrit modes et états et demande d’empêcher un run complet si une précondition manque. Sprint 1-03 dépend de la matrice produite/validée en P1.

**Contrats à préparer :**

- définition du statut `BLOQUÉ` et cause lisible si une précondition manque;
- séparation des modes, états d’exécution et états de mesure;
- transitions et événements permis, issus de P1;
- distinction entre succès technique, qualité du modèle et revue humaine;
- règles selon lesquelles un run peut être qualifié de complet;
- état vide et valeurs manquantes; aucune absence mesurée ne devient `ZÉRO OBSERVÉ`;
- mêmes références et états exposés par Web, CLI et rapport.

Ne pas ajouter de statut ou transition à la liste officielle pour rendre le code supposé plus pratique. Si un détail manque, il reste `À DÉCIDER`.

### 3.5 Génération de rapports

**Source :** le PDF prévoit des rapports Markdown pour lecture humaine et JSON versionné pour automatisation; l’architecture les génère à partir des données et états conservés.

**Spécification future à préparer :**

- contenu partagé et identifiant stable du rapport/run;
- références obligatoires et versionnement du schéma JSON;
- représentation des états de mesure, données manquantes, erreur et valeur zéro observée;
- comportement si le run ou les références sont absents/incomplets;
- cohérence des champs métier Markdown/JSON;
- génération déterministe et différence autorisée entre présentation humaine et export machine;
- limites des logs (aucun secret, contenu de page ou URL complète dans les journaux/rapports par défaut, conformément au cahier).

Les champs, seuils, format exact et nom/version de schéma restent dépendants des livrables P1; ne pas créer un rapport exécutable ni un schéma JSON dans ce dossier.

### 3.6 CLI et dashboard de base

P2 couvre la CLI et le dashboard de base. Les six commandes et six écrans du PDF sont des entrées P1, pas une autorisation d’ajouter des fonctionnalités.

| Interface | Travail documentaire à prévoir | Garde-fou |
|---|---|---|
| CLI `emmlops` | Contrats des opérations P2 de catalogue et d’export/consultation des rapports; erreurs/prérequis et appel aux services communs. | Ne pas ajouter de sous-commandes/flags; respecter les six commandes de la p. 9 et les contrats P1. |
| Dashboard Web | Utiliser les maquettes P1 des écrans Catalogue/Runs/Rapports/Vue d’ensemble et états pertinents du socle. | Pas de nouvelle page, rôle, écran de connexion ou outil graphique sans source/approbation. |
| Parité | Identité des objets/références/états et contenu métier des rapports pour une même exécution. | Pas de test de parité exécuté; objectif et oracle restent à produire/valider. |
| Localité | Web local sur `127.0.0.1`; exécution locale selon le PDF. | Pas d’endpoint public, DNS, proxy, cloud ou exposition réseau créée. |

Les écrans Évaluation et Revue font partie de la liste P1 officielle; leur profondeur en P2 doit suivre le tableau P2 et le backlog P1, sans construire le workflow complet ou la décision de promotion automatique.

## 4. Frontières de phase

| Phase officielle | Fonction/outil cité dans le PDF | Traitement dans Sprint 1/P2 |
|---|---|---|
| P2 | Services applicatifs; SQLite app; catalogue; états; rapports; CLI de base; dashboard de base. | Périmètre documentaire de ce sous-sprint. |
| P3 | Fixtures synthétiques, runner, erreurs/blocages, intégration MLflow. | Mention de dépendance seulement; pas de runner ou tracking actif dans P2. |
| P4 | Vérification du modèle ONNX, adaptateur et tests hors ligne. | Hors Sprint 1/P2; aucun modèle téléchargé/inspecté. |
| P5 | Audit de PhiUSIIL, splits, baselines, entraînement et comparaison. | Hors Sprint 1/P2; aucun dataset téléchargé ou analysé. |
| P6 | Adaptateurs anomalies/alertes, CI/CD, monitoring, documentation et démonstration. | Hors Sprint 1/P2; fournisseur CI/serving non sélectionné. |

Les durées officielles sont P2=4 semaines, P3=3, P4=2, P5=4, P6=4, sans dates de démarrage. Le présent dossier n’ajoute aucune durée ni engagement de réalisation.

## 5. Backlog documentaire P2

Le backlog concret P2 est un livrable de réalisation ultérieure, fondé sur P1; ce tableau est un gabarit de groupes de travail, pas une autorisation de code.

| Groupe documentaire | Entrée | Critère pour le livrable P2 futur | Statut actuel |
|---|---|---|---|
| Services communs | Domaine, états et contrats P1. | Une seule logique de service nourrit CLI et Web; préconditions/erreurs sont traçables. | À spécifier; dépend de P1. |
| Persistance SQLite applicative | Modèle logique P1 et catalogue. | Références, statuts et données applicatives ont une responsabilité claire; base distincte de MLflow. | À spécifier; schéma non défini. |
| Catalogue | Champs et règles de provenance/licence/schéma P1. | Catalogue vide, références complètes et références invalides sont distinguables et visibles. | À spécifier; aucun jeu réel chargé. |
| États | Matrice P1 modes/états/transitions. | États et blocages cohérents entre service, interface et rapport; aucune valeur manquante présentée comme zéro. | À spécifier; aucune transition testée. |
| Rapports Markdown/JSON | Contrat P1 de schéma/version et champs. | Même résultat métier; JSON versionné valide, rapport lisible et traçable. | À spécifier; aucun générateur/rapport créé. |
| CLI de base | Six commandes du PDF et contrats P1. | Opérations P2 limitées, erreurs et sorties conformes; services communs. | À spécifier; aucune commande lancée. |
| Dashboard de base | Maquettes et critères d’accessibilité P1. | Pages P2 dans le périmètre, avec états vides/erreur/clavier comme définis. | À spécifier; aucune UI. |
| Tests futurs | Critères P1 et règles P2. | Tests d’acceptation/contrat explicitement reliés; statuts corrects. | `NOT RUN`; test plan à produire. |

Pour chaque item final, le backlog P2 devra comporter : description, source/page, dépendance, livrable, critère testable, fixture/proof, responsable à désigner, statut, décision/autorisation nécessaire et risque si bloqué. Aucun owner ou estimate n’est supposé.

## 6. Plan de tests futur (NOT RUN)

Les scénarios ci-dessous sont des pistes à détailler à partir de P1; aucun n’est exécuté.

### Typologie des tests et frontière des données

| Catégorie future | Ce qui serait vérifié | Entrées prévues | Phase / état actuel |
|---|---|---|---|
| Tests de plateforme P2 | Contrats des services, SQLite applicative, catalogue, états, rapports, CLI/dashboard, parité et erreurs de précondition. | Fixtures synthétiques contrôlées; mocks si nécessaire; pas de modèle ni de données personnelles. | P2, après prérequis/mandat; `NOT RUN`. |
| Données réelles | Provenance, schéma, licence, mapping et comportement avec l’ensemble retenu dans le PDF; la simple présence d’une référence n’équivaut pas à une donnée validée. | Aucun dataset ni donnée réelle dans Sprint 1/P2; toute utilisation exige les gates et autorisations propres à la phase concernée. | Hors de l’acceptation de Sprint 1; préparation/évaluation selon P5, sous autorisation; `NOT RUN`. |
| Tests d’inférence/modèle | Compatibilité/entrée-sortie d’un artefact de référence, puis mesures ML prévues. | Modèle ONNX selon P4; dataset et protocole d’évaluation selon P5; aucun fichier réel ou modèle fourni ici. | P4/P5, hors P2; `NOT RUN`. |
| CI, sécurité et exploitation | Contrôles et scénarios dédiés selon les tâches officielles ultérieures, pas une propriété implicite d’un test unitaire P2. | Fixtures/systèmes autorisés et isolés seulement si un mandat ultérieur le précise. | Selon les tâches futures P6 et validations distinctes; `NOT RUN`. |

La séparation évite de faire passer les fixtures de test de l’application pour une validation du modèle, ou une référence de catalogue pour une source de données dont les droits et la qualité seraient établis.

| Cas futur | Précondition/fixture à définir | Oracle à rattacher au PDF/P1 | État |
|---|---|---|---|
| Catalogue vide | DB d’essai synthétique/isolée future | État vide explicite, pas de ligne inventée. | `NOT RUN` |
| Catalogue avec références synthétiques valides | Fixture synthétique autorisée; valeurs fictives, pas de dataset ou modèle réel | Métadonnées affichées conformément au contrat et références versionnées. | `NOT RUN` |
| Référence incomplète/invalide | Fixture synthétique contrôlée future | Validation/erreur lisible, aucune référence silencieusement acceptée. | `NOT RUN` |
| Consultation depuis CLI et Web | Même donnée/run synthétique, uniquement après code et mandat de test | Même contenu métier et mêmes références; variations limitées à la présentation. | `NOT RUN` |
| Rapport Markdown et JSON | Rapport synthétique selon schéma P1 approuvé | Champs versionnés valides et champs obligatoires présents. | `NOT RUN` |
| État bloqué par précondition absente | Référence requise volontairement manquante | Statut `BLOQUÉ`, motif visible, aucun rapport décrivant un run complet. | `NOT RUN` |
| SQLite et frontière MLflow | Mocks/fixtures futurs selon design approuvé | Métadonnées applicatives séparées du tracking; aucun couplage caché. | `NOT RUN` |
| Accessibilité de base | Maquettes puis UI future; clavier et libellés définis en P1 | États lisibles autrement que par la couleur seule et navigation clavier. | `NOT RUN` |
| Localité | Environnement futur isolé et méthode approuvée | Serveur local tel que prescrit; aucun endpoint public créé. | `NOT RUN` |

Les critères numériques généraux des pp. 15–16 (p. ex. 6/6 écrans, parité, 100 % de scénarios, 10/10 répétitions, références complètes) sont des cibles du PDF, pas des résultats de Sprint 1. Les tests de run/simulation qui demandent le runner et MLflow relèvent de P3; l’inférence hors ligne relève de P4.

## 7. Responsabilités

- **Agent documentaire :** rédiger contrats/backlog/plan de preuve en marquant les dépendances et statuts; effectuer QA des documents uniquement.
- **Utilisateur :** le dossier Sprint 1 a été validé le 3 novembre 2026; l’autorisation suivante porte uniquement sur la documentation Sprint 2. La validation ne vaut pas réalisation P2 ou autorisation produit.
- **Directeur :** approuver les décisions métier ou la réalisation de P1/P2 si/when l’autorisation est explicitement demandée.
- **Aucun titulaire interne supplémentaire** n’est supposé; ne pas affecter d’owner réel sans preuve.
- Aucune commande, équipe de développement, compte, fournisseur, CI ou système cible n’est requis par la documentation.

## 8. Questions ouvertes, risques et contrôles

### Questions à préserver

- Les livrables P1 officiels seront-ils produits/validés avant toute demande de réalisation P2?
- Le niveau de maquettes P1 permet-il de fixer les écrans de base P2 sans nouvelle décision?
- Le contrat de SQLite, rapport JSON versionné et erreurs CLI est-il défini ou doit-il être précisé dans l’exécution P1?
- Les données du catalogue sont-elles uniquement des références dans le socle initial, conformément au PDF, ou le besoin change-t-il? Ne pas charger de fichier pour trancher.
- Quels cas P2 peuvent être validés avec fixtures synthétiques, et quel signataire acceptera le résultat dans un mandat futur?
- Quel statut de version Python et quelle pile seront approuvés avant installation éventuelle?

### Risques et contrôles

| Risque | Contrôle |
|---|---|
| P2 implémentée sans P1 finalisée | Gate de prérequis explicite; statut `BLOCKED_FOR_IMPLEMENTATION`. |
| Conception physique précipitée avant domaine P1 | Documenter logique/contrats uniquement; reporter tables/ORM/migrations. |
| MLflow inclus trop tôt | Garder sa mise en place à P3 et la base MLflow distincte. |
| Tests planifiés interprétés comme exécutés | Tout cas porte `NOT RUN`; critères et preuve future séparés. |
| Scope creep vers cloud, serving, coûts ou modèle | Exclusions de phase; toute extension exige une nouvelle justification/autorisation. |

### Critères d’acceptation de Sprint 1-03

- [x] Chaque bloc P2 du PDF a un contrat/document futur et une preuve/critère envisagé.
- [x] Le statut P1 et les dépendances manquantes sont visibles.
- [x] Les frontières P3–P6 sont préservées.
- [x] Web et CLI sont définis comme deux interfaces sur des services partagés, selon le PDF.
- [x] SQLite applicative et backend MLflow sont distingués.
- [x] Les rapports Markdown/JSON et leur versionnement sont couverts sans schéma fictif.
- [x] Le plan futur distingue fixtures synthétiques, données réelles, tests de la plateforme et tests ML.
- [x] Aucun code, base, endpoint, UI, test produit ou opération technique n’a été créé/exécuté.

**État documentaire actuel :** `VALIDATED_BY_USER` pour cette fiche de Sprint 1. Cette validation ne signifie pas que la spécification, le backlog ou le socle produit P2 sont réalisés. `READY_FOR_IMPLEMENTATION` reste interdit tant que les livrables P1, la dépendance P2 et les autorisations distinctes ne sont pas satisfaits.
