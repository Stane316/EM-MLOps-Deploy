# Roadmap détaillée — EM MLOps Deploy

**Dossier :** `Blueprint/ROADMAP/`  
**Index documentaire mis à jour :** 3 novembre 2026 · **Dernier relevé détaillé des anciennes phases de planification :** 28 octobre 2026.

> **Référence officielle active du projet :** [cahier des charges v3.0](../Documentation/CAHIER_DES_CHARGES_OFFICIEL_EM_MLOPS_DEPLOY.pdf), déclaré approuvé par le Directeur selon l’utilisateur · [notice permanente](../Documentation/00-REFERENCE-OFFICIELLE-CAHIER-DES-CHARGES.md). Les roadmaps et cahiers V0.1/V2/V3 de travail et les livrables R16 ci-dessous sont conservés comme traces historiques; ils ne prévalent pas sur le PDF.
>
> **Mise à jour du 3 novembre 2026 :** la roadmap officielle demeure P1–P6, sans renommage. L’utilisateur a validé Sprint 0–6 comme documentation et autorisé Sprint 7 documentaire seulement. Sprint 5 prépare P6; Sprint 6 est un complément documentaire validé hors P1–P6; Sprint 7 est un complément `READY_FOR_USER_REVIEW`, sans P7. P6 officielle reste 4 semaines indicatives et dépend de P5; ses activités incluent déjà adaptateurs, CI/CD/monitoring, documentation et démonstration. P1–P6 produit ne sont pas attestées; P5/P6 restent bloquées par leurs dépendances. PDF inchangé; aucun travail produit.

## Plan actif indiqué par le cahier officiel

Le plan du projet dans le PDF v3.0 reste **P1–P6**, pour 19 semaines indicatives (2 + 4 + 3 + 2 + 4 + 4), sans date de démarrage fixée. Les dossiers Sprint 0–5 organisent les correspondances documentaires P1–P6 sans réaliser leurs livrables. Sprint 5, validé comme documentation, prépare P6. Sprint 6 et Sprint 7 sont des compléments documentaires hors phases officielles; Sprint 7 est en revue. Aucun de ces dossiers ne crée P7, ne change une durée ou ne prouve l’exécution de P1–P6 produit. P5/P6 restent bloquées par leurs prérequis.

