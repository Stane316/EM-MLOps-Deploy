# Sprint 1 — Socle applicatif : préparation documentaire du périmètre P2

**Projet :** EM MLOps Deploy  
**Format :** dossier de sprint documentaire, organisé en trois sous-sprints autonomes  
**Statut :** `VALIDATED_BY_USER` le 3 novembre 2026 — validation documentaire seulement; aucun développement de P2 n’est attesté comme commencé.  
**État documentaire courant :** Sprint 0–6 sont `VALIDATED_BY_USER` comme documentation; l’utilisateur a autorisé Sprint 7 documentaire seulement, prêt pour revue (`READY_FOR_USER_REVIEW`) et hors P1–P6; cela ne crée pas P7. P1–P6 produit ne sont pas attestées, P5 reste bloquée par P4 et P6 par P5. Aucune validation documentaire n’autorise une action produit. Après revue de Sprint 7, attendre les corrections ou instructions avant tout autre sprint documentaire.
**Correspondance officielle tracée :** Sprint 1 prépare documentairement le périmètre de **P2 — Socle applicatif** (PDF v3.0, p. 14); il ne renomme pas P2 et ne l’exécute pas.  
**Source prioritaire :** PDF officiel v3.0, en particulier pp. 11–14; les versions exactes restent à revalider avant toute implémentation autorisée.

> **Limite de statut essentielle.** L’approbation du plan Sprint 0 n’a pas réalisé les livrables métier de P1 (spécification technique, maquettes et backlog), ni autorisé l’exécution produit. Le PDF établit P1 comme prérequis officiel de P2. Le présent dossier organise le travail documentaire à accomplir pour préparer le socle; la réalisation de P1 et l’implémentation P2 restent des portes séparées.

## 1. Objet et résultat

Définir comment documenter le socle applicatif prescrit par P2, en restant aligné sur le cahier officiel et les livrables P1 qui devront exister avant tout développement. Le dossier précise le périmètre, les entrées, les décisions techniques à vérifier, les contrats à préparer, les critères de preuve et les blocages. Il ne constitue ni une spécification produit finale, ni un backlog de code approuvé, ni une autorisation de construire l’application.

### Résultat documentaire visé

- une matrice de traçabilité **Sprint 0/P1 documenté → livrables officiels P1 à réaliser → activités/livrables P2 du PDF → sous-sprint → critère/preuve future**;
- un registre de prérequis, choix officiels, propositions et inconnues, notamment la frontière entre P2 et les phases P3–P6;
- une note de compatibilité pour les outils/version candidates prescrits ou cités par le PDF, raccordée aux recherches techniques préparatoires du 3 novembre 2026;
- une description documentaire des modules/services, de la base applicative SQLite, du catalogue, des états, des rapports, de la CLI et du dashboard de base;
- un plan de tests futur et un backlog conceptuel de P2 avec préconditions, sans exécution;
- un statut documentaire (`VALIDATED_BY_USER`) distinct de l’état d’exécution officielle P1/P2.

## 2. Sources, faits et hiérarchie

### 2.1 Sources actives

1. `Documentation/CAHIER_DES_CHARGES_OFFICIEL_EM_MLOPS_DEPLOY.pdf` — source de vérité immuable; notamment Tableau 7, Tableau 8, Tableau 9 et critères des pp. 11–16.
2. `Documentation/00-REFERENCE-OFFICIELLE-CAHIER-DES-CHARGES.md` — règles de priorité et de conservation.
3. Dossier Sprint 0 validé par l’utilisateur : `ROADMAP/SPRINT_0/README.md`, `SPRINT_0.md` et les fiches 0-01/0-02/0-03. Leur validation est documentaire; elle ne prouve pas que P1 a été exécutée.
4. `Documentation/05-RECHERCHE-TECHNIQUE-ET-RECOMMANDATIONS.md` — recherche de versions/compatibilité datée du 3 novembre 2026, recommandations non adoptées et non installées.
5. `Documentation/04-ETAT-INITIAL-ENVIRONNEMENT.md` — résumé du rapport utilisateur Windows, valeurs rapportées, limites et absence de vérification indépendante.
6. `ROADMAP/REGISTRE_AVANCEMENT_P1-P6.md` — état officiel des phases, dépendances et durée P2.

