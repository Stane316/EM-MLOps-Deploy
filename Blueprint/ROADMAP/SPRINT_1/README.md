# Sprint 1 — dossier documentaire

**État :** `VALIDATED_BY_USER` le 3 novembre 2026 — validation documentaire; P1/P2 produit non attestées comme exécutées.  
**Portée actuelle :** Sprint 0–6 sont `VALIDATED_BY_USER` comme documentation; l’utilisateur a autorisé Sprint 7 documentaire seulement, prêt pour revue (`READY_FOR_USER_REVIEW`) et hors P1–P6; cela ne crée pas P7. P1–P6 produit ne sont pas attestées, P5 reste bloquée par P4 et P6 par P5. Aucune validation documentaire n’autorise une action produit. Après revue de Sprint 7, attendre les corrections ou instructions avant tout autre sprint documentaire.
**Correspondance de planification :** Sprint 1 prépare documentairement **P2 — Socle applicatif** (PDF v3.0, p. 14); le PDF officiel n’est pas modifié.  
**Prérequis produit :** P2 dépend officiellement de P1; la validation documentaire de Sprint 0 ne prouve pas la réalisation des livrables officiels de P1.

## Documents de Sprint 1

1. [Sprint 1 — Socle applicatif : préparation documentaire du périmètre P2](SPRINT_1.md) — document maître, mapping officiel, périmètre, crosswalk historique, rôles, risques et portes.
2. [Sprint 1-01 — Prérequis, traçabilité P1→P2 et limites](SPRINT_1-01_PREREQUIS_TRACEABILITE_P1_P2.md) — état des entrées, dépendances, périmètre P2 et questions bloquantes.
3. [Sprint 1-02 — Baseline technique, versions candidates et environnement](SPRINT_1-02_BASE_TECHNIQUE_VERSIONS_ENVIRONNEMENT.md) — stack du PDF, compatibilité des versions candidates et limites du rapport PC.
4. [Sprint 1-03 — Conception documentaire du socle P2, tests et backlog](SPRINT_1-03_CONCEPTION_SOCLE_P2_TESTS_BACKLOG.md) — contrats futurs des services, SQLite, catalogue, états, rapports, CLI/dashboard et porte P2.

## Sources principales

- [PDF officiel v3.0](../../Documentation/CAHIER_DES_CHARGES_OFFICIEL_EM_MLOPS_DEPLOY.pdf) — source de vérité, p. 14 pour P2; pp. 11–13 pour architecture et outils.
- [Notice permanente](../../Documentation/00-REFERENCE-OFFICIELLE-CAHIER-DES-CHARGES.md) — priorité et conservation du PDF.
- [Sprint 0 validé par l’utilisateur](../SPRINT_0/README.md) — validation documentaire, non exécution de P1.
- [Registre officiel P1–P6](../REGISTRE_AVANCEMENT_P1-P6.md) — durées, dépendances et statuts d’exécution.
- [Recherche technique et recommandations](../../Documentation/05-RECHERCHE-TECHNIQUE-ET-RECOMMANDATIONS.md) — versions candidates datées du 3 novembre 2026; non adoptées/non installées.
- [État initial de l’environnement](../../Documentation/04-ETAT-INITIAL-ENVIRONNEMENT.md) — résumé du rapport Windows reçu, non vérifié indépendamment.
- [Ancienne fiche Sprint 1](../SPRINT_1_STACK_VERSIONS_MACHINE_COUTS.md) — source historique à réconcilier, non baseline active.

## Frontière du travail

Ce paquet planifie la documentation du socle P2 : services applicatifs, SQLite applicative, catalogue, états, rapports, CLI et dashboard de base. Il ne crée ni produit, ni code, ni base, ni interface; n’installe rien; n’effectue aucun test produit; ne télécharge aucun modèle/dataset; ne sélectionne pas de fournisseur ou de budget. Les intégrations MLflow, ONNX, entraînement/évaluation, anomalies/alertes, CI/CD et monitoring restent respectivement dans les phases ultérieures prévues par le PDF.

## QA documentaire

QA non destructive du paquet Sprint 1 au moment de sa remise initiale, le 3 novembre 2026 : 19 fichiers Markdown du périmètre relus; 282 liens/destinations locales vérifiés, 0 manquant; 5 références R5 non-Markdown exclues sans ouverture, lecture, hash ou parsing; 22 liens externes non récupérés. Cinquante-cinq blocs de tableaux et 481 lignes contrôlés hors tableau-registre du manifeste, sans incohérence de largeur. Le manifeste comptait alors 151 IDs BPL continus et uniques; les tailles/SHA-256 des 14 ressources nouvelles ou modifiées étaient synchronisées, manifeste auto-exclu. Le statut utilisateur et les index ont depuis été synchronisés; voir le README Sprint 7 pour la QA locale du paquet complémentaire le plus récent; la QA consolidée finale S0–S7 est rapportée dans `CHANGELOG.md`. Cette QA porte sur la documentation seulement : aucun test produit, contrôle de compatibilité ou audit externe.

## Statut après validation et porte d’arrêt

Sprint 0–6 sont `VALIDATED_BY_USER` comme documentation; l’utilisateur a autorisé Sprint 7 documentaire seulement, prêt pour revue (`READY_FOR_USER_REVIEW`) et hors P1–P6; cela ne crée pas P7. P1–P6 produit ne sont pas attestées, P5 reste bloquée par P4 et P6 par P5. Aucune validation documentaire n’autorise une action produit. Après revue de Sprint 7, attendre les corrections ou instructions avant tout autre sprint documentaire.