- [Dossier Sprint 0 — document maître](SPRINT_0/SPRINT_0.md), avec [Sprint 0-01](SPRINT_0/SPRINT_0-01_CADRAGE_BESOIN_PERIMETRE.md), [Sprint 0-02](SPRINT_0/SPRINT_0-02_CONCEPTION_DOMAINES_INTERFACES.md) et [Sprint 0-03](SPRINT_0/SPRINT_0-03_TESTS_ENVIRONNEMENT_BACKLOG.md) — `VALIDATED_BY_USER`; paquet documentaire uniquement, ne constitue pas la réalisation de P1.
- [Dossier Sprint 1 — document maître](SPRINT_1/SPRINT_1.md), avec [Sprint 1-01](SPRINT_1/SPRINT_1-01_PREREQUIS_TRACEABILITE_P1_P2.md), [Sprint 1-02](SPRINT_1/SPRINT_1-02_BASE_TECHNIQUE_VERSIONS_ENVIRONNEMENT.md) et [Sprint 1-03](SPRINT_1/SPRINT_1-03_CONCEPTION_SOCLE_P2_TESTS_BACKLOG.md) — `VALIDATED_BY_USER` le 3 novembre 2026; préparation documentaire P2 seulement; P1/P2 produit non attestées comme réalisées.
- [Dossier Sprint 2 — document maître](SPRINT_2/SPRINT_2.md), avec [Sprint 2-01](SPRINT_2/SPRINT_2-01_PREREQUIS_P2_P3_TRACEABILITE.md), [Sprint 2-02](SPRINT_2/SPRINT_2-02_FIXTURES_SYNTHETIQUES_RUNNER.md) et [Sprint 2-03](SPRINT_2/SPRINT_2-03_ERREURS_MLFLOW_TESTS_SCENARIOS.md) — `VALIDATED_BY_USER` comme documentation; correspondance à P3, trois semaines indicatives et dépendance P2 conservées; P3 produit non attestée.
- [Dossier Sprint 3 — document maître](SPRINT_3/SPRINT_3.md), avec [Sprint 3-01](SPRINT_3/SPRINT_3-01_PREREQUIS_P3_P4_TRACEABILITE.md), [Sprint 3-02](SPRINT_3/SPRINT_3-02_MODELE_ONNX_ADAPTATEUR_INFERENCE.md) et [Sprint 3-03](SPRINT_3/SPRINT_3-03_TESTS_HORS_LIGNE_TRACEABILITE.md) — `VALIDATED_BY_USER` comme documentation; correspondance à P4, deux semaines indicatives et dépendance P3 conservées; P3/P4 produit non attestées, tests `NOT RUN`.
- [Dossier Sprint 4 — document maître](SPRINT_4/SPRINT_4.md), avec [Sprint 4-01](SPRINT_4/SPRINT_4-01_PREREQUIS_P4_AUDIT_PHIUSIIL.md), [Sprint 4-02](SPRINT_4/SPRINT_4-02_DECOUPAGE_BASELINES_EVALUATION.md) et [Sprint 4-03](SPRINT_4/SPRINT_4-03_ENTRAINEMENT_COMPARAISON_VERSIONNEMENT.md) — `VALIDATED_BY_USER` comme documentation; préparation de P5, quatre semaines indicatives, dépendance P4; cibles prospectives, aucun audit, score ou entraînement produit. P5 produit bloquée.
- [Dossier Sprint 5 — document maître](SPRINT_5/SPRINT_5.md), avec [Sprint 5-01](SPRINT_5/SPRINT_5-01_PREQUIS_P5_AUDIT_SOURCES.md), [Sprint 5-02](SPRINT_5/SPRINT_5-02_ADAPTATEURS_EVALUATION_ANOMALIES_ALERTES.md) et [Sprint 5-03](SPRINT_5/SPRINT_5-03_CICD_MONITORING_DOCUMENTATION_DEMO.md) — `VALIDATED_BY_USER`; préparation documentaire de P6, aucune extension, pipeline, monitoring, mesure ou démonstration produit attestée.
- [Dossier Sprint 6 complémentaire — index](SPRINT_6/README.md), [document maître](SPRINT_6/SPRINT_6.md), fiches [6-01](SPRINT_6/SPRINT_6-01_CADRE_PERIMETRE_MANDAT.md), [6-02](SPRINT_6/SPRINT_6-02_PREFLIGHT_DEMO_BATCH_ARRET.md) et [6-03](SPRINT_6/SPRINT_6-03_OBSERVABILITE_SECURITE_PREUVES.md) — `VALIDATED_BY_USER`; préparation documentaire complémentaire hors phase officielle, aucune activité produit.
- [Dossier Sprint 7 complémentaire — index](SPRINT_7/README.md), [document maître](SPRINT_7/SPRINT_7.md), fiches [7-01](SPRINT_7/SPRINT_7-01_CADRAGE_CRITERES_PREUVES.md), [7-02](SPRINT_7/SPRINT_7-02_ECARTS_COUTS_RETROSPECTIVE.md), [7-03](SPRINT_7/SPRINT_7-03_REGRESSION_CLOTURE_DECISION.md) — `READY_FOR_USER_REVIEW`; proposition documentaire de recette/clôture hors P1–P6, sans P7 ni exécution produit.
- [Brouillon de phase P1 antérieur](PHASE_P1_CADRAGE_ET_CONCEPTION.md) — conservé comme trace historique de travail; pas la livraison active.
- [Registre d’avancement officiel P1–P6](REGISTRE_AVANCEMENT_P1-P6.md) — durées, dépendances et portes, sans calendrier inventé.
- [Référentiel global PARTIE I](../Documentation/01-REFERENTIEL-GLOBAL-EM-MLOPS-DEPLOY.md) — synthèse dérivée du PDF, subordonnée à la source.

## Documents historiques S0–S7 (fiches préexistantes à la nouvelle arborescence)

> Les liens qui suivent préservent les anciennes fiches racine `ROADMAP/`. Elles restent historiques et distinctes des dossiers actifs `SPRINT_0/` à `SPRINT_7/`; ces dossiers sont des lots documentaires, pas des phases officielles supplémentaires. Sprint 0–6 sont validés comme documentation; Sprint 7 est complémentaire et en revue. L’ancienne fiche racine Sprint 7 demeure intacte.

