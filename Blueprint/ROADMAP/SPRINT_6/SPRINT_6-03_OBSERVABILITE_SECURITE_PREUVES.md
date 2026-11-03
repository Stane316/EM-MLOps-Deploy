# Sprint 6-03 — Observabilité, sécurité et preuves
## Cadrage documentaire — aucune mesure ni vérification technique

**État :** `VALIDATED_BY_USER` le 3 novembre 2026 comme document; aucun signal, seuil ou contrôle n’est adopté ou testé.  
**Relation à P6 :** le PDF prévoit déjà la préparation de monitoring et une démonstration dans P6; cette fiche est un complément non officiel éventuel, pas une preuve de réalisation P6.

## 1. Objet et limites

Cette fiche décrit les questions à résoudre avant une éventuelle observabilité ou collecte de preuves liée à un Sprint 6 complémentaire. Elle ne configure aucun monitoring, journal, canal, dashboard, stockage ou alerte; elle ne collecte aucune donnée et ne contrôle aucune machine.

Le mot « sécurité » désigne ici des limites et risques à cadrer documentairement. Aucune analyse technique, revue indépendante, inspection, scan, pentest, mesure de vulnérabilité ou certification n’a été conduite ou autorisée.

## 2. Signaux candidats et décisions manquantes

Un signal ne peut être présenté qu’avec source, unité, support/dénominateur, fenêtre temporelle, horodatage, mode, version et statut réellement observé. Les seuils et les règles de fraîcheur doivent être justifiés puis approuvés; aucune valeur n’est choisie ici.

| Signal candidat | Métadonnées requises si collecte autorisée | Limite à respecter |
|---|---|---|
| Mode et mandat | Mode, référence de décision, portée et fenêtre. | Un mandat n’est pas un résultat ni une preuve que l’action est conforme. |
| État d’exécution | État réellement observé et source de l’observation. | `COMPLETED` ne signifie ni qualité, ni acceptation, ni succès métier. |
| Début/fin | Horodatage observé, fuseau et précision convenus. | Ne pas reconstruire une valeur absente. |
| Préflight | Contrôles présents, exécutés/autorisés, refusés et raisons. | Un préflight rempli n’autorise pas le run. |
| Erreur/arrêt | Catégorie, étape, déclencheur et état partiel, après minimisation. | Ne pas masquer une erreur sous zéro, absence ou succès. |
| Ressources | CPU, mémoire, disque ou durée uniquement si une méthode autorisée existe. | Aucun seuil ni moyen de collecte n’est défini; pas d’inspection machine. |
| Entrées et versions | Références exactes réellement utilisées, ou état `NOT USED`. | Une référence ne prouve ni droits ni qualité; aucune donnée examinée ici. |
| Résultat ML éventuel | Tâche, unité, mapping, version, valeur, support et protocole décidés. | Aucun résultat P6/S6 produit disponible; aucune performance inférée. |

Tout signal qui n’a pas de source fiable ou d’unité interprétable doit rester `UNKNOWN` ou être omis; il ne devient pas « zéro » par défaut.

## 3. Sémantique des statuts de mesure

| État | Sens documentaire candidat | Ce qu’il ne signifie pas |
|---|---|---|
| `NO_DATA` | Aucune observation disponible dans le périmètre observé, selon une source/méthode définie. | Ni valeur zéro, ni absence de risque, ni couverture complète. |
| `UNKNOWN` | L’état ou la valeur n’a pas pu être établi. | Ni absence, ni conformité, ni résultat négatif. |
| `STALE` | Une observation dépasse une règle de fraîcheur explicitement décidée, avec horodatage et source. | Sans seuil et horodatage, l’étiquette ne peut pas être calculée. |
| Erreur | Échec ou défaut effectivement observé et décrit dans le protocole autorisé. | Ne doit pas être transformé en `NO_DATA`, zéro ou succès. |
| Zéro observé | Valeur numérique zéro réellement retournée par une source autorisée, avec unité, support et fenêtre. | Un champ absent ou un échec de collecte n’est pas zéro. |
| Valeur partielle | Mesure incomplète/interrompue, avec son statut et ses limites. | Ne prouve pas le critère final d’une tâche complète. |

La grammaire et les seuils restent à arbitrer. La présente fiche ne modifie pas les contrats ou registres centraux et n’adopte aucun vocabulaire de statut pour un produit existant.

## 4. Preuves, minimisation et conservation

Avant toute collecte future, le décideur devrait approuver les champs nécessaires, la destination, les personnes autorisées, la durée de conservation, la suppression et les modalités d’accès. Tant que ces éléments sont inconnus : pas de collecte, copie, stockage, transfert ou partage réel.

Les preuves candidates devraient minimiser les données et exclure secrets, identifiants, payloads, chemins personnels et informations hors scope. Les exemples de champs ci-dessous sont des catégories à étudier, non des journaux créés ou des exigences approuvées :

- référence du mandat, version et mode;
- statut de préflight et décisions de blocage;
- états d’exécution, d’erreur et d’arrêt observés;
- références d’artefacts uniquement si leur usage et leur citation sont permis;
- unités, supports, fenêtres et sources des valeurs mesurées;
- limites connues, données manquantes et écarts de portée.

Aucun rapport ou log réel n’a été généré. Un dossier de preuve ne démontre que les éléments qu’il contient et ne vaut pas une garantie de sécurité générale.

## 5. Frontières de sécurité à faire décider

