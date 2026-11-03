# CAHIER DES CHARGES
## EM MLOps Deploy
### Plateforme locale de gestion du cycle de vie des modèles de cybersécurité

**Organisation :** EM Consulting Bénin  
**Version :** 3.0 — version refondue  
**Date :** 1er novembre 2026  
**Auteur et porteur :** Aniambossou Stane — stagiaire / porteur du projet  
**Destinataire :** Direction d’EM Consulting Bénin  
**Statut :** cadrage fonctionnel et technique du projet

> **Objet du document.** Présenter le contexte, les objectifs, la solution, le périmètre, les outils, la méthode, le calendrier estimatif et les critères de réussite du projet. Cette version décrit une cible et un plan de réalisation; elle ne présente pas de logiciel déjà livré, de tests produit exécutés ni de performance mesurée. Les estimations sont indicatives et ne constituent pas des dates de livraison.

---

## Sommaire

- Résumé exécutif
- 1. Présentation générale
- 2. Contexte et problématique
- 3. Objectifs et résultats attendus
- 4. Solution envisagée
- 5. Périmètre du projet
- 6. Acteurs et responsabilités
- 7. Outils techniques et méthodologiques
- 8. Architecture et fonctionnement
- 9. Exigences fonctionnelles et qualités attendues
- 10. Données et stratégie d’évaluation
- 11. Démarche de développement
- 12. Planning estimatif
- 13. Livrables
- 14. Critères de réussite et d’évaluation
- 15. Contraintes et risques
- 16. Conclusion
- Glossaire
- Bibliographie

---

## Résumé exécutif

EM MLOps Deploy vise à concevoir puis réaliser une plateforme légère qui relie les principales étapes du cycle de vie d’un modèle de cybersécurité : référencement des données et modèles, exécution reproductible, évaluation, traçabilité, revue humaine et préparation d’un déploiement contrôlé.

Le premier incrément comprend une application Web locale et une CLI qui partagent les mêmes services métier. Le travail commence par un socle fonctionnel et une simulation logicielle réellement exécutable sur des fixtures synthétiques. Après cette preuve, le parcours intègre un modèle de référence hors ligne et une évaluation documentaire puis expérimentale sur des données publiques convenablement auditées. L’entraînement d’une baseline et l’amélioration des modèles viennent ensuite. Les anomalies et les alertes sont des extensions distinctes; la CI/CD et le staging contrôlé interviennent lorsque le dépôt, l’environnement et les responsabilités techniques sont établis.

Le projet privilégie un développement local, des formats ouverts, des versions traçables et une revue humaine. Le périmètre initial n’utilise pas de données internes et ne comporte ni collecte d’URL en direct, ni endpoint exposé au public, ni mise en production. Aucune donnée n’a été téléchargée ou traitée pour cette rédaction; aucun test produit R14 n’est déclaré exécuté.

## 1. Présentation générale

### 1.1 Identification

| Élément | Description |
|---|---|
| Intitulé | EM MLOps Deploy — plateforme locale de cycle de vie de modèles cyber |
| Organisation | EM Consulting Bénin |
| Porteur documentaire et technique | Aniambossou Stane, stagiaire / porteur de projet |
| Commanditaire et superviseur | Directeur d’EM Consulting Bénin |
| Domaine | Machine learning appliqué à la cybersécurité et pratiques MLOps |
| Résultat visé | Un démonstrateur local traçable, extensible par tâche et conçu pour progresser vers un déploiement contrôlé |

### 1.2 Objet et portée du cahier

Le présent cahier fixe le besoin de projet, la solution cible, les fonctions attendues, les choix techniques, les étapes de réalisation, les livrables et les critères de réussite. Il constitue le référentiel de conception pour EM MLOps Deploy. Il ne remplace pas les documents historiques V0.1, V2, R3, R14 ou R16, et ne leur attribue pas rétroactivement un statut d’approbation.

## 2. Contexte et problématique

### 2.1 Contexte du projet

Le brief du projet mentionne l’industrialisation du cycle de vie de modèles orientés cybersécurité et cite trois familles de tâches : classification de phishing, détection d’anomalies et classification ou triage d’alertes. Les travaux R3 ont retenu le phishing comme premier cas de démonstration documentaire, les autres familles étant plus tardives en raison de la définition des événements, de l’unité des labels et de la qualité des données nécessaires.

Les documents disponibles ne décrivent pas un processus interne observé, une défaillance d’exploitation, un utilisateur final rencontré ni une mesure de valeur actuelle. Le projet est donc cadré comme une réalisation technique et une démonstration de méthode; il ne prétend pas corriger une insuffisance déjà constatée dans l’entreprise.

### 2.2 Problématique

**Comment réaliser un socle MLOps qui rende vérifiable le parcours d’un modèle de cybersécurité — références, versions, exécution, évaluation, revue et préparation au déploiement — tout en distinguant clairement le fonctionnement du logiciel, la qualité prédictive et l’aptitude à un usage opérationnel ?**

Le défi principal est de construire une chaîne cohérente et reproductible sans commencer par un entraînement important ou un déploiement. Une simulation crédible doit exécuter le véritable chemin logiciel sur des fixtures synthétiques; elle ne doit jamais être présentée comme un résultat de modèle. Les expériences ML doivent ensuite être appuyées par une provenance publique documentée, un protocole de séparation des données adapté et des métriques interprétables.

