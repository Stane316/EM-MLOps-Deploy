# 10_SYNTHESE_ET_TRACABILITE

## Fonction
Consolider R1–R14, distinguer faits/recommandations/décisions/inconnues et préparer une baseline d’exigences candidates traçables avant R16.

## Livrables R15
- [`R15_EXIGENCES_CONSOLIDEES.md`](R15_EXIGENCES_CONSOLIDEES.md) — synthèse documentaire, réconciliation des écarts et gates réservées; aucune approbation métier/directeur présumée.
- [`R15_MATRICE_TRACABILITE.md`](R15_MATRICE_TRACABILITE.md) — 25 exigences candidates reliées à leurs besoins/sources, priorités motivées, critères observables, risques, tests R14 avec statut exact, owners à désigner et états d’approbation.

## Statut et limites
R15 est `IN PROGRESS` — livrables remis pour revue documentaire; aucune baseline d’exigences produit n’est approuvée. Portée DEC-056/SRC-206 : revue documentaire/traçabilité et QA locale non destructive seulement. QA locale finale PASS sur 103 Markdown, 512 liens locaux/0 manquant, 205 blocs de tableaux/0 erreur de largeur, séquences d’IDs continues et 102 empreintes Markdown du manifeste synchronisées, 0 mismatch (manifeste auto-exclu). 26 liens externes/ancres non retestés. Aucun test produit, exécution de code produit, nouvelle expérience, accès interne ou recherche publique hors d’un trou critique démontré.

Les 30 tests de produit R14 restent dans leurs états d’origine (24 `BLOCKED`, 3 `NOT RUN`, 2 `REVIEW REQUIRED`, 1 `NOT APPLICABLE`); 63 références à des cas/statuts dans la matrice R15 correspondent à la source R14, et tous les 30 cas plus `DOC-001` y sont reliés. Seul `DOC-001` était `PASS` pour la QA documentaire R14, pas pour R15 ni le produit. C1/C0, WCAG 2.2, les architectures, outils, seuils, coûts et contrôles candidats gardent leur portée antérieure et ne deviennent pas des décisions par la rédaction.

## Registres et approbations
- [Sources](../02_RECHERCHE_ET_SOURCES/REGISTRE_SOURCES.md) — SRC-206.
- [Décisions](../03_EXIGENCES_ET_DECISIONS/REGISTRE_DECISIONS.md) — DEC-056.
- [Questions ouvertes](../03_EXIGENCES_ET_DECISIONS/REGISTRE_QUESTIONS_OUVERTES.md) — Q-072–073.
- [Risques](../03_EXIGENCES_ET_DECISIONS/REGISTRE_RISQUES.md) — RSK-081–088.
- [Manifeste](../MANIFEST.md) — BPL-116–117.

Le directeur et les owners compétents restent seuls habilités à approuver les exigences, priorités, budget, environnement, risques résiduels, données, architecture et critères de recette. Les noms/fonctions d’approbateur sont à confirmer; la matrice ne leur attribue aucune décision.
