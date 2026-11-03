# Référentiel global — EM MLOps Deploy

**Version du document :** 0.1  
**Date :** 3 novembre 2026  
**Statut :** livrable de la PARTIE I, soumis à revue utilisateur; ce document de consolidation n’est pas une nouvelle approbation du produit et ne remplace pas le cahier des charges officiel.  
**Source prioritaire :** [cahier des charges officiel approuvé, v3.0](CAHIER_DES_CHARGES_OFFICIEL_EM_MLOPS_DEPLOY.pdf).  
**Notice de gouvernance :** [00-REFERENCE-OFFICIELLE-CAHIER-DES-CHARGES.md](00-REFERENCE-OFFICIELLE-CAHIER-DES-CHARGES.md).

> **Règle d’autorité :** en cas d’écart, le PDF officiel prévaut. La présente synthèse sert à le rendre exploitable et à retrouver les preuves historiques; elle ne peut ni le compléter silencieusement, ni modifier ses exigences, sa stack ou son planning.

## 1. Source de vérité et statut des informations

Le cahier des charges actif est le PDF v3.0, daté du 1er novembre 2026, transmis comme approuvé et retenu par le Directeur selon la déclaration de l’utilisateur. Son chemin dans le projet est `Blueprint/Documentation/CAHIER_DES_CHARGES_OFFICIEL_EM_MLOPS_DEPLOY.pdf`; son SHA-256 enregistré est `f86430536b8aa13e55e336c4561f9e688637247bda913025030b9fdae517e74b`. Le PDF comporte **18 pages**, vérifiées par extraction PDF. La preuve d’approbation retenue ici est la déclaration de l’utilisateur; aucun procès-verbal ou visa séparé n’a été fourni à cet audit.

Les termes utilisés dans ce document :

- **Approuvé dans le cahier** : le PDF v3.0 énonce l’orientation ou l’exigence; cela ne signifie pas que le logiciel existe ou a passé un test.
- **Prévu** : étape ou capacité indiquée par le PDF, pas une réalisation observée.
- **Cible prévisionnelle** : valeur proposée par le PDF pour concevoir/évaluer; ce n’est pas un résultat mesuré et elle peut être ajustée conformément au cahier.
- **Historique** : travail R0–R16, cahier antérieur, recommandation ou roadmap antérieure; utile pour la provenance, mais subordonné au PDF v3.0.
- **À vérifier / à décider** : le cahier ou l’inventaire disponible ne fournit pas une preuve ou une valeur suffisante.

Aucun code applicatif ni test produit n’a été créé ou exécuté dans cette PARTIE I. L’état observé du workspace est détaillé dans [04-ETAT-INITIAL-ENVIRONNEMENT.md](04-ETAT-INITIAL-ENVIRONNEMENT.md).

## 2. Vision, finalité et résultats attendus

### 2.1 Problème et positionnement

EM MLOps Deploy est une plateforme MLOps orientée cybersécurité qui relie les références de données et de modèles, les exécutions identifiées (« runs »), les évaluations et les rapports afin de rendre le cycle de vie des modèles plus reproductible et traçable. La problématique est issue des recherches citées dans le cahier; elle **ne décrit pas un dysfonctionnement interne établi** d’EM Consulting Bénin.

La plateforme n’est pas elle-même un détecteur de menaces, un SOC ni un SIEM. Elle fournit un socle local permettant de préparer, mesurer, comparer puis, dans une évolution ultérieure, mettre en service des modèles de cybersécurité de façon contrôlée.

### 2.2 Objectif général et objectifs spécifiques

Le cahier v3.0 vise une plateforme qui industrialise progressivement les modèles de détection de phishing, l’analyse d’anomalies et la classification d’alertes. Ses objectifs spécifiques sont :