### 2.3 Enjeux

- Relier chaque exécution aux versions exactes des entrées, du code, de la configuration, de l’environnement et du modèle.
- Rendre les résultats et leurs limites compréhensibles depuis le Web comme depuis la CLI.
- Éviter les résultats trompeurs dus aux doublons, aux fuites de données, à une unité de label mal définie ou à l’emploi de l’accuracy seule.
- Développer d’abord en local et ne mobiliser des ressources externes qu’après mesure d’un besoin concret.
- Séparer le cycle expérimental d’une approbation humaine, d’une mise en service et de la production.

## 3. Objectifs et résultats attendus

| ID | Objectif | Résultat attendu | Critère de cadrage |
|---|---|---|---|
| O1 | Assurer la traçabilité d’un run | Chaque run relie tâche, données, modèle, code, configuration, environnement, mode, mesures, artefacts et rapport. | Un run ne peut être marqué complet si une référence obligatoire manque; les références manquantes restent visibles. |
| O2 | Démontrer le fonctionnement de la plateforme | Les parcours nominaux, bloqués et en erreur s’exécutent réellement sur des fixtures synthétiques. | Les scénarios d’acceptation définis pour le socle produisent les états et rapports attendus; la simulation reste identifiée comme telle. |
| O3 | Évaluer un premier cas de cybersécurité | Le premier cas quantitatif porte sur la classification de phishing à partir d’une source publique auditée. | Le rapport présente le protocole, les supports, les métriques par classe, les limites et la provenance; aucun score préexistant n’est repris comme résultat du projet. |
| O4 | Préparer l’amélioration des modèles | Après l’évaluation de référence, entraîner une baseline simple et reproductible puis comparer les résultats sur un protocole versionné. | Le modèle et les données utilisés sont identifiés; entraînement, validation et test sont séparés; aucune cible de performance arbitraire n’est imposée. |
| O5 | Préparer les extensions cyber | Étendre le socle aux anomalies puis aux alertes en respectant l’unité de chaque observation et de chaque label. | Chaque extension possède un jeu de données audité, un protocole, des métriques pertinentes et un rapport distincts. |
| O6 | Préparer une livraison contrôlée | Ajouter des vérifications CI puis un staging non-production, avec revue et retour de version documentés. | Aucune promotion n’est automatique; l’environnement et le fonctionnement sont contrôlés avant une mise en service ultérieure. |

## 4. Solution envisagée

La solution est une application de workflow MLOps locale composée de quatre éléments complémentaires :

1. **Un dashboard Web métier** pour consulter le catalogue, les runs, les évaluations, les statuts et les rapports, et pour démarrer les opérations autorisées du parcours local.
2. **Une CLI** pour reproduire les mêmes opérations, automatiser les tâches locales et exporter des rapports exploitables.
3. **Un noyau applicatif partagé** qui porte les règles, les transitions d’état, les références et la production des rapports. Le Web et la CLI ne dupliquent pas la logique métier.
4. **Un suivi d’expériences et un runner local** qui enregistrent les paramètres et mesures réels, exécutent d’abord les simulations, puis les expériences ML prévues.

Le premier incrément concentre l’effort sur une tâche de phishing. Le socle est conçu de manière modulaire afin d’ajouter ensuite les anomalies et les alertes sans transformer le MVP en plateforme distribuée. Les résultats du modèle restent distincts d’une décision de revue ou d’une action de déploiement.

## 5. Périmètre du projet

### 5.1 Socle initial — MVP local

- Dashboard Web local et CLI cohérents, servis par les mêmes services applicatifs.
- Catalogue de métadonnées de datasets, modèles, versions et artefacts : source, licence déclarée, date, schéma connu, usage prévu et limites.
- Création et consultation de runs avec identifiant stable, configuration, statut, mode et références.
- Simulation logicielle reproductible sur fixtures synthétiques indépendantes de toute donnée réelle.
- Génération de rapports Markdown et JSON; les valeurs absentes, inconnues, simulées, en erreur ou égales à zéro sont distinguées.
- Inférence de référence hors ligne sur un artefact public exact après vérification de sa provenance, de son format et de sa compatibilité.
- Évaluation de référence sur un jeu public approprié, puis préparation d’une baseline entraînée dans une étape ultérieure.
- Revue humaine d’une version exacte; aucune promotion ou action de cybersécurité automatique.

### 5.2 Extensions prévues après le socle

- Entraînement et amélioration d’une baseline de phishing après l’évaluation initiale et l’audit du jeu de données.
- Adaptateur et protocole dédiés aux anomalies réseau.
- Adaptateur de traitement d’alertes, puis expérimentation de triage si les labels correspondent réellement à la tâche.
- CI sur dépôt et runner adaptés; packaging, tests automatiques, revue humaine et déploiement contrôlé en staging non-production.
- Surveillance et réévaluation périodique si une cible est ultérieurement exploitée.

### 5.3 Hors périmètre du MVP

