# Objectifs et indicateurs — démonstration MLOps EM MLOps Deploy

**Phase :** R3 — Cas d’usage, objectifs et indicateurs  
**Date :** 26 octobre 2026  
**Statut :** proposition R3 établie sur le cas C1 ; orientation de cadrage validée par l’utilisateur. **Seuils et acceptation métier du directeur non reçus.**  
**Cas lié :** [R3_CHOIX_CAS_USAGE_DEMO.md](R3_CHOIX_CAS_USAGE_DEMO.md) — C1/UCI Phishing Websites candidat principal, C0 synthétique en repli, approche hybride conditionnelle.  
**Portée :** objectifs de démonstration et propositions de KPI. Aucun test, entraînement, traitement de dataset ou déploiement effectué.

## 1. Résumé des objectifs

La démonstration doit établir qu’un **modèle de cybersécurité de référence peut être géré comme un artefact traçable et soumis à évaluation et approbation**, et qu’on peut distinguer clairement les opérations simulées, exécutées, bloquées et non applicables.

Elle ne doit pas prétendre qu’EM MLOps détecte actuellement les attaques, qu’un modèle est apte à la production, qu’un processus métier est plus rapide sans baseline, ou qu’un service est opérationnel.

| ID | Objectif de démonstration | Résultat attendu | Responsable d’approbation |
|---|---|---|---|
| `O-01` | Rendre une version de modèle vérifiable de bout en bout. | Lier une version aux références d’entrée, code, configuration, environnement, exécution, métriques, artefact et décisions. | Approbateur métier/technique à confirmer. |
| `O-02` | Permettre une répétition contrôlée de l’expérience autorisée. | Reproduire un run ou expliquer les écarts à partir des versions/configurations consignées. | Référent ML/MLOps à confirmer. |
| `O-03` | Évaluer le classificateur sans masquer erreurs et limites. | Présenter métriques par classe, confusion matrix, critères de split et limites du dataset ; aucun seuil de déploiement improvisé. | Propriétaire métier à confirmer. |
| `O-04` | Séparer l’évaluation du modèle de la promotion et de l’action opérationnelle. | Une validation humaine explicite précède toute promotion réelle ; les étapes simulées sont étiquetées. | Directeur/propriétaire de la cible à confirmer. |
| `O-05` | Mesurer la valeur opérationnelle seulement avec une baseline fiable. | Mesurer la durée du cycle ou la complétude par rapport à une référence décrite, si le processus actuel est documenté. | Commanditaire et propriétaire du processus. |

## 2. Familles d’indicateurs

### 2.1 Métriques du modèle C1 — candidates pour R5

Les métriques ci-dessous évaluent les prédictions du modèle, **pas** la plateforme MLOps. Le choix est fondé sur la tâche candidate et la documentation de métriques (SRC-076–077). Les labels, le sens de la classe positive, l’équilibre de classes et le coût des erreurs restent à vérifier après audit du fichier autorisé.

| Mesure | Définition / présentation | Usage recommandé | Limite / décision en attente |
|---|---|---|---|
| **Matrice de confusion** | Effectifs TP, FP, FN, TN pour le seuil affiché ; présenter aussi les supports/classe réelle. | Rendre visibles les types d’erreur plutôt que résumer par un seul taux. | Le coût d’un FP ou FN et le seuil acceptable ne sont pas connus. |
| **Précision par classe** | Part des prédictions d’une classe qui sont correctes. | Aide à comprendre les faux positifs pour la classe suivie. | Une haute précision peut masquer des cas manqués ; dépend du seuil et de la distribution. |
| **Rappel par classe** | Part des éléments réels d’une classe retrouvés. | Aide à comprendre les faux négatifs et la couverture de détection. | Un rappel élevé peut augmenter les fausses alertes ; la tolérance relève du propriétaire métier. |
| **F1 et support par classe** | F1 comme synthèse précision/rappel ; le support indique le nombre d’exemples de chaque classe. | Résumé comparatif complémentaire, accompagné des valeurs précision/rappel et des supports. | F1 ne reflète pas à lui seul le coût opérationnel ou les conséquences des erreurs. |
| **Courbe précision-rappel / Average Precision** | Examiner le compromis précision/rappel sur les seuils si le modèle fournit des scores continus. | Utile pour comparer le comportement sur plusieurs seuils sans fixer arbitrairement un seuil unique. | La courbe dépend du jeu, de sa distribution et de la qualité des scores ; pas de cible minimale arrêtée. |
| **Accuracy** | Fraction de prédictions correctes au seuil choisi. | Mesure descriptive secondaire, à rapporter si utile. | Ne doit pas être l’indicateur unique : elle peut masquer la performance d’une classe minoritaire et les coûts d’erreur. |