### 2.2 Sources historiques à ne pas promouvoir

- `ROADMAP/SPRINT_1_STACK_VERSIONS_MACHINE_COUTS.md` — ancienne fiche S1.1–S1.7, matière comparative à réconcilier;
- anciennes fiches S0–S7 et leurs décisions, estimations, fournisseurs, modèles et critères;
- R4, R6, R11, R12, R15, R16 et anciennes recherches — références de contexte seulement, chaque élément retenu devant être rapproché du PDF actif.

Conserver les faits et limites utiles, mais ne pas reprendre une ancienne recommandation comme décision validée. Toute version présentée comme candidate est datée et révisable; une compatibilité de métadonnées n’est pas un test sur le PC utilisateur.

### 2.3 Étiquetage obligatoire

- `OFFICIEL PDF` : exigence, outil ou dépendance explicitement prescrits;
- `VALIDÉ PAR L’UTILISATEUR` : validation de la structure documentaire Sprint 0/Sprint 1; n’équivaut pas à une décision du Directeur sur un choix produit;
- `FAIT RAPPORTÉ` : rapport de machine reçu de l’utilisateur, non vérifié indépendamment;
- `RECOMMANDATION CANDIDATE` : option de travail issue d’un mémo/recherche, non adoptée;
- `À DÉCIDER / INCONNU` : version exacte, capacité, politique ou critère non confirmé;
- `NOT RUN` : aucun test produit ou installation exécuté dans ce cycle.

## 3. Correspondance avec le PDF v3.0

Le rapprochement n’est pas supposé : il est fondé sur le contenu des phases et livrables du Tableau 9, p. 14.

| Élément | Exigence officielle du PDF | Couverture documentaire Sprint 1 | État/limite |
|---|---|---|---|
| Identifiant officiel | P2 — Socle applicatif; 4 semaines indicatives; dépend de P1. | Sprint 1 est la numérotation de livraison demandée; son contenu prépare le périmètre de P2. | Le PDF conserve P1–P6 et leurs durées; aucune durée de sprint additionnelle n’est fixée. |
| Services applicatifs | Services communs aux interfaces et règles métier. | Sprint 1-03 prépare la définition et les contrats logiques des services nécessaires au socle. | Aucun service, API ou code créé. |
| Base | SQLite pour métadonnées applicatives. | Sprint 1-02/03 documente le rôle de SQLite, les frontières logiques et les inconnues restant dépendantes de P1. | Aucune base, migration, ORM ou fichier SQLite créé. |
| Catalogue et états | Catalogue, statuts et références au socle; états définis en conception. | Sprint 1-03 précise les tâches de conception, les champs à reprendre de P1 et les critères futurs. | Aucun manifeste, catalogue de produit ou état exécuté. |
| Rapports | Génération de rapports Markdown et JSON versionné, prévue par le PDF. | Sprint 1-03 planifie contrats, cohérence et preuves futures. | Pas de générateur, schéma exécutable, rapport de run ou test produit. |
| CLI et dashboard | CLI de base et dashboard de base; mêmes services. | Sprint 1-03 prépare les contrats P2 en réutilisant les interfaces P1 une fois P1 réalisé. | Les six commandes/six écrans du PDF sont héritage P1 à spécifier; aucune interface construite. |
| Livrable P2 | « Socle Web + CLI avec catalogue et rapports ». | Paquet documentaire pour définir le périmètre et les critères d’acceptation de ce socle. | Ne constitue pas ce livrable produit. |
| Phases suivantes | P3 simulation/runner/MLflow; P4 ONNX; P5 audit, entraînement/évaluation; P6 adaptateurs, CI/CD, monitoring, documentation et démo. | Un tableau de frontières les garde hors du backlog P2 sauf dépendance explicitement prescrite. | Aucun travail P3–P6 anticipé. |

**Conclusion du mapping :** il est défendable d’indiquer `Sprint 1 ↔ préparation documentaire de P2` pour la structure de planification, parce que les activités et le livrable se recoupent explicitement à la p. 14. Cela ne signifie ni `Sprint 1 = phase officielle P2` pour le PDF, ni `P2 commencée`, ni `P1 achevée`.

## 4. Périmètre, exclusions et frontières des phases

### Inclus dans la documentation de Sprint 1