- Données clients ou internes, alertes SOC réelles, journaux de production ou données personnelles.
- Collecte en direct, ouverture d’URL, résolution DNS ou requêtes HTTP vers les entrées de test.
- Entraînement conséquent, fine-tuning intensif, recherche hyperparamétrique lourde ou réentraînement automatique.
- API publique, exposition sur le réseau de l’entreprise, service d’inférence continu, multi-tenant ou intégration à une plateforme interne.
- Kubernetes, orchestration distribuée, fournisseur cloud, GPU ou stockage externe avant qu’un besoin mesuré le justifie.
- Production, blocage automatique d’URL, réponse à incident ou action sur un utilisateur ou un système.

## 6. Acteurs et responsabilités

Les sources du projet établissent deux rôles dans l’équipe actuelle. Les profils d’utilisateurs ci-dessous décrivent des bénéficiaires visés par la solution; ils ne correspondent pas à des personnes interrogées ou à des postes internes confirmés.

| Rôle | Statut documentaire | Responsabilités dans le projet |
|---|---|---|
| Directeur d’EM Consulting Bénin | Rôle documenté : commanditaire, superviseur et référent métier/technique/ML. | Communique l’orientation générale, suit l’avancement, examine les livrables, fixe les priorités du projet et statue sur les accès à des données ou environnements internes lorsque cela devient nécessaire. Il n’est pas chargé de sélectionner les bibliothèques ou de concevoir la solution technique à la place du porteur. |
| Stagiaire / porteur — Aniambossou Stane | Rôle documenté : auteur et responsable du travail préparatoire. | Conçoit la solution, réalise les recherches documentaires, développe les composants prévus, prépare et exécute les tests du produit dans le périmètre de travail, documente les résultats et tient les versions à jour. |
| Utilisateurs visés : praticiens ML/MLOps et spécialistes cyber | Bénéficiaires fonctionnels envisagés; titulaires non identifiés. | Préparer, suivre ou examiner un run et comprendre le rapport d’évaluation. Ces profils guident l’ergonomie; leur usage réel n’a pas encore fait l’objet d’une étude utilisateur. |
| Responsables futurs des données, de l’infrastructure et de l’exploitation | Fonctions dont les titulaires et l’organisation ne sont pas documentés. | À mobiliser si une étape ultérieure implique des données internes, un système partagé, un staging, une identité d’entreprise ou une exploitation continue. Aucun nom ni mandat n’est attribué dans ce cahier. |

## 7. Outils techniques et méthodologiques

### 7.1 Outils retenus pour la cible de conception

| Outil | Usage prévu | Justification et limite |
|---|---|---|
| Python 3.11 | Langage des services métier, du runner, de la CLI et du traitement ML. | Écosystème adapté aux workflows ML et à l’intégration de bibliothèques; version exacte et correctifs figés au démarrage technique après vérification de compatibilité. |
| Django 5.2 LTS | Dashboard Web rendu côté serveur, formulaires et vues de suivi. | Fournit un socle cohérent pour une interface de workflow locale sans introduire une application monopage séparée. L’interface métier sera développée; l’administration générique ne la remplace pas. |
| SQLite | Persistance locale des métadonnées de l’application et backend local distinct pour MLflow. | Proportionné à un premier démonstrateur mono-utilisateur et sans service de base de données externe. Une base partagée ou multi-utilisateur nécessiterait une évolution de conception. |
| MLflow OSS | Suivi des expériences : paramètres, métriques, références et artefacts. | Réutilise un tracker existant plutôt que de reconstruire la gestion technique des runs. Les décisions métier restent dans l’application; un tag MLflow n’est pas une approbation humaine. |
| scikit-learn | Prétraitement, baseline supervisée, calcul des métriques et contrôles de validation. | Convient à un premier modèle tabulaire CPU et rend le protocole reproductible. Le modèle exact dépendra du schéma audité; une régression logistique constitue la baseline initiale prévue. |
| ONNX Runtime CPU | Inférence hors ligne d’un modèle public de référence au format ONNX. | Permet de tester le chemin d’inférence sans serveur continu. Le modèle exact et ses entrées/sorties seront vérifiés avant intégration; aucun format sérialisé non vérifié n’est chargé. |
| `argparse` et Markdown/JSON | Commandes CLI et rapports respectivement lisibles et automatisables. | `argparse` appartient à la bibliothèque standard de Python; les mêmes services applicatifs sont appelés par la CLI et le Web. |
| Git et pytest | Versionnement du code et tests automatisés. | Git conserve l’historique du code et des spécifications; les datasets et artefacts volumineux ne sont pas placés dans le dépôt. pytest exécutera les cas unitaires et d’intégration prévus. |

Les versions et dépendances seront verrouillées au début de la réalisation et les licences revues sur les versions effectivement utilisées. Leur mention décrit la cible de conception; elle ne signifie pas qu’un outil est déjà installé ou que le produit existe.

### 7.2 Méthodes de travail

- **Développement incrémental :** livrer une tranche de bout en bout à la fois, du catalogue au rapport, puis enrichir les fonctions ML.
- **Simulation avant ML :** exécuter le vrai code du workflow avec des fixtures synthétiques, sans résultat prédictif fictif.
- **Tests définis avant implémentation :** couvrir les chemins nominal, données manquantes, erreur, blocage et export; aucun test produit R14 n’est déclaré exécuté à la date de cette version.
- **Évaluation en deux temps :** audit du jeu et du modèle, puis protocole gelé et comparaison aux baselines. Les prétraitements sont ajustés sur l’entraînement uniquement.
- **Traçabilité par run :** chaque expérience consigne versions, paramètres, environnement, métriques et artefact; les limites et états incomplets restent visibles.
- **Revue humaine :** évaluation et promotion sont deux opérations distinctes; aucun score n’active une promotion automatiquement.
- **Local d’abord :** les besoins CPU, mémoire et stockage sont mesurés sur l’environnement réel avant toute demande de calcul externe.