**Règle de décision :** ne pas sélectionner le seuil de production ou de promotion à partir d’une métrique seule. Il faut d’abord connaître les conséquences métier des faux positifs/faux négatifs et les conditions d’emploi. Aucun seuil de précision, rappel, F1, AP ou accuracy n’est fixé dans cette phase.

### 2.2 KPI de la plateforme et du workflow MLOps — candidats de démonstration

| KPI | Définition opérationnelle proposée | Comment le mesurer | Cible/statut actuel |
|---|---|---|---|
| **Complétude de la provenance** | Runs disposant de toutes les métadonnées requises / runs dans l’ensemble de démonstration. Métadonnées candidates : identifiant/version du dataset, code, configuration, environnement/dépendances, paramètres, sortie de mesure, référence à l’artefact et statut. | Vérification d’un échantillon de runs et d’une fiche de métadonnées ; aucun payload sensible n’est nécessaire au KPI. | Cible chiffrée à faire approuver ; pour une promotion, provenance manquante = gate non satisfaite. |
| **Rejouabilité documentée** | Runs sélectionnés pour revue qui peuvent être relancés avec les références/versionnements documentés / runs sélectionnés. | Rejouer plus tard dans R5/R14 après autorisation ; comparer paramètres, versions et résultats selon une tolérance définie. | À définir après environnement et dataset ; ni répétition ni résultat n’ont été testés. |
| **Respect des approbations** | Promotions réalisées avec approbation explicite / promotions tentées. | Examiner les transitions de statut et leur trace d’approbation. | Invariant de conception proposé : aucune promotion réelle sans approbation. Aucune promotion n’a eu lieu. |
| **Complétion du workflow** | Étapes prévues et documentées avec état connu (PASS/FAIL/BLOCKED/NOT RUN/SIMULÉ) / étapes prévues. | Revue de la trace du workflow ; réel et simulé comptés séparément, sans assimiler `NOT RUN` à `PASS`. | Cible de démo à valider ; aucune étape produit n’a été exécutée. |
| **Durée d’un cycle** | Temps entre deux événements définis (par ex. soumission de version et décision d’approbation), pour un run autorisé. | Capturer des horodatages cohérents ; décrire d’abord le processus existant pour établir une baseline comparable. | Pas de durée de référence, d’objectif de réduction ni de seuil approuvé. |
| **Contrôle d’un déploiement / rollback** | Étapes de promotion, healthcheck et retour arrière réalisées conformément au plan autorisé. | Test contrôlé en R7/R14 seulement, sur une cible explicitement autorisée. | Hors R3 ; cible, opérations, mesures et autorisation inconnues. |

Ces KPI sont des définitions de mesure candidates. Pour un KPI destiné à une exploitation réelle, le propriétaire, la fréquence, la source de télémétrie, la rétention et l’action déclenchée doivent être définis avant son activation.

### 2.3 Données et contrôles de qualité — prérequis d’évaluation ultérieure

Aucune valeur n’est actuellement calculée. Après autorisation et audit du dataset, l’évaluation devra au minimum consigner :

- schéma et mapping de chaque label, classe positive, nombres par classe et lignes exclues ;
- valeurs manquantes, doublons et caractéristiques dérivées, avec version/hachage du fichier autorisé ;
- justification du split selon la provenance des exemples, les doublons ou regroupements et l’existence éventuelle de temps ;
- séparation stricte de l’entraînement, du réglage de seuil et du test ; prétraitements ajustés sans utiliser le test ;
- version du code/configuration, dépendances, environnement, graines lorsqu’elles sont applicables et limites de reproductibilité.

La procédure exacte de split et les contrôles de fuite dépendent du fichier et ne sont pas présumés à partir de la fiche UCI. Les pipelines et la séparation train/test réduisent certains risques de fuite, sans prouver à eux seuls l’absence de fuite (SRC-078).

## 3. Cibles et seuils — décisions laissées ouvertes

