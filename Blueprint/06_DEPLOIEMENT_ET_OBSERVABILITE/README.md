# 06_DEPLOIEMENT_ET_OBSERVABILITE

## Fonction
Conception future du déploiement contrôlé, promotion/rollback, observabilité et réponse opérateur.

## Contenu principal
- Spécifications documentaires R7 (workflow et plan/matrice) sous SRC-130/DEC-045 : [`R7_WORKFLOW_DEPLOIEMENT_ROLLBACK.md`](R7_WORKFLOW_DEPLOIEMENT_ROLLBACK.md) et [`R7_PLAN_DEMO_REELLE_CONTROLEE.md`](R7_PLAN_DEMO_REELLE_CONTROLEE.md). Elles ne constituent ni une procédure approuvée ni une réalisation technique.
- Recherche publique technique R7 read-only et shortlist conditionnelle sous SRC-131/DEC-046 : [`R7_RECHERCHE_CANDIDATS_TECHNIQUES.md`](R7_RECHERCHE_CANDIDATS_TECHNIQUES.md). Elle compare des preuves documentées par les mainteneurs; aucun composant n’est choisi et rien n’a été exécuté pour EM MLOps.
- Recherche et livrables documentaires R8 sous SRC-141/DEC-047 : [`R8_STRATEGIE_OBSERVABILITE.md`](R8_STRATEGIE_OBSERVABILITE.md), [`R8_ALERTES_ET_REPONSE.md`](R8_ALERTES_ET_REPONSE.md), [`R8_REGISTRE_SIGNAUX.md`](R8_REGISTRE_SIGNAUX.md). Seuils/fréquences/owners/actions/retentions sont justifiés ou réservés; aucun outil, monitoring, canal ou processus réel n’est sélectionné/configuré/testé. Aucun log/donnée interne ni simulation.
- Préparation de phase : [`14_RAPPORTS_ET_TRANSITIONS/R7_PREPARATION_PHASE.md`](../14_RAPPORTS_ET_TRANSITIONS/R7_PREPARATION_PHASE.md) et [`R6_PLAN_DIRECTEUR_R6_A_R16.md`](../14_RAPPORTS_ET_TRANSITIONS/R6_PLAN_DIRECTEUR_R6_A_R16.md).

## Organisation et liens
- Les noms `R{PHASE}_...` désignent des livrables dont la phase de production est connue; les registres transversaux gardent un nom stable.
- L’index et l’état courants se trouvent à la racine de `Blueprint/` (`INDEX.md`, `STATUS.md`, `MANIFEST.md`).
- R7 est `IN PROGRESS` : shortlist documentaire conditionnelle en attente de validation; l’utilisateur confirme qu’aucun des éléments d’infrastructure R7 discutés n’est en place, sans sélection ni exécution.
- R8 est `IN PROGRESS` pour la recherche/documentation; les trois livrables sont créés pour revue. Aucun stack, monitoring, endpoint ou canal n’est choisi/configuré; aucun outil/test/simulation/log/donnée interne. Owners, seuils réels, canaux, capacité et rétention restent à confirmer sous Q-042/Q-031–Q-033. DEC-048/SRC-148 autorise R9 pour la recherche et la rédaction documentaires seulement malgré les gates ouverts; R8 reste `IN PROGRESS / REVIEW REQUIRED`, ses unknowns restent `UNKNOWN/RESERVED` et aucune action technique R9 n’est autorisée.
