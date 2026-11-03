# Sprint 6 — Démonstration batch non-production, arrêt, observabilité et sécurité
## Dossier complémentaire de préparation documentaire — aucune exécution produit

**État documentaire :** `VALIDATED_BY_USER` le 3 novembre 2026; validation documentaire seulement.  
**État produit :** aucune activité produit S6 n’est attestée; P5/P6 ne sont pas attestées comme exécutées et les opérations S6 restent bloquées.  
**Validation utilisateur :** Sprint 5 et Sprint 6 ont été validés comme documentation le 3 novembre 2026. Ces validations ne prouvent ni la réalisation ni l’acceptation de P5/P6 produit.  
**Instruction utilisateur la plus récente :** l’utilisateur a validé Sprint 6 documentaire et autorisé la **documentation Sprint 7 seulement**. Aucune exécution produit, donnée, modèle, code, test, installation, accès machine, service, achat, transfert, publication ou déploiement n’est autorisé par ces décisions.  
**Référence officielle :** Cahier des charges MLOps v3.0, déclaré approuvé par le Directeur par l’utilisateur et conservé inchangé.  
**Date :** 3 novembre 2026.

> **Distinction essentielle :** le PDF officiel définit P1 à P6 et s’arrête à P6. Le dossier Sprint 5 prépare **P6 — Extensions et finalisation**, seule phase officielle correspondante. Le présent Sprint 6 est un lot documentaire complémentaire, issu d’une proposition historique; il ne crée ni ne renomme une phase officielle, ne constitue pas un « P7 » et ne remplace aucun livrable de P6.

## 1. Objet et portée

Ce dossier organise une préparation documentaire à une éventuelle démonstration batch bornée, non-production, avec préflight, règles d’arrêt, sémantique d’observabilité et limites de sécurité. Il clarifie d’abord si un Sprint 6 complémentaire est nécessaire après P6, car le PDF inclut déjà une démonstration et la préparation de CI/CD/monitoring dans P6. Aucune démo, simulation, mesure, revue technique, inspection ou action produit n’a été réalisée.

Le périmètre actif est strictement documentaire. Tout usage futur de données/fixtures, toute démonstration C0 ou réelle, tout test, tout accès ou toute modification nécessiterait une autorisation distincte, précise et limitée à l’action concernée.

## 2. Documents du paquet

1. [Document maître Sprint 6](SPRINT_6.md) — statut, distinction avec P6, périmètre complémentaire, dépendances, portes, risques et critères de revue.
2. [Sprint 6-01 — Cadre, périmètre et mandat](SPRINT_6-01_CADRE_PERIMETRE_MANDAT.md) — questions de besoin, modes, cible, audience, données et décisions réservées.
3. [Sprint 6-02 — Préflight, démonstration batch et arrêt](SPRINT_6-02_PREFLIGHT_DEMO_BATCH_ARRET.md) — contrôles documentaires, refus, arrêt, reprise et retour de version futurs.
4. [Sprint 6-03 — Observabilité, sécurité et preuves](SPRINT_6-03_OBSERVABILITE_SECURITE_PREUVES.md) — signaux candidats, distinction absence/zéro/erreur, frontières et preuves minimales.

Les fiches regroupent, pour la remise active, les huit sous-sprints proposés dans l’ancienne fiche S6; le crosswalk figure dans le document maître. Les identifiants S6-Q et S6-T locaux à ce dossier ne modifient aucun registre central.

## 3. Repères officiels et limites