1. un dashboard Web local et une CLI partageant le même noyau de services métier;
2. un catalogue de sources de données et de modèles avec provenance, licence déclarée, schéma, mapping des labels et limites;
3. des simulations logicielles reproductibles sur des fixtures synthétiques avant l’entraînement;
4. une première chaîne d’inférence CPU hors ligne pour un modèle ONNX pré-entraîné de détection de phishing;
5. une évaluation rigoureuse, sans fuite entre domaines/entités, puis l’entraînement et la comparaison de baselines légères;
6. un rapport Markdown lisible et un rapport JSON versionné pour chaque exécution;
7. une extension graduelle aux anomalies réseau et au triage d’alertes, puis la préparation de l’intégration CI/CD, du monitoring et d’un déploiement contrôlé.

Les niveaux de preuve doivent rester séparés : une simulation vérifie le logiciel, une inférence vérifie l’exécution d’un modèle de référence, une évaluation compare des prédictions à des labels selon un protocole, et une étape d’exploitation répond à d’autres critères. Un succès technique n’est pas une validation de la qualité du modèle ni de sa valeur opérationnelle.

### 2.3 Principes structurants approuvés

- **Traçabilité** : un run complet doit référencer au minimum les données, le code, la configuration, l’environnement, le modèle et la méthode.
- **Reproductibilité** : versionner les références, paramètres, graines et découpages utilisés; les résultats doivent pouvoir être reliés aux versions exactes.
- **Revue humaine** : une décision de revue est liée à une version exacte, avec motif et date; aucun tag, alias ou score ne constitue une approbation et aucune promotion automatique n’est prévue.
- **Localité initiale** : la plateforme et les premières expériences s’exécutent sur ressources locales, CPU; le dashboard est local.
- **Séparation des états et des mesures** : une mesure absente ne se transforme jamais en zéro.
- **Évaluation honnête** : documenter supports, limites, déséquilibre, risques de collecte et fuites; ne jamais utiliser l’accuracy seule.

## 3. Périmètre fonctionnel

### 3.1 Socle initial prévu — non observé comme implémenté

| Capacité | Comportement prévu | Source principale | Phase prévue | Statut dans le workspace audité |
|---|---|---|---|---|
| Dashboard Web local | Six écrans : vue d’ensemble, catalogue, runs, évaluation, revue, rapports; état vide explicite. | PDF §§4.1, 4.5 | P2, sur cadrage P1 | Prévu; aucune application trouvée. |
| CLI `emmlops` | Appelle les mêmes services que le Web; formats JSON et codes de sortie stables/documentés. | PDF §§3.1, 4.1, 4.5 | P2 | Prévu; aucune CLI produit trouvée. |
| Catalogue | Sources et modèles, version, licence déclarée, attribution, schéma, labels, mappings et limites. | PDF §§3.3, 4.1 | P2 | Prévu; aucun catalogue applicatif trouvé. |
| Runs traçables | Identifiant, mode, état, références, environnement, résultats et étapes. Une précondition absente bloque le run et ne produit pas de métrique. | PDF §§3.2–3.3, 6.1–6.2 | P2–P3 | Prévu; aucun run de la plateforme trouvé. |
| Simulation | Parcours logiciel réel sur fixtures synthétiques; scénarios de succès, erreur et blocage. Ne démontre pas la performance d’un modèle. | PDF §§3.3, 4.1, 4.4 | P3 | Prévu; aucun runner produit trouvé. |
| Inférence de référence | Modèle ONNX exact, épinglé et vérifié, sur CPU, hors ligne; aucune requête DNS/HTTP. | PDF §§3.3, 4.1, 5.1 | P4 | Prévu; aucun adaptateur ou modèle produit vérifié dans le workspace. |
| Évaluation et entraînement | Audit des données, découpage sans fuite, métriques par classe et supports, puis baselines légères comparées au modèle de référence. | PDF §§2.2, 5.3, 9 | P5 | Prévu; aucun résultat de P5 observé. |
| Revue de modèle | Motif et date rattachés à une version exacte; pas d’auto-promotion. | PDF §§3.3, 6.2 | P2 puis évolution | Prévu; non implémenté dans le workspace audité. |
| Rapports | Markdown et JSON versionné produits à partir des références, états et mesures du run. | PDF §§3.2–3.3, 4.1, 6.2 | P2–P3 puis tous les runs | Prévu; pas de schéma ou rapport applicatif livré trouvé. |

