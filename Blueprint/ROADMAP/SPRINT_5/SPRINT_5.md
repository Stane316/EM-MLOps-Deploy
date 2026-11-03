# Sprint 5 — Extensions et finalisation
## Préparation documentaire de P6, sans exécution produit

**État documentaire :** `VALIDATED_BY_USER` — validation utilisateur reçue le 3 novembre 2026.  
**État produit P5 :** `BLOCKED_BY_P4_NOT_ATTESTED`; aucun livrable P5 produit n’est attesté.  
**État produit P6 :** `BLOCKED_BY_P5_NOT_ATTESTED`; aucun travail P6 produit n’est attesté.  
**Décision utilisateur actuelle :** l’utilisateur a validé les documentations Sprint 5 et Sprint 6 et autorisé Sprint 7 documentaire seulement. Ces validations n’attestent pas P5/P6 produit et n’autorisent aucune donnée, modèle, code, installation, test, CI, service, transfert, achat ou déploiement.  
**Source de vérité :** Cahier des charges officiel MLOps v3.0, déclaré approuvé par le Directeur par l’utilisateur; conservé inchangé.  
**Date :** 3 novembre 2026.

> Sprint 5 est un lot documentaire qui prépare la phase officielle P6; il ne renomme pas cette phase. La validation des dossiers Sprint 5 et Sprint 6 ne prouve pas P5 ni P6, ne satisfait pas P6→P5 et n’ouvre aucune exécution. L’utilisateur a ensuite autorisé Sprint 7 documentaire seulement; les phases officielles P1–P6 restent inchangées.

## 1. Décision de périmètre

Le mapping est **Sprint 5 documentaire → préparation de P6 — Extensions et finalisation**. Le présent dossier transforme les activités et livrables du PDF en prérequis, questions à résoudre, protocoles documentaires et preuves de sortie à produire seulement dans un cycle ultérieur autorisé. Il ne réalise pas les extensions, ne construit pas de pipeline, n’active pas le monitoring et ne mène pas de démonstration.

Le planning officiel demeure : P5 — Évaluation et entraînement (4 semaines indicatives, dépend de P4); P6 — Extensions et finalisation (4 semaines indicatives, dépend de P5). Ces durées sont des estimations relatives au démarrage officiel du projet; aucune date de départ n’est indiquée. Elles ne sont pas des engagements ni des estimations tirées des anciennes fiches de sprint.

| Phase officielle | Activités et livrables tels que définis par le PDF | État pertinent au présent dossier |
|---|---|---|
| P4 — Inférence de référence | Dépendance de P5; vérification ONNX, adaptateur d’inférence et tests hors ligne; livrable : inférence phishing hors ligne tracée (Tableau 9, p. 14). | P4 produit n’est pas attestée. La validation documentaire Sprint 3 n’en prouve pas la réalisation. |
| P5 — Évaluation et entraînement | Dépendance de P4; audit de PhiUSIIL, découpage, baselines, entraînement et comparaison au modèle de référence; rapports d’évaluation et modèles entraînés versionnés (Tableau 9, p. 14). | P5 produit n’est pas attestée; la validation documentaire Sprint 4 ne satisfait pas P4 et ne prouve pas P5. P5 reste bloquée. |
| P6 — Extensions et finalisation | Dépendance de P5; adaptateurs d’anomalies RT-IoT2022 et d’alertes AIT-ADS, préparation CI/CD et monitoring, documentation, démonstration; livrables : extensions, pipeline CI-ready, documentation, démonstration (Tableau 9, p. 14). | P6 n’est pas commencée/attestée comme produit; elle reste bloquée tant que P5 n’est pas démontrée et qu’un mandat produit distinct n’est pas donné. |

Le PDF précise p. 15 que le **déploiement contrôlé** relève d’une étape ultérieure à ce planning. « CI-ready », « préparation CI/CD » et « monitoring » ne sont donc pas reformulés ici en autorisation de servir un modèle, de créer un service ou de déployer.

## 2. Source officielle et métadonnées des sources P6

Les métadonnées de ce tableau sont celles rapportées au Tableau 6, p. 10. Elles ne proviennent pas d’une consultation des jeux et ne valident aucune copie, version, licence ou schéma réel.

