# Inventaire des phases, sources et documents — EM MLOps Deploy

**Date d’audit :** 3 novembre 2026  
**Statut :** inventaire de la PARTIE I, à revoir; il ne remplace ni les sources originales ni le cahier officiel.  
**Référence prioritaire :** [cahier des charges officiel v3.0](CAHIER_DES_CHARGES_OFFICIEL_EM_MLOPS_DEPLOY.pdf).  
**Registre fichier-par-fichier :** [`../MANIFEST.md`](../MANIFEST.md).  
**Index de phase précédent :** [`../STATUS.md`](../STATUS.md); son tableau R0–R16 est un relevé historique daté du 28 octobre 2026.

## 1. Méthode et hiérarchie des sources

L’audit a utilisé le PDF officiel v3.0, les index et statuts du projet, le manifeste, les bilans/plans de phase et les principaux livrables associés. Le contenu du PDF officiel a été extrait sur ses 18 pages avec `pypdf` pour vérifier ses sections et exigences. Les 157 fichiers présents sous `Blueprint/` au début de l’audit ont été recensés; l’inventaire complet des ressources déjà enregistrées est dans `MANIFEST.md`.

**Niveaux de priorité :**

1. `Documentation/CAHIER_DES_CHARGES_OFFICIEL_EM_MLOPS_DEPLOY.pdf` — v3.0, daté du 1er novembre 2026, déclaré approuvé par le Directeur selon l’utilisateur; source de vérité fonctionnelle, technique et organisationnelle.
2. `Documentation/00-REFERENCE-OFFICIELLE-CAHIER-DES-CHARGES.md` — règles permanentes de priorité, de conservation et de modification.
3. Présente synthèse et documents de la PARTIE I — documents dérivés pour faciliter la navigation; soumis à revue et toujours subordonnés au PDF.
4. Documents R0–R16, cahiers antérieurs, roadmaps, notes et conversations — traces de provenance et de recherche; ils ne supplantent pas la version officielle.
5. Sources externes citées dans le PDF et le registre de sources — dates et limites conservées; leur état n’a pas été revalidé sur le Web pendant la présente Partie I.

La distinction « approuvé » du cahier repose sur la déclaration de l’utilisateur; aucune preuve séparée de visa ou de procès-verbal n’a été inspectée. Le PDF est la version 3.0/1er novembre et contient 18 pages. La copie enregistrée est byte-for-byte identique au fichier transmis (SHA-256 `f86430536b8aa13e55e336c4561f9e688637247bda913025030b9fdae517e74b`).

## 2. Phases de recherche et de documentation réellement répertoriées

Le projet contient 17 phases numérotées de R0 à R16. Elles ne doivent pas être confondues avec les six phases d’exécution P1–P6 du cahier approuvé. Les statuts ci-dessous sont ceux du relevé R0–R16 arrêté au **28 octobre 2026**; leur mention ne met pas à jour rétroactivement les livrables et ne remplace pas le PDF v3.0.

