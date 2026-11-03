# Documentation — EM MLOps Deploy

**Mise à jour :** 3 novembre 2026  
**Source de vérité active :** cahier des charges PDF v3.0 approuvé selon la déclaration de l’utilisateur. Les autres documents de cette section sont des notices ou synthèses dérivées; ils ne peuvent pas le modifier ni le supplanter.

## Référence officielle

1. **[CAHIER_DES_CHARGES_OFFICIEL_EM_MLOPS_DEPLOY.pdf](CAHIER_DES_CHARGES_OFFICIEL_EM_MLOPS_DEPLOY.pdf)** — lire avant tout travail sur le projet; v3.0 du 1er novembre 2026, 18 pages, copie identique au fichier transmis.
2. **[00-REFERENCE-OFFICIELLE-CAHIER-DES-CHARGES.md](00-REFERENCE-OFFICIELLE-CAHIER-DES-CHARGES.md)** — statut, hiérarchie, règles de conservation/modification et consigne permanente aux agents IA et collaborateurs.

## Livrables de la PARTIE I — achevée et remise le 3 novembre 2026

| Document | Utilité | Statut |
|---|---|---|
| [01-REFERENTIEL-GLOBAL-EM-MLOPS-DEPLOY.md](01-REFERENTIEL-GLOBAL-EM-MLOPS-DEPLOY.md) | Vision, périmètre, exigences fonctionnelles, architecture, stack, données, flux, roadmap P1–P6 et critères v3.0, sans les présenter comme implémentés. | Synthèse dérivée de la PARTIE I; subordonnée au PDF. |
| [02-INVENTAIRE-PHASES-ET-SOURCES.md](02-INVENTAIRE-PHASES-ET-SOURCES.md) | Inventaire des phases R0–R16, distinction des phases d’exécution P1–P6, pièces sources, historiques et pièces hors périmètre. | Inventaire de la PARTIE I; liens fichier-par-fichier dans `../MANIFEST.md`. |
| [03-DECISIONS-QUESTIONS-RISQUES.md](03-DECISIONS-QUESTIONS-RISQUES.md) | Décisions tirées du cahier, écarts avec les versions de travail, questions/réserves et risques initiaux. | Synthèse locale; points `PI-*` à examiner, non substitutive aux registres existants. |
| [04-ETAT-INITIAL-ENVIRONNEMENT.md](04-ETAT-INITIAL-ENVIRONNEMENT.md) | Constat sur le workspace agent, l’absence de dépôt Git/app trouvée et les limites d’accès de l’audit. | Instantané de l’environnement agent au 3 novembre 2026; pas un audit complet de l’écosystème agentique ou du PC utilisateur. |

## Audit documentaire, purge contrôlée et transfert — 3 novembre 2026

Les livrables ci-dessous sont complémentaires à la PARTIE I; ils restent dérivés du PDF et n’autorisent pas le développement.

| Document | Utilité | Statut |
|---|---|---|
| [Rapport d’audit consolidé](../ROADMAPS_ET_AUDIT/AUDIT_DOCUMENTAIRE_INTEGRAL_2026-11-03.md) | Inventaire, filiation R0–R16, comparaison des versions, état actuel et limites. | Partie A remise; aucun fichier supprimé ou déplacé. |
| [Inventaire fichier-par-fichier](../ROADMAPS_ET_AUDIT/INVENTAIRE_DOCUMENTAIRE_SNAPSHOT_INITIAL_2026-11-03.csv) | Snapshot initial de 222 chemins, tailles, statuts d’inspection et empreintes autorisées. | Les artefacts R5 non-Markdown demeurent `RAW_CODE_ONLY` et non hashés dans ce fichier. |
| [Registre des décisions/conclusions/purge](../ROADMAPS_ET_AUDIT/REGISTRE_DECISIONS_CONCLUSIONS_PURGE.md) | Faits, conclusions, recommandations et disposition finale des documents. | L’utilisateur a choisi « Conserver tout »; purge clôturée sans suppression/déplacement. Toute demande future requiert une nouvelle autorisation. |
| [Index documentaire consolidé](../ROADMAPS_ET_AUDIT/INDEX_DOCUMENTAIRE_CONSOLIDE_2026-11-03.md) | Navigation entre sources actives, historiques et livrables d’audit/transfert. | Document d’orientation, subordonné au PDF. |
| [Prompt de transfert à l’agent de développement](../ROADMAPS_ET_AUDIT/PROMPT_TRANSFERT_AGENT_DEVELOPPEMENT_EM_MLOPS_DEPLOY.md) | Inspection read-only des capacités et du dépôt, rapport de compréhension, question sur Sprint 1/P1 et attente. | Le prompt n’est pas un feu vert; Partie B/développement non commencée; aucune PR. |