| Usage P6 selon le Tableau 9 | Source et caractéristiques rapportées au Tableau 6 | Précautions données par le PDF | Inconnus non résolus |
|---|---|---|---|
| Anomalies réseau | UCI RT-IoT2022 (ID 942); 123 117 lignes, 83 caractéristiques, licence indiquée CC BY 4.0; domaine IoT. | Vérifier la cohérence des comptages par classe avant l’évaluation. | Version, date, fichiers, colonnes, labels réels, distributions, provenance détaillée et conditions d’une copie particulière. |
| Alertes | AIT Alert Data Set (Zenodo), nommé AIT-ADS au Tableau 9; 2 655 821 alertes synthétiques (Suricata, Wazuh, AMiner), licence indiquée CC BY 4.0. | Labels par phase d’attaque; commencer par un scénario borné. | Version, structure réelle, unité du label, correspondance entre alertes/incidents, distribution et conditions d’une copie particulière. |

Le Tableau 6 mentionne aussi SALAD-SOC et Microsoft GUIDE comme autres ressources d’alertes, mais le Tableau 9 sélectionne AIT-ADS pour P6. Ils ne sont pas adoptés comme source P6 par ce dossier. Toute modification du choix exigerait une décision documentée et ne résulterait pas de leur simple mention dans le PDF.

Avant un usage réel, les fiches de provenance doivent identifier source/version, date de récupération, licence, attribution, schéma, labels, transformations et autorisation d’usage. La déclaration CC BY 4.0 du PDF ne remplace ni la vérification de la source/version effective ni une revue des droits. Aucun de ces contrôles n’a été fait sur les artefacts.

## 3. Porte d’entrée P5 → P6

La dépendance officielle de P6 à P5 est impérative. La documentation Sprint 4 validée ne vaut pas exécution P5. P6 ne peut être évaluée ou exécutée avant qu’une preuve de fin de P5 soit disponible et qu’un mandat distinct couvre les opérations concernées.

| Condition avant toute activité P6 produit | Preuve attendue dans un futur cycle autorisé | Situation actuelle / règle si absente |
|---|---|---|
| P4 effectivement terminée | Livrable d’inférence hors ligne tracée et référence réelle identifiée, avec versions et interfaces pertinentes. | Non attestée; P5 reste bloquée. Aucun modèle consulté. |
| P5 effectivement terminée | Rapports d’évaluation et modèles entraînés versionnés; dossier de provenance et comparaison au modèle de référence; audit et protocole traçables. | Non attestée; aucun score, rapport de résultat, split ou modèle P5 produit. Pas de P6 produit. |
| Sources P6 autorisées et identifiées | Version exacte, provenance, licence applicable, schéma, unité/labels et finalité d’usage décidée pour RT-IoT2022/AIT-ADS. | Les artefacts n’ont pas été ouverts; versions et droits effectifs inconnus. Aucun accès sans autorisation distincte. |
| Méthodes par tâche définies | Définition du « normal », fenêtres et labels pour l’anomalie; unité de prédiction/label pour l’alerte; contrôles de fuite et entités liées dans le split. | Non définies sur des données réelles. Les choix futurs dépendent de l’audit. |
| Environnement, tests et preuves autorisés | Cible et mode, données/fixtures, étapes, critères, limites, arrêt, rétention et preuves couverts par un mandat. | Aucun test, runner, dépôt ou environnement P6 n’est établi par ce dossier. |
| Démonstration autorisée et bornée | Version exacte des sources/modèles, commandes et sorties; audience, support et limites décidés. | Pas de démonstration ni de résultat disponible. Aucune présentation produit autorisée ici. |

Tant que ces conditions ne sont pas réunies, chaque tâche produit demeure `BLOCKED` ou `NOT RUN` selon le sens exact. Un plan, une cible, un document validé ou un rapport d’état n’est pas une preuve qu’un adaptateur ou un modèle a fonctionné.

## 4. Méthode documentaire pour les deux familles d’extension

### 4.1 Anomalies réseau — RT-IoT2022