Commandes CLI proposées dans le PDF, non exécutées et non vérifiées comme existantes :

```text
emmlops catalog list
emmlops dataset validate <manifest>
emmlops simulation run --scenario <scenario-id>
emmlops run show <run-id>
emmlops report export <run-id> --format md|json
emmlops model inspect <model-version>
```

### 3.2 Évolutions ultérieures

Le cahier prévoit, après le socle et la première tâche phishing :

- l’entraînement et la comparaison de baselines sur des jeux publics audités;
- des adaptateurs pour l’anomalie réseau et le traitement/triage des alertes;
- la préparation de CI/CD, du monitoring avancé et d’un déploiement contrôlé sur un environnement dédié.

Le staging, le déploiement contrôlé et la production ne sont pas inclus dans les 19 semaines du planning v3.0. P6 prévoit leur préparation documentaire/CI-ready et une démonstration, pas le lancement d’un service de production.

### 3.3 Exclusions explicites

Le cahier exclut :

- le crawling de pages, la résolution DNS et toute requête vers une URL analysée;
- les données internes ou clients;
- l’exposition d’une API publique;
- la promotion ou le déploiement automatiques;
- les actions de remédiation (blocage d’URL, action sur un utilisateur ou un système);
- les infrastructures lourdes, notamment Kubernetes et le cloud payant.

L’intégration de MCP, l’automatisation de navigateur, le motion design/3D, la collecte générale de ressources ou un système de connaissances personnelles **ne figurent pas dans le cahier officiel**. Ils ne sont pas ajoutés par la présente consolidation.

## 4. Données, modèles et règles de traitement

Le cahier sélectionne les sources ci-dessous pour des expérimentations progressives. Leur mention dans le PDF n’atteste pas qu’elles ont été téléchargées, auditées ou exécutées dans le workspace. Chaque ressource doit faire l’objet d’une fiche de provenance, licence, attribution, version, date de récupération, schéma, transformations, mapping de labels et limites avant son utilisation effective.

| Usage prévu | Source décrite dans le PDF v3.0 | Règles / réserves explicitement mentionnées |
|---|---|---|
| Inférence phishing de référence | Modèle Hugging Face `pirocheto/phishing-url-detection` (LinearSVM/ONNX, CPU); jeu associé `pirocheto/phishing-url` (11 430 URL, 87 caractéristiques, licence annoncée CC BY 4.0; modèle licence annoncée MIT). | Les scores publiés par l’auteur ne sont pas repris comme résultats du projet; le découpage aléatoire du jeu associé est une limite. Vérifier le fichier exact, le schéma et l’inférence hors ligne. |
| Évaluation phishing / entraînement | UCI PhiUSIIL, ID 967; 235 795 exemples, 54 caractéristiques, CC BY 4.0; classe `1` = légitime, `0` = phishing selon le cahier. | Auditer variables dérivées, doublons, domaines et découpage; risque de fuite signalé. La cible Macro-F1 peut être ajustée après audit des données. |
| Anomalies réseau | UCI RT-IoT2022, ID 942; 123 117 lignes, 83 caractéristiques, CC BY 4.0. | Vérifier la cohérence des comptages par classe avant évaluation. |
| Ingestion/corrélation d’alertes | AIT Alert Data Set, Zenodo record 8263181; environ 2 655 821 alertes synthétiques. | Labels par phase d’attaque; commencer par un scénario borné. |
| Triage d’alertes (extension) | SALAD-SOC, Zenodo DOI `10.5281/zenodo.18912306`; environ 2 778 424 alertes. | Auditer l’origine des labels et le volume annoncé (~921 Mo). |
| Référence documentaire d’alertes | Microsoft GUIDE, article arXiv et fiche Kaggle. | Usage Kaggle conditionné à la clarification des conditions d’utilisation. |
| Références d’intrusion citées | UNSW-NB15 et CIC-IDS2017. | Sources de référence; aucune adoption ou ingestion initiale n’est établie par leur seule mention. |

Règles approuvées par le cahier : distinguer URL, flux réseau, alerte, incident et décision d’analyste; conserver les labels source avec mapping versionné; garder les fixtures strictement synthétiques; éviter les URLs brutes, alertes ou contenus sensibles dans les journaux; réserver les données réelles d’entreprise à une étape ultérieure et à un cadre propre.