- vérifier les entrées P1 réellement disponibles et signaler les livrables P1 non réalisés;
- détailler la traçabilité de P2 au PDF;
- organiser les outils officiels du PDF par rôle et phase d’usage;
- réconcilier les candidats de versions avec la recherche technique datée et les informations rapportées sur Windows;
- préparer le design documentaire du socle P2 : services applicatifs, SQLite, catalogue, états, rapports, CLI et dashboard de base;
- établir le plan de tests de conception/acceptation à écrire avant tout code futur;
- établir risques, questions, dépendances, critères de passage et backlog conceptuel P2.

### Exclusions explicites

- code, service, interface, endpoint, base, migration, modèle de données physique ou dépôt configuré;
- installation, mise à jour, résolution de dépendances, création d’environnement virtuel ou commande sur le PC utilisateur;
- test produit, benchmark, entraînement, inférence, test d’API, CI, scan ou validation de compatibilité matérielle;
- téléchargement ou inspection de données, modèles, poids, images ou packages;
- activation ou configuration d’un compte/service cloud, fournisseur, DNS, domaine, achat, transfert ou déploiement;
- coûts/comparaison d’hébergement tiers non exigés par le périmètre P2 local du PDF;
- MLflow Tracking (intégration du runner en P3), ONNX Runtime/inférence (P4), audit de données, entraînement et évaluation (P5), adaptateurs anomalies/alertes, CI/CD et monitoring (P6);
- Kubernetes, DVC, KFP, FastAPI/BentoML, MCP, crawling, automatisation de navigateur ou autre fonction non fondée dans le PDF;
- ouverture, lecture, hash ou parsing de fichiers R5 non-Markdown; R5 reste `RAW_CODE_ONLY`.

### Frontière P1 → P2

Le PDF rend P2 dépendante de P1. Avant toute implémentation P2, il faut disposer de la spécification technique, des maquettes et du backlog P1 requis et faire lever les blocages. Sprint 0 a documenté comment produire ces livrables; sa validation ne les a pas matérialisés. Le présent dossier peut préparer les contrats et critères P2, mais si un détail dépend d’une décision ou maquette P1 absente, il reste `BLOCKED`/`À VALIDER`.

## 5. Réconciliation de l’ancien Sprint 1

| Ancien volet S1.1–S1.7 | Disposition dans le dossier actif | Justification |
|---|---|---|
| S1.1 — Entrées S0 et critères | Adapter dans Sprint 1-01 comme vérification des documents P1, exigences du PDF et porte vers P2. | Le Sprint 0 validé est une documentation de planification; aucune décision métier ancienne n’est réactivée. |
| S1.2 — Machine/capacité/permission | Référer au rapport reçu et au mémo, dans Sprint 1-02; garder les valeurs `FAIT RAPPORTÉ`, sans inspection ni nouvelle collecte. | L’accès, les performances, l’espace disponible et l’autorisation d’usage ne sont pas établis par le rapport. |
| S1.3 — Stack, versions et licences | Reprendre seulement le stack officialisé dans le PDF; actualiser la compatibilité à partir du mémo du 3 novembre. | Pas de nouvelle stack générique; versions exactes à valider avant installation. |
| S1.4 — Persistance/tracking/interfaces | Limiter au P2 : SQLite applicative, catalogue, états, rapports, CLI/dashboard de base; garder MLflow pour P3. | Les offres externes/DB additionnelles n’appartiennent pas au socle local de P2 dans le PDF. |
| S1.5 — Hébergement, région, coûts | Écarter du périmètre actif P2; garder les coûts d’équipement/énergie comme inconnus si une décision ultérieure les exige. | Le PDF place le développement en local et traite la préparation d’un environnement dédié comme étape ultérieure; pas de fournisseur/achat dans P2. |
| S1.6 — Choix/récupération d’un modèle | Reporter à P4/P5 selon les tâches du PDF; aucune sélection, récupération ou inspection en Sprint 1. | Le modèle ONNX est une référence de P4; les données et entraînements relèvent de P5; les sources sont déjà décrites par le PDF. |
| S1.7 — Tests, dossier et porte | Adapter dans Sprint 1-03 pour critères de conception/test futur et statut documentaire. | Un plan de tests ne vaut pas exécution; aucune décision n’autorise le développement. |
| Estimation 10–16 h / 1–3 semaines | Garder comme estimation historique de l’ancienne fiche, non reprise comme charge officielle ou estimation active. | Le PDF donne 4 semaines indicatives à P2; il ne fournit pas de durée Sprint 1 séparée. |