| Référence du PDF v3.0 | Fait officiel | Conséquence pour ce dossier |
|---|---|---|
| Tableau 9, p. 14 | P6 — Extensions et finalisation dure 4 semaines indicatives, dépend de P5; activités : adaptateurs anomalies/alertes, préparation CI/CD et monitoring, documentation, démonstration; livrables : extensions, pipeline CI-ready, documentation, démonstration. | Ce contenu relève de P6 et est déjà couvert par la documentation Sprint 5; Sprint 6 ne doit ni le rebaptiser ni dupliquer ces livrables comme s’ils étaient nouveaux. |
| Section 9, p. 15 | Le déploiement contrôlé est une étape ultérieure au planning officiel. | Aucune livraison ou mise en production n’est incluse ou autorisée ici. |
| Tableau 10, p. 16 | Le PDF prévoit des cibles de mesure technique, démonstration et préparation à l’exploitation; les cibles sont prévisionnelles. | Aucune cible n’est présentée comme résultat, preuve acquise ou mandat d’essai. |
| Portée du Tableau 9 | Le planning officiel liste P1–P6; il ne définit pas de Sprint 6 ni de P7. | Le Sprint 6 présent est un complément documentaire proposé, hors séquencement officiel; son besoin doit être confirmé. |

La durée, la dépendance et les critères d’un éventuel Sprint 6 complémentaire ne sont **pas définis par le PDF**. L’enveloppe 16–24 h / 2–4 semaines de l’ancienne fiche S6 datée du 28 octobre demeure une estimation historique non adoptée; elle n’est pas reprise comme estimation actuelle. Effort et coût actuels : `UNKNOWN`.

## 4. Porte d’arrêt et exclusions

- L’état courant est **préparation documentaire seulement**; les modes C0 simulé et réel non-production ne sont pas lancés.
- Le besoin d’un travail complémentaire à P6, le scope, le mode, la cible, la version, la fenêtre, les entrées, l’audience, les limites et les preuves restent à décider.
- L’existence d’un plan, d’une checklist ou d’un statut `READY_FOR_USER_REVIEW` ne permet aucun run, essai, mesure ou partage.
- `RAW_CODE_ONLY` demeure strict : aucun artefact R5 non-Markdown ne doit être ouvert, lu, hashé ou parsé. Aucun jeu de données ou modèle n’a été consulté.
- Aucune installation, dépendance, code, fixture, test produit, mesure machine, CI/CD, monitoring, compte, service, achat, transfert, opération Git, publication ou déploiement n’a été effectué.
- Toute sécurité décrite est une proposition de cadrage, non une évaluation, certification ou garantie technique. Scans, pentests, tests de charge, backup/restore et actions de production sont hors de ce dossier.

L’ancienne fiche [Sprint 6 — Démo batch non-production / sécurité](../SPRINT_6_DEMO_BATCH_NON_PROD_SECURITE.md) reste intacte et distincte. Elle sert de source historique à réexaminer, pas de décision approuvée; ses estimations, rôles, seuils et propositions ne deviennent pas des faits actuels.

## 5. Références

- [Cahier des charges officiel v3.0](../../Documentation/CAHIER_DES_CHARGES_OFFICIEL_EM_MLOPS_DEPLOY.pdf) — Tableau 9, p. 14; section 9 et livrables, p. 15; Tableau 10, p. 16.
- [Sprint 5 — préparation documentaire de P6](../SPRINT_5/README.md) — document validé par l’utilisateur; P6 produit demeure distinct et non attesté.
- [Registre officiel P1–P6](../REGISTRE_AVANCEMENT_P1-P6.md) — durées et dépendances de l’unique roadmap officielle.
- [Ancienne fiche Sprint 6 préservée](../SPRINT_6_DEMO_BATCH_NON_PROD_SECURITE.md) — proposition historique à ne pas promouvoir automatiquement.

## 6. QA documentaire

**QA locale non destructive (3 novembre 2026) :** 5 fichiers Markdown contrôlés; 19 liens locaux vers 7 cibles Markdown, 0 manquante; 5 références PDF non-Markdown exclues du contrôle d’existence des liens; 20 tableaux/185 lignes, 0 erreur de largeur; aucune URL externe ni marqueur provisoire. Ancres/fragments non vérifiés. Le PDF officiel a été consulté séparément comme source de vérité; aucun artefact R5 non-Markdown n’a été ouvert, lu, hashé ou parsé. QA documentaire seulement, sans contrôle produit.