- [Sprint 0 — Cadrage, besoin et portes de décision](SPRINT_0_CADRAGE_ET_DECISIONS.md) — découpage détaillé en sous-sprints S0.1 à S0.5, questionnaires du Directeur, dispositions des exigences candidates R15 et critères de sortie.
- [Sprint 1 — Stack, versions, machine et coûts](SPRINT_1_STACK_VERSIONS_MACHINE_COUTS.md) — découpage détaillé en sous-sprints S1.1 à S1.7, stack/licences/dépendances, alternatives d’hébergement et coûts, fiche machine, questionnaire et porte S1→S2.
- [Sprint 2 — Contrats de domaine, manifeste et invariants](SPRINT_2_CONTRATS_MANIFESTE_INVARIANTS.md) — découpage détaillé en sous-sprints S2.1 à S2.7, objets et champs candidats, états séparés, tests futurs à définir avant code et portes d’autorisation.
- [Sprint 3 — CLI, rapport lisible et workflow synthétique C0](SPRINT_3_CLI_RAPPORT_WORKFLOW_C0.md) — découpage détaillé en sous-sprints S3.1 à S3.7, scénarios C0 proposés, commandes et rapport candidats, tests futurs et critères de séparation simulation/réel.
- [Sprint 4 — Runner local isolé et traitement C1 conditionnel](SPRINT_4_RUNNER_ISOLE_C1_CONDITIONNEL.md) — découpage détaillé en sous-sprints S4.1 à S4.8, portes d’autorisation C0/C1, préflight, isolation, limites, arrêt et tests futurs.
- [Sprint 5 — Provenance d’artefact et revue humaine](SPRINT_5_PROVENANCE_REVUE_HUMAINE.md) — découpage détaillé en sous-sprints S5.1 à S5.8, chaîne de provenance, versions, limites des hashes, décision du Directeur, rapport de preuve et tests futurs.
- [Sprint 6 — Démonstration batch non-production, arrêt, observabilité minimale et sécurité](SPRINT_6_DEMO_BATCH_NON_PROD_SECURITE.md) — découpage détaillé en sous-sprints S6.1 à S6.8, modes et portes, préflight, runbook d’arrêt/retour, sémantique des signaux et tests futurs.
- [Sprint 7 — Recette, rétrospective et décision d’évolution](SPRINT_7_RECETTE_RETROSPECTIVE_CLOTURE.md) — découpage détaillé en sous-sprints S7.1 à S7.7, matrice de recette, gestion des preuves/écarts, tests de régression futurs et décision de clôture ou V2.

## Audit comparatif et reconstruction du cahier des charges

Les trois livrables ci-dessous conservent l’audit et la proposition V0.1 historiques. Le statut non approuvé de V0.1 concerne uniquement cette ancienne proposition; il ne s’applique pas au PDF officiel approuvé enregistré dans `Documentation/`. Aucun de ces anciens livrables ne vaut, à lui seul, une autorisation d’action.

- [Rapport d’audit comparatif EM MLOps Deploy](EM_MLOPS_DEPLOY_AUDIT_RECONSTRUCTION/RAPPORT_AUDIT_COMPARATIF_EM_MLOPS_DEPLOY.md) — constats localisés, comparaison interne avec EM Authentification, hypothèses non attribuées, sources méthodologiques et grille de décision.
- [Cahier des charges EM MLOps Deploy v0.1 — Markdown](EM_MLOPS_DEPLOY_AUDIT_RECONSTRUCTION/CAHIER_DES_CHARGES_EM_MLOPS_DEPLOY_V0.1.md) — version complète, autonome, à arbitrer.
- [Cahier des charges EM MLOps Deploy v0.1 — Microsoft Word](EM_MLOPS_DEPLOY_AUDIT_RECONSTRUCTION/CAHIER_DES_CHARGES_EM_MLOPS_DEPLOY_V0.1.docx) — version éditable destinée à la décision du Directeur.