## Travaux préparatoires antérieurs — recherche technique et diagnostic PC

| Document / fichier | Utilité | Statut |
|---|---|---|
| [05-RECHERCHE-TECHNIQUE-ET-RECOMMANDATIONS.md](05-RECHERCHE-TECHNIQUE-ET-RECOMMANDATIONS.md) | Sources, compatibilité des versions candidates, références, licences, fichiers, unités, métriques, volumes et limites. | Recherche au 3 novembre 2026; recommandations proposées, non installées/adoptées; compatibilité complète non testée; subordonnée au PDF. |
| [`EM_MLOPS_COLLECTE_SYSTEME_WINDOWS.ps1`](../12_SCRIPTS_ET_OUTILS/EM_MLOPS_COLLECTE_SYSTEME_WINDOWS.ps1) et [guide](../12_SCRIPTS_ET_OUTILS/EM_MLOPS_GUIDE_COLLECTE_SYSTEME_WINDOWS.md) | Script de diagnostic en lecture seule et guide. | L’utilisateur a transmis un rapport issu de son exécution Windows; l’agent ne l’a pas exécuté ni validé indépendamment. Sondes Python limitées et encodage dégradé; ne pas relancer l’ancienne version. Rapport résumé dans [04-ETAT-INITIAL-ENVIRONNEMENT.md](04-ETAT-INITIAL-ENVIRONNEMENT.md); JSON brut non copié dans Blueprint. |

## Documentation active par sprints — correspondance au plan officiel P1–P6