| Phase | Objectif et travail répertorié | Livrables / chemins principaux | Statut documenté au 28-10-2026 | Rapport à la référence officielle v3.0 / action |
|---|---|---|---|---|
| R0 — Cadrage | Inventaire initial des pièces, questions, limites et plan de recherche; travail documentaire. | `01_CONTEXTE_PROJET/R0_AUDIT_CADRAGE.md`; `14_RAPPORTS_ET_TRANSITIONS/R0_PLAN_DIRECTEUR_RECHERCHE.md`. | Plan de recherche validé par l’utilisateur pour poursuivre le travail documentaire; non validation directeur/produit. | Conserver comme historique de méthode; le plan R0 ne constitue pas le plan d’exécution actif. |
| R1 — Découverte métier et ressources | État des besoins, ressources connues/inconnues et questions à la direction; aucun entretien ou accès interne établi dans le bilan. | `01_CONTEXTE_PROJET/R1_ETAT_DES_LIEUX_BESOINS.md`; `R1_INVENTAIRE_RESSOURCES.md`; `03_EXIGENCES_ET_DECISIONS/R1_QUESTIONS_DIRECTEUR.md`; bilan R1. | Partiel; validation interne/commanditaire manquante. | Les constats de R1 restent des preuves historiques. Le cahier v3.0 définit désormais le périmètre du projet, sans transformer des hypothèses internes en faits. |
| R2 — Gouvernance, données, confidentialité et droit | Recherche documentaire béninoise, flux possibles, données, licences et formalités; scénarios conditionnels, pas d’audit interne. | `03_EXIGENCES_ET_DECISIONS/R2_*`; `07_CYBERSECURITE_ET_SUPPLY_CHAIN/R2_REGLES_DONNEES_ET_CONFIDENTIALITE.md`; bilan R2; `02_RECHERCHE_ET_SOURCES/REGISTRE_SOURCES.md` (SRC-046–066). | Livrée avec réserves; aucune conformité, activité interne ou flux confirmé. | Source de réserves juridiques et de données. Toute utilisation réelle doit rester dans le cadre du PDF et faire l’objet des validations applicables; le bilan R2 n’est pas un avis juridique. |
| R3 — Cas d’usage, objectifs et KPI | Comparaison du cas phishing/C0, objectifs et indicateurs candidats. | `04_PRODUIT_ET_SPECIFICATIONS/R3_CHOIX_CAS_USAGE_DEMO.md`; `R3_OBJECTIFS_ET_KPI.md`; bilan R3. | Cadrage documentaire livré; validation métier et seuils réservés. | Le PDF v3.0 établit la progression phishing puis extensions; les recommandations/labels de R3 ne remplacent pas ses choix. |
| R4 — Paysage MLOps et outils | Comparaison documentaire d’options MLOps, licences, modes et critères. | `02_RECHERCHE_ET_SOURCES/R4_ETAT_DE_L_ART_MLOPS.md`; `R4_MATRICE_OPTIONS_MLOPS.md`; `08_INFRASTRUCTURE_ET_COUTS/R4_RECHERCHE_KAGGLE_AGINITY.md`; bilan R4. | Comparaison documentaire; choix de stack non adopté à cette date. | La stack v3.0 approuvée est maintenant la source active. Les anciennes shortlists ne justifient pas d’ajouter un outil non prévu. |
| R5 — Données, modèle, entraînement et évaluation | Exploration documentaire et run d’assistant limité relatif à UCI Phishing Websites ID 327; mapping des codes `result` resté opaque. | `13_DATASETS_ET_RESULTATS/R5_*`; `05_ML_TRACKING_ET_ARTEFACTS/R5_*`; `12_SCRIPTS_ET_OUTILS/R5_*`; bilan R5. | `IN PROGRESS`; anciennes métriques acceptées pour documentation `RAW_CODE_ONLY` seulement; droits/provenance et sens des labels ouverts. | Le cahier v3.0 sélectionne un autre dispositif (modèle HF/ONNX et PhiUSIIL ID 967, entre autres). Les anciens résultats ne sont pas des métriques v3.0 et `-1/1` ne se mappe pas à la classe `0/1` de PhiUSIIL. Les artefacts R5 non-Markdown n’ont pas été lus dans cette Partie I. |
| R6 — Tracking, packaging, registre et provenance | Schémas, cycle de vie, tracking/artefacts, workflow, sécurité et comparaison MLflow/DVC. | `05_ML_TRACKING_ET_ARTEFACTS/R6_*`; `07_CYBERSECURITE_ET_SUPPLY_CHAIN/R6_SECURITE_EXPLOITATION.md`; bilan R6. | `IN PROGRESS`; pas de chaîne opérationnelle test→artefact entièrement prouvée. | Le cahier v3.0 retient MLflow Tracking et une séparation des bases app/MLflow; les détails de R6 qui ne sont pas repris doivent être considérés comme historiques/candidats. |
| R7 — Déploiement, promotion, rollback et démo contrôlée | Recherche de candidats et définition de workflows/portes; pas de déploiement réel. | `06_DEPLOIEMENT_ET_OBSERVABILITE/R7_*`; préparation R7. | Recherche/shortlist conditionnelle; implémentation et exécution `NOT STARTED`. | La v3.0 exclut le déploiement contrôlé du planning de 19 semaines et diffère la mise en production. Les candidats R7 ne sont pas des choix actuels. |
| R8 — Observabilité et réponse | Stratégie, alertes et registre de signaux; recherche Prometheus/OpenTelemetry/Grafana/Evidently/NannyML consignée dans les sources. | `06_DEPLOIEMENT_ET_OBSERVABILITE/R8_*`; registre de 16 signaux. | Documentation pour revue; aucun stack, owner ou seuil opérationnel confirmé. | La v3.0 ne sélectionne pas de stack de monitoring; P6 prévoit une préparation, non l’adoption d’un outil. |
| R9 — Modèle de menace et contrôles | Modèle conceptuel, contrôles candidats et matrice de traçabilité; aucune cible interne testée. | `07_CYBERSECURITE_ET_SUPPLY_CHAIN/R9_*`; sources SRC-148–157. | `IN PROGRESS — DOCUMENTATION ONLY / REVIEW REQUIRED`. | Conserver comme analyse de risque, sans l’interpréter comme test ou conformité. Les contrôles doivent se conformer aux exclusions du PDF. |
| R10 — Composants, supply chain et vulnérabilités | Revue publique de cinq comparateurs et risques de chaîne logistique; pas de scan/adoption. | `07_CYBERSECURITE_ET_SUPPLY_CHAIN/R10_*`; sources SRC-158–178. | `PASS` pour la seule portée documentaire comparative acceptée. | Aucun composant n’en découle automatiquement; la stack v3.0 approuvée prévaut. |
| R11 — Infrastructure, coûts et exploitation | Scénarios, ressources/coûts illustratifs et responsabilités; inventaire vierge. | `08_INFRASTRUCTURE_ET_COUTS/R11_*`; workbook `R11_MODELE_CALCUL_COUTS.xlsx`; sources SRC-179–198. | Documents livrés pour revue; aucun provider, achat, service ou prix interne confirmé. | Le PDF v3.0 requiert un socle local et exclut cloud payant/Kubernetes du périmètre actuel. Les scénarios R11 restent historiques et non adoptés. |
| R12 — Architecture, API et modèle de domaine | Documents conceptuels neutres/génériques, sans recherche de composants ciblée. | `04_PRODUIT_ET_SPECIFICATIONS/R12_*`; sources SRC-199/200. | Pour revue; pas d’architecture finale ou de service confirmé à cette date. | La v3.0 approuve maintenant une architecture logique : monolithe modulaire Django + CLI + services communs, SQLite applicatif, runner local et MLflow Tracking. R12 reste historique et n’est pas une deuxième architecture active. |
| R13 — UX/UI et parcours opérateurs | Spécification UX préliminaire, wireframes textuels, accessibilité et registre de revue vide. | `09_UX_TESTS_ET_QUALITE/R13_*`; sources SRC-201–204. | Préliminaire; aucun test utilisateur ni UI implémentée. | Le PDF v3.0 fixe les six écrans et la direction locale/rendu serveur, mais les détails de présentation et tests restent à concevoir en P1/P2. |
| R14 — Tests, critères, preuves et démonstration | Stratégie de test/recette et matrice de preuves; documentation seulement. | `09_UX_TESTS_ET_QUALITE/R14_*`; source/autorisation DEC-055/SRC-205. | Aucun test produit exécuté ou autorisé dans la phase R14. | Le tableau de réussite du PDF v3.0 est la référence des critères; la matrice R14 peut aider à les détailler après autorisation, sans modifier les cibles. |
| R15 — Synthèse et traçabilité | Consolidation R1–R14 en 25 exigences candidates et matrice de tests/statuts. | `10_SYNTHESE_ET_TRACABILITE/R15_*`; SRC-206. | Propositions documentaires, aucune baseline R15 approuvée à cette date. | La v3.0 approuvée devient la baseline active. Les 25 IDs R15 restent des traces; aucune correspondance ligne à ligne n’est déclarée dans cet inventaire. |
| R16 — Cahier et spécifications de travail | Cahier R16 v1.1, PRD, API, UX/UI, backend, domaine, annexes et scores pondérés; étape de rédaction/read-only. | `11_CAHIER_DES_CHARGES/R16_*`; ressources BPL-118–127; SRC-207–217. | `PRÊT SOUS RÉSERVE` au 28-10-2026; recommandations non adoptées à cette date. | **Historique seulement.** Ce dossier n’est pas la v3.0 officielle. Ses priorités, stack, modalité CLI/Web, estimations, scores et décisions ouvertes ne doivent pas guider le travail si le PDF approuvé dit autre chose. |