Les documents de référence restent à leur emplacement d’origine dans `Blueprint/`; ce dossier ne les déplace ni ne les remplace. Sprint 0–6 sont validés comme documentation; Sprint 5 est tracé à P6 selon le PDF. Sprint 6 et Sprint 7 restent des compléments documentaires hors P1–P6; Sprint 7 est en revue. P1–P6 produit ne sont pas attestées, P5/P6 restent bloquées. Après revue de Sprint 7, attendre corrections ou instructions avant tout autre sprint documentaire. Les anciennes fiches racine S0–S7, dont l’ancienne fiche S7 recette/rétrospective, restent historiques et non promues.

## Version V2 — cahier des charges et analyse stratégique (1er novembre 2026)

La V2 est une proposition autonome créée distinctement de V0.1. Elle recommande un dashboard Web local complété par une CLI, une simulation logicielle vérifiable avant entraînement, puis une inférence de référence et des phases ultérieures d’évaluation, d’entraînement et de déploiement contrôlé. **Elle est conservée comme version historique seulement** : son contenu n’est pas actif et ne prévaut pas sur le PDF officiel approuvé. Le fichier est préservé sans modification.

- [Cahier des charges EM MLOps Deploy V2 — DOCX](EM_MLOPS_DEPLOY_AUDIT_RECONSTRUCTION/CAHIER_DES_CHARGES_EM_MLOPS_DEPLOY_V2.docx) — document historique.
- [Cahier des charges EM MLOps Deploy V2 — Markdown](EM_MLOPS_DEPLOY_AUDIT_RECONSTRUCTION/CAHIER_DES_CHARGES_EM_MLOPS_DEPLOY_V2.md) — source éditable historique.
- [Analyse stratégique et arbitrages V2 — Markdown](EM_MLOPS_DEPLOY_AUDIT_RECONSTRUCTION/ANALYSE_STRATEGIQUE_ET_ARBITRAGES_EM_MLOPS_DEPLOY.md) — comparaisons approfondies, recherche publique, réserves de licence/qualité et motifs techniques de V2.

Les documents V0.1, V2, R3–R7, R15, R16 et R14 restent en place; leurs statuts et garde-fous ne sont pas modifiés. Aucune donnée n’a été téléchargée ou traitée, aucun test produit exécuté et aucun code ou déploiement produit réalisé pour la production documentaire de V2.

## V3 de travail — historique, non active (1er novembre 2026)

Les fichiers V3 liés ci-dessous sont des **livrables de travail antérieurs**, distincts du PDF final transmis par l’utilisateur et enregistré dans `Documentation/`. Ils sont conservés pour traçabilité et ne sont ni le document officiellement approuvé ni une source d’exigences active. Toute description de solution, outil, architecture, méthode, planning ou livrable dans ces fichiers décrit uniquement cette ancienne V3 de travail; elle ne doit pas être réutilisée pour compléter ou contredire le PDF officiel.

- [Ancienne V3 de travail — DOCX](EM_MLOPS_DEPLOY_AUDIT_RECONSTRUCTION/CAHIER_DES_CHARGES_EM_MLOPS_DEPLOY_V3.docx) — document éditable historique, non officiel.
- [Ancienne V3 de travail — Markdown](EM_MLOPS_DEPLOY_AUDIT_RECONSTRUCTION/CAHIER_DES_CHARGES_EM_MLOPS_DEPLOY_V3.md) — source de travail historique, non officielle.
- [Rapport interne de révision comparative V2 → V3 — Markdown](EM_MLOPS_DEPLOY_AUDIT_RECONSTRUCTION/RAPPORT_REVISION_CAHIER_DES_CHARGES_EM_MLOPS_DEPLOY.md) — rapport historique lié à cette ancienne V3.

Ces fichiers n’affirment ni implémentation ni test produit exécuté. Ils ne modifient aucun document source historique et ne supplantent pas le PDF officiel.

## Lecture des versions historiques et garde-fous

> Le PDF officiel dans `Documentation/` prévaut sur tous les plans, résumés et garde-fous de phase ci-dessous. Ces éléments conservent le contexte des travaux antérieurs et ne s’appliquent que dans la mesure où ils ne contredisent pas le cahier approuvé.