| Sujet | Proposition R3 | Pourquoi la cible ne peut pas être inventée |
|---|---|---|
| Performance minimale du classificateur | Définir les métriques descriptives ci-dessus et établir une baseline; fixer ensuite des seuils par cas. | Coût FP/FN, impact de l’action et labels non confirmés ; le dataset n’est pas audité. |
| Réduction du délai de mise à disposition | Mesurer une baseline actuelle puis le délai sur le workflow de démo, en définissant le début et la fin. | Processus actuel et données de durée inconnus ; le pourcentage de gain ne peut être justifié. |
| Disponibilité/latence du service | Ne pas en faire une promesse de R3 ; ajouter seulement si un serving réel et son utilisateur sont approuvés. | Cible, charge, SLO, matériel et réseau inconnus. |
| Faux positifs/faux négatifs acceptables | Analyser une matrice de coûts avec utilisateur/commanditaire et choisir un seuil sous contrôle humain. | Ni tâche aval ni coûts/risques métier ne sont confirmés. |
| Couverture de traçabilité | Définir les champs obligatoires et vérifier leur présence ; faire approuver la cible de complétude avant recette. | La valeur cible relève de l’acceptation du produit ; l’invariant de promotion ne remplace pas la validation globale. |
| Biais/sous-groupes | Identifier les dimensions pertinentes après examen autorisé des données et du contexte ; ne pas inventer de catégories. | La population et les caractéristiques permettant une analyse de sous-groupe ne sont pas connues. |

## 4. Protocole de mesure proposé pour les phases suivantes

1. **Avant un run :** permission et audit de données distincts ; identifier fichier/version, provenance, licence, labels et exclusions.
2. **Avant d’entraîner :** fixer la tâche et la classe positive ; documenter les erreurs attendues ; choisir un modèle baseline simple ; verrouiller les splits et la méthode de prétraitement.
3. **Pendant l’évaluation :** publier matrice de confusion, mesures par classe et courbe PR si applicable ; indiquer supports, seuils, données/split utilisés et ce qui n’a pas été testé.
4. **Éviter la fuite :** ne pas ajuster le prétraitement sur le test ; examiner les doublons/relations entre exemples et adapter le split si le contenu le justifie. Le protocole final dépend de l’audit de fichier (SRC-078).
5. **Pour les KPI plateforme :** horodater les étapes, référencer versions et décisions, distinguer simulation et exécution, consigner les statuts non exécutés et préserver la trace d’approbation.
6. **Pour le temps de cycle :** recueillir une baseline du processus réel seulement si le propriétaire autorise et décrit ce processus ; comparer avec la même définition de départ/fin.
7. **Avant un seuil ou un déploiement :** examiner les coûts d’erreur, l’incertitude, les conditions d’usage, la revue humaine et le plan de retrait/rollback ; validation métier et autorisation R7 distinctes.

Aucune expérience ou mesure de référence n’a été exécutée pendant R3.

## 5. Matrice de traçabilité objectif–KPI–preuve–statut

| Objectif | KPI principal | Preuve attendue dans une phase d’exécution ultérieure | Statut à date |
|---|---|---|---|
| `O-01` Traçabilité | Complétude de provenance | Enregistrement de run reliant source, code/configuration/environnement, évaluation, artefact et statut. | Définition proposée ; outil et exécution non décidés. |
| `O-02` Reproductibilité | Rejouabilité documentée | Protocole de reproduction, versions verrouillées et comparaison d’un run autorisé. | À tester après autorisation R5 ; aucune reproduction effectuée. |
| `O-03` Évaluation lisible | Métriques par classe + matrice de confusion, courbe PR si applicable | Résultats annotés avec version/split/supports/seuils et limites ; test indépendant réservé à R5/R14. | Métriques proposées ; aucune valeur calculée, labels/seuils non confirmés. |
| `O-04` Promotion humaine contrôlée | Respect des approbations et statut réel/simulé | Trace d’approbation, transitions de statut, healthcheck et rollback si autorisés. | Règle de conception proposée ; aucun rôle ni déploiement confirmé. |
| `O-05` Valeur temporelle | Durée de cycle mesurée | Baseline documentée, horodatages et comparaison de périmètre identique. | Pas de baseline ; aucune réduction revendiquée. |

## 6. Source, limites et décisions

- Brief, tâches candidates, objectifs généraux et utilisateurs hypothétiques : `ETAT_DES_LIEUX_BESOINS.md` et plan directeur.
- Métriques classification, précision-rappel et rapport par classe : SRC-076–077.
- Fuite, séparation train/test et pipelines : SRC-078.
- Simplicité/objectifs et mesure des systèmes ML : SRC-074–075.
- Métadonnées et limites des candidats : SRC-025–027, SRC-062, SRC-079–080.
- Contexte EM-AUTH et site officiel : SRC-067–073 ; aucun de ces éléments ne confirme un seuil d’acceptation EM MLOps.

**Décisions réservées :** le propriétaire métier/directeur doit confirmer le problème, utilisateur, coût d’erreur, seuils, baseline et critères de recette. L’approbation utilisateur de la recommandation ne permet pas de choisir ces seuils à la place des personnes responsables.

**Gates :** données et entraînement en R5 seulement après autorisation et audit ; cible réelle en R7 seulement après approbation distincte ; code produit après validation du cahier des charges par le directeur. R3 n’accorde aucune de ces permissions.