## 6. Découpage et dépendances des sous-sprints

| Sous-sprint | Intitulé | Niveau d’effort documentaire proposé | Dépendances | Résultat attendu |
|---|---|---|---|---|
| **Sprint 1-01** | Prérequis, traçabilité P1→P2 et limites | Moyen | PDF v3.0; Sprint 0 `VALIDATED_BY_USER`; inventaire des artefacts P1 effectivement réalisés. | Matrice de passage et liste `READY/BLOCKED/UNKNOWN`; aucune tâche P1/P2 considérée exécutée sans preuve. |
| **Sprint 1-02** | Baseline technique, versions candidates et environnement local | Moyen | Sprint 1-01; PDF pp. 11–14; mémo technique du 3 novembre; rapport PC utilisateur résumé. | Matrice de stack/versions/compatibilité avec couples Python-dépendances non résolus et questions d’installation différées. |
| **Sprint 1-03** | Conception du socle P2, tests futurs, backlog et sortie | Moyen | Sprint 1-01 et 1-02; spécification/maquettes/backlog P1 si déjà disponibles, sinon blocages explicités. | Contrats/documentation pour services, SQLite, catalogue, états, rapports, CLI/dashboard de base et porte P2. |

Ces niveaux sont des estimations documentaires de catégorie (`Moyen`), non des durées officiellement fixées. La durée de **4 semaines** reste attachée à la phase officielle P2 dans le PDF et n’est pas changée par les trois fiches.

## 7. Rôles

| Rôle | Responsabilités dans ce dossier documentaire | Autorité/limite |
|---|---|---|
| Agent documentaire | Relire les sources actives, préparer la traçabilité, les contrats logiques, la matrice de versions, le plan de tests futur et le backlog documentaire; signaler les blocages. | Aucun code, test, installation, service, dépense ou choix non soutenu par la source. |
| Utilisateur / porteur | L’utilisateur a validé les documentations Sprint 0–6 et autorisé Sprint 7 documentaire seulement; le dossier Sprint 7 complémentaire est `READY_FOR_USER_REVIEW`. | Cette validation et cette autorisation ne prouvent aucune réalisation P1–P6, approbation produit ou autorisation d’implémentation. |
| Directeur / commanditaire | Confirmer les décisions métier, arbitrer les éléments réellement ouverts et approuver les livrables de P1/P2 qui relèvent de lui. | Aucune décision de stack ou autorisation d’opération n’est inventée dans ce dossier. |

Pas d’owner tiers, d’équipe IT, de finance, de sécurité ou de fournisseur supposé. Si un responsable est requis, inscrire `À DÉSIGNER` plutôt que lui attribuer un rôle réel.

## 8. Questions ouvertes à rendre visibles

1. Les livrables P1 de réalisation (spécification technique, maquettes, backlog) ont-ils été produits et approuvés? Pour l’instant, la réponse attestée est `NON DOCUMENTÉ / NON EXÉCUTÉ`.
2. Quel statut explicite donne le Directeur à l’entrée P1 requise par le PDF avant l’ouverture opérationnelle de P2?
3. Quelle version Python est compatible avec les contraintes du poste et de toutes les dépendances réellement retenues : série 3.14 candidate ou série 3.11 rapportée? Aucun choix n’est pris.
4. Le rapport Windows décrit-il toujours l’état courant du poste, et le poste est-il autorisé/disponible pour le développement futur? Aucun nouvel accès n’est demandé ici.
5. Quelles exigences P1 validées définissent précisément les champs du catalogue, les états, rapports, contrôles et erreurs CLI/Web? Si elles manquent, laisser les détails dépendants `BLOCKED`.
6. Quelles tâches et règles appartiennent exclusivement à P2, et lesquelles attendent P3 (runner/MLflow), P4 (ONNX) ou P5 (données/évaluation)? Le PDF donne la séparation générale; les contrats fins restent à écrire à partir des livrables P1.
7. Si un coût local ou une politique d’installation doit bloquer P2, quelle information et quelle autorité sont requises? Pas d’estimation de fournisseur ni de budget inventé.
8. Quel est le critère humain d’acceptation des documents Sprint 1, et quelle autorisation distincte serait nécessaire avant tout travail technique?

