# Gouvernance des statuts et des niveaux de preuve

**Version :** 1.0  
**Créé le :** 28 octobre 2026 · **Actualisé le :** 3 novembre 2026  
**Portée :** documents, tâches, tests, décisions et phases du programme EM MLOps Deploy. Cette convention ne vaut pas validation du directeur ni autorisation d’exécuter une phase. La source de vérité du projet reste le [cahier des charges officiel approuvé v3.0](../Documentation/CAHIER_DES_CHARGES_OFFICIEL_EM_MLOPS_DEPLOY.pdf), enregistré selon la [notice permanente](../Documentation/00-REFERENCE-OFFICIELLE-CAHIER-DES-CHARGES.md).

## 1. Statuts de travail obligatoires

| Statut | Définition | Preuve minimale / usage |
|---|---|---|
| `NOT STARTED` | Aucun travail substantiel n’a commencé pour le périmètre indiqué. | Une ligne de plan peut exister; cela ne signifie pas que la phase a démarré. |
| `IN PROGRESS` | Le travail autorisé a commencé et le périmètre n’est pas encore terminé. | Journal ou livrable en cours, avec le travail restant explicite. |
| `PASS` | Les critères d’acceptation définis pour un périmètre précis ont été vérifiés. | Contrôle reproductible ou preuve documentaire identifiable; le PASS ne s’étend pas à des critères non testés. |
| `FAIL` | Un critère vérifié n’est pas satisfait. | Résultat/observation, contexte, date et conséquence enregistrés; ne pas masquer par un nouveau statut. |
| `BLOCKED` | La tâche ne peut pas avancer tant qu’une autorisation, une entrée, un fait ou une décision externe manque. | Le blocage, son propriétaire et la condition de levée sont nommés. |
| `NOT RUN` | Le test, l’expérience, le scan ou l’exécution n’a pas été effectué. | Ne constitue ni PASS, ni FAIL, ni preuve d’absence de défaut. |
| `NOT APPLICABLE` | Le critère ne s’applique pas au périmètre, avec justification. | Motif documenté; ne pas utiliser pour contourner un contrôle. |
| `REVIEW REQUIRED` | Un résultat/proposition existe, mais exige une revue humaine ou une autorité compétente avant acceptation. | Relecteur attendu, objet de revue et effet sur la suite sont identifiés. |

### Statut de préparation documentaire R16 — distinct des statuts de test

Pour présenter la maturité d’un dossier de spécification, utiliser uniquement ces libellés documentaires :

| Statut documentaire | Sens |
|---|---|
| `PRÊT À SOUMETTRE` | Le paquet est cohérent pour revue; il ne vaut jamais approbation. |
| `PRÊT SOUS RÉSERVE` | Le paquet est cohérent pour revue avec des décisions/gates matériels ouverts; il ne vaut pas acceptation des réserves ou GO produit. |
| `NON PRÊT` | Des défauts documentaires empêchent une revue éclairée. |

Ces statuts de préparation ne remplacent pas `IN PROGRESS`, `BLOCKED`, `REVIEW REQUIRED`, `PASS` ou les statuts exacts des cas R14. **Au relevé historique du 28 octobre 2026**, le dossier de travail R16 était `PRÊT SOUS RÉSERVE` (l’ancien libellé `READY WITH RESERVATIONS` est également historique). Ce statut ne décrit pas le cahier officiel : le PDF v3.0 transmis et déclaré approuvé par le Directeur est désormais la référence active. Aucun statut de préparation documentaire ne constitue, à lui seul, une autorisation d’implémentation.

### Règles d’application

- Toujours préciser **l’objet** du statut (phase, lot, script, résultat, critère ou permission) et la date/portée.
- Un statut de phase ne remplace pas le statut de chacun de ses tests et gates. Une QA documentaire `PASS` ne prouve pas un test produit ou une approbation métier.
- `NOT RUN` se rapporte à une exécution précise; un autre test ou run doit avoir son propre enregistrement. Les comptes du preview R5 ne sont pas le statut du run R5 distinct.
- Un run réussi ne clôture pas automatiquement une phase lorsque des critères ou revues restent ouverts.
- `BLOCKED` ne signifie pas qu’une action est impossible en soi; il signale une condition requise non satisfaite.
- Un statut `PASS` n’est jamais déduit de l’absence de preuve contraire.

