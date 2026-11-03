# INDEX — navigation documentaire

**Mis à jour :** 3 novembre 2026  
**Racine documentaire :** `Blueprint/`  
**Référence officielle active du cahier des charges :** [PDF approuvé](Documentation/CAHIER_DES_CHARGES_OFFICIEL_EM_MLOPS_DEPLOY.pdf); consulter aussi la [notice permanente](Documentation/00-REFERENCE-OFFICIELLE-CAHIER-DES-CHARGES.md).  
**Dernier relevé détaillé des phases :** 28 octobre 2026. Les mentions R0–R16 ci-dessous décrivent les livrables et portes de ces phases; les mentions d’absence d’approbation R16 ne s’appliquent pas au PDF officiel approuvé et ne le remplacent pas. Voir [`STATUS.md`](STATUS.md).

## Entrées stables

- [`README.md`](README.md) — objet, limites et règles de travail.
- [`Documentation/README.md`](Documentation/README.md) — index de la référence officielle et des livrables des PARTIES I et II.
- [`STATUS.md`](STATUS.md) — phases R0–R16, faits réalisés et gates.
- [`MANIFEST.md`](MANIFEST.md) — IDs, chemins courants et historiques, statuts, preuves, dépendances et restrictions.
- [`CHANGELOG.md`](CHANGELOG.md) — historique des opérations documentaires locales.
- [`ROADMAP/README.md`](ROADMAP/README.md) — index de planification et documents historiques, subordonnés au cahier officiel.
- [`GOUVERNANCE_STATUTS.md`](00_GOUVERNANCE/GOUVERNANCE_STATUTS.md) — définition des statuts et catégories de preuve.

## Référence officielle du cahier des charges

- **Active et prioritaire :** [Documentation/CAHIER_DES_CHARGES_OFFICIEL_EM_MLOPS_DEPLOY.pdf](Documentation/CAHIER_DES_CHARGES_OFFICIEL_EM_MLOPS_DEPLOY.pdf), déclaré approuvé par le Directeur.
- [Notice de référence permanente](Documentation/00-REFERENCE-OFFICIELLE-CAHIER-DES-CHARGES.md) — priorité documentaire, conservation et règles de mise à jour.
- V0.1, V2, V3 de travail, R16 et autres documents antérieurs restent historiques; aucun ne remplace le PDF officiel.

## PARTIE I — consolidation documentaire du 3 novembre 2026 (achevée et remise)

- [Index Documentation](Documentation/README.md).
- [Référentiel global dérivé du PDF v3.0](Documentation/01-REFERENTIEL-GLOBAL-EM-MLOPS-DEPLOY.md).
- [Inventaire des phases et sources](Documentation/02-INVENTAIRE-PHASES-ET-SOURCES.md).
- [Décisions, écarts, questions et risques](Documentation/03-DECISIONS-QUESTIONS-RISQUES.md).
- [État initial de l’environnement](Documentation/04-ETAT-INITIAL-ENVIRONNEMENT.md).
- Ces documents sont des aides de navigation/consolidation, pas une nouvelle baseline.

## Audit, purge contrôlée et transfert — 3 novembre 2026

- [Index documentaire consolidé](ROADMAPS_ET_AUDIT/INDEX_DOCUMENTAIRE_CONSOLIDE_2026-11-03.md) — point d’entrée vers les preuves, décisions, versions et ressources.
- [Rapport d’audit documentaire consolidé](ROADMAPS_ET_AUDIT/AUDIT_DOCUMENTAIRE_INTEGRAL_2026-11-03.md) — inventaire du snapshot, filiation R0–R16, comparaison des cahiers et limites de vérification.
- [Inventaire fichier-par-fichier du snapshot initial](ROADMAPS_ET_AUDIT/INVENTAIRE_DOCUMENTAIRE_SNAPSHOT_INITIAL_2026-11-03.csv) — 222 fichiers recensés; les artefacts R5 non-Markdown sont métadonnées seulement.
- [Registre de conclusions et purge](ROADMAPS_ET_AUDIT/REGISTRE_DECISIONS_CONCLUSIONS_PURGE.md) — l’utilisateur a choisi de conserver tout; purge clôturée sans suppression ni déplacement.
- [Prompt autonome de transfert à l’agent de développement](ROADMAPS_ET_AUDIT/PROMPT_TRANSFERT_AGENT_DEVELOPPEMENT_EM_MLOPS_DEPLOY.md) — audit read-only des capacités/dépôt, rapport préalable, puis attente d’un feu vert explicite avant Sprint 1/P1.
- **Partie A** (audit, consolidation, vérification et transfert préparé) est remise; **Partie B** (développement) n’a pas commencé. Aucune pull request ne peut être créée.