Avant le choix d’un modèle ou d’une métrique, le futur audit doit établir la définition de normal/anomalie, l’unité d’observation, la sémantique des labels, les fenêtres éventuelles, l’identité des entités liées et la cohérence des comptes par classe. Le PDF demande que la définition du « normal », des fenêtres et des labels précède le choix du modèle (méthode, p. 10).

Le protocole futur devra fixer un découpage qui conserve ensemble les entités liées, consigner les exclusions et contrôles de fuite, et n’ajuster les transformations que sur l’entraînement. Les métriques adaptées à la définition de la tâche restent à sélectionner après l’audit; le PDF n’établit pas ici un score chiffré pour l’extension anomalies. Il interdit de s’appuyer sur l’accuracy seule (méthode, p. 10).

### 4.2 Alertes — AIT-ADS

Le futur protocole doit définir si la prédiction porte sur une alerte, une file, un incident ou une autre unité justifiée, puis préserver la relation entre les entités liées dans le découpage. Le PDF demande une évaluation à l’unité du label (incident, file ou alerte) et indique que les labels d’AIT-ADS sont par phase d’attaque (Tableau 6 et méthode, p. 10). Le mapping entre ces concepts ne peut pas être deviné à partir du nom du dataset.

Commencer par un scénario borné est une précaution officielle. Le nombre de familles à documenter est deux — anomalies et alertes — et le Tableau 10, p. 16, vise au moins une évaluation documentée par famille. La mesure elle-même n’a pas été réalisée.

### 4.3 Règles transversales officielles

Le PDF (méthode p. 10) demande de distinguer URL, flux, alerte, incident et décision d’analyste; de faire correspondre le label à l’unité de prédiction; de versionner le mapping des labels; de garder les entités liées dans le split; de vérifier doublons/fuites; et d’ajuster les transformations sur l’entraînement seulement. Aucun mapping ou split n’est fixé dans ce dossier.

Les modèles/baselines de phishing attendus en P5 ne sont pas présumés compatibles avec des anomalies réseau ou des alertes. Leur réutilisation, adaptation, métrique ou seuil ne peut être décidée avant l’identification des tâches, données et interfaces réelles. Le nombre d’exemples ou de caractéristiques rapporté par le PDF ne constitue pas un audit, un résultat ou une autorisation.

## 5. Livrables P6 et niveau de preuve

### Livrables officiels

| Livrable P6 | Référence officielle | Preuves attendues plus tard, si autorisées |
|---|---|---|
| Extensions | Tableau 9, p. 14 : adaptateurs anomalies RT-IoT2022 et alertes AIT-ADS; Tableau 10, p. 16 : au moins une évaluation documentée par famille. | Sources et versions identifiées; contrats d’entrée/sortie décidés; unités/labels et protocoles précisés; rapports par famille; limites et métriques reliées à la version réellement évaluée. |
| Pipeline CI-ready | Tableau 9, p. 14; Tableau 8, p. 13 : fournisseur CI à identifier; exécution de la CLI sur fixtures, tests et vérification des rapports lorsque dépôt et runner sont disponibles. | Conception/artefacts autorisés, fournisseurs et environnements décidés, étapes et preuves documentées. Rien n’est installé ou exécuté dans ce paquet. |
| Documentation | Tableau 9, p. 14; section 8.5, p. 14 : documentation technique/fonctionnelle actualisée à chaque cycle, fiches de sources, guide d’usage CLI/dashboard. | Sources, schémas, protocoles, commandes, limites et changements alignés sur des éléments effectivement vérifiés. Aucun guide produit n’est actualisé ici. |
| Démonstration | Tableau 9, p. 14 et livrable général no 7, p. 15 : démonstration et support de démonstration. | Parcours, versions, entrées autorisées, commandes, rapports et limites préparés et approuvés; résultat constaté seulement lors d’une démo effectivement autorisée. |

### Rapport d’évaluation et traçabilité

Le livrable général no 4, p. 15, prévoit des rapports d’évaluation pour le phishing, puis les anomalies et alertes, aux formats Markdown et JSON. Le livrable no 5, p. 15, porte sur des modèles de baseline entraînés/versionnés avec dossier de provenance. Ces éléments décrivent les attendus du projet, pas des fichiers produits par ce Sprint 5 documentaire.