## 8. Architecture et fonctionnement

### 8.1 Architecture logique

```text
┌────────────────────────────┐       ┌─────────────────────────┐
│ Dashboard Web local        │       │ CLI Python               │
│ Django, vues métier        │       │ argparse, même domaine   │
└──────────────┬─────────────┘       └────────────┬────────────┘
               └──────────────────┬──────────────┘
                                  ▼
                    Services applicatifs partagés
             validation · règles · statuts · rapports · revue
                           │               │
                 ┌─────────▼──────┐  ┌─────▼──────────────────┐
                 │ SQLite produit │  │ Runner local batch     │
                 │ runs/références│  │ fixtures, puis modèles │
                 └────────────────┘  └──────────┬─────────────┘
                                                ▼
                                  MLflow Tracking local
                                  SQLite distincte + fichiers
                                                │
                                                ▼
                               Rapports Markdown / JSON
```

Le dashboard est destiné à un usage local; il n’implique ni DNS ni exposition à Internet. Le runner ne contacte pas les URL utilisées comme entrées. Les fichiers de données et artefacts sont conservés hors du dépôt de code et référencés par version.

### 8.2 Parcours fonctionnel

1. **Référencer** une tâche, une source de données et une version de modèle avec leurs métadonnées disponibles.
2. **Préparer** un run en identifiant ses entrées, son mode, son code, ses paramètres et son environnement.
3. **Valider** les champs et préconditions; un élément obligatoire absent maintient le run incomplet ou bloqué.
4. **Exécuter** d’abord le scénario logiciel synthétique, puis une inférence ou une évaluation ML réelle dans la phase appropriée.
5. **Enregistrer** l’identifiant du run, les étapes, les statuts, les métriques réellement calculées et les références aux artefacts.
6. **Examiner** le rapport et les limites; l’avis humain est conservé séparément du statut technique.
7. **Exporter** les mêmes informations en Markdown depuis l’interface et en JSON depuis la CLI.

### 8.3 Modes et états

Le **mode** indique la nature de l’activité; le **statut** indique son état d’exécution. Ils ne sont jamais fusionnés.

| Mode | Signification | Limite d’interprétation |
|---|---|---|
| Documentaire | Consultation ou description d’un workflow. | Aucun logiciel ou modèle n’a nécessairement été exécuté. |
| Simulation | Exécution du code sur fixtures synthétiques. | Ne mesure pas une performance de modèle sur des données observées. |
| Évaluation | Calcul de métriques sur un jeu et un protocole versionnés. | Les résultats valent pour le jeu, le split et la méthode décrits. |
| Démonstration non-production | Run contrôlé sur un environnement de démonstration identifié. | Ne vaut pas déploiement de production ni engagement de service. |
| Production | Mise en service éventuelle dans une phase ultérieure. | Hors périmètre du MVP. |

Les états de base sont `NON EXÉCUTÉ`, `EN COURS`, `RÉUSSI TECHNIQUEMENT`, `ÉCHEC TECHNIQUE`, `BLOQUÉ` et `À REVOIR`. `AUCUNE DONNÉE`, `INCONNU`, `ERREUR DE MESURE` et `ZÉRO OBSERVÉ` gardent des significations distinctes. Une exécution techniquement réussie ne signifie pas que le modèle est exact, utile ou approuvé.

## 9. Exigences fonctionnelles et qualités attendues

### 9.1 Fonctions principales

| ID | Fonction attendue | Critère observable futur |
|---|---|---|
| F-01 | Consulter le catalogue des sources, datasets, modèles et versions. | Les métadonnées disponibles, la provenance, la licence déclarée et les limites sont visibles; une source non téléchargée n’est pas affichée comme traitée. |
| F-02 | Créer et consulter un run depuis le Web ou la CLI. | Le run porte le même identifiant, le même mode et les mêmes références depuis les deux interfaces. |
| F-03 | Simuler le workflow de bout en bout. | Le code parcourt les étapes sur une fixture synthétique, enregistre les états et produit un rapport clairement marqué `SIMULATION`. |
| F-04 | Évaluer un modèle de référence sur des données publiques. | Le rapport relie données, modèle, split, supports et métriques; il sépare ce qui est mesuré de ce qui est inconnu. |
| F-05 | Produire un dossier de provenance. | Tout run marqué complet contient les références obligatoires au code, à la configuration, aux entrées, à l’environnement et aux sorties. |
| F-06 | Produire et exporter des rapports. | Les exports Markdown et JSON décrivent les mêmes valeurs métier et la même sémantique de statut. |
| F-07 | Préparer une revue de version. | L’objet examiné est une version exacte; une métrique ou un statut technique ne déclenche aucune promotion. |
| F-08 | Préparer les extensions ML et de livraison. | Les tâches anomalies/alertes et les étapes CI/staging s’ajoutent par incréments distincts, après le socle initial. |

