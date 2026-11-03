# 09_UX_TESTS_ET_QUALITE

## Fonction
Parcours opérateurs, accessibilité, stratégie de test, critères d’acceptation et preuves de démonstration.

## État
- R13 est `IN PROGRESS — DOCUMENTATION PRÉLIMINAIRE / REVIEW REQUIRED`; aucun parcours critique n’est approuvé, aucun utilisateur n’a été testé et aucune UI n’existe.
- R14 est `IN PROGRESS — DOCUMENTATION ET QA DOCUMENTAIRE SEULEMENT / REVIEW REQUIRED`; aucun test produit n’est autorisé ou exécuté.
- La QA documentaire du workspace ne vaut pas test de produit, sécurité, modèle, accessibilité ou recette.

## Livrables R13
- [`R13_SPECIFICATION_UX_PRELIMINAIRE.md`](R13_SPECIFICATION_UX_PRELIMINAIRE.md) — tâches, rôles hypothétiques, états, erreurs, confirmations, critères d’accessibilité et questions.
- [`R13_PARCOURS_OPERATEURS_WIREFRAMES.md`](R13_PARCOURS_OPERATEURS_WIREFRAMES.md) — parcours et écrans conceptuels textuels, sans frontend.
- [`R13_REGISTRE_OBSERVATIONS_REVUE.md`](R13_REGISTRE_OBSERVATIONS_REVUE.md) — gabarit de revue; aucune session/observation effectuée.

## Livrables R14
- [`R14_STRATEGIE_TESTS_ET_RECETTE.md`](R14_STRATEGIE_TESTS_ET_RECETTE.md) — stratégie par discipline/niveau, statuts exacts, critères, prérequis, preuves, gates et sources déjà inscrites.
- [`R14_MATRICE_PREUVES_DEMO.md`](R14_MATRICE_PREUVES_DEMO.md) — traçabilité exigences → critères observables → tests → preuves, avec owner, environnement/mode et statut unique.
- Aucune source/outillage/framework n’est sélectionné par R12; aucune recherche de test runner ou repo d’exemple nouvelle n’est lancée en R14. Les versions et URLs officielles antérieurement consultées restent dans le registre des sources.
- Les essais produit nécessitent une autorisation distincte précisant phase, cible, environnement, données/artefacts, action, owner/opérateur, critères et preuves. Ne pas accéder à de nouveaux artefacts R5; `result=-1/1` reste opaque.
- Simulation synthétique, réel non-production et production sont séparés. Aucune simulation, recette, sécurité, validation ML, accessibilité, API, E2E ou backup/restore produit n’est exécuté.

## Navigation
- L’état courant est dans [`STATUS.md`](../STATUS.md) et [`INDEX.md`](../INDEX.md).
- Le plan de phase et les gates figurent dans [`R6_PLAN_DIRECTEUR_R6_A_R16.md`](../14_RAPPORTS_ET_TRANSITIONS/R6_PLAN_DIRECTEUR_R6_A_R16.md).
- Chaque cas de test doit porter une seule des huit valeurs exactes de [`GOUVERNANCE_STATUTS.md`](../00_GOUVERNANCE/GOUVERNANCE_STATUTS.md); préconditions et blocages restent des champs séparés.