Le registre de décisions existant, les questions ouvertes (jusqu’à Q-075) et les risques (jusqu’à RSK-090) sont conservés dans `03_EXIGENCES_ET_DECISIONS/`. Les entrées R16 Q-074/Q-075/DEC-057/058/RSK-089/090 visent l’ancienne version de travail R16. Elles ne sont pas réécrites ici ni déclarées closes; voir [03-DECISIONS-QUESTIONS-RISQUES.md](03-DECISIONS-QUESTIONS-RISQUES.md) pour leur portée historique vis-à-vis du PDF v3.0.

## 3. Phases d’exécution du cahier v3.0 — distinctes de R0–R16

| Phase approuvée | Durée indicative | Étape/livrable résumé |
|---|---:|---|
| P1 — Cadrage et conception | 2 semaines | Domaines, écrans, CLI, états, manifestes, plan de tests et environnement local; spécification, maquettes, backlog. |
| P2 — Socle applicatif | 4 semaines | Services, SQLite, catalogue, états, rapports, CLI et dashboard de base. |
| P3 — Simulation et workflows | 3 semaines | Fixtures synthétiques, runner, scénarios d’erreur/blocage, MLflow. |
| P4 — Inférence de référence | 2 semaines | Modèle ONNX vérifié, adaptateur, tests hors ligne. |
| P5 — Évaluation et entraînement | 4 semaines | Audit PhiUSIIL, découpage, baselines, entraînement et comparaison. |
| P6 — Extensions et finalisation | 4 semaines | Adaptateurs anomalies/alertes, préparation CI/CD/monitoring, documentation et démonstration. |