## 2. Catégories d’affirmation et de décision

Les termes ci-dessous indiquent la nature d’une affirmation, indépendamment de son statut d’exécution :

- **CONFIRMÉ** — directement établi par une preuve identifiée ou une déclaration utilisateur, dont la source et les limites sont nommées. Si la confirmation repose sur une déclaration, l’indiquer.
- **HYPOTHÈSE** — supposition de travail explicitement non vérifiée; ne pas la présenter comme un fait.
- **QUESTION OUVERTE** — information ou arbitrage demandé, non résolu; associer un identifiant `Q-...` quand il existe.
- **RECOMMANDATION** — option proposée par l’agent ou une source; non adoptée tant qu’une autorité compétente ne l’a pas décidé.
- **DÉCISION RÉSERVÉE** — décision appartenant au directeur, propriétaire métier, propriétaire des données, sécurité/IT, juridique, achats ou autre personne désignée; préciser le répondant à confirmer.
- **INCONNU** — la preuve requise n’est pas disponible. Ne pas inférer l’existence ou l’absence d’un système, d’une donnée, d’un contrôle ou d’une permission.

Une même ligne peut porter plusieurs étiquettes. Par exemple : `RECOMMANDATION` + `REVIEW REQUIRED`, ou `CONFIRMÉ (déclaration utilisateur)` + `BLOCKED` pour l’action qui en dépend.

## 3. Exécution, preuve et traçabilité

Pour tout test ou expérience, consigner au minimum : identifiant; objectif et critères; autorisation; opérateur et environnement; entrées et version/hash; commande/configuration; état parmi la liste ci-dessus; sorties/preuve; limites; revue; prochaine action. Si un champ est inconnu, le marquer explicitement.

Pour tout document ou artefact, conserver : ID stable dans `MANIFEST.md`; phase de production ou `PHASE_A_CONFIRMER`; domaine/fonction; statut réel; preuve; dépendances; date/version; chemin courant; historique de chemin; restrictions/droits de publication pertinents.

## 4. Application présente — instantané historique des phases au 28 octobre 2026

> Les statuts et réserves des lignes suivantes sont ceux du dernier relevé R0–R16 au 28 octobre 2026; ils ne sont pas le statut d’approbation du cahier officiel v3.0. En cas de divergence, le PDF officiel et sa notice prévalent. La présente Partie I ne démarre aucune phase produit.