### 9.2 Qualités et contraintes techniques

| ID | Exigence de qualité | Critère de contrôle futur |
|---|---|---|
| Q-01 | Traçabilité | Chaque run complet référence toutes les versions obligatoires; sinon il reste incomplet. |
| Q-02 | Reproductibilité | Les mêmes fixtures, versions et paramètres donnent le même parcours et la même structure de rapport; les versions et graines applicables sont consignées. |
| Q-03 | Parité d’interface | Web et CLI passent par le même service métier; leurs données et statuts sont cohérents. |
| Q-04 | Localité et minimisation | Le MVP fonctionne sans exposition réseau; les logs et rapports n’enregistrent ni secrets ni contenu brut inutile. |
| Q-05 | Lisibilité | Les statuts sont textuels et ne reposent pas uniquement sur la couleur; les erreurs identifient la cause sans divulguer de données sensibles. |
| Q-06 | Performance mesurée | Durée, CPU, mémoire et stockage sont relevés sur un appareil et une charge identifiés; aucun seuil de performance n’est annoncé avant mesure. |

## 10. Données et stratégie d’évaluation

### 10.1 Séquence de données prévue

| Étape | Source / jeu de travail | Usage prévu | Conditions et limites |
|---|---|---|---|
| Simulation du socle | Fixtures synthétiques construites indépendamment de données réelles. | Vérifier états, rapports, erreurs et parité Web/CLI. | Une sortie simulée n’est pas une mesure ML. Les fixtures ne sont pas dérivées de R5 ni de données internes. |
| Première évaluation publique | UCI PhiUSIIL Phishing URL, ID 967. La fiche indique 235 795 exemples, 54 caractéristiques, des labels `1 = légitime` et `0 = phishing`, et une licence affichée CC BY 4.0. | Première étude quantitative de phishing, après audit du schéma, de la provenance, du mapping, des doublons et de la compatibilité des entrées. | Un signal d’audit tiers rapporte un risque de fuite associé à des variables de collecte. Il n’a pas été reproduit ici. Les scores publiés ne sont pas repris comme résultats du projet. |
| Intégration d’inférence de référence | `pirocheto/phishing-url-detection`, modèle public dont la fiche indique LinearSVM et un format d’inférence ONNX. | Vérifier la chaîne locale d’inférence et son enregistrement; l’utiliser comme référence technique, non comme détecteur approuvé. | Vérifier version exacte, provenance, licence déclarée, prétraitement, entrée/sortie et compatibilité avec l’évaluation avant usage. Aucune performance de la fiche n’est attribuée au projet. |
| Entraînement ultérieur | Baseline scikit-learn sur une partition d’entraînement du jeu public audité. | Comparer un modèle simple à la référence après l’évaluation initiale. | Séparer entraînement, réglage et test; ne pas ajuster les transformations sur le test. Le protocole est fixé après l’audit. |
| Extension anomalies | UCI RT-IoT2022, ID 942. | Étudier une classification de flux/anomalies dans une phase ultérieure. | La fiche présente une incohérence entre le total annoncé et les comptages de classes; celle-ci doit être résolue sur une version autorisée avant évaluation. |
| Extension alertes | AIT Alert Data Set pour l’ingestion/corrélation; SALAD-SOC pour une étude distincte du triage. | Tester des formats d’alertes synthétiques puis, si pertinent, une tâche de classement. | AIT-ADS porte des labels de phases d’attaque, pas des décisions d’analystes. SALAD-SOC est dérivé d’autres jeux et ses labels doivent être audités. Les unités alerte, incident et file restent distinctes. |

Les références publiques ci-dessus ont été recherchées dans le cadrage documentaire antérieur; aucune donnée, archive ou modèle n’a été téléchargé ou traité pour la présente V3.

### 10.2 Règles de provenance et de traitement

- Pour chaque jeu utilisé, consigner source, version, date de récupération, auteur, licence affichée, attribution, finalité, schéma, labels et transformations.
- Une licence affichée par un dépôt ne suffit pas à établir la provenance de toutes les données, les droits de tiers ou l’aptitude de l’usage prévu.
- Dédoublonner et regrouper les observations liées; pour le phishing, séparer les domaines lorsque les champs le permettent et utiliser une séparation temporelle si des dates fiables existent.
- Utiliser des données internes uniquement dans une phase ultérieure dont les propriétaires, la finalité, les accès et la conservation sont établis. Elles ne sont pas supposées disponibles dans le MVP.
- Le dataset et les artefacts historiques associés à R5 sont hors du protocole V3; `R5` reste `RAW_CODE_ONLY` et `result=-1/1` demeure opaque. Aucun artefact R5 non-Markdown n’est consulté, haché ou analysé.

### 10.3 Métriques de modèle

Le rapport d’évaluation comprend, selon la tâche, une matrice de confusion, précision, rappel et F1 par classe, macro-F1, balanced accuracy, supports et average precision / PR-AUC lorsque les sorties le permettent. L’accuracy est descriptive et n’est jamais utilisée seule. Pour les alertes et incidents, le dénominateur et l’unité de prédiction sont précisés avant le calcul.