## Travaux préparatoires antérieurs — recherche technique et diagnostic PC

- [Recherche technique et recommandations](Documentation/05-RECHERCHE-TECHNIQUE-ET-RECOMMANDATIONS.md) — recherche du 3 novembre 2026; recommandations non adoptées/non installées, compatibilité complète non testée.
- Rapport utilisateur `EM_MLOPS_DIAGNOSTIC_20261103_111832.json` reçu et résumé dans [l’état initial de l’environnement](Documentation/04-ETAT-INITIAL-ENVIRONNEMENT.md). Il décrit partiellement le PC; sondes Python et encodage présentent des limites. Le JSON brut n’est pas copié dans Blueprint.
- [Script Windows](12_SCRIPTS_ET_OUTILS/EM_MLOPS_COLLECTE_SYSTEME_WINDOWS.ps1) et [guide](12_SCRIPTS_ET_OUTILS/EM_MLOPS_GUIDE_COLLECTE_SYSTEME_WINDOWS.md) : l’utilisateur a transmis le rapport produit par sa collecte locale; le script n’a pas été exécuté par l’agent ni validé indépendamment. Ne pas relancer l’ancienne version.

## Documentation active par sprints et correspondance officielle P1–P6

- [Dossier Sprint 0 — index](ROADMAP/SPRINT_0/README.md) — document maître et trois sous-sprints autonomes; `VALIDATED_BY_USER` le 3 novembre 2026, organisation documentaire reliée à P1 seulement. Le PDF conserve P1–P6 et leurs durées; les livrables officiels P1 ne sont pas attestés comme réalisés.
- [Sprint 0 — document maître](ROADMAP/SPRINT_0/SPRINT_0.md), [Sprint 0-01](ROADMAP/SPRINT_0/SPRINT_0-01_CADRAGE_BESOIN_PERIMETRE.md), [Sprint 0-02](ROADMAP/SPRINT_0/SPRINT_0-02_CONCEPTION_DOMAINES_INTERFACES.md) et [Sprint 0-03](ROADMAP/SPRINT_0/SPRINT_0-03_TESTS_ENVIRONNEMENT_BACKLOG.md) — paquet documentaire validé par l’utilisateur, sans approbation Directeur ou exécution P1 présumée.
- [Dossier Sprint 1 — index](ROADMAP/SPRINT_1/README.md), [document maître](ROADMAP/SPRINT_1/SPRINT_1.md) et les fiches [1-01](ROADMAP/SPRINT_1/SPRINT_1-01_PREREQUIS_TRACEABILITE_P1_P2.md), [1-02](ROADMAP/SPRINT_1/SPRINT_1-02_BASE_TECHNIQUE_VERSIONS_ENVIRONNEMENT.md), [1-03](ROADMAP/SPRINT_1/SPRINT_1-03_CONCEPTION_SOCLE_P2_TESTS_BACKLOG.md) — `VALIDATED_BY_USER` le 3 novembre 2026 comme documentation; mapping à la préparation de P2 selon le PDF p. 14, sans exécuter P2. P2 conserve quatre semaines indicatives et dépend de P1.
- [Dossier Sprint 2 — index](ROADMAP/SPRINT_2/README.md), [document maître](ROADMAP/SPRINT_2/SPRINT_2.md) et les fiches [2-01](ROADMAP/SPRINT_2/SPRINT_2-01_PREREQUIS_P2_P3_TRACEABILITE.md), [2-02](ROADMAP/SPRINT_2/SPRINT_2-02_FIXTURES_SYNTHETIQUES_RUNNER.md), [2-03](ROADMAP/SPRINT_2/SPRINT_2-03_ERREURS_MLFLOW_TESTS_SCENARIOS.md) — `VALIDATED_BY_USER` le 3 novembre 2026 comme documentation seulement; mapping à P3, trois semaines indicatives et dépendance P2 conservées. P2/P3 produit non attestées.
- [Dossier Sprint 3 — index](ROADMAP/SPRINT_3/README.md), [document maître](ROADMAP/SPRINT_3/SPRINT_3.md) et les fiches [3-01](ROADMAP/SPRINT_3/SPRINT_3-01_PREREQUIS_P3_P4_TRACEABILITE.md), [3-02](ROADMAP/SPRINT_3/SPRINT_3-02_MODELE_ONNX_ADAPTATEUR_INFERENCE.md), [3-03](ROADMAP/SPRINT_3/SPRINT_3-03_TESTS_HORS_LIGNE_TRACEABILITE.md) — `VALIDATED_BY_USER` comme documentation; mapping à P4, deux semaines indicatives et dépendance P3 conservées; P3/P4 produit non attestées, tests `NOT RUN`.
- [Dossier Sprint 4 — index](ROADMAP/SPRINT_4/README.md), [document maître](ROADMAP/SPRINT_4/SPRINT_4.md) et fiches [4-01](ROADMAP/SPRINT_4/SPRINT_4-01_PREREQUIS_P4_AUDIT_PHIUSIIL.md), [4-02](ROADMAP/SPRINT_4/SPRINT_4-02_DECOUPAGE_BASELINES_EVALUATION.md), [4-03](ROADMAP/SPRINT_4/SPRINT_4-03_ENTRAINEMENT_COMPARAISON_VERSIONNEMENT.md) — `VALIDATED_BY_USER` comme documentation; préparation de P5, quatre semaines indicatives, dépendance P4; cibles prévisionnelles, aucun audit/score/entraînement réalisé; P5 produit bloquée.
- [Dossier Sprint 5 — index](ROADMAP/SPRINT_5/README.md), [document maître](ROADMAP/SPRINT_5/SPRINT_5.md) et fiches [5-01](ROADMAP/SPRINT_5/SPRINT_5-01_PREQUIS_P5_AUDIT_SOURCES.md), [5-02](ROADMAP/SPRINT_5/SPRINT_5-02_ADAPTATEURS_EVALUATION_ANOMALIES_ALERTES.md), [5-03](ROADMAP/SPRINT_5/SPRINT_5-03_CICD_MONITORING_DOCUMENTATION_DEMO.md) — `VALIDATED_BY_USER` comme documentation; préparation de P6 selon le PDF, sans exécution P6 produit attestée.
- [Dossier Sprint 6 complémentaire — index](ROADMAP/SPRINT_6/README.md), [document maître](ROADMAP/SPRINT_6/SPRINT_6.md) et fiches [6-01](ROADMAP/SPRINT_6/SPRINT_6-01_CADRE_PERIMETRE_MANDAT.md), [6-02](ROADMAP/SPRINT_6/SPRINT_6-02_PREFLIGHT_DEMO_BATCH_ARRET.md), [6-03](ROADMAP/SPRINT_6/SPRINT_6-03_OBSERVABILITE_SECURITE_PREUVES.md) — `VALIDATED_BY_USER` comme documentation; complément hors P1–P6, aucun travail produit.
- [Dossier Sprint 7 complémentaire — index](ROADMAP/SPRINT_7/README.md), [document maître](ROADMAP/SPRINT_7/SPRINT_7.md) et fiches [7-01](ROADMAP/SPRINT_7/SPRINT_7-01_CADRAGE_CRITERES_PREUVES.md), [7-02](ROADMAP/SPRINT_7/SPRINT_7-02_ECARTS_COUTS_RETROSPECTIVE.md), [7-03](ROADMAP/SPRINT_7/SPRINT_7-03_REGRESSION_CLOTURE_DECISION.md) — `READY_FOR_USER_REVIEW`; proposition documentaire hors P1–P6, sans P7 ni recette produit.
- Le [brouillon de phase P1 antérieur](ROADMAP/PHASE_P1_CADRAGE_ET_CONCEPTION.md) et l’[ancienne fiche S1.1–S1.7](ROADMAP/SPRINT_1_STACK_VERSIONS_MACHINE_COUTS.md) sont conservés comme traces, non comme format actif ni comme décisions validées.
- [Registre d’avancement officiel P1–P6](ROADMAP/REGISTRE_AVANCEMENT_P1-P6.md) — durées officielles, dépendances, statuts séparés de la documentation et de l’exécution produit.
- L’utilisateur a validé Sprint 0–6 comme documentation et autorisé Sprint 7 documentaire seulement. Sprint 7 est un complément hors phases officielles P1–P6; les produits P1–P6 ne sont pas attestés, P5/P6 restent bloquées par leurs dépendances. Après revue de Sprint 7, attendre corrections ou instructions avant tout sprint documentaire ultérieur. Aucun développement, installation, test produit, accès aux données/modèles ou déploiement n’est autorisé; les fiches racine historiques S0–S7 restent préservées.

