# 14_RAPPORTS_ET_TRANSITIONS

## Fonction
Bilans de phase, fiches de préparation, état de phase et portes de passage.

## Contenu principal
- Bilans et préparations R0–R7; plusieurs sont historiques, partiels ou assortis de réserves.
- [`R6_BILAN_REMISE_EN_ORDRE.md`](R6_BILAN_REMISE_EN_ORDRE.md) — audit/migration locale et état prouvé.
- [`R6_PLAN_DIRECTEUR_R6_A_R16.md`](R6_PLAN_DIRECTEUR_R6_A_R16.md) — plan directeur R6–R16, avec estimations et gates.
- [`../10_SYNTHESE_ET_TRACABILITE/R15_EXIGENCES_CONSOLIDEES.md`](../10_SYNTHESE_ET_TRACABILITE/R15_EXIGENCES_CONSOLIDEES.md) et [`R15_MATRICE_TRACABILITE.md`](../10_SYNTHESE_ET_TRACABILITE/R15_MATRICE_TRACABILITE.md) — livrables R15 pour revue documentaire; exigences candidates, pas de baseline approuvée.
- [`../07_CYBERSECURITE_ET_SUPPLY_CHAIN/R10_REGISTRE_COMPOSANTS_VULNERABILITES.md`](../07_CYBERSECURITE_ET_SUPPLY_CHAIN/R10_REGISTRE_COMPOSANTS_VULNERABILITES.md) et [`R10_REVUE_DEPOTS_GITHUB.md`](../07_CYBERSECURITE_ET_SUPPLY_CHAIN/R10_REVUE_DEPOTS_GITHUB.md) — comparateurs R10, sans adoption, SBOM ou scan.
- [`../06_DEPLOIEMENT_ET_OBSERVABILITE/R7_RECHERCHE_CANDIDATS_TECHNIQUES.md`](../06_DEPLOIEMENT_ET_OBSERVABILITE/R7_RECHERCHE_CANDIDATS_TECHNIQUES.md) — recherche publique comparative/shortlist conditionnelle; aucune exécution R7.

## Organisation et liens
- Les noms `R{PHASE}_...` désignent des livrables dont la phase de production est connue; les registres transversaux gardent un nom stable.
- L’index et l’état courants se trouvent à la racine de `Blueprint/` (`INDEX.md`, `STATUS.md`, `MANIFEST.md`).
- R6 demeure `IN PROGRESS`. Les recherches restantes R6 ont été réalisées sous DEC-042; R7 comprend une recherche publique read-only sous DEC-046, consignée dans le mémo R7. Aucun test, clone, installation ou déploiement R7 n’a été exécuté.
- R10 a livré deux documents de comparaison publique sous DEC-049; MLflow, DVC, FastAPI, BentoML et KServe restent des comparateurs uniquement. Aucune SBOM/scan, adoption, résolution, installation ou cible interne.
- R15 est `IN PROGRESS` sous DEC-056/SRC-206 : deux livrables documentaires et QA de traçabilité sont en cours; aucune exigence métier/directeur n’est approuvée et aucune activité produit n’est autorisée.
