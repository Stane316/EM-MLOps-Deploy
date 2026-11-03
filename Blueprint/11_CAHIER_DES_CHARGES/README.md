# 11_CAHIER_DES_CHARGES — archives documentaires de la phase R16

**Version archivée :** R16 v1.1 · 28 octobre 2026  
**Statut R16 au dernier relevé :** `PRÊT SOUS RÉSERVE` pour revue documentaire; les livrables R16 eux-mêmes n’étaient pas approuvés à cette date.  
**Référence officielle active du projet :** [PDF approuvé](../Documentation/CAHIER_DES_CHARGES_OFFICIEL_EM_MLOPS_DEPLOY.pdf) · [notice permanente](../Documentation/00-REFERENCE-OFFICIELLE-CAHIER-DES-CHARGES.md).

> Ce dossier conserve les livrables historiques R16 pour traçabilité. Il ne constitue pas le cahier des charges actif et ne prévaut pas sur le PDF officiel approuvé.

## Livrables R16

- [`R16_CAHIER_DES_CHARGES_EM_MLOPS_DEPLOY.md`](R16_CAHIER_DES_CHARGES_EM_MLOPS_DEPLOY.md) — document principal, problème de travail, parcours cible, exigences R15, limites et recommandation MVP.
- [`R16_PRD_EM_MLOPS_DEPLOY.md`](R16_PRD_EM_MLOPS_DEPLOY.md) — hypothèse de produit, scope MVP, critères candidats et plan d’évolution conditionnel.
- [`R16_SPECIFICATION_API_CONCEPTUELLE.md`](R16_SPECIFICATION_API_CONCEPTUELLE.md) — opérations logiques; aucun endpoint, transport ou service sélectionné; batch local recommandé plutôt qu’inférence HTTP.
- [`R16_SPECIFICATION_UX_UI.md`](R16_SPECIFICATION_UX_UI.md) — parcours/maquettes textuels; CLI + rapport par défaut, UI locale conditionnelle; aucune UI ni test utilisateur.
- [`R16_ARCHITECTURE_BACKEND.md`](R16_ARCHITECTURE_BACKEND.md) — noyau modulaire + runner isolé recommandés; aucune stack, store, identité ou ADR.
- [`R16_MODELE_DOMAINE.md`](R16_MODELE_DOMAINE.md) — entités, relations, états et projection conceptuelle du batch local.
- [`R16_MATRICE_TRACEABILITE.md`](R16_MATRICE_TRACEABILITE.md) — 25 exigences R15, statuts R14 exacts et matrice de cohérence inter-documents.
- [`R16_REGISTRE_REVALIDATION_SOURCES.md`](R16_REGISTRE_REVALIDATION_SOURCES.md) — revalidation ciblée et preuves/limites supportant les comparaisons.
- [`R16_DECISIONS_ET_PORTES.md`](R16_DECISIONS_ET_PORTES.md) — matrices pondérées, scores, alternatives, triggers et décisions réservées.
- [`R16_RAPPORT_QA_ET_AUDIT_PROMPT.md`](R16_RAPPORT_QA_ET_AUDIT_PROMPT.md) — QA statique finale, audit du prompt maître et décision de préparation.

## Recommandation synthétique de R16 — historique et non adoptée

MVP proposé : vertical slice local-first, un scope/une tâche/un candidat, manifeste-first, un runner isolé, revue humaine et batch/CLI local non-production si ressources et autorisations sont confirmées. C1/UCI reste conditionnel à une autorisation propre au nouvel usage; C0 sert de fixture/repli et ne valide pas la qualité d’un modèle. Principaux scores : MVP 77/100; topologie 89/100; manifeste 82/100; C1 76/100 vs C0 74/100; batch local 79/100; interface CLI + rapport 84/100 vs UI locale 66/100 et UI web 58/100. Ces scores sont analytiques, non empiriques ni approuvés. Les détails/sensibilités sont dans le registre de décisions/gates.

## Portée du travail R16 — relevé historique du 28 octobre 2026

> Les limites et consignes ci-dessous décrivent l’autorisation propre à la préparation des livrables R16 à cette date; elles ne remplacent pas le PDF officiel approuvé, qui demeure la référence active du projet.

- DEC-057 autorise la documentation, la revalidation publique read-only ciblée et la QA; SRC-217/DEC-058 autorise explicitement les comparaisons/recommandations documentaires, pas leur adoption.
- Les 25 exigences `R15-REQ-001` à `R15-REQ-025` restent candidates non approuvées.
- R5 demeure `RAW_CODE_ONLY`; ne pas inspecter, hasher ou parser d’autre artefact R5 non-Markdown. Les permissions R5 ne sont pas étendues.
- Aucun code produit, test produit, clone/install/scan/SBOM, nouveau dépôt, accès interne/cible, publication, compte/service, achat/DNS/exposition, transfert ou déploiement n’est autorisé.
- `PRÊT SOUS RÉSERVE` qualifie la préparation documentaire, pas l’approbation. Le directeur seul approuve le dossier et autorise l’implémentation; la revue utilisateur ne s’y substitue.
- Consigne de restitution historique propre au dossier R16 : présenter ce dossier à l’utilisateur et ne pas le transmettre au directeur. Cette instruction d’arrêt ne désigne pas la référence active; pour le cahier courant, suivre le PDF officiel et sa notice.