## Vue par fonction

| Fonction | Dossier | Contenu / point d’entrée |
|---|---|---|
| Gouvernance | [`00_GOUVERNANCE/`](00_GOUVERNANCE/README.md) | [`JOURNAL_RECHERCHE.md`](00_GOUVERNANCE/JOURNAL_RECHERCHE.md), prompt source `PHASE_A_CONFIRMER`. |
| Contexte | [`01_CONTEXTE_PROJET/`](01_CONTEXTE_PROJET/README.md) | Audit R0, état des besoins et inventaire R1, source Blueprint préliminaire. |
| Recherche et sources | [`02_RECHERCHE_ET_SOURCES/`](02_RECHERCHE_ET_SOURCES/README.md) | [`REGISTRE_SOURCES.md`](02_RECHERCHE_ET_SOURCES/REGISTRE_SOURCES.md), sources juridiques et UCI. |
| Exigences et décisions | [`03_EXIGENCES_ET_DECISIONS/`](03_EXIGENCES_ET_DECISIONS/README.md) | [`REGISTRE_DECISIONS.md`](03_EXIGENCES_ET_DECISIONS/REGISTRE_DECISIONS.md), [`REGISTRE_QUESTIONS_OUVERTES.md`](03_EXIGENCES_ET_DECISIONS/REGISTRE_QUESTIONS_OUVERTES.md), [`REGISTRE_RISQUES.md`](03_EXIGENCES_ET_DECISIONS/REGISTRE_RISQUES.md), matrices R2. |
| Produit | [`04_PRODUIT_ET_SPECIFICATIONS/`](04_PRODUIT_ET_SPECIFICATIONS/README.md) | Cas/objectifs R3; R12 architecture candidate, API conceptuelle sans routes et modèle de domaine générique. |
| Tracking et artefacts ML | [`05_ML_TRACKING_ET_ARTEFACTS/`](05_ML_TRACKING_ET_ARTEFACTS/README.md) | Conception R6, comparaison officielle revalidée, workflow et fiche documentaire de preuve R5; aucun registre opérationnel. |
| Déploiement et observabilité | [`06_DEPLOIEMENT_ET_OBSERVABILITE/`](06_DEPLOIEMENT_ET_OBSERVABILITE/README.md) | Spécifications/recherche conditionnelle R7; documents R8 et registre de 16 signaux; aucun stack/service/endpoint/test/simulation EM MLOps choisi ou exécuté. |
| Cyber et supply chain | [`07_CYBERSECURITE_ET_SUPPLY_CHAIN/`](07_CYBERSECURITE_ET_SUPPLY_CHAIN/README.md) | Analyse R2, contrôles candidats R6/R9 et comparateurs documentaires R10; aucune sélection ou action technique. |
| Infrastructure/coûts | [`08_INFRASTRUCTURE_ET_COUTS/`](08_INFRASTRUCTURE_ET_COUTS/README.md) | Recherche R4; livrables R11 comparant démo/cible, coûts partiels et responsabilités; prix publics illustratifs, inventaire vierge; aucun provider/architecture sélectionné. |
| UX, tests et qualité | [`09_UX_TESTS_ET_QUALITE/`](09_UX_TESTS_ET_QUALITE/README.md) | R13 : UX préliminaire/wireframes/registres, aucun test utilisateur; R14 : stratégie, matrice preuves/démo et QA documentaire seulement, aucun test produit. |
| Synthèse et traçabilité | [`10_SYNTHESE_ET_TRACABILITE/`](10_SYNTHESE_ET_TRACABILITE/README.md) | R15 : [`exigences consolidées`](10_SYNTHESE_ET_TRACABILITE/R15_EXIGENCES_CONSOLIDEES.md) et [`matrice de traçabilité`](10_SYNTHESE_ET_TRACABILITE/R15_MATRICE_TRACABILITE.md); 25 exigences candidates, pas de baseline approuvée. |
| Cahier des charges | [Notice permanente](Documentation/00-REFERENCE-OFFICIELLE-CAHIER-DES-CHARGES.md) | Référence active : [PDF officiel approuvé](Documentation/CAHIER_DES_CHARGES_OFFICIEL_EM_MLOPS_DEPLOY.pdf). Les livrables R16 de [`11_CAHIER_DES_CHARGES/`](11_CAHIER_DES_CHARGES/README.md) sont conservés comme historiques, sans priorité sur le PDF. |
| Scripts et outils | [`12_SCRIPTS_ET_OUTILS/`](12_SCRIPTS_ET_OUTILS/README.md) | Scripts R5 soumis à leurs garde-fous; diagnostic Windows historique et rapport utilisateur reçu, sans validation indépendante; l’ancienne version ne doit pas être relancée. |
| Datasets et résultats | [`13_DATASETS_ET_RESULTATS/`](13_DATASETS_ET_RESULTATS/README.md) | CSV UCI et artefacts R5 raw-code-only, exclus de Git par défaut. |
| Bilans et transitions | [`14_RAPPORTS_ET_TRANSITIONS/`](14_RAPPORTS_ET_TRANSITIONS/README.md) | Bilans/fiches R0–R7, bilan migration R6, plan R6–R16. |
| Archives | [`99_ARCHIVE/`](99_ARCHIVE/README.md) | Snapshot pré-migration, sources incertaines, documents antérieurs et pièce historique; pas l’état courant. |