- La migration locale vers `Blueprint/` est `PASS` pour les critères de déplacement/intégrité et de vérification des liens décrits dans `R6_BILAN_REMISE_EN_ORDRE.md`. 
- La phase R6 demeure `IN PROGRESS`: les documents R6-A–F et la revalidation documentaire officielle sont réalisés, mais le critère de traçabilité opérationnelle d’une version test à son artefact, les décisions de gouvernance et les droits/provenance ne sont pas entièrement prouvés. Q-038 est résolue uniquement pour l’acceptation documentaire des métriques `RAW_CODE_ONLY` (SRC-129/DEC-044); Q-031–033 et les droits/provenance restent `BLOCKED/UNKNOWN` ou `REVIEW REQUIRED`.
- L’utilisateur autorise la préparation d’une recommandation de test opérationnel R6, mais aucun système/outillage/environnement/entrée/action précise n’est défini; aucun test opérationnel n’a été lancé.
- SRC-130/DEC-045 autorisent les spécifications initiales R7; SRC-131/DEC-046 autorisent la recherche publique read-only, la comparaison et les recommandations conditionnelles. R7 est `IN PROGRESS`; la première shortlist publique conditionnelle FastAPI/BentoML/MLflow/KServe est documentée dans `R7_RECHERCHE_CANDIDATS_TECHNIQUES.md` et attend la validation utilisateur. Aucun composant, target, service, endpoint ou test EM MLOps n’est établi. Prototype, installation, accès interne, tests exécutés et déploiement restent `NOT STARTED / NON AUTORISÉS`; toute opération réelle exige une autorisation bornée distincte.
- R8 : recherche publique officielle et livrables documentaires créés sous SRC-141/DEC-047, avec sources SRC-142–147. Aucun outil installé/testé/choisi, aucune donnée interne, log ou simulation; R8 reste `IN PROGRESS / REVIEW REQUIRED`. Seuils/fréquences/owners/actions/retentions réels non confirmés; DEC-048 autorise R9 pour la recherche/rédaction documentaire seulement malgré les gates ouverts, sans les fermer ni autoriser une action technique.
- R9 : `IN PROGRESS — DOCUMENTATION ONLY / REVIEW REQUIRED` sous DEC-048/SRC-148–157; modèle conceptuel, contrôles candidats et matrice BPL-099–101 créés. Aucun système, composant, owner ou contrôle interne confirmé; aucun test/scan/cible/accès interne/implémentation/déploiement. Q-043/RSK-055 ouverts; unknowns R8 restent `UNKNOWN/RESERVED`.
- R12 est `IN PROGRESS — DOCUMENTATION CONCEPTUELLE LIVRÉE POUR REVUE` sous DEC-052/053/SRC-199–200 : trois documents neutres/génériques fondés sur les preuves existantes, sans recherche composant-spécifique; QA documentaire locale `PASS` (liens locaux, tableaux, IDs et empreintes). Aucune architecture finale, route/API réelle, service, intégration active ou ADR. Q-053–058 et les gates antérieurs restent ouverts.
- R13 est `IN PROGRESS — DOCUMENTATION PRÉLIMINAIRE / REVIEW REQUIRED` sous DEC-054/SRC-201 : spécification UX, wireframes textuels, registre de revue vide; sources officielles W3C datées/consultées SRC-202–204. QA bornée `PASS` sur les 15 Markdown modifiés et le manifeste (134 liens locaux/0 manquant; 50 blocs de tableaux/0 erreur de largeur; IDs/empreintes synchronisés). Aucun utilisateur/rôle confirmé, aucune revue utilisateur, UI, frontend, Figma ou service externe; WCAG 2.2 est une référence candidate, non une conformité approuvée. Aucun parcours critique n’est approuvé avant revue ou non-approbation explicite avant R14; Q-059–064 ouverts.
- `result` reste sémantiquement `INCONNU`, codes opaques `-1`/`1`; l’acceptation des chiffres bruts pour documentation n’est ni une interprétation métier ni une approbation du modèle.
- R14 est autorisée uniquement pour documentation et QA locale non destructive (DEC-055/SRC-205). Aucun test produit n’est autorisé; chaque ligne de matrice doit porter exactement un des huit statuts et enregistrer préconditions/blocages séparément. Chaque test doit nommer un owner et un environnement, ou déclarer explicitement qu’ils ne sont pas établis. `SIMULATION`, `RÉEL NON-PRODUCTION` et `PRODUCTION` sont des modes, jamais des statuts. Simulation/réel, résultat observé, preuves et limites restent séparés; la couverture ne vaut pas preuve de sécurité et un résultat absent n’est jamais un PASS. Toute exécution produit exige une autorisation distincte bornant phase, cible, environnement, données et action.
- R15 : les exigences `R15-REQ-*` sont des IDs de traçabilité et des candidates, pas des exigences approuvées. Leur statut d’approbation est distinct du statut unique des cas de test R14; ne pas convertir `BLOCKED`, `NOT RUN`, `REVIEW REQUIRED`, `NOT APPLICABLE` ou un `PASS` documentaire en succès produit. R16 v1.1 est `PRÊT SOUS RÉSERVE`; ses recommandations pondérées SRC-217/DEC-058 restent non adoptées.
- Une priorité, un owner fonctionnel, une source ou un critère candidat ne crée ni mandat, ni rôle interne, ni autorisation, ni seuil de recette. Les décisions de baseline, budget, risque, environnement et exigence restent à l’autorité compétente; conserver les inconnues et historiques.