**Garde-fou sur l’historique R5 :** les documents R5 portent sur un autre CSV UCI (ID 327), des codes de résultat `-1/1` dont la sémantique était opaque et des métriques acceptées uniquement pour documentation `RAW_CODE_ONLY`. Ces fichiers et métriques ne sont pas la baseline de la v3.0. Ils ne doivent pas être remappés à la classe `0/1` de PhiUSIIL ni repris comme résultats du modèle de référence. Les artefacts R5 non-Markdown n’ont pas été inspectés pendant cette PARTIE I.

## 5. Architecture cible — prévue, non implémentée

```mermaid
flowchart LR
    Browser[Dashboard Web local\nDjango, rendu serveur] --> Services[Services applicatifs communs\nrègles, préconditions, états, IDs, rapports]
    CLI[CLI emmlops\nPython argparse] --> Services
    Services --> AppDB[(SQLite applicatif\ncatalogue, références, états, revue)]
    Services --> Runner[Runner local / batch]
    Runner --> ONNX[ONNX Runtime CPU\ninférence de référence hors ligne]
    Runner --> Eval[scikit-learn\névaluation / baselines]
    Runner --> Tracking[MLflow Tracking\nbackend et artefacts locaux]
    Services --> Reports[Rapports Markdown\n+ JSON versionné]
    Services --> Human[Revue humaine\nversion exacte, motif, date]
```

**Statut de chaque élément du schéma : prévu dans le cahier approuvé, mais non trouvé comme implémenté dans l’espace audité.** Le schéma représente la cible de la v3.0; il ne décrit pas l’état réel actuel.

Précisions d’architecture du PDF :

- monolithe modulaire plutôt que microservices/orchestrateur distribué;
- dashboard rendu côté serveur avec Django; le cahier ne requiert pas de SPA;
- Web et CLI appellent les mêmes services applicatifs;
- SQLite pour les métadonnées de l’application et base distincte pour MLflow;
- runner local/batch pour simulation puis inférence ONNX;
- MLflow Tracking suit paramètres, mesures et artefacts; son tag/alias ne remplace pas la revue métier;
- rapports produits à partir des références et états de l’application;
- le serveur Web initial est lié à `127.0.0.1`; aucune requête réseau n’est requise pour simulation et inférence hors ligne.

Aucune architecture de serveur MCP, RAG, automatisation de navigateur, service cloud, API publique ou multi-tenant n’est approuvée par le PDF v3.0.

## 6. Stack consolidée

Les outils de la table sont ceux retenus par le cahier v3.0; leurs versions exactes, licences effectives, dépendances et configurations doivent être revalidées et figées au démarrage de l’implémentation. Aucun n’a été repéré comme installé ou configuré pour l’application dans le workspace audité.