Somme indicative : 19 semaines, sans date calendaire de départ. Les documents `ROADMAP/SPRINT_0_...` à `SPRINT_7_...` décrivent une roadmap antérieure R16; leur existence ne les transforme pas en sprints approuvés de la v3.0.

## 4. Inventaire documentaire synthétique

| Nom / emplacement réel | Rôle | Phase/origine | Statut | Dépendances | Action |
|---|---|---|---|---|---|
| `Documentation/CAHIER_DES_CHARGES_OFFICIEL_EM_MLOPS_DEPLOY.pdf` | Référence projet v3.0. | Source officielle | Active, approuvée selon déclaration utilisateur. | Déclaration utilisateur; fichier original transmis. | Lire avant tout travail; préserver byte-for-byte. |
| `Documentation/00-REFERENCE-OFFICIELLE-CAHIER-DES-CHARGES.md` | Notice de priorité, conservation et mise à jour. | Gouvernance | Active. | PDF officiel. | Conserver et maintenir avec validation lors d’une nouvelle version. |
| `README.md`, `INDEX.md`, `STATUS.md`, `MANIFEST.md`, `CHANGELOG.md` | Navigation, état, inventaire et historique du Blueprint. | Transversal | Actifs; actualisés pour pointer vers v3.0. | PDF, notice, registres existants. | Conserver; les statuts historiques restent datés et contextualisés. |
| `00_GOUVERNANCE/GOUVERNANCE_STATUTS.md`, `00_GOUVERNANCE/README.md` | Convention des statuts et navigation gouvernance. | R0–R16 / transversal | Révisés en Partie I pour distinguer la v3.0 du relevé R16 historique. | PDF, notice. | Préserver la convention; les lignes historiques ne deviennent pas des exigences. |
| `02_RECHERCHE_ET_SOURCES/REGISTRE_SOURCES.md`; `03_EXIGENCES_ET_DECISIONS/REGISTRE_*.md` | Sources, décisions, questions et risques R0–R16. | Transversal | Conservés; leurs derniers IDs et états sont historiques. | Bilans et documents de phase. | Ne pas réécrire l’historique; référencer la portée lors d’une mise à jour. |
| `ROADMAP/README.md`, `ROADMAP/SPRINT_0_...` à `SPRINT_7_...`, `ROADMAPS_ET_AUDIT/ROADMAP_EM_MLOPS_DEPLOY.md` | Roadmaps et fiches de sprint de travail antérieures. | R16 / versions de travail | Historiques, pas planning actif de v3.0. | Anciennes propositions et décisions de phase. | Conserver; ne pas détailler/mettre en œuvre sans validation; P1–P6 prévalent. |
| `11_CAHIER_DES_CHARGES/R16_*`, `Blueprint/CAHIER_DES_CHARGES_EM_MLOPS_DEPLOY.docx` | Cahiers et annexes de travail antérieurs. | R16 / version 1.1 | Historiques; non officiels. | R15 candidates et décisions DEC-057/058. | Conserver; ne pas utiliser pour reconstruire la v3.0. |
| `ROADMAP/EM_MLOPS_DEPLOY_AUDIT_RECONSTRUCTION/CAHIER_DES_CHARGES_*_V0.1/V2/V3.*` | Propositions, cahiers de travail et rapports antérieurs. | Avant le PDF officiel | Archives historiques. | Analyses et recherches préalables. | Conserver en place; le V3 de travail n’est pas le PDF v3.0. |
| `/home/user/uploads/CAHIER_DES_CHARGES_EM_MLOPS_DEPLOY_ANIAMBOSSOU_Stane.pdf` (v1.1, 28-10-2026, 28 pages) | Proposition antérieure. | Upload antérieur | Historique; sa première page l’identifie comme non approuvée. | Recherche R0–R16. | Ne pas déplacer ni présenter comme actif. |
| `/home/user/uploads/CAHIER_DES_CHARGES_EM_MLOPS_DEPLOY_v2.0_ANIAMBOSSOU_Sane.pdf` (25 pages, 01-11-2026) | Proposition autonome antérieure. | Upload antérieur | Historique; première page indique non approuvée. | V2 de travail. | Conserver dans `uploads`; ne pas la traiter comme référence. |
| `/home/user/uploads/CAHIER_DES_CHARGES_EM_MLOPS_DEPLOY_V3_FINAL.pdf` (18 pages, version 3.0) | Source binaire transmise, copiée dans `Documentation/`. | Source officielle | Original conservé dans `uploads`; copie officielle identique. | PDF officiel de destination. | Préserver l’original; consulter la copie officielle de `Documentation/`. |
| `/home/user/uploads/CAHIER_DES_CHARGES_EM_AUTH_ANIAMBOSSOU_Stane.pdf` | Cahier EM-AUTH. | Produit distinct | Hors périmètre MLOps. | Aucun lien de besoin établi dans v3.0. | Ne pas transférer ses exigences. |

