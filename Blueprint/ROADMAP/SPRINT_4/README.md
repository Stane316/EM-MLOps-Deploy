# Sprint 4 — dossier documentaire

**État :** `VALIDATED_BY_USER` — documentation Sprint 4 validée le 3 novembre 2026; aucun travail produit P5 n’est exécuté ou attesté.  
**Décision utilisateur actuelle :** Sprint 0–6 sont `VALIDATED_BY_USER` comme documentation; l’utilisateur a autorisé Sprint 7 documentaire seulement, prêt pour revue (`READY_FOR_USER_REVIEW`) et hors P1–P6; cela ne crée pas P7. P1–P6 produit ne sont pas attestées, P5 reste bloquée par P4 et P6 par P5. Aucune validation documentaire n’autorise une action produit. Après revue de Sprint 7, attendre les corrections ou instructions avant tout autre sprint documentaire.
**Correspondance officielle :** Sprint 4 prépare documentairement **P5 — Évaluation et entraînement** (PDF v3.0, Tableau 9, p. 14).  
**Durée et dépendance officielles :** P5 — 4 semaines indicatives; dépend de P4 — **Inférence de référence** (2 semaines indicatives; vérification du modèle ONNX, adaptateur d’inférence, tests hors ligne; livrable : inférence phishing hors ligne tracée). P4 produit n’est pas attestée; le dossier Sprint 3 validé est une validation documentaire, pas la réalisation de P4; P5 produit reste bloquée.

## Documents de Sprint 4

1. [Sprint 4 — Évaluation et entraînement : préparation documentaire de P5](SPRINT_4.md) — document maître, traçabilité PDF, prérequis P4, données/modèle de référence, périmètre, cibles, crosswalk historique et portes.
2. [Sprint 4-01 — Prérequis P4 et audit documentaire de PhiUSIIL](SPRINT_4-01_PREREQUIS_P4_AUDIT_PHIUSIIL.md) — disponibilité réelle de P4, caractéristiques données citées par le PDF et plan d’audit futur; aucun fichier de données lu.
3. [Sprint 4-02 — Découpage, baselines et évaluation](SPRINT_4-02_DECOUPAGE_BASELINES_EVALUATION.md) — protocole documentaire de découpage, fuite, mesures et critères futurs `NOT RUN`.
4. [Sprint 4-03 — Entraînement, comparaison et versionnement](SPRINT_4-03_ENTRAINEMENT_COMPARAISON_VERSIONNEMENT.md) — rapports et modèles versionnés attendus; comparaison au modèle de référence sans entraînement ou inférence effectué.

## Sources principales

- [PDF officiel v3.0](../../Documentation/CAHIER_DES_CHARGES_OFFICIEL_EM_MLOPS_DEPLOY.pdf) — Tableau 9 p. 14 pour P5; Tableau 6 p. 10 pour les sources de données/modèle rapportées; méthodologie pp. 10 et 13; outils Tableau 8 pp. 12–13; cibles prévisionnelles du Tableau 10, pp. 15–16.
- [Notice permanente de référence](../../Documentation/00-REFERENCE-OFFICIELLE-CAHIER-DES-CHARGES.md) — priorité et conservation du PDF.
- [Sprint 3 validé par l’utilisateur comme documentation](../SPRINT_3/README.md) et [registre officiel P1–P6](../REGISTRE_AVANCEMENT_P1-P6.md) — la validation de Sprint 3 ne prouve pas l’exécution de P4.
- [Ancienne fiche Sprint 4 — runner local isolé/C1 conditionnel](../SPRINT_4_RUNNER_ISOLE_C1_CONDITIONNEL.md), [Sprint 5 — provenance/revue humaine](../SPRINT_5_PROVENANCE_REVUE_HUMAINE.md), [Sprint 6 — démonstration batch/observabilité/sécurité](../SPRINT_6_DEMO_BATCH_NON_PROD_SECURITE.md) et [Sprint 7 — recette/rétrospective](../SPRINT_7_RECETTE_RETROSPECTIVE_CLOTURE.md) — fiches historiques préservées, non baselines P5.

## Frontière du travail

Le paquet prépare documentairement P5 : audit du jeu PhiUSIIL, découpage, baselines, entraînement et comparaison au modèle de référence; le Tableau 9 (p. 14) prévoit des rapports d’évaluation et des modèles entraînés versionnés. Le Tableau 10 (p. 15) précise les rapports d’évaluation au format Markdown et JSON, et le livrable général de modèles de baseline versionnés avec dossier de provenance. Le PDF rapporte PhiUSIIL (UCI ID 967, 235 795 exemples, 54 caractéristiques, CC BY 4.0; classe 1 légitime, classe 0 phishing) et un modèle de référence phishing ONNX distinct, décrit dans le document maître. Ces métadonnées proviennent du PDF; aucun fichier de données ou de modèle n’a été téléchargé, ouvert, lu, hashé ou inspecté.

Les critères de Macro-F1, rappel/précision par classe, PR-AUC, matrice de confusion, découpage par domaine, contrôle des fuites et comparaison sur le même découpage sont des critères de conception futurs. La cible Macro-F1 ≥ 0,90 est prévisionnelle et ajustable après l’audit des données; aucune métrique ou réussite n’est revendiquée.

P4 produit n’est pas attestée comme exécutée. La validation documentaire Sprint 3 ne satisfait pas la dépendance P5→P4; la réalisation P5 est donc bloquée. Aucun modèle/dataset, code, fixture, environnement, dépendance, installation, entraînement, inférence, test produit, compte, service, achat, transfert ou déploiement n’est créé, utilisé ou exécuté. `RAW_CODE_ONLY` reste strict : aucun artefact R5 non-Markdown n’est touché.

## QA documentaire

**QA locale non destructive du paquet Sprint 4 (3 novembre 2026) :** 5 fichiers Markdown contrôlés; 24 liens locaux vers des cibles Markdown/PDF et 13 cibles distinctes vérifiés au niveau du fichier, 0 cible manquante; 9 blocs de tableaux et 64 lignes, 0 incohérence de largeur; aucune URL externe ni marqueur provisoire détecté. Ancres/fragments non vérifiés. Aucun lien vers un artefact R5 non-Markdown; ces artefacts restent strictement exclus de tout contrôle d’existence, ouverture, lecture, hash et parsing. QA documentaire seulement : aucun code, donnée, modèle, entraînement, inférence ou test produit vérifié/exécuté.

## Porte d’arrêt

L’utilisateur a validé les documentations Sprint 4, Sprint 5 et Sprint 6 le 3 novembre 2026 et autorisé Sprint 7 documentaire seulement. Ces validations ne valent ni réalisation de P4/P5/P6, ni approbation du Directeur sur des choix produit, ni autorisation d’accéder aux données/modèles, de coder, d’installer ou de tester. La suite active est la revue du dossier Sprint 7 complémentaire; P5/P6/S6/S7 produit ne sont pas démarrés.
