# Sprint 2 — dossier documentaire

**État :** `VALIDATED_BY_USER` — dossier documentaire Sprint 2 validé par l’utilisateur le 3 novembre 2026; P2/P3 produit non exécutées/non attestées.  
**État documentaire courant :** Sprint 0–6 sont `VALIDATED_BY_USER` comme documentation; l’utilisateur a autorisé Sprint 7 documentaire seulement, prêt pour revue (`READY_FOR_USER_REVIEW`) et hors P1–P6; cela ne crée pas P7. P1–P6 produit ne sont pas attestées, P5 reste bloquée par P4 et P6 par P5. Aucune validation documentaire n’autorise une action produit. Après revue de Sprint 7, attendre les corrections ou instructions avant tout autre sprint documentaire.
**Correspondance de planification :** Sprint 2 prépare documentairement **P3 — Simulation et workflows** (PDF v3.0, Tableau 9, p. 14).  
**Dépendance officielle :** P3 dépend de P2 et conserve sa durée indicative officielle de trois semaines. La validation documentaire Sprint 2 ne constitue ni la réalisation de P2 ni celle du livrable P3.

## Documents de Sprint 2

1. [Sprint 2 — Simulation et workflows : préparation documentaire de P3](SPRINT_2.md) — document maître, traçabilité au PDF, périmètre, dépendances, crosswalk historique, rôles, risques et porte de sortie.
2. [Sprint 2-01 — Prérequis P2, traçabilité P3 et porte d’entrée](SPRINT_2-01_PREREQUIS_P2_P3_TRACEABILITE.md) — état des entrées P2, dépendances, tâches, livrables et blocages.
3. [Sprint 2-02 — Fixtures synthétiques et runner de simulation](SPRINT_2-02_FIXTURES_SYNTHETIQUES_RUNNER.md) — préparation documentaire des fixtures, du parcours synthétique et du runner local; aucun fichier ou code n’est créé.
4. [Sprint 2-03 — Erreurs, blocages, MLflow et tests de scénarios](SPRINT_2-03_ERREURS_MLFLOW_TESTS_SCENARIOS.md) — contrats futurs d’erreur/blocage, frontière MLflow et matrice de tests `NOT RUN`.

## Sources principales

- [PDF officiel v3.0](../../Documentation/CAHIER_DES_CHARGES_OFFICIEL_EM_MLOPS_DEPLOY.pdf) — Tableau 9 p. 14 pour P3; architecture/outils pp. 11–13; critères prévisionnels pp. 15–16.
- [Notice permanente](../../Documentation/00-REFERENCE-OFFICIELLE-CAHIER-DES-CHARGES.md) — priorité et conservation du PDF.
- [Sprint 1 validé par l’utilisateur](../SPRINT_1/README.md) — validation documentaire P2, non réalisation de P2.
- [Registre officiel P1–P6](../REGISTRE_AVANCEMENT_P1-P6.md) — durées, dépendances et statuts d’exécution.
- [Ancienne fiche Sprint 2](../SPRINT_2_CONTRATS_MANIFESTE_INVARIANTS.md) et [ancienne fiche Sprint 3](../SPRINT_3_CLI_RAPPORT_WORKFLOW_C0.md) — sources historiques à réconcilier, non baselines actives.
- [Recherche technique et recommandations](../../Documentation/05-RECHERCHE-TECHNIQUE-ET-RECOMMANDATIONS.md) — candidates existantes seulement; aucune version ou intégration n’est adoptée par ce dossier.

## Frontière du travail

Le paquet couvre uniquement la préparation documentaire de P3 : fixtures synthétiques, runner, scénarios d’erreur/de blocage, intégration de MLflow, simulation de bout en bout et tests de scénarios. Il ne crée ni fixture, ni code, ni runner, ni configuration/base MLflow; n’installe rien; n’exécute aucun test; ne manipule aucune donnée ou modèle; ne commence pas P3. L’inférence ONNX et ses tests sont réservés à P4; l’audit des données et l’évaluation/entraînement à P5.

**P2 n’est pas attestée comme réalisée.** Tant que le socle P2 prévu par le PDF n’est pas produit et accepté selon les décisions requises, toute réalisation de P3 demeure bloquée. La documentation de Sprint 2 ne lève pas ce gate et ne vaut pas autorisation d’implémentation.

## QA documentaire

QA locale non destructive du snapshot consolidé après Sprint 2/Sprint 3 et avant la création du paquet Sprint 4 : 24 fichiers Markdown du périmètre de modifications contrôlés; 338 liens locaux vérifiés au niveau de la cible de fichier (130 cibles distinctes), 0 cible manquante; ancres/fragments non vérifiés. Cinq références R5 non-Markdown exclues sans contrôle d’existence et sans ouverture/lecture/hash/parsing; aucune URL externe dans ce périmètre, aucune requête réseau. Cinquante tableaux Markdown et 421 lignes contrôlés hors tableau-registre du manifeste, 0 erreur de largeur. Le manifeste compte 164 IDs BPL continus/uniques; tailles/SHA-256 des 24 ressources Markdown nouvelles ou modifiées concordantes, manifeste auto-exclu. QA documentaire seulement : aucun test produit, vérification dynamique ou audit externe.

## Porte d’arrêt

Sprint 0–6 sont `VALIDATED_BY_USER` comme documentation; l’utilisateur a autorisé Sprint 7 documentaire seulement, prêt pour revue (`READY_FOR_USER_REVIEW`) et hors P1–P6; cela ne crée pas P7. P1–P6 produit ne sont pas attestées, P5 reste bloquée par P4 et P6 par P5. Aucune validation documentaire n’autorise une action produit. Après revue de Sprint 7, attendre les corrections ou instructions avant tout autre sprint documentaire.
