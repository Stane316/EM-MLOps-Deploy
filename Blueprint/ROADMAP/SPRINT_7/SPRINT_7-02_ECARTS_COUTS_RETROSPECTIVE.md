# Sprint 7-02 — Écarts, coûts et rétrospective
## Fiche documentaire — aucun incident ou risque accepté

**État documentaire :** `READY_FOR_USER_REVIEW`.  
**État produit :** `BLOCKED` / `NOT RUN`; aucun incident, défaut, coût ou résultat de produit n’est vérifié par cette fiche.  
**Portée autorisée :** rédaction Sprint 7 seulement; aucune consultation de données, systèmes, factures, comptes, machines ou artefacts R5 non-Markdown.

## 1. Objet

Préparer des structures documentaires pour consigner des constats et une rétrospective future, seulement à partir d’éléments que l’utilisateur aura autorisés. Ce document n’affirme aucun incident, défaut, retard, coût ou risque courant. La fiche historique Sprint 7 peut inspirer les thèmes, mais ses rôles, estimations et décisions ne sont pas adoptés.

## 2. Registre de constats — champs candidats

| Champ | Règle de rédaction |
|---|---|
| ID et source | Identifier le constat et sa source autorisée; ne pas fabriquer une preuve. |
| Version/scope/mode | Préciser à quoi le constat pourrait s’appliquer; inconnu si non documenté. |
| Fait observé | Décrire seulement l’observation documentée, sans interprétation causale. |
| Hypothèse | L’étiqueter comme hypothèse distincte du fait. |
| Impact | Décrire ce qui est établi et ce qui reste inconnu; ne pas extrapoler. |
| Gravité/priorité | Ne pas attribuer de classe ou score sans méthode approuvée. |
| Recommandation | Option de traitement, séparée de la décision. |
| Décision | Décision de l’autorité compétente si elle existe; sinon `REVIEW REQUIRED`. |
| Suite | Question ou action future, qui nécessite une autorisation propre. |

Une fiche vide ou une absence de constat ne signifie pas qu’aucun défaut ou risque n’existe.

## 3. Écarts, incidents, défauts et risques

| Notion | Traitement documentaire possible | Limite actuelle |
|---|---|---|
| Écart | Comparer un critère décidé à une observation autorisée. | Aucun critère produit n’est établi par ce document. |
| Défaut | Décrire un échec observé avec sa version, son mode et son oracle. | Aucun défaut produit n’est vérifié; toute reproduction demanderait un mandat. |
| Incident | Référencer une pièce autorisée et l’événement exact, si applicable. | Aucun système/log/interne n’est consulté. |
| Risque | Décrire cause/effet/incertitude comme éléments distincts. | Pas d’acceptation du risque ni de score inventé. |
| Question ouverte | Conserver l’incertitude et la décision manquante. | Ne pas remplacer par un zéro, une absence ou une conformité supposée. |

Toute analyse ou qualification future doit être bornée au critère et au scope réellement examinés. L’autorité de classement et d’acceptation demeure à confirmer; la fiche historique ne lui donne pas effet.

## 4. Coûts et ressources — aucun montant établi

| Catégorie | Source acceptable si autorisée ultérieurement | État dans ce dossier |
|---|---|---|
| Dépenses réellement payées | Pièce datée, devise, période, objet, taxes et périmètre. | `UNKNOWN`; aucune facture consultée. |
| Devis | Offre datée avec validité et hypothèses. | `UNKNOWN`; aucun devis recueilli. |
| Prix public de référence | Source/date et distinction explicite d’avec une dépense réelle. | Non recherché; ne vaut pas coût du projet. |
| Temps de travail | Méthode et taux décidés, si cette mesure est autorisée. | Non mesuré; aucun coût horaire calculé. |
| Maintenance / stockage | Période, volume, responsabilité et politique décidés. | Non établi; aucune charge supposée. |
| Coût total | Agrégation des catégories documentées sur une période définie. | `UNKNOWN`, jamais zéro par défaut. |

Les valeurs 10–16 h et 1–3 semaines figurant dans la fiche historique sont des estimations préparatoires du 28 octobre 2026; elles ne sont pas adoptées comme effort, durée ou engagement actuels. Aucune estimation nouvelle n’est formulée.

## 5. Maintenance et responsabilités

La maintenance, le support, les mises à jour, la conservation des preuves et un éventuel transfert exigeraient des décisions distinctes et explicites. Aucun rôle supplémentaire n’est créé; aucun rôle décrit dans la fiche historique n’est réputé accepté ici. Tant qu’une décision n’existe pas, ne pas présenter un produit comme remis à l’exploitation, maintenu ou disponible.

| Question | État prudent actuel |
|---|---|
| Qui aurait la capacité et l’autorité de maintenir? | Non établi; pas d’attribution implicite. |
| Quelle période, quel niveau de service et quelles ressources? | Non établis; aucune promesse de support. |
| Quelles preuves sont conservées, où, par qui et combien de temps? | Non décidé; aucune collecte/stockage/partage. |
| Quelles tâches exigent une permission nouvelle? | Toute correction, mise à jour, accès ou transfert doit faire l’objet d’une instruction distincte. |

## 6. Rétrospective documentaire future

Si une rétrospective est ultérieurement demandée et autorisée, sa rédaction pourrait séparer :

1. décisions effectivement prises et portée de chaque décision;
2. travail réellement autorisé, exécuté et non exécuté;
3. dépendances, blocages et limites observés;
4. constats et écarts appuyés par des sources accessibles;
5. hypothèses, inconnues et informations non disponibles;
6. coûts documentés et catégories restant `UNKNOWN`;
7. leçons/propositions, clairement distinctes des décisions;
8. suite demandée par l’autorité compétente.

La rétrospective ne permet pas de convertir un plan en réalisation, de modifier rétroactivement une décision, d’accepter un risque ou d’étendre un résultat hors de sa portée. Les éléments qui ne sont pas dans les pièces autorisées restent `UNKNOWN`.

## 7. Questions locales

| ID | Question | Défaut prudent |
|---|---|---|
| S7-Q07 | Quelles sources de constats sont permises et pertinentes? | Aucun inventaire produit ou système. |
| S7-Q08 | Quel cadre de gravité/priorité, s’il existe, a été approuvé? | Ne pas classer par score ou vocabulaire inventé. |
| S7-Q09 | Quels coûts réels sont documentés, avec période/devise/périmètre? | `UNKNOWN`; ne pas afficher zéro. |
| S7-Q10 | Une responsabilité de maintenance est-elle explicitement attribuée? | Aucune maintenance/handoff supposée. |
| S7-Q11 | Une rétrospective opérationnelle est-elle demandée et autorisée? | Documenter uniquement la proposition; aucun fait opérationnel inféré. |

Ces ID sont locaux au dossier S7 et n’ajoutent pas de décisions aux registres centraux.

## Références

- [Document maître Sprint 7](SPRINT_7.md).
- [Sprint 7-01 — Cadrage, critères et preuves](SPRINT_7-01_CADRAGE_CRITERES_PREUVES.md).
- [Sprint 7-03 — Régression, clôture et décision](SPRINT_7-03_REGRESSION_CLOTURE_DECISION.md).
- [Ancienne fiche Sprint 7, conservée à la racine](../SPRINT_7_RECETTE_RETROSPECTIVE_CLOTURE.md) — historique non adopté.