Ces questions ne rendent pas la documentation du plan impossible; elles déterminent les éléments à classer `OPEN`, `BLOCKED` ou `À DÉCIDER`. Ne pas solliciter/recevoir une autorisation d’implémentation par défaut.

## 9. Critères d’acceptation du paquet documentaire Sprint 1

- [x] Le mapping Sprint 1/P2 est justifié par la p. 14 du PDF et décrit comme correspondance de livraison documentaire, sans modifier P1–P6.
- [x] La dépendance officielle P2 qui requiert P1 est conservée; la validation de Sprint 0 n’est pas présentée comme une P1 exécutée.
- [x] Toutes les activités et le livrable officiels P2 sont couverts par les sous-sprints ou justifiés comme exclus.
- [x] Les activités P3–P6 ne sont pas importées dans le socle P2, sauf mention d’une dépendance/limite.
- [x] Les outils restent ceux du PDF; les versions candidates viennent du mémo daté et sont explicitement non installées/non verrouillées.
- [x] Les incompatibilités/unknowns Python 3.11/3.14 et l’état rapporté du PC sont clairement exposés.
- [x] L’ancien Sprint 1, son estimation 10–16 h et ses choix de fournisseurs/modèles sont réconciliés, non promus comme décision active.
- [x] Les tests P2 sont planifiés comme cibles futures et marqués `NOT RUN`.
- [x] Aucun code, test produit, installation, commande PC, téléchargement, compte, service, achat, accès ou déploiement n’est effectué.
- [x] Le paquet comporte son index, document maître et trois sous-sprints autonomes; l’utilisateur l’a validé avant d’autoriser séparément la documentation Sprint 2.

## 10. Risques et garde-fous

| Risque | Conséquence | Garde-fou |
|---|---|---|
| Confondre validation du dossier Sprint 0 avec réalisation des livrables P1 | P2 démarrée sans prérequis officiel | Afficher le statut P1 séparément et garder la porte d’implémentation fermée. |
| Importer les sept anciens sous-sprints et leurs estimations tels quels | Scope P2 gonflé, décisions historiques réactivées | Utiliser le crosswalk §5; préserver l’ancien fichier en lecture/référence seulement. |
| Traiter les versions du mémo comme verrouillées | Installation non compatible ou non approuvée | Les appeler candidates, revalider juste avant une éventuelle installation autorisée. |
| Mélanger les SQLite app et MLflow ou avancer MLflow en P2 | Architecture/phase incohérente | SQLite applicative en P2; tracking MLflow relève de P3 selon le PDF et reste distinct. |
| Ajouter des fournisseurs, coûts, GPU ou modèle sans besoin officiel | Dépenses/transferts/fonctions non autorisés | Exclusions explicites; tout changement de périmètre exige une source/décision séparée. |
| Présenter le rapport PC comme test de compatibilité | Fausse assurance sur capacité/installation | Étiqueter `FAIT RAPPORTÉ`; sondes incomplètes; aucun test matériel. |
| Commencer le code du fait de la validation documentaire | Travail produit non autorisé | Porte d’implémentation distincte et fermée dans README, registre et fiches. |

## 11. QA documentaire réalisée

QA non destructive du paquet Sprint 1 au moment de sa remise initiale, le 3 novembre 2026 : 19 fichiers Markdown du périmètre relus; 282 liens/destinations locales vérifiés, 0 manquant; 5 références R5 non-Markdown exclues sans ouverture/lecture/hash/parsing; 22 liens externes non récupérés. Cinquante-cinq blocs de tableaux et 481 lignes contrôlés hors tableau-registre du manifeste, 0 incohérence de largeur. Le manifeste comptait alors 151 IDs BPL uniques/continus; tailles/SHA-256 des 14 ressources inscrites vérifiées après synchronisation, manifeste auto-exclu. Les statuts et index ont été synchronisés après les validations utilisateur; voir le README Sprint 7 pour la QA locale du paquet complémentaire le plus récent; la QA consolidée finale S0–S7 est rapportée dans `CHANGELOG.md`. Cette QA porte sur la documentation seulement; aucun test produit ou contrôle dynamique.