## Navigation par phase

| Phase | Bilan / statut | Préparation / document principal |
|---|---|---|
| R0 | [R0_AUDIT_CADRAGE.md](01_CONTEXTE_PROJET/R0_AUDIT_CADRAGE.md) | [R0_PLAN_DIRECTEUR_RECHERCHE.md](14_RAPPORTS_ET_TRANSITIONS/R0_PLAN_DIRECTEUR_RECHERCHE.md) |
| R1 | [`R1_BILAN_PHASE.md`](14_RAPPORTS_ET_TRANSITIONS/R1_BILAN_PHASE.md) | [R1_ETAT_DES_LIEUX_BESOINS.md](01_CONTEXTE_PROJET/R1_ETAT_DES_LIEUX_BESOINS.md) |
| R2 | [`R2_BILAN_PHASE.md`](14_RAPPORTS_ET_TRANSITIONS/R2_BILAN_PHASE.md) | [`R2_PREPARATION_PHASE.md`](14_RAPPORTS_ET_TRANSITIONS/R2_PREPARATION_PHASE.md) |
| R3 | [`R3_BILAN_PHASE.md`](14_RAPPORTS_ET_TRANSITIONS/R3_BILAN_PHASE.md) | [`R3_PREPARATION_PHASE.md`](14_RAPPORTS_ET_TRANSITIONS/R3_PREPARATION_PHASE.md) |
| R4 | [`R4_BILAN_PHASE.md`](14_RAPPORTS_ET_TRANSITIONS/R4_BILAN_PHASE.md) | [`R4_PREPARATION_PHASE.md`](14_RAPPORTS_ET_TRANSITIONS/R4_PREPARATION_PHASE.md) |
| R5 | [`R5_BILAN_PHASE.md`](14_RAPPORTS_ET_TRANSITIONS/R5_BILAN_PHASE.md) | [`R5_PREPARATION_PHASE.md`](14_RAPPORTS_ET_TRANSITIONS/R5_PREPARATION_PHASE.md), [`R5_GUIDE_EXECUTION_LOCALE.md`](12_SCRIPTS_ET_OUTILS/R5_GUIDE_EXECUTION_LOCALE.md) |
| R6 | [`R6_BILAN_PHASE.md`](14_RAPPORTS_ET_TRANSITIONS/R6_BILAN_PHASE.md); [`R6_BILAN_REMISE_EN_ORDRE.md`](14_RAPPORTS_ET_TRANSITIONS/R6_BILAN_REMISE_EN_ORDRE.md) | [`R6_PREPARATION_PHASE.md`](14_RAPPORTS_ET_TRANSITIONS/R6_PREPARATION_PHASE.md); [`R6_PLAN_DIRECTEUR_R6_A_R16.md`](14_RAPPORTS_ET_TRANSITIONS/R6_PLAN_DIRECTEUR_R6_A_R16.md); [`R6_COMPARAISON_OUTILS_TRACKING.md`](05_ML_TRACKING_ET_ARTEFACTS/R6_COMPARAISON_OUTILS_TRACKING.md); [`R6_MANIFESTE_PREUVE_RUN_R5.md`](05_ML_TRACKING_ET_ARTEFACTS/R6_MANIFESTE_PREUVE_RUN_R5.md) |
| R7 | `IN PROGRESS` — shortlist publique produite, validation utilisateur en attente; implémentation/test `NOT STARTED` | [`R7_PREPARATION_PHASE.md`](14_RAPPORTS_ET_TRANSITIONS/R7_PREPARATION_PHASE.md), [`R7_WORKFLOW_DEPLOIEMENT_ROLLBACK.md`](06_DEPLOIEMENT_ET_OBSERVABILITE/R7_WORKFLOW_DEPLOIEMENT_ROLLBACK.md), [`R7_PLAN_DEMO_REELLE_CONTROLEE.md`](06_DEPLOIEMENT_ET_OBSERVABILITE/R7_PLAN_DEMO_REELLE_CONTROLEE.md), [`R7_RECHERCHE_CANDIDATS_TECHNIQUES.md`](06_DEPLOIEMENT_ET_OBSERVABILITE/R7_RECHERCHE_CANDIDATS_TECHNIQUES.md) |
| R8 | `IN PROGRESS` — recherche/documentation livrées pour revue, gates critiques ouverts | [`R8_STRATEGIE_OBSERVABILITE.md`](06_DEPLOIEMENT_ET_OBSERVABILITE/R8_STRATEGIE_OBSERVABILITE.md), [`R8_ALERTES_ET_REPONSE.md`](06_DEPLOIEMENT_ET_OBSERVABILITE/R8_ALERTES_ET_REPONSE.md), [`R8_REGISTRE_SIGNAUX.md`](06_DEPLOIEMENT_ET_OBSERVABILITE/R8_REGISTRE_SIGNAUX.md). |
| R9 | `IN PROGRESS — DOCUMENTATION ONLY / REVIEW REQUIRED` | [`R9_MODELE_DE_MENACE.md`](07_CYBERSECURITE_ET_SUPPLY_CHAIN/R9_MODELE_DE_MENACE.md), [`R9_CONTROLES_SECURITE_CANDIDATS.md`](07_CYBERSECURITE_ET_SUPPLY_CHAIN/R9_CONTROLES_SECURITE_CANDIDATS.md), [`R9_MATRICE_MENACES_CONTROLES.md`](07_CYBERSECURITE_ET_SUPPLY_CHAIN/R9_MATRICE_MENACES_CONTROLES.md); DEC-048; R8 reste ouvert. |
| R10 | `PASS — revue documentaire comparatrice acceptée sous DEC-050/SRC-178; aucune adoption, SBOM/scan ou action technique` | [`R10_REGISTRE_COMPOSANTS_VULNERABILITES.md`](07_CYBERSECURITE_ET_SUPPLY_CHAIN/R10_REGISTRE_COMPOSANTS_VULNERABILITES.md), [`R10_REVUE_DEPOTS_GITHUB.md`](07_CYBERSECURITE_ET_SUPPLY_CHAIN/R10_REVUE_DEPOTS_GITHUB.md); cinq comparateurs seulement; Q-044/045, RSK-056–058 ouverts. |
| R11 | `IN PROGRESS — documentation livrée pour revue; QA documentaire PASS; aucune décision opérationnelle` | [`R11_SCENARIOS_HEBERGEMENT.md`](08_INFRASTRUCTURE_ET_COUTS/R11_SCENARIOS_HEBERGEMENT.md), [`R11_RESSOURCES_COUTS_EXPLOITATION.md`](08_INFRASTRUCTURE_ET_COUTS/R11_RESSOURCES_COUTS_EXPLOITATION.md), [`R11_REGISTRE_PRIX_ET_RESPONSABILITES.md`](08_INFRASTRUCTURE_ET_COUTS/R11_REGISTRE_PRIX_ET_RESPONSABILITES.md), [`R11_MODELE_CALCUL_COUTS.xlsx`](08_INFRASTRUCTURE_ET_COUTS/R11_MODELE_CALCUL_COUTS.xlsx); prix illustratifs, inventaire vierge, aucune recommandation/provider. |
| R12 | `IN PROGRESS — documentation conceptuelle livrée pour revue; QA locale PASS; architecture neutre, cycle générique, aucune recherche composant-spécifique, aucun choix final` | [`R12_ARCHITECTURE_CANDIDATE.md`](04_PRODUIT_ET_SPECIFICATIONS/R12_ARCHITECTURE_CANDIDATE.md), [`R12_API_CONCEPTUELLE.md`](04_PRODUIT_ET_SPECIFICATIONS/R12_API_CONCEPTUELLE.md), [`R12_MODELE_DOMAINE.md`](04_PRODUIT_ET_SPECIFICATIONS/R12_MODELE_DOMAINE.md); pas de route/endpoint réel, API déployable, code, service, intégration active ou ADR. Q-053–058 ouverts. |
| R13 | `IN PROGRESS — documentation UX préliminaire / REVIEW REQUIRED; QA documentaire bornée PASS; aucun test utilisateur ni UI` | [`R13_SPECIFICATION_UX_PRELIMINAIRE.md`](09_UX_TESTS_ET_QUALITE/R13_SPECIFICATION_UX_PRELIMINAIRE.md), [`R13_PARCOURS_OPERATEURS_WIREFRAMES.md`](09_UX_TESTS_ET_QUALITE/R13_PARCOURS_OPERATEURS_WIREFRAMES.md), [`R13_REGISTRE_OBSERVATIONS_REVUE.md`](09_UX_TESTS_ET_QUALITE/R13_REGISTRE_OBSERVATIONS_REVUE.md); rôles non confirmés, parcours à revoir avant tout test/recette fondé sur R13. |
| R14 | `IN PROGRESS — documentation et QA documentaire seulement / REVIEW REQUIRED; aucun test produit autorisé ou exécuté` | [`R14_STRATEGIE_TESTS_ET_RECETTE.md`](09_UX_TESTS_ET_QUALITE/R14_STRATEGIE_TESTS_ET_RECETTE.md), [`R14_MATRICE_PREUVES_DEMO.md`](09_UX_TESTS_ET_QUALITE/R14_MATRICE_PREUVES_DEMO.md); sources officielles déjà inscrites, aucun outil retenu par R12, Q-065–071 / RSK-075–080 ouverts. |
| R15 | `IN PROGRESS — documentation produite pour revue; aucune exigence métier/directeur approuvée` | [`R15_EXIGENCES_CONSOLIDEES.md`](10_SYNTHESE_ET_TRACABILITE/R15_EXIGENCES_CONSOLIDEES.md), [`R15_MATRICE_TRACABILITE.md`](10_SYNTHESE_ET_TRACABILITE/R15_MATRICE_TRACABILITE.md); 25 exigences candidates, DEC-056/SRC-206, Q-072–073, RSK-081–088. |
| R16 (dossier historique) | Statut du livrable R16 au dernier relevé : `IN PROGRESS — DOCUMENTATION ONLY; PRÊT SOUS RÉSERVE`; ne décrit pas le statut du PDF officiel. | [`R16_CAHIER_DES_CHARGES_EM_MLOPS_DEPLOY.md`](11_CAHIER_DES_CHARGES/R16_CAHIER_DES_CHARGES_EM_MLOPS_DEPLOY.md) et annexes BPL-118–127, conservés comme historiques. La référence active est le [PDF approuvé](Documentation/CAHIER_DES_CHARGES_OFFICIEL_EM_MLOPS_DEPLOY.pdf); voir Q-074/075 pour l’historique de phase. |