| Document | Utilité | Statut |
|---|---|---|
| [Dossier Sprint 0 — index](../ROADMAP/SPRINT_0/README.md) et [document maître](../ROADMAP/SPRINT_0/SPRINT_0.md) | Organisation documentaire demandée par l’utilisateur, avec Sprint 0-01/02/03; reliée au périmètre officiel P1 sans modifier le PDF. | `VALIDATED_BY_USER` le 3 novembre 2026; cela ne réalise pas les livrables P1 et ne constitue pas une approbation Directeur. |
| [Sprint 0-01](../ROADMAP/SPRINT_0/SPRINT_0-01_CADRAGE_BESOIN_PERIMETRE.md), [Sprint 0-02](../ROADMAP/SPRINT_0/SPRINT_0-02_CONCEPTION_DOMAINES_INTERFACES.md) et [Sprint 0-03](../ROADMAP/SPRINT_0/SPRINT_0-03_TESTS_ENVIRONNEMENT_BACKLOG.md) | Fiches détaillées de cadrage/traçabilité, spécification des domaines/interfaces et préparation tests/environnement/backlog. | Paquet documentaire validé par l’utilisateur; aucune approbation métier/Directeur ou exécution P1 présumée. |
| [Dossier Sprint 1 — index](../ROADMAP/SPRINT_1/README.md), [document maître](../ROADMAP/SPRINT_1/SPRINT_1.md) et fiches [1-01](../ROADMAP/SPRINT_1/SPRINT_1-01_PREREQUIS_TRACEABILITE_P1_P2.md), [1-02](../ROADMAP/SPRINT_1/SPRINT_1-02_BASE_TECHNIQUE_VERSIONS_ENVIRONNEMENT.md), [1-03](../ROADMAP/SPRINT_1/SPRINT_1-03_CONCEPTION_SOCLE_P2_TESTS_BACKLOG.md) | Préparation documentaire du socle P2 : prérequis/traçabilité, base technique, conception du socle et tests futurs. | `VALIDATED_BY_USER` le 3 novembre 2026 comme documentation; mapping au Tableau 9 p. 14, P2 garde quatre semaines indicatives et dépend de P1; P2 non attestée comme exécutée. |
| [Dossier Sprint 2 — index](../ROADMAP/SPRINT_2/README.md), [document maître](../ROADMAP/SPRINT_2/SPRINT_2.md) et fiches [2-01](../ROADMAP/SPRINT_2/SPRINT_2-01_PREREQUIS_P2_P3_TRACEABILITE.md), [2-02](../ROADMAP/SPRINT_2/SPRINT_2-02_FIXTURES_SYNTHETIQUES_RUNNER.md), [2-03](../ROADMAP/SPRINT_2/SPRINT_2-03_ERREURS_MLFLOW_TESTS_SCENARIOS.md) | Préparation documentaire de P3 : prérequis P2, fixtures synthétiques/runner, erreurs/blocages, MLflow et tests futurs. | `VALIDATED_BY_USER` le 3 novembre 2026 comme documentation seulement; P2/P3 produit non attestées comme exécutées. P3 conserve trois semaines indicatives et dépend de P2. |
| [Dossier Sprint 3 — index](../ROADMAP/SPRINT_3/README.md), [document maître](../ROADMAP/SPRINT_3/SPRINT_3.md) et fiches [3-01](../ROADMAP/SPRINT_3/SPRINT_3-01_PREREQUIS_P3_P4_TRACEABILITE.md), [3-02](../ROADMAP/SPRINT_3/SPRINT_3-02_MODELE_ONNX_ADAPTATEUR_INFERENCE.md), [3-03](../ROADMAP/SPRINT_3/SPRINT_3-03_TESTS_HORS_LIGNE_TRACEABILITE.md) | Préparation documentaire de P4 : prérequis P3, modèle ONNX/adaptateur, tests hors ligne et traçabilité. | `VALIDATED_BY_USER` comme documentation; P4 conserve deux semaines indicatives et dépend de P3. P3/P4 produit non attestées; cibles p. 16 prévisionnelles, tests `NOT RUN`. |
| [Dossier Sprint 4 — index](../ROADMAP/SPRINT_4/README.md), [document maître](../ROADMAP/SPRINT_4/SPRINT_4.md) et fiches [4-01](../ROADMAP/SPRINT_4/SPRINT_4-01_PREREQUIS_P4_AUDIT_PHIUSIIL.md), [4-02](../ROADMAP/SPRINT_4/SPRINT_4-02_DECOUPAGE_BASELINES_EVALUATION.md), [4-03](../ROADMAP/SPRINT_4/SPRINT_4-03_ENTRAINEMENT_COMPARAISON_VERSIONNEMENT.md) | Préparation documentaire de P5 : prérequis P4, audit PhiUSIIL, découpage, baselines, entraînement, comparaison et traçabilité. | `VALIDATED_BY_USER` comme documentation; mapping au Tableau 9 p. 14, P5 garde quatre semaines indicatives et dépend de P4; rapports Markdown/JSON et modèles baseline versionnés avec provenance selon p. 15. Cibles p. 16 prospectives; P4 non attestée, P5 produit bloquée. |
| [Dossier Sprint 5 — index](../ROADMAP/SPRINT_5/README.md), [document maître](../ROADMAP/SPRINT_5/SPRINT_5.md) et fiches [5-01](../ROADMAP/SPRINT_5/SPRINT_5-01_PREQUIS_P5_AUDIT_SOURCES.md), [5-02](../ROADMAP/SPRINT_5/SPRINT_5-02_ADAPTATEURS_EVALUATION_ANOMALIES_ALERTES.md), [5-03](../ROADMAP/SPRINT_5/SPRINT_5-03_CICD_MONITORING_DOCUMENTATION_DEMO.md) | Préparation documentaire de P6 — Extensions et finalisation : RT-IoT2022/AIT-ADS, CI/CD/monitoring, documentation et démonstration. | `VALIDATED_BY_USER`; la validation ne réalise pas P6 produit, qui reste bloquée par P5 non attestée. |
| [Dossier Sprint 6 complémentaire — index](../ROADMAP/SPRINT_6/README.md), [document maître](../ROADMAP/SPRINT_6/SPRINT_6.md) et fiches [6-01](../ROADMAP/SPRINT_6/SPRINT_6-01_CADRE_PERIMETRE_MANDAT.md), [6-02](../ROADMAP/SPRINT_6/SPRINT_6-02_PREFLIGHT_DEMO_BATCH_ARRET.md), [6-03](../ROADMAP/SPRINT_6/SPRINT_6-03_OBSERVABILITE_SECURITE_PREUVES.md) | Préparation documentaire complémentaire issue de la fiche S6 historique : cadrage, préflight, démo batch éventuelle, arrêt, observabilité et preuves. | `VALIDATED_BY_USER`; complément hors P1–P6, aucune réalisation produit. |
| [Dossier Sprint 7 complémentaire — index](../ROADMAP/SPRINT_7/README.md), [document maître](../ROADMAP/SPRINT_7/SPRINT_7.md) et fiches [7-01](../ROADMAP/SPRINT_7/SPRINT_7-01_CADRAGE_CRITERES_PREUVES.md), [7-02](../ROADMAP/SPRINT_7/SPRINT_7-02_ECARTS_COUTS_RETROSPECTIVE.md), [7-03](../ROADMAP/SPRINT_7/SPRINT_7-03_REGRESSION_CLOTURE_DECISION.md) | Proposition documentaire de recette, preuves, constats, rétrospective et décision de sortie. | `READY_FOR_USER_REVIEW`; complément hors P1–P6, sans P7 ni recette produit. |
| [Ancienne fiche Sprint 1 S1.1–S1.7](../ROADMAP/SPRINT_1_STACK_VERSIONS_MACHINE_COUTS.md) | Contenu historique préexistant préservé, source de réconciliation des lots et sujets. | Non active; estimations, versions et coûts anciens ne sont pas des décisions ou faits actuels. |
| [Brouillon de phase P1 antérieur](../ROADMAP/PHASE_P1_CADRAGE_ET_CONCEPTION.md) | Trace de la première approche documentaire, conservée sans suppression. | N’est plus le format de remise actif, conformément à la correction de l’utilisateur. |
| [Registre d’avancement P1–P6](../ROADMAP/REGISTRE_AVANCEMENT_P1-P6.md) | État séparé des phases officielles, des dossiers documentaires Sprint 0–7 et de l’exécution produit. | Sprint 0–6 `VALIDATED_BY_USER` comme documentation; Sprint 7 complémentaire `READY_FOR_USER_REVIEW`, hors P1–P6; P1–P6 produit non attestées, P5/P6 bloquées par leurs dépendances. |