| Domaine | Proposition de prudence documentaire | État actuel |
|---|---|---|
| Périmètre | Cible, version, actions et fenêtre nommées avant tout essai. | Aucune cible/action définie. |
| Privilèges | Limiter les accès au mandat et à la personne autorisée. | Aucun accès ou privilège vérifié. |
| Réseau | Aucun réseau/listener/service par défaut; toute exception à cadrer et autoriser explicitement. | Aucune activité réseau ou de service. |
| Entrées | Référence exacte et finalité confirmées; ne pas réutiliser une autorisation d’un usage antérieur. | Aucune entrée ouverte. `RAW_CODE_ONLY` demeure strict. |
| Secrets/logs | Pas de secret ni de payload dans les supports; minimisation à définir avant collecte. | Aucun log consulté, collecté ou créé. |
| Arrêt | Déclencheurs et procédure décidés avant l’essai; aucun retry automatique supposé. | Aucun seuil ou mécanisme testé. |
| Retour | Retour de code/configuration uniquement si cible/version/procédure approuvées; pas de restauration implicite. | Aucun rollback, backup ou restore effectué. |
| Partage | Audience, destination et rétention décidées avant preuve. | Aucun partage/publication autorisé ou effectué. |

Ces lignes sont des propositions de cadrage. Elles ne prouvent pas qu’un système est isolé, conforme, sûr ou exempt de vulnérabilité.

## 6. Risques et réponses documentaires candidates

| Risque | Effet potentiel | Réponse documentaire proposée |
|---|---|---|
| Confusion entre démo P6 et S6 complémentaire | Travail redondant ou annonce erronée d’un nouveau jalon officiel. | Décider d’abord si le besoin post-P6 existe; ne pas créer de P7. |
| Mesure manquante rendue comme zéro | Fausse assurance, métrique ou couverture erronée. | Conserver `NO_DATA`/`UNKNOWN`; zéro seulement si observé avec support et unité. |
| Valeur périmée mal étiquetée | Interprétation trompeuse de l’état courant. | `STALE` uniquement avec règle, horodatage et source préapprouvés. |
| Logs trop détaillés | Divulgation ou conservation non autorisée. | Minimisation, revue des champs, accès et rétention avant collecte. |
| Mode simulé présenté comme réel | Conclusions ML/opérationnelles non fondées. | Séparer modes et preuves, étiquetage visible, aucune promotion automatique. |
| Réseau ou cible dépasse le mandat | Effet externe ou exposition imprévue. | Refus/arrêt selon procédure approuvée; aucun scan pour investiguer la cible. |
| Retour de version confondu avec restauration | Action destructive ou hors scope. | Définir les limites et bloquer si une restauration non autorisée est requise. |
| R5/C1 réutilisé par héritage | Dépassement des règles de données/droits. | Ne pas ouvrir R5 non-Markdown; nouvelle permission exacte pour tout nouvel usage C1. |

Aucun risque n’est déclaré accepté ou résolu par cette fiche.

## 7. Scénarios de validation futurs — non exécutés

| ID local | Scénario candidat | Oracle à approuver avant toute implémentation/mesure | Statut actuel |
|---|---|---|---|
| S6-T11 | Rapport contient un champ hors périmètre | Refuser/minimiser selon règles approuvées; aucune collecte ou diffusion automatique. | `NOT RUN` |
| S6-T12 | Demande de partage non autorisée | Aucun partage ou publication. | `NOT RUN` |
| S6-T13a | Signal absent | `NO_DATA` ou `UNKNOWN` selon source et protocole; jamais zéro implicite. | `NOT RUN` |
| S6-T13b | Zéro retourné par une source permise | Présenter zéro avec unité, support, fenêtre et origine. | `NOT RUN` |
| S6-T13c | Valeur périmée | `STALE` uniquement selon seuil et horodatage décidés. | `NOT RUN` |
| S6-T13d | Erreur de collecte ou d’exécution | Afficher une erreur distincte; ne pas la masquer comme absence ou zéro. | `NOT RUN` |
| S6-T14 | Signal de ressource sans source/unités | Garder `UNKNOWN` ou omettre; aucune valeur inventée. | `NOT RUN` |
| S6-T15 | Arrêt/interruption | Statut partiel, déclencheur et preuve autorisée; pas de faux résultat complet. | `NOT RUN` |

Les identifiants locaux S6-T ne modifient pas les registres de tests centraux. Aucun contrôle technique ou test produit n’a été exécuté; aucun `PASS` n’est revendiqué.

## 8. Questions et critères de revue

À faire trancher avant toute extension opérationnelle : besoin distinct après P6; signaux réellement nécessaires; sources, unités, supports et règles de fraîcheur; champs/destination/accès/rétention des preuves; frontières réseau et procédure d’arrêt; test et oracle; personnes responsables et audience.

La fiche est prête pour revue documentaire si les signaux candidats ne sont pas confondus avec des mesures, les statuts manquants restent distincts, les propositions ne sont pas présentées comme vérifiées, et la destination/collecte restent bloquées jusqu’à une décision précise.

## Références

- [PDF officiel v3.0](../../Documentation/CAHIER_DES_CHARGES_OFFICIEL_EM_MLOPS_DEPLOY.pdf) — P6/monitoring et démonstration, Tableau 9 p. 14; critères prévisionnels, Tableau 10 p. 16.
- [Document maître Sprint 6](SPRINT_6.md).
- [Préflight et arrêt Sprint 6-02](SPRINT_6-02_PREFLIGHT_DEMO_BATCH_ARRET.md).
- [Proposition historique S6 préservée](../SPRINT_6_DEMO_BATCH_NON_PROD_SECURITE.md).