Le score n’est pas le critère unique de réussite du projet. Aucune valeur minimale ML n’est fixée avant l’audit des données, la mesure d’une baseline et la compréhension des conséquences des faux positifs et faux négatifs. Toute valeur rapportée est associée à la version du jeu, au modèle, au split, au seuil éventuel et aux limites de généralisation.

## 11. Démarche de développement

Le développement suit une progression de la preuve logicielle vers la preuve ML puis vers la livraison contrôlée :

1. Définir le contrat des objets, des modes, des états, des rapports et des scénarios de test.
2. Construire le noyau applicatif et la simulation réelle sur fixtures synthétiques.
3. Ajouter le dashboard et la CLI sur la même logique métier; automatiser les tests fonctionnels et les contrôles de provenance.
4. Intégrer un modèle public de référence en local et vérifier le parcours d’inférence hors ligne.
5. Auditer le jeu public, établir le protocole puis produire le premier rapport d’évaluation.
6. Entraîner une baseline simple et documenter les écarts par rapport à la référence.
7. Ajouter les tâches d’anomalies et d’alertes dans des incréments autonomes.
8. Préparer une CI qui exécute les tests sur fixtures et versions verrouillées; introduire un staging manuel seulement lorsque l’environnement et les responsables sont établis.

Les changements sont versionnés dans Git. La construction et les premiers essais restent locaux. Aucun calcul externe n’est planifié par défaut; il ne devient pertinent que si une mesure reproductible démontre que les ressources locales sont insuffisantes.

## 12. Planning estimatif

### 12.1 MVP local — phases, livrables et dépendances

| Phase et effort estimatif | Activités principales | Livrables de sortie | Dépendances |
|---|---|---|---|
| P0 — Cadrage et spécification exécutable · **8–12 h** | Consolider besoins, périmètre, rôles, fonctions et scénarios d’acceptation à partir du présent cahier et des sources projet. | Spécification de réalisation, backlog priorisé et plan de tests. | Cahier V3 et documents projet disponibles. |
| P1 — Architecture et environnement local · **10–16 h** | Structurer l’application, figer les versions compatibles, préparer le stockage local et les configurations de développement. | Architecture détaillée, dépendances verrouillées, environnement local documenté. | P0 achevée; disponibilité de l’environnement local. |
| P2 — Contrats métier et traçabilité · **12–18 h** | Définir les objets run/source/modèle/évaluation/rapport, les états, les validations et le schéma de provenance. | Modèle de domaine, contrats de données et rapport de référence. | P1 achevée. |
| P3 — Application Web/CLI et simulation · **34–54 h** | Développer le noyau commun, le dashboard Django, la CLI et le parcours synthétique réel. | Socle exécutable, fixtures indépendantes, rapports Markdown/JSON et tests fonctionnels. | P2 achevée. L’effort inclut l’extension Web propre à la V3. |
| P4 — Référence ML et première évaluation publique · **16–24 h** | Vérifier l’artefact public exact, auditer le jeu de phishing, établir le protocole et produire un rapport d’évaluation. | Run local référencé, fiche de provenance et rapport avec métriques/supports/limites. | P3 achevée; audit de licence, schéma et mapping du jeu. |
| P5 — Tracking, baseline et revue humaine · **24–40 h** | Intégrer MLflow, relier versions et artefacts, entraîner une baseline simple après l’évaluation initiale, associer la revue à une version précise. | Runs MLflow locaux, comparaison reproductible, historique de revue et documentation. | P4 achevée; données et protocole audités. |
| P6 — Démonstration locale et qualité · **16–24 h** | Vérifier les parcours complets, mesurer les ressources, contrôler les erreurs et préparer le guide de démonstration et d’arrêt. | Dossier de vérification, mesures sur environnement identifié et guide d’utilisation. | P5 achevée; environnement et cas de test disponibles. |
| P7 — Recette et clôture du MVP · **10–16 h** | Comparer critères et preuves, documenter écarts, stabiliser les livrables et décrire la suite. | Version livrable, matrice de recette et rapport de clôture. | P6 achevée; résultats et documentation disponibles. |

**Base d’estimation.** La roadmap documentaire antérieure chiffre S0–S7 à 102–156 h pour un parcours principalement CLI/rapport. La présente V3 ajoute une enveloppe de **20–32 h** pour le dashboard Web et de **8–16 h** pour l’intégration locale de MLflow. L’effort estimatif du MVP est ainsi de **130–204 h**, soit environ **22–34 journées de six heures**. À titre de conversion, cela représente environ 22–34 semaines à 6 h/semaine, 17–26 semaines à 8 h/semaine, ou 13–21 semaines à 10 h/semaine. Ces rythmes sont des hypothèses de planification, non une disponibilité confirmée.

Ces estimations couvrent l’effort de réalisation et excluent l’attente de revue, les délais d’accès, les congés, toute fourniture de matériel, les coûts externes, les phases anomalies/alertes et une CI/CD/staging connecté à une infrastructure réelle. Elles seront recalculées si le périmètre ou les conditions techniques évoluent; aucune date de livraison officielle n’est fixée dans ce cahier.

### 12.2 Extensions après MVP