| Catégorie | Outil / choix du cahier | Rôle | Statut documentaire | À vérifier avant emploi |
|---|---|---|---|---|
| Web | Django 5.2 LTS | Dashboard de workflow rendu côté serveur, formulaires et permissions. | Retenu dans le cahier; non installé ici. | Version supportée au démarrage, compatibilité Python/OS et dépendances; politique locale d’écoute. |
| CLI | Python `argparse` | Commandes `emmlops`; appelle les services applicatifs communs. | Retenu; CLI non trouvée. | Version Python cible, packaging, codes de sortie et schémas de sortie. |
| Métadonnées | SQLite | Catalogue, références, statuts et revue de l’application mono-utilisateur locale. | Retenu pour le socle; aucune base créée. | Migrations, sauvegarde/restore, chemin de stockage, concurrence et limites de volume. |
| Tracking | MLflow OSS | Paramètres, mesures et artefacts, avec backend et artefacts locaux documentés. | Retenu pour P3; non configuré. | Version, URI/backend, chemin d’artefacts, séparation avec SQLite applicatif, rétention et permissions. |
| Inférence | ONNX Runtime CPU | Exécution portable hors ligne du modèle de référence. | Retenu pour P4; non installé/vérifié. | Fichier modèle exact, provenance, hash, schéma, licence et absence de trafic réseau. |
| Modèles / métriques | scikit-learn | Baselines légères, métriques et évaluation. | Retenu pour P5; non installé/vérifié. | Version, pipeline fit sur train seulement, protocole et métriques par tâche. |
| Données | pandas, NumPy | Chargement, audit, distributions et transformations. | Retenus dans le cahier; non installés/vérifiés. | Versions, formats, dtypes, mémoire et tests de fuite. |
| Tests | pytest | Tests unitaires, contrats et scénarios sur fixtures synthétiques. | Retenu; aucun test produit trouvé. | Versions, fixtures, environnements et rapports de test. |
| Qualité / versionnement | Git, ruff, mypy | Versionnement, lint et vérification de types. | Retenus; Git est disponible comme outil, mais aucun dépôt du projet n’est initialisé dans ce workspace. | Configuration, règles de branches, versions, paramètres CI et accès au dépôt réel. |
| Rapports | Markdown et JSON versionné | Lecture humaine et automatisation. | Format retenu; formats applicatifs non implémentés. | Schéma JSON, versionnement et validation. PDF seulement envisagé pour une évolution. |
| CI | Fournisseur à identifier | Lancer CLI/tests/validation rapports dès qu’un dépôt et un runner existent. | À décider; aucune CI présente. | Dépôt cible, runner, permissions, secrets, limites de quota, mode de revue. |
| Serving ultérieur | FastAPI, BentoML ou MLflow Serving | Option si une API synchrone devient nécessaire. | Options comparées par le cahier; aucun choix, hors socle initial. | Besoin réel, cible, sécurité, licence et coûts avant toute adoption. |

Les coûts détaillés, versions précises hors Django 5.2 LTS, OS cible, matériel, provider CI, serveurs de modèle et paramètres finaux ne sont pas fixés dans le cahier. Les anciennes comparaisons de cloud ne deviennent pas des choix actifs : le PDF exclut le cloud payant et Kubernetes du périmètre actuel.

## 7. Flux opérationnel nominal prévu

Le flux résumé ci-dessous reprend les §§3.2, 6.1–6.2 du PDF; il n’a pas été exécuté :

1. **Déclencheur :** un utilisateur consulte le catalogue via Web ou CLI et prépare une tâche/mode/version.
2. **Catalogue et références :** vérifier la licence, provenance, schéma, mapping des labels et limites de la source/modèle.
3. **Préparation :** enregistrer tâche, mode, versions et environnement; créer l’identifiant de run.
4. **Préconditions :** les services applicatifs vérifient les références et le mode. Si une précondition manque, le run est `BLOQUÉ` et aucune métrique n’est produite.
5. **Exécution :** selon le mode, lancer la simulation sur fixtures synthétiques, l’inférence de référence hors ligne, ou une évaluation autorisée dans son étape.
6. **Traçage :** l’application conserve les références et l’état; MLflow consigne les paramètres, mesures et artefacts de tracking.
7. **Rapport :** produire Markdown et JSON versionné à partir des mêmes informations, indépendamment de l’interface ayant déclenché le run.
8. **Revue :** enregistrer séparément une décision humaine liée à une version exacte; aucun tag ou alias ne promeut automatiquement un modèle.

Modes et états ne doivent pas être confondus :

- Modes / nature de la preuve : `SIMULATION`, `INFÉRENCE DE RÉFÉRENCE`, `ÉVALUATION`, `RÉEL NON-PRODUCTION` (étape ultérieure), `PRODUCTION` (horizon d’évolution).
- États de run : `NON EXÉCUTÉ`, `BLOQUÉ`, `SIMULÉ`, `EN COURS`, `RÉUSSI TECHNIQUEMENT`, `ÉCHEC TECHNIQUE`, `À REVOIR`.
- États de mesure : `AUCUNE DONNÉE`, `INCONNU`, `PÉRIMÉ`, `ERREUR DE MESURE`, `ZÉRO OBSERVÉ`.

## 8. Roadmap officielle v3.0