Les fiches racine historiques S0–S7 demeurent préservées, dont les anciennes fiches Sprint 6 et Sprint 7; chacune reste distincte des nouveaux dossiers actifs `ROADMAP/SPRINT_6/` et `ROADMAP/SPRINT_7/` et n’est pas promue en exigence officielle. En particulier, l’ancienne [fiche Sprint 3 CLI/rapport/workflow C0](../ROADMAP/SPRINT_3_CLI_RAPPORT_WORKFLOW_C0.md) et l’ancienne [fiche Sprint 4 runner isolé/C1 conditionnel](../ROADMAP/SPRINT_4_RUNNER_ISOLE_C1_CONDITIONNEL.md) ne sont ni écrasées ni promues en exigences actives; les dossiers actifs `ROADMAP/SPRINT_3/` et `ROADMAP/SPRINT_4/` restent distincts et reliés respectivement à P4 et P5 selon le PDF.

## Gouvernance de la suite

- La PARTIE I est achevée et remise; ses synthèses restent subordonnées au PDF officiel.
- La documentation est organisée sprint par sprint. Sprint 0–6 sont validés par l’utilisateur comme documentation; Sprint 7 complémentaire est autorisé et prêt pour revue, sans phase officielle P7. Sprint 5 reste la préparation documentaire de P6; P1–P6 produit ne sont pas attestées et P5/P6 restent bloquées. Après revue de Sprint 7, attendre corrections ou instructions avant tout sprint documentaire ultérieur.
- La recherche technique antérieure et le rapport PC sont des travaux préparatoires, pas des phases officielles P1–P6. Les recommandations ne sont ni adoptées ni installées; le rapport PC est rapporté, partiel et non vérifié indépendamment.
- Aucun dataset/modèle n’a été téléchargé; aucune dépendance produit, stack, service ou environnement virtuel n’a été installé; aucun test produit, déploiement ou code applicatif n’a été effectué.
- L’approbation d’un dossier documentaire ne vaut pas autorisation d’implémenter. Aucune pull request ne doit être créée; les versions de travail V0.1/V2/V3, R16, les anciennes fiches racines S0–S7 et l’ancienne fiche de Sprint 0 restent historiques et subordonnées au PDF officiel.
- La PARTIE III n’a pas commencé et nécessite sa propre autorisation ultérieure.