## 12. Statut de transition documentaire et portes courantes

Sprint 0–6 sont `VALIDATED_BY_USER` comme documentation; l’utilisateur a autorisé Sprint 7 documentaire seulement, prêt pour revue (`READY_FOR_USER_REVIEW`) et hors P1–P6; cela ne crée pas P7. P1–P6 produit ne sont pas attestées, P5 reste bloquée par P4 et P6 par P5. Aucune validation documentaire n’autorise une action produit. Après revue de Sprint 7, attendre les corrections ou instructions avant tout autre sprint documentaire.

Après présentation du dossier Sprint 7 :
1. présenter le paquet et les résultats réels de QA documentaire;
2. attendre les corrections ou instructions de l’utilisateur avant tout autre sprint documentaire;
3. ne pas assimiler la validation documentaire Sprint 5 ou l’autorisation documentaire Sprint 6 à une autorisation d’exécution P5/P6/S6;
4. ne pas interpréter une validation documentaire comme réalisation de P1/P2/P3/P4/P5/P6 ou comme approbation du Directeur;
5. garder toute implémentation, tout test produit, accès modèle/données et acte externe soumis à une autorisation distincte.

**État courant :** Sprint 0–6 sont `VALIDATED_BY_USER` comme documentation; l’utilisateur a autorisé Sprint 7 documentaire seulement, prêt pour revue (`READY_FOR_USER_REVIEW`) et hors P1–P6; cela ne crée pas P7. P1–P6 produit ne sont pas attestées, P5 reste bloquée par P4 et P6 par P5. Aucune validation documentaire n’autorise une action produit. Après revue de Sprint 7, attendre les corrections ou instructions avant tout autre sprint documentaire.

## 13. Prompt autonome de lancement documentaire Sprint 1 (trace historique)

> **Note de statut :** le prompt ci-dessous décrit la mission documentaire Sprint 1, désormais terminée et validée par l’utilisateur. Sa consigne d’attendre avant Sprint 2 est historique; Sprint 2 a depuis été validé comme documentation et Sprint 3 documentaire a été autorisé séparément. Les interdictions produit restent en vigueur.
>
> Documente uniquement Sprint 1 dans `ROADMAP/SPRINT_1/`, après la validation utilisateur de Sprint 0. Lis d’abord le PDF officiel v3.0 et utilise-le comme source de vérité. Le mapping explicite est : Sprint 1 = paquet documentaire préparant P2 — Socle applicatif (activités/livrable du Tableau 9, p. 14), et non renommage ou exécution de P2. Maintiens explicitement le fait que P2 dépend de P1 et constate que la validation du dossier Sprint 0 n’a pas réalisé la spécification, les maquettes ou le backlog officiels de P1.
>
> Crée un README, un document maître et les fiches autonomes Sprint 1-01/02/03. Adapte l’ancien `SPRINT_1_STACK_VERSIONS_MACHINE_COUTS.md` par un crosswalk; ne reprends pas sans preuve ses options cloud, coûts, DVC/KFP, modèle, estimation ou décisions. Limite le périmètre au socle P2 du PDF : services applicatifs, SQLite, catalogue, états, génération de rapports, CLI de base et dashboard de base. Garde MLflow pour P3, ONNX pour P4, les données/évaluation pour P5, les extensions et CI/CD/monitoring pour P6.
>
> Utilise `Documentation/05-RECHERCHE-TECHNIQUE-ET-RECOMMANDATIONS.md` pour les candidats de versions; revalide les versions comme nécessaires au moment d’une future implémentation, sans installation maintenant. Traite le rapport PC comme information rapportée. Ne relance pas l’ancien script Windows. Respecte `RAW_CODE_ONLY` et n’ouvre/lis/hash/parse aucun artefact R5 non-Markdown.
>
> Ne modifie pas le PDF, n’écris pas de code produit, n’installe pas de dépendances, n’exécute pas de tests produit, ne télécharge pas de données/modèles, ne crée pas de compte/service, n’achète rien, ne déploie rien, ne crée pas de PR et ne pousse/fusionne aucun changement. Planifie seulement les validations futures et marque-les `NOT RUN`. À la fin, présente la documentation Sprint 1 et la QA réellement effectuée; arrête-toi et attends l’approbation explicite avant Sprint 2.