Le planning du PDF est exprimé en durées **relatives au démarrage**, ajustables selon la durée effective du stage. Il totalise 19 semaines indicatives; aucune date calendaire de début ou de fin n’est disponible.

| Phase officielle | Durée indicative | Activités principales | Livrable prévu | Dépendance | Statut observé |
|---|---:|---|---|---|---|
| P1 — Cadrage et conception | 2 semaines | Spécifier domaines, écrans, CLI, états et manifestes; plan de tests; préparer l’environnement local. | Spécification technique, maquettes, backlog. | — | Non commencée dans l’espace audité. |
| P2 — Socle applicatif | 4 semaines | Services applicatifs, SQLite, catalogue, états, rapports, CLI et dashboard de base. | Socle Web + CLI avec catalogue et rapports. | P1 | Non commencée dans l’espace audité. |
| P3 — Simulation et workflows | 3 semaines | Fixtures synthétiques, runner, scénarios d’erreur/blocage, MLflow. | Simulation de bout en bout et tests de scénarios. | P2 | Non commencée dans l’espace audité. |
| P4 — Inférence de référence | 2 semaines | Vérifier le modèle ONNX, créer l’adaptateur, tester hors ligne. | Inférence phishing hors ligne et tracée. | P3 | Non commencée dans l’espace audité. |
| P5 — Évaluation et entraînement | 4 semaines | Auditer PhiUSIIL, définir le split, établir les baselines, entraîner et comparer au modèle de référence. | Rapports d’évaluation et modèles entraînés/versionnés. | P4 | Non commencée dans l’espace audité. |
| P6 — Extensions et finalisation | 4 semaines | Adaptateurs anomalies RT-IoT2022 et alertes AIT-ADS; préparer CI/CD/monitoring; documentation et démonstration. | Extensions, pipeline CI-ready, documentation, démonstration. | P5 | Non commencée dans l’espace audité. |

### 8.1 Relation avec les roadmaps antérieures

Le dossier `Blueprint/ROADMAP/` contient huit documents détaillés S0–S7 issus de la conception antérieure R16. Ils ne sont pas la roadmap active du projet après l’approbation du PDF v3.0. Ils restent conservés comme historique; leurs durées, leur ordre, leurs hypothèses de stack et leurs estimations ne doivent pas être fusionnés silencieusement avec les phases P1–P6.

Pour une future PARTIE II, la proposition cohérente avec la hiérarchie des sources est de détailler **P1 puis P2…P6 dans l’ordre et avec les durées du cahier v3.0**, sans commencer l’implémentation. Toute correspondance entre S0–S7 et P1–P6 reste à documenter comme mapping, et ne doit pas changer le planning sans validation utilisateur.

## 9. Critères de réussite et mesure

Toutes les valeurs ci-dessous sont des cibles prévisionnelles du cahier. **Aucun résultat correspondant n’a été mesuré dans l’audit présent.** Les critères de classification sont notamment conditionnés par l’audit des données.

| Axe | Critère et méthode prévus | Cible du cahier | Statut actuel |
|---|---|---:|---|
| Couverture fonctionnelle | Parcours complet sur les écrans du dashboard. | 6/6 écrans, parcours sans erreur. | Non exécuté. |
| Fonctionnement | Scénarios d’acceptation P1 (état vide, simulation, référence manquante, donnée non conforme, parité, revue sans auto-promotion, localité, etc.). | 100 % réussis. | Scénarios à définir en P1; non exécutés. |
| Parité Web/CLI | Comparaison automatique des champs obligatoires du rapport d’un même run. | 0 divergence. | Non exécuté. |
| Traçabilité | Vérification automatisée des références requises des runs terminés. | 100 % complets. | Non exécuté. |
| Reproductibilité de simulation | Dix exécutions déterministes comparées. | 10/10 identiques. | Non exécuté. |
| Rapports / blocages | Validation de schéma JSON et scénarios de préconditions manquantes. | 100 % JSON valides; 0 run complet sans références. | Non exécuté. |
| Inférence de référence | Tester avec sortie réseau désactivée et lier la sortie à la version modèle. | 100 % des entrées traitées; 0 requête DNS/HTTP. | Non exécuté. |
| Phishing | Macro-F1, rappel/précision par classe, PR-AUC, matrice de confusion; split groupé par domaine et contrôles de fuite. | Macro-F1 ≥ 0,90, cible ajustable après audit. | Aucun résultat v3.0. |
| Comparaison de modèles | Comparer baselines et modèle de référence sur le même split/métriques. | Comparaison complète documentée. | Non exécuté. |
| Anomalies / alertes | Rapport par jeu et unité du label. | Au moins une évaluation documentée par famille. | P6; non exécuté. |
| Performance technique | Mesurer démarrage, durée, mémoire, CPU et stockage sur une machine identifiée. | Valeurs consignées; seuils après première mesure. | Machine et mesures inconnues. |
| Démonstration | Démonstration de bout en bout en une session. | Sans intervention hors commandes prévues. | Non réalisée. |
| Évolution vers exploitation | Revue documentaire des prérequis CI/CD, monitoring, rétention et rollback. | Dossier complet. | À produire en P6; aucun déploiement autorisé par cette synthèse. |