Un futur rapport doit rendre explicites au minimum : dataset et version; autorisation et licence applicable; tâche, unité d’observation/label et mapping; split et traitement des entités liées; transformations; modèle/version; paramètres et environnement si mesurés; métriques et supports; erreurs, limites et cas non évaluables; lien vers exécution et artefact lorsque ces éléments existent. Le schéma JSON exact et les métriques propres à chaque tâche restent à définir après audit.

## 6. Cibles officielles liées à P6 — état prévisionnel

Le PDF signale que les valeurs de Tableau 10 sont des cibles de conception et que les résultats réels sont établis par expérimentation. Les cibles pertinentes ici sont :

| Axe du Tableau 10 | Cible prospective | Interprétation et état |
|---|---|---|
| Anomalies et alertes | Au moins une évaluation documentée par famille (RT-IoT2022 et AIT-ADS), avec l’unité du label. | Prévision; aucune évaluation n’existe ici. |
| Performances techniques | Démarrage, durée d’un run, mémoire, CPU et stockage consignés sur une machine identifiée; seuils fixés après première mesure. | Aucune machine n’a été inspectée et aucune mesure n’a été prise; seuils non fixés. |
| Démonstration | Démonstration de bout en bout en une session; aucune intervention hors commandes prévues. | Cible prospective, jamais démontrée dans ce dossier. |
| Évolution vers l’exploitation | Dossier complet sur CI/CD, monitoring, rétention et retour arrière, examiné par revue documentaire. | Préparation documentaire future; ne signifie pas déploiement, service en production ni rollback testé. |

Le Tableau 10 contient aussi des critères généraux de qualité (notamment traçabilité, reproductibilité, rapports et parcours Web/CLI). Ils restent des objectifs de projet qui doivent être interprétés dans leur contexte; ce document ne les réaffecte pas tous à P6 et ne prétend pas les avoir contrôlés.

## 7. Recommandations documentaires pour la traçabilité

Les champs suivants sont des recommandations de preuve future, pas des champs officiels nouvellement imposés ni un schéma déjà approuvé :

| Élément à relier | Rôle dans l’évaluation | État actuel |
|---|---|---|
| Source, version, provenance et autorisation | Déterminer quelle ressource et quelle copie ont servi. | Versions et autorisations effectives inconnues; aucun jeu consulté. |
| Tâche, unité, labels et mapping versionné | Interpréter ce que prédit chaque extension. | Non établis sur les artefacts; ne pas inférer l’unité. |
| Règle de split et entités liées | Prévenir un chevauchement entre données d’apprentissage et d’évaluation. | Aucun split ou modèle P6. |
| Code/configuration/environnement, si autorisés et observés | Comprendre l’exécution réellement menée. | Aucun environnement, code produit ou configuration P6 contrôlé. |
| Run, modèle, protocole, mesures et rapport liés | Rendre chaque résultat vérifiable et limiter les claims. | Aucun run P6, aucune mesure ni rapport de résultats. |
| Limites, exclusions, erreurs et changements | Préserver les écarts et éviter une interprétation excessive. | Aucun résultat à décrire; contraintes à établir plus tard. |

Pas d’identifiant de run, métrique, version ou état `PASS` fictif. Les statuts futurs doivent distinguer `UNKNOWN`, `NOT RUN`, `BLOCKED` et une mesure effectivement obtenue. Les mesures de référence P5 restent séparées des nouveaux résultats P6.

## 8. Crosswalk des anciennes fiches — conservées, non promues

Les fichiers historiques S0–S7 demeurent à leur emplacement racine et ne sont ni remplacés ni absorbés par ce nouveau dossier. Le rapprochement thématique n’en fait pas des exigences P6.