## Preuves R5 à consulter ensemble

- [`R5_AUDIT_CSV_UCI_327.md`](13_DATASETS_ET_RESULTATS/R5_AUDIT_CSV_UCI_327.md) — audit du fichier exact et limites de mapping.
- [`R5_DATASET_UCI_327_API.csv`](13_DATASETS_ET_RESULTATS/R5_DATASET_UCI_327_API.csv) — seul dataset autorisé dans le scope.
- [`R5_SCRIPT_EVALUATION_RAW_CODE.py`](12_SCRIPTS_ET_OUTILS/R5_SCRIPT_EVALUATION_RAW_CODE.py) — script v0.1.1; ne pas relancer sans instruction distincte.
- [`R5_RESULTATS_PREVIEW_SPLIT_ASSISTANT_SEED_12000.json`](13_DATASETS_ET_RESULTATS/R5_RESULTATS_PREVIEW_SPLIT_ASSISTANT_SEED_12000.json) — preview seulement (`NOT RUN` quant au modèle).
- [`R5_RESULTATS_RUN_ASSISTANT_20261028T001740Z.json`](13_DATASETS_ET_RESULTATS/R5_RESULTATS_RUN_ASSISTANT_20261028T001740Z.json) et [`R5_PARAMETRES_MODELE_ASSISTANT_20261028T001740Z.json`](13_DATASETS_ET_RESULTATS/R5_PARAMETRES_MODELE_ASSISTANT_20261028T001740Z.json) — run assistant-side réel réussi; métriques acceptées pour documentation `RAW_CODE_ONLY` seulement (SRC-129/DEC-044); aucun run PC par l’assistant.
- [`R6_MANIFESTE_PREUVE_RUN_R5.md`](05_ML_TRACKING_ET_ARTEFACTS/R6_MANIFESTE_PREUVE_RUN_R5.md) — références R5; contrôle local taille/SHA-256 `MATCH` sur rapport et paramètres seulement, aucun autre fichier R5 testé.

## Registres d’identifiants

Les séries sont définies dans les registres; la matrice de migration et le manifeste donnent les IDs de ressource. Vérifier la numérotation actuelle dans le manifeste et le journal avant d’ajouter un identifiant.

## Limites de cette indexation

L’index résume les chemins actuels, mais ne remplace pas le manifeste. Les anciens chemins présents dans `99_ARCHIVE/` et dans les instantanés antérieurs sont conservés comme provenance historique. Aucun lien externe n’est déclaré vérifié par le simple fait qu’il figure ici.