L’inventaire complet fichier-par-fichier reste `../MANIFEST.md`; cette table ne le duplique pas.

## 5. Sources jointes ou demandées mais non utilisées comme exigences EM MLOps

| Fichier réel | Observation effectuée | Traitement dans cette Partie I |
|---|---|---|
| `/home/user/uploads/EM-Cloud-Secure_sources_recherche.md` | Titre et sommaire identifient un projet distinct « EM-Cloud Secure » (console React, serveur Node, agent Windows, Android, commercialisation). L’introduction et les titres ont été consultés; le document entier n’a pas été audité comme source MLOps. | Ne pas importer sa stack, ses besoins, son UI, son agent, ses services ni ses recommandations dans EM MLOps Deploy. Le PDF v3.0 prévaut. |
| `/home/user/uploads/00_Reference_Generique.md` | Modèle générique de cahier des charges pour des projets P1–P9; aucune adaptation à EM MLOps dans le document. | Méthode générique seulement; pas une exigence de projet. Non copié. |
| `/home/user/uploads/03_Sources_et_Conventions.md` | Références de normalisation documentaire, conventions et sources génériques; non spécifique à la stack MLOps. | Non utilisé pour définir l’architecture/les exigences; non copié. |
| `/home/user/uploads/Cahier_des_charges_Cybermarche_EMshield.docx.md` | Cahier de deux produits distincts, Cybermarché et EMShield. | Hors périmètre; ne pas transférer ses fonctions. |
| `DIGITAL EXPERIENCE DESIGN SYSTEM.md`; `DIGITAL EXPERIENCE UX & QUALITY SYSTEM.md`; `DIGITAL EXPERIENCE 3D & MOTION ENGINEERING SYSTEM.md` | Recherche de fichiers effectuée sous `/home/user`; aucun des trois documents n’a été trouvé. | Contenu indisponible; aucune hypothèse sur leur contenu. Ils ne sont pas des sources d’exigences v3.0. |