- Les rôles de l’équipe projet documentés sont **le Directeur** et **le stagiaire/porteur**. Les futurs utilisateurs et les responsables de données, d’infrastructure ou d’exploitation sont distingués des personnes effectivement nommées; aucun titulaire interne supplémentaire n’est inventé. Les choix techniques relèvent du travail de conception du porteur et ne sont pas renvoyés au Directeur comme un catalogue à arbitrer.
- Les cahiers et roadmaps décrivent des travaux et des critères; leur présence ne signifie pas que le produit a été réalisé ou qu’un déploiement a eu lieu.
- Les statuts R15/R16 décrivent les livrables de ces phases et demeurent historiques; ils ne qualifient pas le nouveau PDF officiel. L’ancienne V3 de travail n’est pas une source active de recommandations ou de décisions; le cahier approuvé est seul prioritaire.
- **Garde-fou historique de R5 uniquement :** le run UCI ID 327 demeure strictement `RAW_CODE_ONLY`; `result=-1/1` reste opaque et les artefacts R5 non-Markdown ne doivent pas être ouverts, lus, hashés ou parsés. Cela ne décrit pas les jeux de données distincts prévus par le PDF officiel v3.0 pour les phases futures.
- Aucun test produit R14 n’est déclaré exécuté. Une simulation ou une fixture démontre un workflow logiciel, non une performance de modèle sur des données observées.
- L’estimation de **130–204 h** figurant dans l’ancienne V3 de travail est conservée uniquement pour la traçabilité de ce brouillon; elle n’est pas l’estimation officielle du projet et ne doit pas servir à orienter un travail actuel. Toute estimation ou planning en vigueur doit être établi à partir du PDF officiel et faire l’objet des validations requises.

## Sources principales

- **Source prioritaire et active :** [cahier des charges officiel approuvé](../Documentation/CAHIER_DES_CHARGES_OFFICIEL_EM_MLOPS_DEPLOY.pdf) et sa [notice permanente](../Documentation/00-REFERENCE-OFFICIELLE-CAHIER-DES-CHARGES.md).
- Les liens suivants donnent accès à des documents d’appui ou historiques; ils ne prévalent pas sur la source officielle.
- [`ROADMAPS_ET_AUDIT/ROADMAP_EM_MLOPS_DEPLOY.md`](../ROADMAPS_ET_AUDIT/ROADMAP_EM_MLOPS_DEPLOY.md)
- [`10_SYNTHESE_ET_TRACABILITE/R15_EXIGENCES_CONSOLIDEES.md`](../10_SYNTHESE_ET_TRACABILITE/R15_EXIGENCES_CONSOLIDEES.md) et [`R15_MATRICE_TRACABILITE.md`](../10_SYNTHESE_ET_TRACABILITE/R15_MATRICE_TRACABILITE.md)
- Archives de travail R16 : [`11_CAHIER_DES_CHARGES/R16_DECISIONS_ET_PORTES.md`](../11_CAHIER_DES_CHARGES/R16_DECISIONS_ET_PORTES.md) et [`R16_ARCHITECTURE_BACKEND.md`](../11_CAHIER_DES_CHARGES/R16_ARCHITECTURE_BACKEND.md)
- [`02_RECHERCHE_ET_SOURCES/R4_MATRICE_OPTIONS_MLOPS.md`](../02_RECHERCHE_ET_SOURCES/R4_MATRICE_OPTIONS_MLOPS.md), [`R4_ETAT_DE_L_ART_MLOPS.md`](../02_RECHERCHE_ET_SOURCES/R4_ETAT_DE_L_ART_MLOPS.md) et [`05_ML_TRACKING_ET_ARTEFACTS/R6_COMPARAISON_OUTILS_TRACKING.md`](../05_ML_TRACKING_ET_ARTEFACTS/R6_COMPARAISON_OUTILS_TRACKING.md)
- [`03_EXIGENCES_ET_DECISIONS/REGISTRE_QUESTIONS_OUVERTES.md`](../03_EXIGENCES_ET_DECISIONS/REGISTRE_QUESTIONS_OUVERTES.md) et [`08_INFRASTRUCTURE_ET_COUTS/R11_REGISTRE_PRIX_ET_RESPONSABILITES.md`](../08_INFRASTRUCTURE_ET_COUTS/R11_REGISTRE_PRIX_ET_RESPONSABILITES.md)
- `Blueprint/CAHIER_DES_CHARGES_EM_MLOPS_DEPLOY.docx` — cahier de travail historique v1.1, non actif. La référence officielle est le PDF situé dans `Blueprint/Documentation/`.
