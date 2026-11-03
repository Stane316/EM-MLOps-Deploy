# Cahier des charges — EM MLOps Deploy

## Version 2.0 — proposition autonome pour arbitrage et autorisation

**Organisation :** EM Consulting Bénin  
**Date :** 1er novembre 2026  
**Statut :** proposition recommandée, non approuvée par le Directeur  
**Destinataire décisionnel :** le Directeur  
**Porteur documentaire :** le stagiaire / porteur du projet, dans les limites des autorisations reçues  
**Recherche publique revalidée :** 1er novembre 2026  
**Livrable de référence :** présent document; une copie éditable Markdown est conservée à côté du DOCX.

> **Décision attendue.** Valider ou corriger le besoin, la portée du MVP et la prochaine phase autorisée. Ce cahier recommande une solution Web locale complétée par une CLI, et un chemin par étapes allant de la simulation logicielle vérifiable à l’inférence d’un modèle pré-entraîné, puis à l’évaluation, à l’entraînement et à un déploiement contrôlé ultérieurs. Il ne vaut ni approbation produit, ni autorisation de traitement ou de téléchargement, ni GO de développement, de test, d’achat, d’accès interne, de transfert ou de déploiement.

> **Indépendance et préservation des sources.** V2 est un nouveau livrable. Il ne remplace pas le cahier V0.1, le rapport d’audit, R15, R16, R5 ou R14; aucune source originale n’est écrasée. Les exigences R15 demeurent candidates, les recommandations R16 ne sont pas des décisions, et les tests produit R14 restent non exécutés.

---

## Sommaire