## 6. Couverture et limites de l’inventaire

- Au départ de la Partie I, `Blueprint/` contenait **157 fichiers** et un manifeste de 130 ressources. Les documents de cette Partie I sont ajoutés ensuite au manifeste; voir `MANIFEST.md` pour le total courant.
- Les index, manifeste et résumés de phase ont été lus et utilisés pour décrire R0–R16. Les 157 fichiers n’ont pas tous été relus intégralement; l’inventaire par phase indique les livrables principaux et renvoie au manifeste pour les chemins exacts.
- **Portée historique de la première revue Partie I :** les PDFs antérieurs v1.1, v2.0 et EM-AUTH avaient alors été identifiés à partir de leurs métadonnées et première page, sans comparaison complète.
- **Mise à jour postérieure du 3 novembre 2026 :** l’audit documentaire consolidé a extrait et comparé lexicalement les cahiers MLOps v1.1/v2.0, les DOCX/Markdown de travail V0.1/V2/V3 et le PDF officiel v3.0. Ces mesures ne sont pas une redline sémantique. Le PDF EM-AUTH n’a pas été comparé au cahier MLOps. Méthode, chiffres et décision de non-purge : [`../ROADMAPS_ET_AUDIT/AUDIT_DOCUMENTAIRE_INTEGRAL_2026-11-03.md`](../ROADMAPS_ET_AUDIT/AUDIT_DOCUMENTAIRE_INTEGRAL_2026-11-03.md).
- Le PDF v3.0 a été extrait intégralement sur 18 pages; ses sources publiques ne sont pas revalidées aujourd’hui.
- Aucun fichier source historique n’a été déplacé ou supprimé. Aucun résultat de test, accès interne, historique de dépôt distant ou comportement d’un service n’a été inféré de son absence.

## 7. Addendum — audit documentaire consolidé du 3 novembre 2026

Cet addendum complète le snapshot initial ci-dessus sans en réécrire les constats historiques. Le nouvel inventaire de métadonnées a été réalisé avant l’ajout des livrables de l’audit : 207 fichiers dans `Blueprint/`, 9 dans `uploads/` et 6 sous `.cache/pip/` hors projet. Tous les 184 chemins BPL étaient présents; 23 fichiers physiques restaient hors du manifeste. Le détail fichier-par-fichier figure dans [`../ROADMAPS_ET_AUDIT/INVENTAIRE_DOCUMENTAIRE_SNAPSHOT_INITIAL_2026-11-03.csv`](../ROADMAPS_ET_AUDIT/INVENTAIRE_DOCUMENTAIRE_SNAPSHOT_INITIAL_2026-11-03.csv).

Les 186 Markdown du snapshot ont des empreintes SHA-256 distinctes. La copie du PDF officiel v3.0 est identique au fichier reçu. La V3 de travail est fortement différente du PDF officiel; les similarités élevées entre certains couples Markdown/DOCX ne prouvent pas que l’export soit superflu. Aucun fichier n’a été déplacé ou supprimé. L’utilisateur a choisi « Conserver tout » le 3 novembre 2026; les quatre DOCX envisagés comme candidats conditionnels restent en place.

Aucun artefact R5 non-Markdown n’a été ouvert, lu, hashé ou parsé; `RAW_CODE_ONLY` demeure strict. Aucun développement, test produit, installation, inspection du PC ou action GitHub n’a été effectué. L’audit complet, ses mesures et ses limites sont dans [`../ROADMAPS_ET_AUDIT/AUDIT_DOCUMENTAIRE_INTEGRAL_2026-11-03.md`](../ROADMAPS_ET_AUDIT/AUDIT_DOCUMENTAIRE_INTEGRAL_2026-11-03.md).