| Fiche historique | Relation apparente | Traitement dans le présent dossier |
|---|---|---|
| [Ancienne Sprint 5 — provenance/revue humaine](../SPRINT_5_PROVENANCE_REVUE_HUMAINE.md) | Thème de provenance/revue pouvant croiser la traçabilité des livrables; différent du mapping Sprint 5 documentaire → P6. | Préservée; aucune de ses étapes, charge, rôles, décisions ou tests n’est reprise comme exigence officielle P6. |
| [Ancienne Sprint 6 — démo batch/observabilité/sécurité](../SPRINT_6_DEMO_BATCH_NON_PROD_SECURITE.md) | Thèmes de démonstration/monitoring similaires à certaines activités P6. | Préservée; la portée P6 provient uniquement du PDF, sans promotion des propositions historiques. |
| [Ancienne Sprint 7 — recette/rétrospective/clôture](../SPRINT_7_RECETTE_RETROSPECTIVE_CLOTURE.md) | Clôture historique; aucun mapping officiel P6 établi par son seul titre. | Préservée; non convertie en critères ou résultats P6. |
| [Sprint 4 runner/C1 conditionnel](../SPRINT_4_RUNNER_ISOLE_C1_CONDITIONNEL.md) et [Sprint 3 CLI/C0](../SPRINT_3_CLI_RAPPORT_WORKFLOW_C0.md) | Anciennes propositions de workflow, distinctes des phases P4/P5/P6. | Préservées; ne prouvent ni P4/P5/P6, ni ne définissent le pipeline CI-ready P6. |

## 9. Non-réalisations et restrictions

Aucun jeu RT-IoT2022, AIT-ADS ou autre dataset n’a été téléchargé, ouvert, lu, hashé ou parsé. Aucun modèle P5/P6, code produit, script, fixture, rapport de résultats, pipeline CI, monitoring, mesure machine, installation, environnement, test, compte, service, achat, transfert, déploiement ou démonstration n’a été créé ou exécuté. Aucun artefact R5 non-Markdown n’a été touché. Le PDF officiel demeure inchangé; aucun contenu externe n’a été consulté.

La préparation documentaire ne valide pas les licences, les schémas, la qualité, les labels, la reproductibilité, la sécurité, la performance ou la pertinence métier. `RAW_CODE_ONLY` demeure strict.

## 10. Porte de sortie documentaire et prochaine action

- Les activités, durées, dépendances, livrables et cibles officielles P6 sont reliés aux pages pertinentes du PDF.
- P5/P6 produit, les sources citées, les informations inconnues et les restrictions sont distingués.
- QA locale non destructive du paquet le 3 novembre 2026 : 5 Markdown, 33 liens locaux vers 13 cibles Markdown/PDF, aucune cible manquante; 19 blocs de tableaux/126 lignes, aucune erreur de largeur; aucune URL externe ou référence non-Markdown; ancres/fragments non vérifiés. Aucun artefact R5 non-Markdown n’a été touché.
- Les statuts, registres, navigation et manifeste sont synchronisés seulement après cette finalisation et cette QA.
- Sprint 0–6 sont `VALIDATED_BY_USER` comme documentation; l’utilisateur a autorisé Sprint 7 documentaire seulement, prêt pour revue (`READY_FOR_USER_REVIEW`) et hors P1–P6; cela ne crée pas P7. P1–P6 produit ne sont pas attestées, P5 reste bloquée par P4 et P6 par P5. Aucune validation documentaire n’autorise une action produit. Après revue de Sprint 7, attendre les corrections ou instructions avant tout autre sprint documentaire.

La validation des documentations Sprint 5 et Sprint 6 n’atteste pas P5/P6 produit et ne lève pas la dépendance officielle P6→P5. L’utilisateur a autorisé Sprint 7 documentaire seulement; aucune exécution P5/P6/S6/S7 n’est autorisée. Toute activité produit devra attendre les preuves de ses prérequis et un mandat distinct couvrant explicitement les accès et actions.

## Références

- [Cahier des charges officiel v3.0](../../Documentation/CAHIER_DES_CHARGES_OFFICIEL_EM_MLOPS_DEPLOY.pdf) — Tableau 6 et méthode, p. 10; Tableau 8, pp. 12–13; Tableau 9, p. 14; livrables et Tableau 10, pp. 15–16.
- [Notice permanente de référence](../../Documentation/00-REFERENCE-OFFICIELLE-CAHIER-DES-CHARGES.md).
- [Dossier Sprint 4](../SPRINT_4/README.md) — accepté comme documentation, sans preuve P4/P5 produit.
- [Registre P1–P6](../REGISTRE_AVANCEMENT_P1-P6.md) — à mettre à jour après la QA finale.