1. [Décision proposée en une page](#1-décision-proposée-en-une-page)
2. [Objet, statut et règles de preuve](#2-objet-statut-et-règles-de-preuve)
3. [Besoin, valeur et utilisateurs](#3-besoin-valeur-et-utilisateurs)
4. [Périmètre et trajectoire du produit](#4-périmètre-et-trajectoire-du-produit)
5. [Exigences candidates V2](#5-exigences-candidates-v2)
6. [Parcours, modes et statuts](#6-parcours-modes-et-statuts)
7. [Architecture recommandée](#7-architecture-recommandée)
8. [Données et modèles de démonstration](#8-données-et-modèles-de-démonstration)
9. [Évaluation, métriques et critères de réussite](#9-évaluation-métriques-et-critères-de-réussite)
10. [Sécurité, gouvernance et limites de données](#10-sécurité-gouvernance-et-limites-de-données)
11. [CI/CD, déploiement, exploitation et amélioration](#11-cicd-déploiement-exploitation-et-amélioration)
12. [Étapes et portes de décision](#12-étapes-et-portes-de-décision)
13. [Plan de vérification et recette proposée](#13-plan-de-vérification-et-recette-proposée)
14. [Arbitrages réellement réservés au Directeur](#14-arbitrages-réellement-réservés-au-directeur)
15. [Traçabilité des 25 exigences R15](#15-traçabilité-des-25-exigences-r15)
16. [Glossaire](#16-glossaire)
17. [Sources et documents de référence](#17-sources-et-documents-de-référence)

---

## 1. Décision proposée en une page

### 1.1 Recommandation

**Recommander un MVP MLOps local-first, utilisable par une interface Web/dashboard et une CLI cohérente, les deux partageant le même noyau de services.** Le MVP commence par une vraie simulation logicielle locale, reproductible et vérifiable, sur des fixtures synthétiques. Il ajoute ensuite l’inférence hors ligne d’un modèle de phishing pré-entraîné, sans entraînement initial. Les résultats de ces deux étapes prouvent le fonctionnement du logiciel, pas la valeur d’un détecteur en entreprise.

| Sujet | Direction recommandée pour V2 | Limite de portée |
|---|---|---|
| Produit | Un socle de gestion du cycle de vie ML cyber : références de données/modèles, runs, évaluations, décisions humaines et rapports. | La plateforme n’est pas elle-même un détecteur approuvé ni un SOC/SIEM. |
| Interface | Dashboard Web fonctionnel local + CLI destinée aux opérations, à l’automatisation et aux rapports. | Pas de sous-domaine, d’accès public, d’exposition réseau d’entreprise ni d’API de serving dans le MVP. |
| Architecture | Monolithe modulaire local; services de domaine partagés; SQLite et stockage local pour une démonstration mono-utilisateur; MLflow pour le tracking technique des runs si la version et les dépendances sont revalidées. | Pas de microservices, Kubernetes, plateforme managée ou stockage externe par défaut. |
| Première tâche ML | Classification d’URL de phishing, conformément au cadrage R3, avec données publiques documentées. | Les candidats de données et de modèle restent soumis à leur fiche de licence, de provenance, de schéma et de qualité. Aucun résultat de performance n’est accepté d’avance. |
| Première preuve | Simulation du workflow avec données synthétiques, puis inférence CPU hors ligne d’un artefact pré-entraîné vérifié. | Pas d’entraînement lourd, de crawling, de requête DNS/HTTP vers les URL, ni de test sur données internes. |
| Évolution | Évaluer et entraîner des baselines légères après la simulation; étendre ensuite aux anomalies réseau et au triage d’alertes. | Aucun entraînement automatisé, promotion automatique, service continu ou déploiement de production. |
| CI/CD et exploitation | Préparer des commandes et formats de sortie exploitables par un pipeline; intégrer le CI/CD après confirmation d’un dépôt et d’un runner autorisés. | Aucun fournisseur, budget, dépôt, runner, cible, identité ou environnement d’entreprise n’est présumé. |

### 1.2 Pourquoi cette proposition

- Elle respecte le besoin exprimé de construire une plateforme MLOps pour plusieurs familles d’usages cyber, sans tenter de livrer trois modèles et toute l’exploitation en un seul MVP.
- Elle répond à la demande explicite d’un **dashboard Web et d’une CLI**. Le choix antérieur R16 « CLI + rapport par défaut, UI seulement si besoin » est révisé pour ce cahier parce que l’interface Web fait maintenant partie du besoin formulé; ce changement de portée n’est pas une approbation de déploiement sur le réseau de l’entreprise.
- Elle minimise les dépendances et les transferts au début, tout en gardant un chemin réaliste vers l’entraînement, les pipelines CI/CD, le serving contrôlé et la surveillance.
- Elle sépare quatre questions qui ne doivent pas être confondues : le logiciel fonctionne-t-il, le modèle prédit-il correctement sur un protocole défini, le résultat a-t-il une valeur métier, et l’usage peut-il être déployé et opéré en sécurité?

### 1.3 Décision immédiate demandée

Le Directeur est invité à décider si le besoin et le périmètre V2 sont acceptables et à autoriser ou non la prochaine phase documentaire/technique. Il n’est pas invité à choisir le framework, le tracker, les métriques ou les jeux publics : le cahier prend position sur ces choix. Une autorisation de phase devra nommer les activités permises; l’approbation du cahier ne donne pas à elle seule accès à des systèmes, des données, un domaine ou une cible de déploiement.

---

## 2. Objet, statut et règles de preuve

### 2.1 Objet

Ce cahier fixe une proposition exploitable de besoin, de périmètre MVP, d’architecture, d’interfaces, de données candidates, de méthodes de vérification et de trajectoire de déploiement pour **EM MLOps Deploy**. Il est autonome pour la revue du Directeur; l’analyse stratégique complémentaire détaille les comparaisons et réserves de recherche sans remplacer le présent cahier.

### 2.2 Vocabulaire de preuve

| Marqueur | Sens dans ce document |
|---|---|
| **Fait documentaire** | Élément rapporté par un document du projet ou par la source primaire citée; sa portée ne dépasse pas cette preuve. |
| **Instruction utilisateur** | Demande de cadrage prise en compte pour la proposition; elle ne vaut pas automatiquement approbation institutionnelle ou autorisation d’exécution. |
| **Recommandation V2** | Direction choisie par expertise et recherche; elle reste une proposition jusqu’à la validation de la version concernée. |
| **Hypothèse de travail** | Hypothèse utile à la conception, non vérifiée sur un processus ou une capacité interne. |
| **À vérifier** | Donnée, droit, capacité, version ou condition pour laquelle aucune preuve suffisante n’est disponible. |
| **Décision réservée** | Arbitrage de besoin, de valeur, de politique, d’autorité, d’accès ou de risque relevant du Directeur ou d’une autorité compétente. |

### 2.3 État des sources existantes conservé

- **R15 :** les 25 `R15-REQ-*` demeurent des exigences candidates; la table de traçabilité V2 ci-dessous propose leur traitement sans changer leur statut.
- **R16 :** son PRD, ses comparaisons, ses poids et son architecture restent des recommandations non approuvées. V2 les réexamine et documente les changements, notamment l’ajout explicite du Web/dashboard.
- **R14 :** sa stratégie et sa matrice de tests restent planifiées; aucun test produit n’est déclaré exécuté par ce cahier.
- **R5 :** demeure strictement `RAW_CODE_ONLY`; `result=-1/1` reste opaque. V2 ne réutilise pas les résultats R5, ne relit pas les artefacts R5 non-Markdown et ne tire aucune conclusion de phishing/légitime à partir de ces codes.
- **Machine personnelle :** le profil matériel rapporté dans les documents du projet n’a pas été vérifié indépendamment. Il ne constitue ni une ressource garantie, ni une promesse de performance.
- **Recherche publique du 1er novembre 2026 :** elle porte sur des fiches et conditions accessibles publiquement. Elle ne correspond ni au téléchargement, ni à l’inspection de fichiers de données, ni à un test de modèle ou de produit.

### 2.4 Ce qui n’a pas été fait

Aucun jeu de données ou modèle n’a été téléchargé; aucun dataset ou artefact R5 n’a été traité; aucun code produit, entraînement, test produit, scan, transfert, achat, accès interne, lancement de serveur, publication ou déploiement n’a été réalisé pour produire V2.

---

## 3. Besoin, valeur et utilisateurs

### 3.1 Besoin de travail

**Hypothèse à confirmer :** si l’entreprise souhaite industrialiser des modèles de cybersécurité, elle a besoin d’un moyen commun de préparer et suivre une expérience, de relier les références de données et de modèle à ses résultats, d’examiner ces résultats, de conserver les décisions humaines et de préparer ultérieurement un déploiement contrôlé.

Ce besoin est une hypothèse de produit, pas la preuve d’une défaillance actuelle. Le processus existant, ses délais, ses utilisateurs, les erreurs ou les coûts actuels et l’existence d’outils internes ne sont pas établis dans les documents examinés.

### 3.2 Valeur attendue, sans promesse non mesurée

| Valeur candidate | Comment elle pourrait être vérifiée | État actuel |
|---|---|---|
| Rendre un run et ses références compréhensibles | Vérifier qu’un lecteur retrouve source, version, code/configuration, environnement, méthode, mesures et limites. | Objectif de conception; aucun produit mesuré. |
| Séparer simulation, évaluation, approbation et déploiement | Examiner les statuts et l’historique des transitions. | Invariant recommandé; aucune transition produit testée. |
| Faciliter l’examen des modèles | Comparer rapports complets, avec méthode et supports. | Hypothèse; utilisateurs et tâche réelle à confirmer. |
| Réduire éventuellement l’effort ou le délai de cycle | Mesurer une baseline du processus actuel puis la même métrique sur le workflow cible. | Aucune baseline; aucun gain revendiqué. |
| Améliorer éventuellement une tâche de cybersécurité | Évaluer sur des données, des labels, une population et un protocole adaptés, puis mesurer la valeur métier. | Aucune performance ou valeur opérationnelle validée. |

### 3.3 Acteurs et responsabilités

Dans le cadrage projet, les seuls rôles confirmés sont le **Directeur** et le **stagiaire/porteur**. Le Directeur arbitre le besoin et autorise les phases; le stagiaire prépare et exécute seulement les tâches autorisées. Les personnes qui utiliseront le produit au quotidien, les fonctions de revue, l’exploitation, les responsables de systèmes et les propriétaires de données ne sont pas confirmés.

Pour concevoir les écrans, V2 utilise des **capacités fonctionnelles candidates** — préparer un run, examiner un résultat, décider d’un usage, consulter un rapport — et non des postes supposés. Si une action nécessite une responsabilité distincte, le Directeur désigne la personne habilitée avant cette étape. Le nom d’un rôle à l’écran ne crée pas une permission.

**Langue de travail de l’interface :** français proposé pour le premier démonstrateur, par cohérence avec le dossier et la demande; à confirmer avant la recette. Aucun besoin multilingue, mobile ou client n’est établi.

---

## 4. Périmètre et trajectoire du produit

### 4.1 MVP recommandé : une tranche verticale réutilisable

Le MVP est un logiciel réellement exécutable en local, et non une maquette ou un jeu de captures. Il traverse une seule tâche (URL phishing) de la référence de données/modèle jusqu’au run, au résultat, à la revue et au rapport. Son architecture est générique, mais ses adaptateurs et données de démonstration restent limités à cette tâche.

**Inclus dans le MVP recommandé, sous réserve d’approbation et des portes propres à chaque activité :**

1. Une application Web/dashboard local qui permet de voir les sources référencées, les runs, leurs statuts, les mesures disponibles et les rapports.
2. Une CLI qui appelle les mêmes services applicatifs que le Web et peut automatiser les opérations non destructives et produire les mêmes rapports.
3. Un catalogue de métadonnées de datasets et de modèles : source, version, licence déclarée, attribution, schéma, mapping documenté, limites, statut de vérification et autorisation applicable.
4. Une simulation logicielle reproductible avec fixtures synthétiques, un runner réel et des scénarios d’erreur/blocage. Les sorties synthétiques sont visiblement identifiées comme telles.
5. Après autorisation et vérification de l’artefact, une étape distincte d’inférence CPU hors ligne avec un modèle pré-entraîné de classification d’URL, sans entraînement dans cette première phase.
6. Le suivi des références, de la configuration, de l’environnement, des statuts et des résultats; un rapport humain en Markdown et une sortie machine en JSON.
7. La préparation d’une revue humaine liée à une version exacte. Aucune promotion automatique; aucune action de production dans le MVP.

### 4.2 Hors périmètre du MVP

- Entraînement conséquent, fine-tuning, recherche hyperparamétrique intensive ou réentraînement automatique.
- Collecte/crawling de pages ou URLs, résolution DNS, requête HTTP vers une URL d’entrée, vérification en direct ou interaction avec une cible Internet.
- Données internes, client, SOC, emails, logs de production ou données de comptes, sans autorisation distincte et cadre approprié.
- Classificateurs opérationnels d’anomalies réseau et de triage d’alertes; ces travaux sont des phases ultérieures possibles, pas une prétention de couverture MVP.
- API publique ou endpoint d’inférence en service continu; sous-domaine, DNS, exposition Internet, multi-tenant et connexion à des systèmes de l’entreprise.
- Promotion/déploiement automatiques, remédiation cyber, blocage d’URL ou action sur un utilisateur/système.
- Cluster Kubernetes, fournisseur cloud, stockage distant, comptes payants, SLA, astreinte ou disponibilité de production.

### 4.3 Trajectoire cible

Le projet suit une progression par portes : **simulation du logiciel → inférence de référence hors ligne → évaluation contrôlée → entraînement de baselines → essais des autres cas cyber → staging et CI/CD contrôlés → éventuel service de production surveillé.** Chaque étape dépend des preuves et autorisations de la précédente. La disponibilité d’une fonction dans un outil ne suffit pas à justifier son ajout.

---

## 5. Exigences candidates V2

Les exigences ci-dessous sont des propositions à valider; elles ne sont pas présentées comme une baseline déjà approuvée. `MVP` indique la portée recommandée, `ULTÉRIEUR` une capacité différée et `GATE` une condition bloquante. La colonne R15 assure le lien de traçabilité sans modifier les statuts de R15.

| ID | Exigence candidate et critère d’acceptation observable | Portée | R15 lié |
|---|---|---|---|
| **V2-F-01 — Dashboard Web fonctionnel** | L’utilisateur peut consulter le catalogue, les runs, les statuts, les mesures disponibles et les rapports; lancer uniquement une simulation ou une inférence locale autorisée; ouvrir le détail d’une version/run. Une page décorative sans données de workflow ne satisfait pas l’exigence. | MVP | 007, 010, 013, 018, 019 |
| **V2-F-02 — Parité Web/CLI** | Les mêmes opérations métier passent par un noyau de services commun. Un run créé par le Web est consultable par la CLI, et inversement; les rapports contiennent les mêmes valeurs et le même identifiant de run. | MVP | 007, 008, 011 |
| **V2-F-03 — Catalogue de sources** | Chaque source référencée expose titre/ID, URL ou DOI, auteur, licence déclarée, date/version, attribution, usage visé, unité des lignes, schéma/labels connus, limites et statut de revue. Une donnée non présente localement n’est pas affichée comme téléchargée. | MVP | 003, 004, 005, 020, 023 |
| **V2-F-04 — Contrôle de préconditions** | Avant une opération, la plateforme vérifie que les références, la version, le mode, les droits applicables et l’autorisation de phase sont présents. Une porte manquante produit `BLOQUÉ` et aucune exécution de modèle ni métrique fictive. | MVP / GATE | 003, 005, 010, 014, 025 |
| **V2-F-05 — Simulation logicielle réelle** | Le runner exécute le chemin logiciel sur des fixtures synthétiques, produit un run identifiable, journalise les étapes autorisées et génère un rapport reproductible. Les scénarios de succès et d’erreur sont de vrais comportements du logiciel, pas des sorties préfabriquées. Le statut reste `SIMULÉ`. | MVP | 007, 008, 010, 013, 020 |
| **V2-F-06 — Inférence du modèle de référence** | Après gate, le modèle pré-entraîné exact est épinglé et son format/signature vérifiés; l’inférence CPU reçoit des chaînes d’URL sans réseau, et lie chaque sortie à la version du modèle et à l’entrée/schéma autorisés. Le résultat est marqué `INFÉRENCE DE RÉFÉRENCE`, non validation opérationnelle. | MVP conditionnel | 004, 007, 008, 010 |
| **V2-F-07 — Entraînement différé et contrôlé** | La version initiale ne lance pas d’entraînement. Une commande ou action d’entraînement ne devient disponible que dans une phase ultérieure autorisée, avec protocole, données, split et environnement définis. | MVP exclut; phase ultérieure | 003, 005, 006, 025 |
| **V2-F-08 — Dossier de provenance** | Chaque run terminé référence la version du dataset, du code, de la configuration, de l’environnement, du modèle/artefact, de la méthode, du split, des mesures et des décisions applicables. Un champ obligatoire absent empêche l’état « complet ». | MVP | 007, 008, 020 |
| **V2-F-09 — Évaluation lisible** | Pour chaque tâche, le rapport indique unité de prédiction, mapping autorisé, supports, méthode, split, métriques et limites. Les valeurs sont attribuées à une tâche et à un jeu précis; aucune accuracy seule ne sert de preuve de qualité. | MVP pour affichage; calcul ML après gate data | 005, 006, 013 |
| **V2-F-10 — Revue humaine versionnée** | Une décision de revue, si elle est autorisée, est reliée à une version exacte, une finalité, une date, un motif et une portée. Un score, un alias ou un test réussi ne l’approuve pas automatiquement. | MVP conceptuel, opération à autoriser | 009, 012, 021, 024 |
| **V2-F-11 — Rapports** | La CLI et le Web permettent d’afficher et d’exporter un rapport Markdown pour revue et un JSON pour automatisation. Le rapport inclut l’état, le mode, les références, la méthode, les mesures réellement obtenues ou leur absence, les limites et les erreurs sûres; il n’inclut pas de secret ou de payload brut inutile. | MVP | 013, 020, 021 |
| **V2-F-12 — Contrat CLI** | La CLI propose au minimum des commandes candidates de consultation du catalogue, validation de manifeste, simulation, affichage d’un run et génération de rapport; les sorties non destructives ont un format JSON stable et un code de sortie documenté. Aucune commande de déploiement actif n’est exposée dans le MVP. | MVP | 007, 011, 013, 020 |
| **V2-F-13 — États exacts** | `NON EXÉCUTÉ`, `BLOQUÉ`, `SIMULÉ`, `EN COURS`, `RÉUSSI TECHNIQUEMENT`, `ÉCHEC TECHNIQUE`, `À REVOIR`, `INCONNU` et `AUCUNE DONNÉE` restent distinguables; une mesure manquante n’est jamais convertie en zéro. | MVP | 010, 013, 020 |
| **V2-F-14 — Absence de collecte live** | Dans le MVP, aucune fonction n’ouvre une URL, ne résout un domaine, ne collecte une page ou ne contacte une cible externe. Un test futur doit vérifier que le chemin d’inférence traite uniquement la chaîne fournie et le modèle local. | MVP | 003, 010, 014, 025 |
| **V2-F-15 — Intention de release séparée** | La plateforme peut documenter à terme une intention de déploiement et ses portes; l’intention n’exécute pas d’action. Le MVP ne fournit pas de bouton « Déployer » ni de commande qui change une cible réelle. | Futur; dossier seulement | 009, 010, 016, 025 |
| **V2-F-16 — CI/CD contrôlé** | À l’existence d’un dépôt et d’un runner autorisés, le CLI peut être invoqué par un pipeline sur fixtures, avec tests et vérifications de version; l’étape de promotion ou publication exige une revue humaine explicite. | Futur | 007, 009, 015, 021, 025 |
| **V2-F-17 — Signaux d’exploitation** | Une future exploitation distingue métriques d’application, de ressources, de données et de performance ML; source, période, support et état de fraîcheur sont visibles. Les signaux n’existent pas dans le MVP tant qu’une source n’est pas autorisée. | Futur | 013, 016, 017 |
| **V2-F-18 — Changement versionné** | Toute modification approuvée d’une exigence, d’un dataset ou d’une configuration possède une date, une source, une portée et un lien avec la version précédente; aucune décision ou limite n’est supprimée silencieusement. | MVP documentaire | 001, 023, 024 |
| **V2-N-01 — Localité et réseau** | Le démonstrateur Web écoute uniquement sur l’interface de bouclage de la machine de travail; aucun port ou sous-domaine d’entreprise n’est exposé. Le worker n’a pas besoin d’egress réseau pour la simulation ou l’inférence offline. | MVP | 010, 012, 014, 025 |
| **V2-N-02 — Traçabilité complète** | **Invariant recommandé :** 100 % des runs marqués terminés possèdent l’ensemble des références obligatoires approuvées; sinon le run reste incomplet ou bloqué. Cette cible structurelle est un oracle de conception, pas un résultat mesuré ni un seuil de performance ML. | MVP | 007, 008, 020, 021 |
| **V2-N-03 — Autorisation humaine** | **Invariant recommandé :** aucune action d’usage ou de promotion réelle n’est exécutée sans une autorisation vérifiable couvrant l’objet, la version, l’usage, l’environnement et la période. | MVP comme règle; action réelle hors MVP | 009, 010, 012, 016, 025 |
| **V2-N-04 — Sécurité des artefacts** | N’utiliser aucun format de désérialisation exécutable non vérifié; privilégier un artefact ONNX épinglé pour l’intégration de référence et examiner signature, provenance, version et dépendances avant chargement. | Gate MVP | 014, 015, 025 |
| **V2-N-05 — Minimisation des journaux** | Les rapports et logs omettent secrets, tokens, contenus de page, données internes et URLs complètes sauf besoin autorisé et documenté. Le diagnostic reste utile sans exposer le payload. | MVP | 003, 012, 020 |
| **V2-N-06 — Reproductibilité** | Les versions, graines applicables, splits, dépendances et paramètres sont consignés. Une simulation déterministe avec les mêmes références produit la même structure et les mêmes états; toute tolérance numérique ultérieure est fixée selon le modèle/runtime. | MVP pour simulation | 008, 013, 020 |
| **V2-N-07 — Mesure des ressources** | Temps d’exécution, démarrage, mémoire et CPU sont mesurés sur une machine identifiée et un protocole décrit. Aucun SLO/temps maximal n’est fixé avant mesure et besoin. | MVP : mesurer; seuil ultérieur | 022, 023 |
| **V2-N-08 — Utilisabilité et accessibilité** | Les statuts ne reposent pas sur la couleur seule; les écrans fonctionnent au clavier, les libellés et erreurs sont associés aux contrôles et le focus reste prévisible. Les critères WCAG/juridiction et la recette formelle sont confirmés avant toute déclaration de conformité. | MVP : critères de conception; recette autorisée | 018, 019, 021 |
| **V2-N-09 — Conservation** | Le stockage, l’accès, les sauvegardes, la rétention et la suppression sont explicités avant de conserver des artefacts réels. Le MVP n’affirme pas une restauration garantie tant qu’elle n’a pas été conçue et testée avec autorisation. | Gate | 017, 020, 025 |

---

## 6. Parcours, modes et statuts

### 6.1 Parcours utilisateur du MVP

1. **Consulter** le dashboard local ou le catalogue CLI; lire l’état et les sources disponibles.
2. **Vérifier** une référence dataset/modèle et son statut de licence, de provenance, de mapping et d’autorisation.
3. **Préparer** un run avec une tâche, un mode, des versions et un environnement explicitement identifiés.
4. **Lancer une simulation** sur les fixtures synthétiques; le système exécute effectivement le chemin de traitement local.
5. **Examiner** l’identifiant de run, les étapes, les erreurs, les mesures de démonstration et leurs limites.
6. **Générer** le rapport Markdown/JSON dans les deux interfaces.
7. **Ajouter ultérieurement** une inférence de référence hors ligne, puis une évaluation autorisée; la décision humaine reste distincte du résultat technique.

### 6.2 Modes d’exécution à afficher séparément

| Mode | Ce qu’il décrit | Ce qu’il ne permet pas de conclure |
|---|---|---|
| `DOCUMENTAIRE` | État de la source, de la recommandation ou d’une décision. | Aucun comportement logiciel ou résultat ML. |
| `SIMULATION` | Exécution réelle du logiciel sur fixtures ou modèle simulé. | Aucune performance sur une donnée réelle; aucune validité métier. |
| `INFÉRENCE DE RÉFÉRENCE` | Exécution effective d’un modèle pré-entraîné exact sur une entrée locale autorisée. | Ni évaluation indépendante, ni validation opérationnelle, ni autorisation de production. |
| `ÉVALUATION` | Comparaison des prédictions et labels sur un protocole versionné. | Aucun seuil d’acceptation métier tant qu’il n’est pas validé. |
| `RÉEL NON-PRODUCTION` | Étape ultérieure sur une cible explicitement autorisée. | Aucun service de production ou trafic client. |
| `PRODUCTION` | État futur, hors autorisation actuelle. | Rien dans V2 ne donne un GO de production. |

### 6.3 États et sémantique de mesure

Les états d’exécution ne se confondent pas avec les modes. Le système distingue notamment `NON EXÉCUTÉ`, `BLOQUÉ`, `EN COURS`, `RÉUSSI TECHNIQUEMENT`, `ÉCHEC TECHNIQUE` et `À REVOIR`. La mesure possède en plus les états `AUCUNE DONNÉE`, `INCONNU`, `PÉRIMÉ`, `ERREUR DE MESURE` et `ZÉRO OBSERVÉ` avec son unité, sa fenêtre, sa source et son dénominateur.

Un badge vert ou un run `RÉUSSI TECHNIQUEMENT` ne signifie pas qu’un modèle est exact, utile, approuvé ou déployé. Une liste vide indique seulement qu’aucune donnée n’est visible dans le périmètre et les filtres indiqués.

### 6.4 Interface Web et CLI

**Dashboard Web — écrans fonctionnels du MVP :**

- **Vue d’ensemble :** runs par mode et statut, derniers événements, blocages à examiner; état vide explicite, jamais des zéros fictifs.
- **Catalogue :** sources de données, modèles, versions, licences déclarées, labels/mappings, limites et portes ouvertes.
- **Runs :** créer une simulation, voir l’étape courante, l’historique, les références, les résultats et les erreurs sûres.
- **Évaluation :** afficher les métriques par classe, les supports, la matrice de confusion et le protocole; ne pas afficher un score sans méthode et périmètre.
- **Revue :** dossier d’une version exacte, commentaire, décision et justification si l’acteur est autorisé; aucune promotion automatique.
- **Rapports :** consulter et exporter Markdown/JSON.

**CLI complémentaire — commandes candidates, non exécutées :**

```text
emmlops catalog list
emmlops dataset validate <manifest>
emmlops simulation run --scenario <scenario-id>
emmlops run show <run-id>
emmlops report export <run-id> --format md|json
emmlops model inspect <model-version>
```

Le nom, les options et les codes de sortie sont à préciser dans la spécification d’implémentation. `deploy`, `train` et toute action destructive ne sont pas des commandes activées dans le MVP. Les deux interfaces appellent la même logique métier et n’entretiennent pas deux systèmes de règles.

---

## 7. Architecture recommandée

### 7.1 Architecture logique

```text
┌─────────────────────────┐       ┌────────────────────────┐
│ Dashboard Web local     │       │ CLI emmlops             │
│ (Django, pages métier)  │       │ (mêmes services métier) │
└────────────┬────────────┘       └────────────┬───────────┘
             └──────────────────┬──────────────┘
                                ▼
                 ┌──────────────────────────┐
                 │ Services applicatifs     │
                 │ règles, gates, états, ID │
                 └───────┬──────────┬───────┘
                         │          │
              ┌──────────▼───┐  ┌───▼──────────────────────┐
              │ SQLite app   │  │ Runner local / batch     │
              │ métadonnées  │  │ simulation puis ONNX CPU │
              └──────────────┘  └───┬──────────────────────┘
                                    │
                    ┌───────────────▼────────────────┐
                    │ MLflow Tracking + artifacts    │
                    │ backend SQLite / fichiers      │
                    └───────────────┬────────────────┘
                                    ▼
                       Rapports Markdown / JSON

     Réseau externe : aucun appel requis dans la simulation et l'inférence hors ligne.
     Cible staging/production : hors MVP, raccordée seulement après mandat distinct.
```

### 7.2 Décisions techniques recommandées

| Couche | Recommandation V2 | Justification et limite |
|---|---|---|
| Interface Web | **Django 5.2 LTS**, dernière mise à jour de sécurité disponible au démarrage, pages rendues côté serveur et petits scripts locaux si nécessaires. | Bon ajustement à un dashboard de workflow, métadonnées, formulaires, statuts et permissions sans introduire un SPA séparé. L’admin Django ne remplace pas le dashboard métier. Revalider version/support avant implémentation; l’éditeur annonce le support étendu de la série 5.2 jusqu’en avril 2028. |
| Architecture applicative | Monolithe modulaire; mêmes services de domaine pour la Web et la CLI; un runner batch local. | Adapté à une tranche verticale et moins coûteux à exploiter que plusieurs services. La séparation logique du runner ne prouve pas qu’un sandbox existe; son isolation doit être conçue/testée avant usage. |
| CLI | CLI Python légère avec `argparse` (bibliothèque standard) ou commandes équivalentes appelant directement le même service applicatif. | Évite de dupliquer les règles et limite les dépendances. Un adaptateur API pourra être ajouté si un usage CI/CD distant est autorisé. |
| Métadonnées produit | SQLite locale pour catalogue, références, statuts et décisions de démonstration mono-utilisateur. | Candidat réversible et proportionné au mode local; ne convient pas comme choix implicite pour du multi-utilisateur ou une base partagée. |
| Tracking d’expériences | **MLflow OSS** comme tracker technique à intégrer; le catalogue et les décisions métier restent dans le domaine applicatif. Backend local SQLite et artefacts locaux possibles; séparer la base MLflow de la base de l’application. | Évite de réimplémenter le tracking; MLflow documente le backend SQLite, et son Model Registry requiert un backend de base de données. Un tag/alias MLflow n’est pas une approbation humaine. Revalider versions, authentification, formats et exploitation avant usage. |
| Artefacts | Fichiers locaux référencés par version; manifeste de provenance avec source, date, licence, digest, code, configuration et liens de run. | Pas de dépôt de données brutes dans un dépôt Git; le digest identifie un fichier, mais ne prouve ni licence, ni provenance, ni absence de fuite. |
| Modèle de référence | Adaptateur d’inférence ONNX sur CPU pour un modèle vérifié; aucune désérialisation `pickle` dans le MVP. | Portabilité et exécution locale; inspecter l’entrée/sortie, l’origine, la version et les dépendances avant intégration. Cette recommandation n’approuve pas un modèle particulier. |
| Rapports | Markdown pour revue humaine; JSON versionné pour CLI et futurs pipelines. | Lisible et automatisable; un PDF est une évolution si un besoin institutionnel l’exige. |
| Orchestration | Script/runner local simple; pas de Kubernetes Pipelines, queue distribuée ou microservices dans le MVP. | Une tâche et un modèle ne démontrent pas un besoin de cluster ni la capacité d’opérer une plateforme distribuée. |
| Versionnement de grands datasets | Ne pas adopter DVC par défaut; réévaluer si des fichiers volumineux, des pipelines Git-natifs et un remote autorisé deviennent un besoin établi. | Évite d’introduire cache, credentials et stockage distant avant besoin et autorisation. |
| API/serving | Aucun endpoint public/continu dans le MVP. Si une API synchrone est confirmée plus tard, comparer FastAPI/BentoML/MLflow serving selon l’artefact et la cible; KServe seulement si un cluster compatible et ses owners existent. | Ces composants n’apportent pas tous les mêmes fonctions; une API n’est pas une plateforme MLOps complète. Aucune cible n’est sélectionnée. |

### 7.3 Choix d’interface Web

Le choix recommandé est une interface serveur rendue (Django) plutôt qu’un tableau de bord Streamlit orienté démonstration ou une combinaison React + API séparée. Ce choix minimise les couches à maintenir et permet de construire une vraie navigation de workflow avec formulaires, historiques et permissions. La décision ne prétend pas que Django est déjà installé ou adopté. Si l’étude des tâches réelles révèle un besoin de visualisation interactive intensive, la couche de présentation pourra être réexaminée sans changer les contrats de domaine.

### 7.4 Adaptation aux ressources

Le plan privilégie une simulation déterministe, l’inférence CPU d’un petit artefact pré-entraîné et, plus tard, des baselines tabulaires légères. Le profil matériel rapporté est un indice de planification seulement. Mesurer l’usage réel de CPU, RAM, stockage, démarrage et durée avant de promettre une capacité. **Calcul externe/GPU :** ne l’envisager que si un besoin est mesuré et si la classification des données, le transfert, le fournisseur, les coûts et les autorisations sont documentés.

---

## 8. Données et modèles de démonstration

### 8.1 Sélection de travail

| Tâche | Candidat de référence | Utilisation proposée | Limites et portes |
|---|---|---|---|
| Phishing — intégration logicielle | `pirocheto/phishing-url-detection` sur Hugging Face; fiche du modèle : LinearSVM, licence déclarée MIT, exemple d’inférence ONNX CPU. Dataset associé `pirocheto/phishing-url` : 11 430 URLs, 87 caractéristiques, licence déclarée CC BY 4.0. | Candidat pour vérifier une chaîne d’inférence hors ligne, l’enregistrement de run et la génération de rapport; pas pour valider la détection. | Modèle et scores publiés par l’auteur non vérifiés indépendamment. Dataset associé comporte des caractéristiques extraites d’URL, de pages et de services externes, et un split aléatoire; contrôler la provenance et ne pas en faire une preuve de généralisation. Pas de téléchargement dans cette phase. |
| Phishing — évaluation ultérieure | **UCI PhiUSIIL, ID 967** : fiche officielle 235 795 exemples, 54 caractéristiques, classe `1 = légitime`, `0 = phishing`, licence affichée CC BY 4.0. | Candidat public prioritaire pour un audit et une évaluation ultérieure; le champ URL pourrait alimenter un modèle prenant une URL brute, après contrôle de schéma et d’overlap. | Une analyse communautaire non vérifiée indépendamment signale un risque de fuite et d’artefact de collecte. Avant usage, auditer variables dérivées, doublons, domaines, distribution, disponibilité temporelle et découpage. N’utiliser ni les performances publiées ni les labels pour une revendication opérationnelle avant ce travail. |
| Anomalies réseau | **UCI RT-IoT2022, ID 942** : fiche 123 117 lignes, 83 caractéristiques, données IoT et attaques, licence affichée CC BY 4.0. | Candidat secondaire pour une étape de classification de flux/anomalies après le MVP phishing. | Domaine IoT spécifique; la liste de comptages par classe présentée sur la fiche ne s’accorde pas avec le total déclaré, d’après l’addition des nombres affichés. Résoudre cette incohérence sur une version autorisée avant toute évaluation. |
| Alertes — ingestion/corrélation | **AIT Alert Data Set (AIT-ADS), Zenodo** : 2 655 821 alertes synthétiques Suricata/Wazuh/AMiner; licence CC BY 4.0; archive annoncée 96,2 MB compressée. | Bon candidat pour l’ingestion de formats hétérogènes, les scénarios d’attaque et la corrélation/agrégation. | Les labels portent sur des phases d’attaque et les alertes sont synthétiques; ce ne sont pas des décisions de triage d’analystes. Examiner la taille décompressée et ne commencer que par un scénario borné. |
| Alertes — expérimentation de triage | **SALAD-SOC**, Zenodo DOI `10.5281/zenodo.18912306`: description de 2 778 424 alertes dérivées de CIC-IDS2017 et UNSW-NB15, avec décisions de triage et autres champs; CC BY 4.0 déclaré. | Candidat de recherche secondaire pour le schéma et des expériences de classement/triage de démonstration. | Construction et origine des labels à auditer; le caractère dérivé ne constitue pas une disposition d’analyste en entreprise. Environ 921 MB pour les trois CSV de train/validation/test d’après les tailles de fichiers du dépôt Zenodo. |
| Alertes — référence de terrain publiée | **Microsoft GUIDE** : collection publique d’incidents; environ 1,6 M d’alertes et 1 M d’incidents portant des labels de triage; extension 2026 de priorisation par file pour 9 980 incidents. | Benchmark scientifiquement plus proche du triage d’incidents avec labels de clients et priorités expertes, si l’unité de prédiction correspond au besoin. | Distribution par Kaggle; les Terms of Use de Kaggle consultées réservent les Services à un usage interne/personnel/non commercial et excluent le bénéfice d’un tiers sans écrit différent. Ne pas l’utiliser pour le travail de l’entreprise via Kaggle sans clarification écrite ou autre canal autorisé. Les labels sont au niveau incident/file, pas automatiquement chaque alerte. |
| Ancien jeu R5 | UCI Phishing Websites, ID 327, et son `result=-1/1`. | **Aucun nouvel usage dans V2.** Conserver uniquement son historique et la garde `RAW_CODE_ONLY` dans les sources R5. | Mapping opaque et autorisations antérieures étroites; aucune relecture d’artefacts R5 non-Markdown, aucun transfert de métrique vers V2. |

**Aucune donnée publique n’a été téléchargée, ouverte ou traitée pour cette rédaction.** Le choix public relève du travail technique du porteur : il n’est pas demandé au Directeur de fournir un dataset. Avant une phase d’utilisation, l’équipe documente la provenance, la licence, l’attribution, les termes de la plateforme, la finalité, la structure, le mapping, les doublons/fuites et les limites. Une permission interne supplémentaire n’est requise que si les règles de l’organisation ou l’activité envisagée l’exigent; l’accès à des données internes demeure bloqué jusqu’à autorisation spécifique.

### 8.2 Règles de traitement des données

1. Toujours distinguer URL, flux réseau, alerte, incident et décision d’analyste; le label doit correspondre à la même unité que la prédiction.
2. Conserver la valeur de label telle que définie par la source et une table de mapping versionnée. La classe positive doit être définie pour chaque tâche avant calcul de métriques.
3. Ne pas confondre licence affichée par un dépôt, droit des sources amont, conformité vie privée et autorisation d’utilisation par l’entreprise.
4. Pour chaque fichier futur autorisé, consigner la source/version, la date de récupération, les conditions, le schéma, l’attribution, les transformations, les exclusions et l’empreinte exacte si elle est permise.
5. Ne pas ajouter de données réelles aux fixtures de simulation; les données synthétiques doivent être indépendantes et explicitement marquées.
6. Ne pas enregistrer d’URL brute, d’alerte ou de contenu sensible dans les logs par défaut. Stocker un identifiant/référence minimisée lorsque cela suffit.

### 8.3 Méthode d’évaluation adaptée

Pour les URL, les lignes issues du même domaine/registrable domain ne doivent pas être réparties naïvement entre entraînement et test; contrôler doublons et fuite avant de fixer le split. Si des dates fiables existent, documenter aussi un holdout temporel. Toute transformation est ajustée sur l’entraînement seulement. Pour les alertes, un split conserve ensemble les entités liées; pour GUIDE, le label d’incident doit être évalué à l’unité incident et la priorisation à l’unité file/organisation. Pour les anomalies, définir « normal », les périodes, les flux et les labels avant de choisir un modèle.

---

## 9. Évaluation, métriques et critères de réussite

### 9.1 Métriques de modèle

| Tâche | Métriques candidates à publier | Unité et précautions |
|---|---|---|
| Phishing URL | Matrice de confusion; précision, rappel et F1 par classe; macro-F1; balanced accuracy; average precision/PR-AUC si scores continus; éventuellement rappel à un FPR donné après décision du métier. | URL ou domaine selon dédoublonnage et protocole. Indiquer prevalence/support, split, source, seuil et période; vérifier l’absence de fuite et l’overlap entre domaines. |
| Anomalies / flux réseau | Précision/rappel/F1 par classe d’attaque; macro-F1; balanced accuracy; PR-AUC; faux positifs par volume/temps si une unité exploitable existe; délai de détection si les horodatages sont fiables. | Flux ou fenêtre temporelle définie; la fréquence de fausses alertes peut compter plus que l’accuracy sur une classe dominante. |
| Triage d’alertes/incidents | Macro-F1 et précision/rappel par classe pour le triage; average precision si scores; Precision@K ou métrique de classement pour priorité de file; calibration si les scores probabilistes sont réellement calibrés. | Incident, alerte ou file selon le label source. Ne pas utiliser un label d’incident comme vérité terrain par alerte. |
| Plateforme MLOps | Complétude de provenance; taux de scénarios déterministes aboutis; écart de contenu Web/CLI; temps de run mesuré; taux d’exports valides; état de couverture des preuves. | Rapport de mesure comprenant définition, numérateur/dénominateur, version, fenêtre et statut. Aucun gain temporel ne peut être annoncé sans baseline du processus actuel. |
| Ressources d’exécution | Démarrage, durée, CPU, RAM et stockage observés. | Mesure sur un appareil/environnement identifié, données et charge nommées; pas de promesse avant benchmark. |

**Accuracy seule n’est jamais un critère suffisant.** Un score de classement ne fixe pas le seuil d’action. Pour sélectionner un seuil, le responsable métier devra établir le coût des faux positifs et faux négatifs, les conséquences opérationnelles, l’action humaine prévue et le contexte de population. Aucun seuil ML n’est inventé dans V2.

### 9.2 Invariants de plateforme recommandés

Ces invariants sont proposés comme critères structurels, non comme résultats constatés :

- aucune exécution n’est marquée complète si les références requises ne sont pas présentes;
- aucune transition d’usage/promotion réelle ne se produit sans autorisation vérifiable;
- simulation, inférence de référence, évaluation, staging et production sont séparés dans l’interface et les rapports;
- `AUCUNE DONNÉE`, `INCONNU`, zéro observé et erreur de mesure ne sont pas interchangeables;
- chaque rapport indique exactement ce qui a été exécuté et ce qui ne l’a pas été;
- les tests d’acceptation futurs ne marquent pas comme succès un scénario `BLOQUÉ`, `NON EXÉCUTÉ` ou `SIMULÉ` lorsque le critère attend une exécution réelle.

---

## 10. Sécurité, gouvernance et limites de données

### 10.1 Contrôles recommandés pour le MVP local

- Liaison du serveur Web à `127.0.0.1` uniquement; interdiction de l’exposition sur le réseau local/Internet dans le MVP.
- Worker sans accès réseau sortant nécessaire; aucun appel DNS/HTTP vers les URL d’entrée.
- Modèle téléchargé/vérifié séparément seulement après autorisation de phase; modèle épinglé, licence et empreinte documentées; préférence pour ONNX plutôt qu’un pickle exécutable.
- Dépendances et versions figées au moment de l’implémentation; revue de licence et d’avis de sécurité avant adoption, sans prétendre qu’un scan a été fait.
- Secrètes, tokens et données sensibles hors rapports et logs; erreurs minimisées et sûres.
- Contrôle des transitions, des modes et des droits dans le service applicatif, pas uniquement dans l’affichage Web.
- Identifiants stables de run, timestamps fiables, journalisation proportionnée et statut conservé.
- Politique de rétention, suppression et sauvegarde décidée avant d’enregistrer des données réelles; aucune suppression n’est déclarée sans preuve.

### 10.2 Passage à une équipe ou à un environnement d’entreprise

Dès que plusieurs utilisateurs, une machine partagée ou un réseau interne sont concernés, revoir l’authentification, la gestion de sessions, CSRF, rôles, séparation des tâches, secrets, journalisation, base, backups, rétention et modèle de menace. L’authentification locale de démonstration ne vaut pas SSO, RBAC d’entreprise ou validation de sécurité. Toute intégration avec EM-AUTH, EM-CYBERSENTINEL AI, EM-DEVPILOT AI ou une autre plateforme exige un besoin, un contrat, un owner et une autorisation distincts; aucune intégration n’est présumée.

---

## 11. CI/CD, déploiement, exploitation et amélioration

### 11.1 CI/CD : chemin recommandé, sous autorisation

Le CLI et les rapports sont conçus pour pouvoir être appelés par un pipeline ultérieur. Quand un dépôt de code et un runner autorisés seront identifiés :

1. **Pull request / changement de code :** lint/type-check le cas échéant, tests unitaires, tests de contrat et scénarios Web/CLI sur fixtures synthétiques; vérifier versions verrouillées et sortie de rapport.
2. **Construction :** produire un artefact/version identifié; garder modèles et gros datasets hors du dépôt de code, selon les droits et la politique approuvée.
3. **Validation data/model :** exécuter les contrôles de source, schéma, label, leakage/split et métriques seulement sur un dataset exact dont l’usage est autorisé.
4. **Gate de revue :** attacher les résultats à la version; la revue humaine décide si une version mérite un essai ultérieur.
5. **Staging éventuel :** déployer manuellement après autorisation de cible, d’identité, de fenêtre, de réseau, de critères de santé et de plan d’arrêt.
6. **Production éventuelle :** porte séparée; aucun automatisme du pipeline ne peut convertir un test ou une métrique en approbation.

Le fournisseur CI/CD, le dépôt et le runner restent à identifier par les responsables compétents. Les données publiques ou internes ne sont pas envoyées à un runner externe par défaut.

### 11.2 Déploiement contrôlé — phases futures

La progression proposée est : local hors ligne → environnement de démonstration non-production isolé → staging interne fermé si autorisé → production seulement après décision spécifique. Avant un staging, identifier version du modèle et du code, owner de cible, méthode d’accès, mode d’authentification, monitoring, health-check, capacité, logs, plan d’arrêt, restauration/rollback, rétention et critères de recette. Un déploiement sur un sous-domaine d’entreprise n’est pas présumé ou réservé par V2.

Pour un modèle servi ultérieurement, distinguer le plan de contrôle (dashboard/CLI), le processus de serving, la version des données/modèles et le mécanisme qui route le trafic. Un alias de registry n’est pas un rollback du trafic. Préférer un changement manuel et observable vers une version exacte, avec vérification de santé et possibilité documentée de revenir à la version précédente; le mécanisme précis sera choisi avec la cible réelle.

### 11.3 Surveillance et amélioration continue

La surveillance réelle n’est activée qu’après choix d’une cible et d’un owner. Elle devra distinguer :

- **santé de la plateforme :** disponibilité, erreurs, latence, débit, CPU/RAM/stockage;
- **qualité des données :** schéma, champs manquants, source, fraîcheur, distribution et drift;
- **performance ML :** précision/rappel/PR-AUC et calibration uniquement si des labels fiables deviennent disponibles;
- **utilité métier :** faux positifs/faux négatifs et charge analyste uniquement si l’action et le coût d’erreur sont définis;
- **gouvernance :** versions actives, décisions, écarts, réentraînements et dates de revue.

Un changement de distribution n’est pas automatiquement une preuve de baisse de performance. Une alerte de drift ne déclenche pas de réentraînement ou de déploiement automatique dans la portée V2. La décision de réentraîner reste humaine, versionnée et précédée d’une nouvelle évaluation.

---

## 12. Étapes et portes de décision

Aucune durée, date de livraison ou enveloppe financière n’est fixée faute de base vérifiée.

| Phase | Travail recommandé | Porte de sortie observable | À ne pas revendiquer |
|---|---|---|---|
| **0 — Décision de besoin** | Valider le problème, la valeur, les bénéficiaires et le périmètre V2. | Décision datée sur la version exacte; prochaine phase explicitement autorisée ou refusée. | Aucune approbation implicite par lecture du document. |
| **1 — Conception détaillée et préparation** | Verrouiller les contrats de domaine, écrans, CLI, états, manifeste, dépendances et plan de tests; confirmer l’environnement local. | Spécifications versionnées; règles de données, d’accès, d’arrêt et de preuve documentées. | Aucun code ou test produit exécuté par cette phase documentaire. |
| **2 — MVP logiciel synthétique** | Construire le dashboard, la CLI et un runner; exécuter une simulation reproductible sur fixtures indépendantes et vérifier erreurs/blocages. | Scénarios déterministes de la section 13 passent dans l’environnement approuvé; rapports générés; Web/CLI en parité. | Aucun résultat ML ou gain opérationnel. |
| **3 — Inférence de référence phishing** | Vérifier un modèle ONNX pré-entraîné épinglé; lancer l’inférence locale sur entrées publiques/synthétiques autorisées, sans réseau. | Signature d’entrée/sortie, provenance et exécution tracées; limitations affichées; aucune performance présentée comme validée. | Aucune généralisation, exactitude métier ou capacité de production. |
| **4 — Évaluation et baselines** | Auditer le dataset public retenu; définir split/groupes; comparer le modèle et une baseline légère; entraîner si l’usage et le protocole sont autorisés. | Rapport avec labels, supports, métriques, split, fuite/duplications, incertitude et review humaine. | Aucun seuil de production sans décision métier. |
| **5 — Extension anomalies/alertes** | Étudier RT-IoT2022 et les datasets d’alertes; choisir la tâche et l’unité du label; construire un adaptateur à la fois. | Qualité, droits, schéma et utilité de chaque dataset documentés; benchmark préenregistré et autorisé. | Aucune confusion entre intrusion, anomalie, incident et disposition analyste. |
| **6 — CI/CD et staging interne** | Relier un dépôt/runner approuvés; exécuter pipeline sur fixtures et artefacts autorisés; préparer un staging fermé. | Tests du service réel, identité, garde-fous, health-check, retour arrière et revue validés sur cible autorisée. | Aucun sous-domaine ou déploiement d’entreprise sans autorisation distincte. |
| **7 — Production et amélioration** | N’envisager un service continu que si le besoin, le budget, l’owner, le support et le modèle de risque le justifient. | Recette signée, monitoring, runbooks, backup/restore, incident, rétention et critères de promotion définis. | Aucun SLA, bénéfice ou disponibilité promis avant mesure/accord. |

### 12.1 Déclencheur de calcul externe

Le développement démarre localement selon le profil réellement disponible. Le calcul externe n’est proposé que si des mesures reproductibles montrent une contrainte de temps, mémoire, CPU/GPU, stockage ou débit incompatible avec le besoin approuvé, et après analyse du transfert des données, du lieu de traitement, des conditions fournisseur, des coûts, de l’identité et de la sortie/effacement. Aucun provider n’est proposé comme choix actuel.

---

## 13. Plan de vérification et recette proposée

Les cas ci-dessous sont des **tests futurs à concevoir/exécuter après autorisation**, non des tests effectués. Ils s’ajoutent à la stratégie R14 sans modifier les statuts ou les préconditions de ses cas.

| ID futur | Scénario de vérification | Résultat attendu |
|---|---|---|
| **V2-AT-01 — État vide** | Ouvrir le dashboard sans run ni mesure. | Le produit affiche « aucun run / aucune donnée dans ce périmètre », pas un zéro ou un état sain. |
| **V2-AT-02 — Simulation de bout en bout** | Lancer une fixture synthétique autorisée via le Web puis via la CLI. | Runner exécuté, ID et états observés, rapport Markdown/JSON créés; même sémantique dans les deux interfaces; mode `SIMULATION`. |
| **V2-AT-03 — Référence manquante** | Préparer une demande sans version/source/autorisation requise. | État `BLOQUÉ`; aucune inference, training, métrique ou artefact fictif généré. |
| **V2-AT-04 — Donnée non conforme** | Utiliser une fixture de schéma invalide dans un scénario de test autorisé. | Validation échoue avec erreur sûre; aucun run n’est marqué réussi. |
| **V2-AT-05 — Parité de rapport** | Générer le même rapport via Web et CLI. | Champs obligatoires, valeurs et version de schéma identiques; seules les métadonnées de présentation peuvent différer. |
| **V2-AT-06 — Inférence ONNX offline** | Charger un modèle exact après revue, sur chaînes de test autorisées, avec sortie réseau désactivée. | Signature/format vérifiés, score enregistré avec son interprétation/source, aucune requête DNS/HTTP; statut d’inférence de référence. |
| **V2-AT-07 — Aucune formation dans MVP** | Inspecter les actions accessibles et le pipeline de démonstration. | Aucun entraînement n’est lancé ou présenté; capacité absente/désactivée tant que la phase n’est pas autorisée. |
| **V2-AT-08 — Provenance obligatoire** | Tenter de marquer un run complet en omettant un lien/version/mode requis. | Le run reste incomplet/bloqué; le système indique le champ absent. |
| **V2-AT-09 — Métriques et labels** | Générer un rapport d’évaluation autorisée avec labels connus. | Métriques par classe, supports, matrice, split, classe positive, seuil et limites visibles; accuracy seule rejetée comme preuve. |
| **V2-AT-10 — Revue sans auto-promotion** | Présenter un score élevé ou un alias `approved` sans décision habilitée. | Aucun statut d’approbation ou déploiement ne change automatiquement. |
| **V2-AT-11 — Localité et confidentialité** | Vérifier binding réseau, accès sortant, logs et rapport sur les fixtures. | Binding boucle locale; aucune visite d’URL; pas de secret ou de payload brut dans les logs de test. |
| **V2-AT-12 — UX/accessibilité** | Parcourir les tâches approuvées au clavier et vérifier libellés, focus, états et erreurs. | Aucun état dépend de la couleur seule; défauts et critères appliqués sont consignés. Aucun claim WCAG global sans portée d’audit. |
| **V2-AT-13 — Mesure des ressources** | Chronométrer les scénarios sur appareil/environnement identifié. | Durée, CPU/RAM et version consignés; aucune cible de performance n’est inférée si elle n’a pas été approuvée. |
| **V2-AT-14 — Staging futur** | Test uniquement après mandat distinct, sur une cible de non-production nommée. | Health-check, version active, arrêt et retour observés selon le runbook; sinon le cas demeure bloqué/non exécuté. |

**Conditions de recette produit futures :** version du code et du cahier connue; autorisation de phase; critères approuvés; environnement, dataset, modèle et target exacts; prérequis de sécurité; owner/opérateur; preuve datée; traitement explicite des écarts. Toute acceptation distingue la réussite technique, la qualité ML, la valeur métier et la sécurité/aptitude de déploiement.

---

## 14. Arbitrages réellement réservés au Directeur

Les choix de framework, tracker, modèle public, protocole d’évaluation, métriques candidates et outils de reporting sont des recommandations techniques de l’équipe; ils ne sont pas renvoyés au Directeur comme une liste de choix à instruire. Les décisions ci-dessous sont celles qui engagent le besoin, le mandat, la valeur ou les ressources de l’organisation.

| Arbitrage / autorisation | Recommandation V2 | Décision attendue du Directeur |
|---|---|---|
| **D-01 — Besoin et valeur** | Confirmer qu’un workflow MLOps cyber est bien le problème à traiter; conserver phishing comme premier vertical et anomalies/alertes en étapes suivantes. | Approuver, corriger ou arrêter la direction; indiquer la valeur attendue et les bénéficiaires à confirmer. |
| **D-02 — Baseline V2** | Valider le périmètre Web + CLI local et les exigences candidates V2; renvoyer seulement les exceptions qui nécessitent un arbitrage. | Approuver cette version, demander des corrections ou refuser; confirmer les priorités métier, non les outils. |
| **D-03 — GO de la prochaine phase** | Autoriser séparément la conception détaillée puis, si souhaité, le code et les tests de simulation locale sur fixtures synthétiques. | Définir les actes permis, l’environnement, l’opérateur et les limites; sans GO écrit, le travail reste documentaire. |
| **D-04 — Ressources organisationnelles** | Aucune demande au Directeur pour fournir un dataset public; le porteur source et compare les candidats publics selon la procédure. | Désigner, seulement si une phase le requiert, les personnes habilitées pour données internes, identité, systèmes, sécurité, exploitation ou recette. |
| **D-05 — Données/systèmes internes** | Hors MVP; aucune intégration interne présumée. | Autoriser ou refuser, par cible et finalité, tout accès à des données ou systèmes d’entreprise, toute intégration ou tout transfert. Les autorisations d’autres propriétaires restent requises lorsqu’applicables. |
| **D-06 — Environnement de déploiement** | Local seulement au MVP; staging/production conditionnels à une justification et à un propriétaire. | Décider ultérieurement si un sous-domaine, service interne, staging ou production est requis; approuver le mandat sans être invité à sélectionner le mécanisme technique. |
| **D-07 — Dépense/calcul externe** | Aucun cloud/GPU/achat avant un besoin mesuré; privilégier l’exécution locale tant qu’elle suffit. | Autoriser un budget ou un fournisseur seulement si la mesure, la localisation, les conditions et le plan de sortie l’exigent. |

**Fourniture de données :** V2 ne demande pas au Directeur de transmettre ou de rechercher les données publiques. Le porteur prépare le dossier public. L’utilisation effective est cependant soumise aux licences/conditions, à la vérification de la qualité et aux règles internes applicables; les données internes nécessitent une autorisation spécifique.

---

## 15. Traçabilité des 25 exigences R15

La disposition ci-dessous est une **proposition V2**. Elle ne retire ni ne réécrit aucune ligne source; l’approbation de la baseline reste réservée au Directeur et aux autorités compétentes. Le statut de chaque exigence R15 reste `candidate / non approuvé` jusqu’à une décision enregistrée.

| R15 | Traitement proposé dans V2 | Renvoi principal | Statut R15 conservé |
|---|---|---|---|
| `R15-REQ-001` | Conserver l’identifiant, la preuve, l’owner à désigner et le contrôle de changement dans les documents et le catalogue. | §§2, 5, 14 | Candidate |
| `R15-REQ-002` | Décrire le besoin et mesurer la valeur seulement après confirmation d’une baseline. | §3, §9 | Candidate |
| `R15-REQ-003` | Vérifier source/droits/finalité pour toute donnée exacte; privilégier des sources publiques sans demander de dataset au Directeur. | §8, §10, §14 | Candidate |
| `R15-REQ-004` | Maintenir `RAW_CODE_ONLY` et l’opacité `-1/1` dans R5; V2 utilise des sources nouvelles sans transférer de sémantique R5. | §§2, 8 | Candidate |
| `R15-REQ-005` | Auditer doublons/fuite/overlap et approuver split avant une évaluation réelle. | §§8, 9, 13 | Candidate |
| `R15-REQ-006` | Choisir seuils après mapping, coût des erreurs, population et méthode; aucun seuil ML inventé. | §9 | Candidate |
| `R15-REQ-007` | Relier source, code, config, runtime, run, métriques, artefact et décision. | §§5, 7, 13 | Candidate |
| `R15-REQ-008` | Versionner les références, paramètres et environnement; distinguer reproductibilité d’une simple empreinte. | §§7, 13 | Candidate |
| `R15-REQ-009` | Décision humaine explicite liée à l’usage et à la version; pas d’alias/tag auto-approuvant. | §§5, 10, 11 | Candidate |
| `R15-REQ-010` | Garder document, simulation, inférence, évaluation, non-production et production distincts. | §§6, 12, 13 | Candidate |
| `R15-REQ-011` | Aucune API distante au MVP; futur contrat/version seulement si une intégration est autorisée. | §§5, 7, 11 | Candidate |
| `R15-REQ-012` | Localité stricte et contrôle d’accès; identité/SSO/RBAC d’entreprise restent une porte future. | §§7, 10 | Candidate |
| `R15-REQ-013` | Sémantique explicite des états et des mesures absentes, inconnues, nulles, périmées ou simulées. | §§5, 6, 9 | Candidate |
| `R15-REQ-014` | Aucun test de sécurité/intrusif sans mandat écrit; contrôles locaux à concevoir avant test. | §10, §13 | Candidate |
| `R15-REQ-015` | Épingler dépendances/artefacts et faire une revue de supply chain avant adoption; aucun scan effectué. | §§7, 10 | Candidate |
| `R15-REQ-016` | Health-check, arrêt et rollback uniquement dans une cible non-production ultérieure autorisée. | §§11, 12, 13 | Candidate |
| `R15-REQ-017` | Rétention, backup, restauration et RPO/RTO différés jusqu’à un stockage et un owner identifiés. | §§7, 10, 11 | Candidate |
| `R15-REQ-018` | États lisibles, clavier, focus et erreurs; cible normative/juridiction à confirmer avant claim de conformité. | §§5, 6, 13 | Candidate |
| `R15-REQ-019` | Confirmer tâches et utilisateurs avec l’autorité; aucune recherche utilisateur réalisée. | §§3, 14 | Candidate |
| `R15-REQ-020` | Rapports liés aux runs, modes, versions, méthode et emplacement de preuve autorisés. | §§5, 7, 13 | Candidate |
| `R15-REQ-021` | Recette par critères approuvés, preuves datées et signataire habilité; tests non exécutés restent tels. | §§13, 14 | Candidate |
| `R15-REQ-022` | Local-first; aucun budget/provider; réexaminer après mesure d’un besoin externe. | §§7, 12, 14 | Candidate |
| `R15-REQ-023` | Sources dynamiques datées et revalidées avant implémentation/achat. | §§2, 17 | Candidate |
| `R15-REQ-024` | Versionner décisions, changements, motifs et références; ne supprimer aucun historique. | §§2, 14, 15 | Candidate |
| `R15-REQ-025` | Aucune mise en œuvre, lecture d’artefact R5 interdit, données internes, transfert, scan ou déploiement n’est autorisé par V2 seul. | §§2, 4, 10, 14 | Candidate |

---

## 16. Glossaire

| Terme | Définition utilisée ici |
|---|---|
| **MLOps** | Pratiques et composants qui relient préparation des données, expérimentation, évaluation, versionnement, revue, mise en service, surveillance et amélioration des modèles. |
| **Run** | Exécution identifiée d’un workflow avec ses entrées, paramètres, environnement, sorties et statut. |
| **Dataset** | Collection de données définie par une source/version, une structure, une unité d’observation et des labels éventuels. |
| **Modèle de référence pré-entraîné** | Modèle existant utilisé pour vérifier l’intégration d’inférence; ce n’est pas un modèle validé par l’organisation. |
| **ONNX** | Format portable de représentation de modèle; sa présence ne prouve ni l’innocuité, ni la provenance, ni la validité d’un artefact. |
| **Simulation** | Exécution du logiciel sur données/modèles synthétiques ou comportement simulé; elle ne prouve pas la performance ML sur des observations réelles. |
| **Triage d’alertes** | Priorisation ou classification d’alertes/incidents pour l’attention humaine; l’unité du label doit être explicite. |
| **Staging** | Environnement pré-production contrôlé; aucun environnement ou service de cette nature n’est actuellement confirmé. |
| **CI/CD** | Vérifications et livraison automatisées de code/modèles, avec portes de validation et d’autorisation. |
| **Dérive (drift)** | Changement observable de distribution des données ou des prédictions; ce n’est pas automatiquement une dégradation de performance. |

---

## 17. Sources et documents de référence

### 17.1 Documents du projet examinés

- `Blueprint/ROADMAP/EM_MLOPS_DEPLOY_AUDIT_RECONSTRUCTION/CAHIER_DES_CHARGES_EM_MLOPS_DEPLOY_V0.1.md` et `.docx` — proposition antérieure, conservée sans remplacement.
- `Blueprint/ROADMAP/EM_MLOPS_DEPLOY_AUDIT_RECONSTRUCTION/RAPPORT_AUDIT_COMPARATIF_EM_MLOPS_DEPLOY.md` — constats documentaires et comparaisons.
- `Blueprint/04_PRODUIT_ET_SPECIFICATIONS/R3_CHOIX_CAS_USAGE_DEMO.md` et `R3_OBJECTIFS_ET_KPI.md` — phishing, anomalies/alertes, objectif de traçabilité et métriques candidates.
- `Blueprint/02_RECHERCHE_ET_SOURCES/R4_ETAT_DE_L_ART_MLOPS.md` et `R4_MATRICE_OPTIONS_MLOPS.md` — comparaison build/buy/hybrid, MLflow, KFP, FastAPI et BentoML.
- `Blueprint/05_ML_TRACKING_ET_ARTEFACTS/R6_COMPARAISON_OUTILS_TRACKING.md` — manifeste, MLflow et DVC.
- `Blueprint/06_DEPLOIEMENT_ET_OBSERVABILITE/R7_RECHERCHE_CANDIDATS_TECHNIQUES.md` — serving, API, health-check, canary et rollback.
- `Blueprint/10_SYNTHESE_ET_TRACABILITE/R15_EXIGENCES_CONSOLIDEES.md` et `R15_MATRICE_TRACABILITE.md` — 25 exigences candidates et limites de statut.
- `Blueprint/11_CAHIER_DES_CHARGES/R16_PRD_EM_MLOPS_DEPLOY.md`, `R16_DECISIONS_ET_PORTES.md`, `R16_ARCHITECTURE_BACKEND.md`, `R16_SPECIFICATION_UX_UI.md` — recommandations antérieures, non approuvées.
- `Blueprint/13_DATASETS_ET_RESULTATS/R5_STRATEGIE_DATASET_DEMO.md`, `R5_PROVENANCE_DONNEES.md` et `R5_AUDIT_CSV_UCI_327.md` — garde-fous et portée R5; aucun artefact R5 non-Markdown n’a été ouvert.
- `Blueprint/09_UX_TESTS_ET_QUALITE/R14_STRATEGIE_TESTS_ET_RECETTE.md` et `R14_MATRICE_PREUVES_DEMO.md` — tests futurs; aucun statut produit R14 n’est modifié.

### 17.2 Sources publiques consultées le 1er novembre 2026

- **UCI PhiUSIIL Phishing URL Dataset, ID 967** — [fiche UCI](https://archive.ics.uci.edu/dataset/967/phiusiil+phishing+url+dataset): instances, variables, labels et licence affichée CC BY 4.0.
- **UCI RT-IoT2022, ID 942** — [fiche UCI](https://archive.ics.uci.edu/dataset/942/rt-iot2022): tâche, taille, caractéristiques, classes listées et licence affichée CC BY 4.0.
- **Modèle pré-entraîné phishing** — [fiche `pirocheto/phishing-url-detection`](https://huggingface.co/pirocheto/phishing-url-detection): LinearSVM, licence déclarée MIT et exemple de chargement ONNX sur CPU. Les scores annoncés par l’auteur ne sont pas repris comme résultats validés.
- **Dataset associé au modèle** — [fiche `pirocheto/phishing-url`](https://huggingface.co/datasets/pirocheto/phishing-url): 11 430 lignes déclarées, 87 caractéristiques, split aléatoire et licence déclarée CC BY 4.0.
- **Signalement communautaire de fuite PhiUSIIL** — [dépôt GitHub `Yoyagm/phishing-url-detector`](https://github.com/Yoyagm/phishing-url-detector): hypothèse d’audit publiée par un tiers, non évaluée indépendamment dans ce travail.
- **AIT Alert Data Set** — [Zenodo, record 8263181](https://zenodo.org/records/8263181): alertes synthétiques, sources IDS, labels par phase, taille de l’archive et licence CC BY 4.0.
- **SALAD-SOC** — [Zenodo, DOI 10.5281/zenodo.18912306](https://zenodo.org/records/18912306): jeu SOC dérivé, description, fichiers et licence CC BY 4.0 déclarée; méthode des labels à auditer.
- **Microsoft GUIDE** — [article arXiv](https://arxiv.org/html/2407.09017v2) et [fiche Kaggle](https://www.kaggle.com/datasets/Microsoft/microsoft-security-incident-prediction): unités données et labels. Les [Terms of Use Kaggle](https://www.kaggle.com/terms) consultées indiquent une restriction d’usage des Services; toute utilisation pour le projet d’entreprise nécessite une clarification appropriée.
- **Phishing Websites, dataset UCI 327 historique** — [fiche UCI](https://archive.ics.uci.edu/dataset/327/phishing+websites); référence documentaire seulement; son mapping `result=-1/1` reste interdit d’interprétation dans R5.
- **Django — versions et support** — [page officielle de téléchargement](https://www.djangoproject.com/download/): comparaison des branches et support affiché à la date de consultation.
- **MLflow — backend store** — [documentation officielle](https://mlflow.org/docs/latest/self-hosting/architecture/backend-store/): support des bases relationnelles, SQLite par défaut et exigence de backend DB pour le Model Registry.
- **Scikit-learn — métriques** — [documentation officielle d’évaluation](https://scikit-learn.org/stable/modules/model_evaluation.html): choix des scores selon la tâche et séparation entre prédiction et décision.
- **UNSW-NB15 et CIC-IDS2017** — [UNSW Research](https://research.unsw.edu.au/projects/unsw-nb15-dataset) et [Canadian Institute for Cybersecurity](https://www.unb.ca/cic/datasets/ids-2017.html): options comparatives; conditions d’usage commercial et licence à vérifier avant usage.

Les pages web et conditions de service évoluent; elles doivent être revalidées à la phase d’implémentation. Cette bibliographie n’affirme ni revue exhaustive, ni conseil juridique, ni audit de sécurité, ni téléchargement des jeux.

---

## Conclusion

La recommandation V2 est de construire, **après approbation et autorisation de phase**, un dashboard Web local et une CLI reposant sur les mêmes services, puis d’en vérifier le comportement par une simulation logicielle réelle sur des fixtures synthétiques. La prochaine preuve ML est une inférence locale avec un modèle pré-entraîné vérifié; l’entraînement et l’évaluation de performance viennent seulement après.

Le premier cas reste le phishing; les anomalies réseau et le triage d’alertes sont des extensions ordonnées par leur besoin et la qualité des labels, pas des promesses du MVP. Aucun score, threshold, gain, capacité matérielle, budget, modèle d’entreprise, dataset opérationnel ou déploiement n’est déclaré établi.

**Décision attendue du Directeur :** confirmer le besoin et le périmètre, accepter/modifier/refuser ce cahier et autoriser explicitement la prochaine phase. Toutes les autres options sont proposées et justifiées dans le document; aucune autorisation d’exécution ne se déduit de sa seule présence.