| Incrément | Contenu | Estimation et dépendances |
|---|---|---|
| P8 — Anomalies et alertes | Étudier RT-IoT2022, puis une source d’alertes; produire un protocole distinct pour ingestion/corrélation et, si pertinent, triage. | Hors total MVP. Charge à estimer par source après audit du schéma, des labels, des droits et du volume; les deux familles ne sont pas fusionnées en un seul modèle. |
| P9 — CI/CD et staging contrôlé | Exécuter les tests automatiques sur le dépôt, construire un artefact versionné et préparer une mise à l’essai manuelle en environnement non-production. | Enveloppe initiale de **16–32 h** pour une intégration simple si un dépôt, un runner et une cible existants sont disponibles; sinon réestimation après identification de l’environnement. Dépend de P7 et d’une cible avec responsables désignés. |
| P10 — Production et suivi continu | Étudier la mise en service, la surveillance, la maintenance, l’arrêt et le retour de version. | Projet distinct, non estimé ici; dépend d’un besoin opérationnel établi, d’un propriétaire de service, d’un budget, d’une sécurité et d’une capacité de support. |

## 13. Livrables

1. **Cahier des charges V3** — source Markdown et version Word.
2. **Spécification de réalisation** — contrats, états, parcours, schéma de provenance et décisions de conception détaillées.
3. **Application locale** — dashboard Web et CLI partageant les services communs.
4. **Simulation fonctionnelle** — scénarios synthétiques, rapport associé et preuve que les chemins sont exécutés par le logiciel.
5. **Dossier de données et de modèles** — fiches de provenance/licence, protocole, modèle exact, versions et limites.
6. **Rapport d’évaluation ML** — métriques par classe, supports, split, comparaison, erreurs et limites; aucun résultat prérempli.
7. **Tests et preuves** — cas unitaires, d’intégration et de recette avec versions et statut réellement observés.
8. **Documentation d’usage et d’exploitation** — guide Web/CLI, démarrage local, limites, mesures de ressources et procédure d’arrêt.
9. **Dossier d’évolution** — conception de CI/CD, extensions anomalies/alertes et staging lorsque les conditions techniques sont établies.

## 14. Critères de réussite et d’évaluation

| Domaine | Critère de réussite prévu | Cible et interprétation |
|---|---|---|
| Fonctionnement du workflow | Les scénarios de bout en bout nominal, bloqué et en erreur produisent les états, rapports et identifiants attendus. | Tous les scénarios d’acceptation du socle doivent être exécutés et documentés avant la recette; aucun statut R14 n’est modifié par la seule présence du cahier. |
| Traçabilité | Les runs complets portent toutes les références obligatoires et relient leurs artefacts et rapports. | Invariant structurel : 100 % des runs marqués complets satisfont les champs requis; sinon le run demeure incomplet. |
| Parité Web/CLI | Les deux interfaces accèdent au même run et aux mêmes services. | Les identifiants, valeurs de statut et champs de rapport métier concordent; seules les présentations diffèrent. |
| Simulation | Les mêmes versions de fixtures et de code rejouent le même parcours et la même structure de sortie. | Répétabilité fonctionnelle attendue; les sorties sont explicitement synthétiques et ne servent pas de preuve ML. |
| Évaluation ML | Le rapport documente protocole, split, classe positive, support, métriques par classe et limites. | Une comparaison à la baseline est exigée; aucun seuil de performance métier n’est fixé avant mesure et définition des coûts d’erreur. |
| Ressources | Durée, CPU, mémoire et stockage sont enregistrés sur une machine et une charge identifiées. | Les résultats servent au dimensionnement; aucun SLO n’est déclaré avant qu’un besoin soit établi. |
| Sécurité et contrôle | Les parcours locaux n’ouvrent pas de données internes ni d’URL; une promotion n’a lieu qu’après revue humaine et ciblée. | Cible de conception : aucune promotion automatique; les tests correspondants sont à exécuter dans le périmètre prévu avant toute mise en service. |
| CI/CD et staging | Les tests d’intégration s’exécutent sur fixtures, l’artefact est versionné et une mise à l’essai reste manuelle. | Critère applicable après P7 et identification d’un dépôt, d’un runner et d’une cible non-production. |

La réussite du projet ne se réduit pas à obtenir un score élevé. Un résultat faible ou un benchmark insuffisant est un résultat d’évaluation valable s’il est reproductible, correctement interprété et relié à ses limites; il conduit à améliorer le modèle ou à revoir l’adéquation des données, non à masquer l’écart.

## 15. Contraintes et risques

| Risque / contrainte | Effet possible | Mesure prévue |
|---|---|---|
| Fuite ou chevauchement dans les données de phishing | Score artificiellement élevé et faible généralisation. | Auditer les variables, doublons et domaines; utiliser un split par groupe et, si fiable, temporel; ne pas reprendre les scores publiés sans protocole. |
| Licence ou provenance insuffisamment comprise | Usage inadapté ou attribution manquante. | Vérifier la fiche, la provenance, les termes applicables et l’attribution de la version exacte avant l’usage. |
| Labels d’anomalies et d’alertes hétérogènes | Mesures sans rapport avec l’événement réellement prédit. | Fixer l’unité de prédiction et le mapping pour chaque tâche; séparer flux, alerte, incident, phase et file. |
| Performance inconnue de l’environnement local | Durée ou charge supérieure aux attentes. | Démarrer CPU-first, mesurer sur l’appareil effectivement utilisé et ne prévoir un calcul externe qu’après preuve du besoin. |
| Interface Web locale exposée par erreur | Accès non prévu aux métadonnées ou runs. | Limiter le MVP à l’usage local; ne pas configurer de DNS, de port public ou de connexion réseau d’entreprise. |
| Utilisateurs réels non étudiés | Parcours ou ergonomie à revoir. | Présenter les personnes comme profils visés; recueillir un retour d’usage avant d’étendre le produit à une équipe. |
| Dépendance à un seul porteur | Retard ou perte de connaissance projet. | Maintenir code, schémas, guides, décisions et versions dans des livrables documentés; structurer les services de façon modulaire. |
| Données internes ou déploiement anticipés | Dépassement de périmètre et risque de confidentialité/exploitation. | Les exclure du MVP; traiter ces sujets dans un incrément séparé, avec les responsabilités et conditions opérationnelles établies. |

