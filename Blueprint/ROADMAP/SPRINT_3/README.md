# Sprint 3 — dossier documentaire

**État :** `VALIDATED_BY_USER` — documentation Sprint 3 validée par l’utilisateur; cela ne réalise pas P4 produit.  
**Décision utilisateur actuelle :** Sprint 0–6 sont `VALIDATED_BY_USER` comme documentation; l’utilisateur a autorisé Sprint 7 documentaire seulement, prêt pour revue (`READY_FOR_USER_REVIEW`) et hors P1–P6; cela ne crée pas P7. P1–P6 produit ne sont pas attestées, P5 reste bloquée par P4 et P6 par P5. Aucune validation documentaire n’autorise une action produit. Après revue de Sprint 7, attendre les corrections ou instructions avant tout autre sprint documentaire.
**Correspondance officielle :** Sprint 3 prépare documentairement **P4 — Inférence de référence** (PDF v3.0, Tableau 9, p. 14).  
**Durée et dépendance officielles :** P4 — 2 semaines indicatives; dépend de P3. La documentation validée de Sprint 2 ne constitue pas la réalisation de P3; P4 produit demeure bloquée.

## Documents de Sprint 3

1. [Sprint 3 — Inférence de référence : préparation documentaire de P4](SPRINT_3.md) — document maître, traçabilité au PDF, dépendances, périmètre, crosswalk historique, risques, tests futurs et portes.
2. [Sprint 3-01 — Prérequis P3, traçabilité P4 et porte d’entrée](SPRINT_3-01_PREREQUIS_P3_P4_TRACEABILITE.md) — état des preuves P3, dépendances et blocages.
3. [Sprint 3-02 — Modèle ONNX et adaptateur d’inférence](SPRINT_3-02_MODELE_ONNX_ADAPTATEUR_INFERENCE.md) — spécification documentaire seulement; aucun modèle n’est sélectionné, ouvert, chargé ou téléchargé.
4. [Sprint 3-03 — Tests hors ligne et traçabilité](SPRINT_3-03_TESTS_HORS_LIGNE_TRACEABILITE.md) — matrice des tests futurs `NOT RUN`, critères du PDF et versionnement de sortie.

## Sources principales

- [PDF officiel v3.0](../../Documentation/CAHIER_DES_CHARGES_OFFICIEL_EM_MLOPS_DEPLOY.pdf) — Tableau 9 p. 14 pour P4; architecture/outils pp. 11–13; cibles prévisionnelles du Tableau 10 pp. 15–16.
- [Notice permanente de référence](../../Documentation/00-REFERENCE-OFFICIELLE-CAHIER-DES-CHARGES.md) — priorité et conservation du PDF.
- [Sprint 2 validé par l’utilisateur](../SPRINT_2/README.md) et [registre officiel P1–P6](../REGISTRE_AVANCEMENT_P1-P6.md) — validation documentaire, non réalisation de P3.
- [Anciennes fiches Sprint 3](../SPRINT_3_CLI_RAPPORT_WORKFLOW_C0.md) et [Sprint 4](../SPRINT_4_RUNNER_ISOLE_C1_CONDITIONNEL.md) — sources historiques préservées, non baselines actives.
- [Mémo de recherche technique](../../Documentation/05-RECHERCHE-TECHNIQUE-ET-RECOMMANDATIONS.md) — recommandations candidates seulement; versions non verrouillées et non installées.

## Frontière du travail

Le paquet couvre uniquement la préparation documentaire de P4 : vérification future d’un modèle ONNX approuvé, adaptateur d’inférence, tests hors ligne et traçabilité de la sortie à la version du modèle. Le PDF retient ONNX Runtime (CPU) comme outil d’inférence; aucune version n’est choisie ici. Les cibles de P4 — 100 % des entrées traitées et 0 requête DNS/HTTP, sortie liée à la version du modèle — sont des objectifs prévisionnels, pas des résultats.

P3 n’est pas attestée comme exécutée; sa réalisation dépend elle-même de P2, qui n’est pas attestée comme réalisée. Cette validation documentaire de Sprint 2 n’ouvre donc pas P4 produit. Aucun modèle/dataset, fixture, code, adaptateur, environnement, installation, inférence, test, service ou configuration réseau n’est créé, inspecté ou exécuté.

## QA documentaire

QA non destructive du dossier Sprint 3 au 3 novembre 2026, snapshot antérieur au paquet Sprint 4 : 24 fichiers Markdown du périmètre de modifications contrôlés; 338 liens locaux vérifiés au niveau de la cible de fichier (130 cibles distinctes), 0 manquante; ancres/fragments non vérifiés. Cinq références R5 non-Markdown exclues sans contrôle d’existence et sans ouverture/lecture/hash/parsing; aucune URL externe dans ce périmètre et aucune requête réseau. Cinquante tableaux Markdown et 421 lignes contrôlés hors tableau-registre du manifeste, 0 erreur de largeur. Le manifeste comptait alors 164 IDs BPL continus et uniques; tailles/SHA-256 des 24 ressources Markdown nouvelles ou modifiées concordaient, manifeste auto-exclu. QA documentaire seulement : aucun code, modèle, donnée, test produit, réseau ou phase P2/P3/P4 n’a été vérifié/exécuté. Voir le README Sprint 7 pour la QA locale du dernier paquet; la QA consolidée finale S0–S7 est rapportée dans `CHANGELOG.md`.

## Porte d’arrêt

Sprint 0–6 sont `VALIDATED_BY_USER` comme documentation; l’utilisateur a autorisé Sprint 7 documentaire seulement, prêt pour revue (`READY_FOR_USER_REVIEW`) et hors P1–P6; cela ne crée pas P7. P1–P6 produit ne sont pas attestées, P5 reste bloquée par P4 et P6 par P5. Aucune validation documentaire n’autorise une action produit. Après revue de Sprint 7, attendre les corrections ou instructions avant tout autre sprint documentaire.