## 10. Gouvernance de travail et limites de l’audit

### 10.1 Instructions utilisateur pour la collaboration future

Le modèle souhaité par l’utilisateur est VS Code sur son poste et un agent dans un workspace séparé, avec dépôt commun, branche dédiée, commits/push selon permissions. L’utilisateur a imposé une **interdiction absolue de créer une pull request**, de déclencher un workflow qui en crée une ou de pousser automatiquement vers `main`, `master` ou une branche protégée. Cette contrainte est applicable aux travaux futurs; elle ne prouve pas qu’un dépôt ou un accès GitHub existe déjà.

À la date de l’audit, aucun dépôt Git local n’est initialisé dans `/home/user/Blueprint`, aucun remote/branche n’est disponible, et le connecteur GitHub d’Arena a répondu `unsupported`. Le dépôt commun, les permissions, la politique de branches et le processus de récupération dans VS Code ne sont donc pas vérifiés. Aucun guide opératoire complet de branche/push n’est produit ici; il devra être fondé sur le vrai dépôt avant la PARTIE II.

### 10.2 Limites et interdictions de la présente Partie I

- La présente mission est documentaire : aucun code produit, service, base applicative, installation de stack, test, déploiement, téléchargement de données ou action Git n’a été réalisé.
- L’inventaire est limité au workspace et aux fichiers effectivement visibles; l’ordinateur de l’utilisateur, un dépôt distant, les comptes d’entreprise et les environnements internes n’ont pas été inspectés.
- Les sources externes listées dans le PDF et les registres antérieurs n’ont pas été revalidées sur le Web pendant cette Partie I; le PDF demande leur revalidation à l’implémentation.
- Les artefacts R5 non-Markdown n’ont pas été ouverts ni analysés. Les documents Markdown historiques, le manifeste et les statuts ont servi à identifier leur existence et leur portée.
- L’audit d’ensemble de l’écosystème agentique (MCP, API, services, accès distant, capacité de test de bout en bout) est réservé à la PARTIE III et n’a pas commencé.

## 11. Documents liés et suite gouvernée

- [Inventaire des phases, sources et documents](02-INVENTAIRE-PHASES-ET-SOURCES.md) — R0–R16, pièces accessibles, statuts et provenance.
- [Décisions, écarts, questions et risques](03-DECISIONS-QUESTIONS-RISQUES.md) — priorités, contradictions historiques et points à arbitrer.
- [État initial de l’environnement](04-ETAT-INITIAL-ENVIRONNEMENT.md) — fichiers, code/configuration réellement trouvés et limites d’accès.
- [Index de la documentation](README.md).

**Point d’arrêt :** cette consolidation correspond à la PARTIE I et est soumise à la revue de l’utilisateur. La PARTIE II (ingénierie détaillée de P1–P6, un sprint/phases à la fois) et la PARTIE III (audit agentique complet) ne sont pas commencées. Aucune approbation de ce document ne vaudra autorisation d’implémenter; toute instruction de développement devra être distincte et explicite.