Aucun budget cloud, coût de matériel ou coût d’exploitation n’est établi par les documents accessibles. Le scénario initial est local et sans dépense cloud planifiée; cela ne signifie pas que le coût global du projet est nul. Aucun engagement de conformité à une norme ou à une réglementation n’est formulé dans ce cahier.

## 16. Conclusion

EM MLOps Deploy se construit comme un socle local, progressif et traçable pour les workflows de modèles de cybersécurité. La première étape prouve le fonctionnement du logiciel par une simulation réellement exécutée; la suite évalue un modèle sur des données publiques auditées, puis prépare une baseline, des extensions aux anomalies et aux alertes, et enfin une livraison contrôlée lorsque l’environnement le permet.

Cette organisation sépare les preuves de fonctionnement, les mesures ML, la revue humaine et le déploiement. Elle limite le MVP à un périmètre réaliste, préserve l’absence de données internes dans le parcours initial et fixe des critères vérifiables sans inventer de performance. Le cahier constitue la base de travail du projet et de sa planification; il ne décrit pas des résultats qui n’ont pas encore été obtenus.

## Glossaire

| Terme | Définition dans le projet |
|---|---|
| MLOps | Pratiques qui relient la préparation des données, les expériences ML, l’évaluation, la traçabilité, la livraison et le suivi des modèles. |
| Run | Exécution identifiée d’un workflow avec ses entrées, paramètres, versions, sorties et statut. |
| Fixture | Donnée artificielle conçue pour tester un comportement logiciel sans représenter une observation réelle. |
| Dataset | Jeu de données défini par une source, une version, une structure, une unité d’observation et, le cas échéant, des labels. |
| Baseline | Modèle ou règle simple servant de point de comparaison à une méthode ultérieure. |
| ONNX | Format portable de représentation de modèles; sa présence ne prouve pas la provenance ou la validité d’un modèle. |
| CI/CD | Vérifications automatisées des changements de code et préparation/livraison contrôlée d’artefacts. |
| Staging | Environnement de préproduction contrôlé, distinct du poste local et de la production. |
| Triage | Classement ou priorisation d’alertes ou d’incidents pour une revue humaine. |
| Dérive | Changement de distribution des données ou des prédictions; ce changement ne prouve pas à lui seul une baisse de performance. |

## Bibliographie

### Documents de cadrage

- EM Consulting Bénin, **R3 — Choix du cas d’usage de démonstration**, 26 octobre 2026.
- EM Consulting Bénin, **R3 — Objectifs et indicateurs**, 26 octobre 2026.
- EM Consulting Bénin, **R16 — Cahier des charges et recommandations documentaires**, version 1.1, 28 octobre 2026. Source d’analyse et de planification; non utilisé comme preuve d’approbation.

### Sources publiques techniques et jeux de données

- UCI Machine Learning Repository, **PhiUSIIL Phishing URL Dataset**, ID 967 : <https://archive.ics.uci.edu/dataset/967/phiusiil+phishing+url+dataset> — fiche consultée dans la recherche documentaire du 1er novembre 2026.
- UCI Machine Learning Repository, **RT-IoT2022**, ID 942 : <https://archive.ics.uci.edu/dataset/942/rt-iot2022> — fiche consultée dans la recherche documentaire du 1er novembre 2026.
- Zenodo, **AIT Alert Data Set**, record 8263181 : <https://zenodo.org/records/8263181>.
- Zenodo, **SALAD-SOC**, record 18912306 : <https://zenodo.org/records/18912306>.
- Hugging Face, **pirocheto/phishing-url-detection** — carte du modèle et exemple ONNX : <https://huggingface.co/pirocheto/phishing-url-detection>.
- Django Software Foundation, **Download / supported versions** : <https://www.djangoproject.com/download/>.
- MLflow, **Backend Store** : <https://mlflow.org/docs/latest/self-hosting/architecture/backend-store/>.
- scikit-learn, **Metrics and scoring** : <https://scikit-learn.org/stable/modules/model_evaluation.html>.
- Yoyagm, **Audit communautaire de PhiUSIIL** : <https://github.com/Yoyagm/phishing-url-detector> — signalement tiers de fuite possible, non reproduit dans ce projet.

Les licences, versions et conditions d’accès évoluent. Les fiches et conditions seront revalidées au début de l’étape d’utilisation concernée. Aucune conformité normative ou juridique n’est revendiquée par cette bibliographie.
