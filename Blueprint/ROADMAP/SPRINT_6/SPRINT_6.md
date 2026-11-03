# Sprint 6 — Document maître
## Démonstration batch non-production, arrêt, observabilité et sécurité — proposition complémentaire

**État documentaire :** `VALIDATED_BY_USER` le 3 novembre 2026; validation documentaire seulement.  
**État produit :** `BLOCKED` / `NOT RUN`; aucune réalisation S6 n’est attestée.  
**Décision utilisateur :** l’utilisateur a validé les documentations Sprint 5 et Sprint 6 le 3 novembre 2026, puis autorisé la documentation Sprint 7 seulement. Ces validations/permissions ne constituent pas un mandat produit.  
**Limite d’autorisation :** l’instruction la plus récente autorise uniquement la rédaction documentaire Sprint 7; aucune opération produit ou technique n’est autorisée.  
**Référence :** PDF officiel MLOps v3.0, conservé inchangé; phases officielles P1–P6 seulement.

> Le présent dossier ne crée pas de phase officielle P7. Il s’appuie sur une proposition S6 antérieure, conservée à la racine de `ROADMAP/`, et la recadre comme **préparation documentaire complémentaire**. Le PDF place déjà la démonstration et la préparation CI/CD/monitoring en P6. La nécessité d’un Sprint 6 supplémentaire après P6 doit donc être arbitrée; ce document ne présume ni doublon utile, ni mandat produit.

## 1. Décision de périmètre et mapping

| Repère | Ce qui est établi | Ce qui ne l’est pas |
|---|---|---|
| Phase officielle P6 | Le Tableau 9, p. 14, définit « P6 — Extensions et finalisation », 4 semaines indicatives, dépend de P5. Ses activités et livrables couvrent adaptateurs anomalies/alertes, préparation CI/CD/monitoring, documentation et démonstration. | Aucun livrable produit P6 n’est attesté; P5 n’est pas attestée et la dépendance P6→P5 n’est pas levée. |
| Sprint 5 documentaire | Prépare la documentation de P6; l’utilisateur a validé ce dossier le 3 novembre 2026. | Cette validation n’est ni une validation de P6 produit, ni la preuve d’une démonstration, d’un pipeline ou d’un monitoring. |
| Sprint 6 documentaire | Organise une proposition complémentaire centrée sur le cadrage d’une éventuelle démo batch, le préflight, l’arrêt, les preuves et les limites d’observabilité/sécurité. | Le PDF ne définit ni Sprint 6, ni durée/dépendance de S6, ni P7. Le besoin, l’acceptation et tout scope opérationnel restent ouverts. |
| Exécution future | Peut être considérée seulement après décision, preuves des prérequis et autorisation propre à chaque activité. | Aucun feu vert documentaire n’autorise une exécution, un accès, un test, un déploiement ou une action sur des données. |

La correspondance retenue est donc **Sprint 5 documentaire → préparation de P6 officielle** et **Sprint 6 documentaire → proposition complémentaire hors séquencement officiel P1–P6**. Si l’objectif est en réalité d’achever un livrable déjà inclus dans P6, le bon chemin peut être une correction de la documentation P6, pas une nouvelle phase. Cette décision reste à l’utilisateur / Directeur.

## 2. But, résultats visés et non-objectifs

### But documentaire

Rendre explicites les questions et conditions préalables avant toute démonstration complémentaire : nécessité du travail au-delà de P6, mode, besoin, cible, version, entrées, audience, fenêtre, actions permises/interdites, seuils, arrêt, retour de version, collecte et destination des preuves.

### Livrables documentaires candidats

- note de décision indiquant si un Sprint 6 complémentaire est nécessaire, redondant avec P6 ou à reporter;
- fiche de cadrage/mandat futur, non signée et non autorisante;
- checklist de préflight pouvant conclure `BLOCKED` sans lancer d’action;
- runbook documentaire d’arrêt et de retour de configuration/version, sans procédure destructive;
- dictionnaire de signaux et de statuts distinguant `NO_DATA`, `UNKNOWN`, `STALE`, erreur et zéro réellement observé;
- matrice documentaire de risques, tests futurs et preuves attendues;
- état de sortie exact (`BLOCKED`, `NOT RUN`, `REVIEW REQUIRED`) si les portes ne sont pas levées.

### Hors objectifs

Aucune démonstration, simulation, collecte, mesure, validation technique, recette, audit de sécurité, scan, pentest, test de charge, backup/restore, déploiement, opération sur cible ou test produit. Aucune donnée, fixture, modèle, code, dépendance, service, compte ou secret ne sera créé, consulté ou manipulé.

## 3. Source officielle et durée

Le Tableau 9, p. 14 du PDF, définit la seule phase P6 officielle : 4 semaines indicatives, dépendance P5, activités et livrables indiqués en section 1. La section 9, p. 15, place le déploiement contrôlé après le planning. Le Tableau 10, p. 16, contient des cibles prévisionnelles pour les critères du projet; ce ne sont pas des résultats ou autorisations.

Aucune durée, charge ou dépendance de Sprint 6 complémentaire n’est donnée par le PDF. L’ancienne fiche S6 du 28 octobre avance 16–24 h et 2–4 semaines à titre de proposition historique; ces chiffres ne sont **pas** repris comme plan actuel. L’estimation de S6 et le coût restent `UNKNOWN` et requièrent une décision distincte.

## 4. Dépendances et portes

### Porte documentaire déjà franchie

L’utilisateur a validé les documentations Sprint 5 et Sprint 6 et autorisé la documentation Sprint 7 seulement. Ces décisions portent sur les documents, pas sur P5/P6/S6/S7 produit.

### Portes produit toujours fermées

| Porte avant une éventuelle action S6 | Preuve/decision nécessaire | Règle actuelle |
|---|---|---|
| Justification post-P6 | Décision expliquant pourquoi une activité additionnelle est nécessaire alors que P6 officiel contient déjà une démonstration et la préparation CI/CD/monitoring. | Aucun travail produit S6; éviter le doublon ou marquer le sujet reporté. |
| Prérequis P5→P6 | Preuve de fin de P5, puis de réalisation/acceptation des éléments P6 pertinents. | P5/P6 produit non attestées; activité opérationnelle bloquée. |
| Mandat exact | Objectif, cible/environnement, version, mode, fenêtre, entrées, actions permises/interdites, seuils et personne autorisée. | Aucun scope n’est inféré; aucun accès ni run. |
| Données et droits | Source/fichier exact, provenance, licence applicable, finalité et nouvelle permission; pour C0, définition/autorisation explicite des fixtures. | Aucune entrée n’est consultée ou utilisée. R5 non-Markdown demeure exclu. |
| Réseau et sécurité | Frontière de réseau, privilèges, collecte, preuves, conditions d’arrêt, destination et rétention approuvées. | Aucun test, scan, service, listener, partage ou sécurité technique vérifiée. |
| Test et acceptation | Cas/oracles écrits avant code/essai, mandat de test distinct et critères de sortie attribués. | Tous les tests produits restent `BLOCKED` / `NOT RUN`. |

Une permission partielle ne couvre que l’action nommée. Un changement de cible, de données, de version, de mode ou d’audience impose une nouvelle décision avant toute activité.

## 5. Modes strictement séparés

| Mode futur éventuel | Description documentaire | Conditions et statut actuel |
|---|---|---|
| **Documentaire** | Présentation des plans, questions, checklists et limites. C’est le seul mode de ce travail. | En cours; ne prouve ni qu’un système existe ni qu’un contrôle fonctionne. |
| **Simulation synthétique C0** | Parcours pédagogique avec fixtures synthétiques explicitement autorisées. | `NOT RUN`; nécessite une autorisation distincte. Ne prouve aucune performance ML, aucun comportement réel, ni conformité de production. |
| **Batch réel non-production** | Action sur une cible et une version exactes, dans une fenêtre et une portée approuvées. | `BLOCKED`; dépend des prérequis P5/P6, des permissions données et d’un mandat précis. « Non-production » n’est pas une garantie de risque faible. |
| **Production / service continu** | Service exposé, utilisateurs, client, trafic, promotion ou exploitation continue. | Hors scope et non autorisés. Toute proposition requerrait une nouvelle instruction et un cadrage distinct. |

Ne jamais présenter une étape simulée et une étape réelle sous un seul statut. Un plan, une simulation, un run terminé ou un rapport ne vaut pas une acceptation métier, une certification sécurité ou une autorisation de déploiement.

## 6. Découpage documentaire et crosswalk historique

Les trois fiches actives regroupent les huit thèmes de l’ancienne proposition, sans reprendre ses estimations ni convertir ses propositions en exigences :

| Ancien thème S6 historique | Dossier actif correspondant | État |
|---|---|---|
| S6.1 — besoin, périmètre, mode et cible | SPRINT_6-01 — Cadre, périmètre et mandat | Questions et portes; aucune décision ou cible présumée. |
| S6.2 — entrées, audience, fenêtre, actions | SPRINT_6-01 — Cadre, périmètre et mandat | Droits et limites à décider; aucune donnée utilisée. |
| S6.3 — préflight et arrêt | SPRINT_6-02 — Préflight, démonstration batch et arrêt | Checklist documentaire; aucun lancement. |
| S6.4 — retour de version et état sûr | SPRINT_6-02 — Préflight, démonstration batch et arrêt | Procédure candidate non destructive; aucun rollback ou restore. |
| S6.5 — observabilité et preuves | SPRINT_6-03 — Observabilité, sécurité et preuves | Signaux candidats; aucune métrique ou surveillance adoptée. |
| S6.6 — risques et frontière réseau | SPRINT_6-03 — Observabilité, sécurité et preuves | Cadrage documentaire; aucune inspection ni analyse technique. |
| S6.7 — tests et scénario de démo | SPRINT_6-02 / SPRINT_6-03 | Cas prospectifs et oracles à décider; tests `NOT RUN`. |
| S6.8 — revue et décision de sortie | Document maître et README | Documentation `VALIDATED_BY_USER`; aucune autorisation opérationnelle. |

La fiche historique reste intacte sous [SPRINT_6_DEMO_BATCH_NON_PROD_SECURITE.md](../SPRINT_6_DEMO_BATCH_NON_PROD_SECURITE.md). Le nouveau paquet est une remise distincte, plus explicite sur la frontière avec P6 officielle.

## 7. Questions ouvertes à arbitrer

| ID local | Question | Défaut prudent en l’absence de réponse |
|---|---|---|
| S6-Q01 | Quel besoin subsiste après la démonstration officielle prévue en P6? | Considérer S6 complémentaire redondant/non justifié; rester documentaire. |
| S6-Q02 | Le résultat visé est-il un support de démonstration P6, une simulation C0, ou une activité distincte après P6? | Ne choisir aucun mode opérationnel. |
| S6-Q03 | Quelle cible, version et environnement seraient nommés? | `UNKNOWN`; aucun accès. |
| S6-Q04 | Quelles entrées et finalités seraient autorisées? | Aucune donnée/fixture utilisée. |
| S6-Q05 | Quelle audience peut voir la démonstration et ses preuves? | Aucun partage présumé. |
| S6-Q06 | Quelles fenêtres, limites et règles d’arrêt seraient approuvées? | Aucun lancement ou seuil inventé. |
| S6-Q07 | Quel mécanisme de retour est pertinent et non destructif? | Aucune modification ni restauration. |
| S6-Q08 | Quels signaux sont nécessaires, avec quelle source, unité, support et fraîcheur? | Signaux omis ou `UNKNOWN`; aucun `STALE`/zéro inféré. |
| S6-Q09 | Qui décide, agit, conserve et consulte les preuves? | Rôles et responsabilités non confirmés pour toute exécution. |
| S6-Q10 | Faut-il une estimation et un échéancier pour un complément réellement accepté? | Durée/effort/coût `UNKNOWN`; anciennes estimations non reprises. |

Ces ID sont locaux au dossier et ne sont pas ajoutés aux registres centraux. Toute réponse future doit rester limitée à son objet et être transcrite dans une décision appropriée avant de lever une porte opérationnelle.

## 8. Risques principaux et garde-fous documentaires

| Risque | Conséquence | Garde-fou proposé, non vérifié |
|---|---|---|
| Confusion Sprint 6 / P6 / P7 | Phase officielle renommée ou livrable dupliqué. | Afficher le mapping exact; ne pas créer de P7; demander si un complément est réellement utile. |
| Sprint 6 considéré comme produit commencé | Accès, démonstration ou test sans mandat. | Distinguer statut documentaire `READY_FOR_USER_REVIEW` de `BLOCKED` / `NOT RUN` produit. |
| Cible ou environnement mal identifié | Action hors portée. | Cible/version exactes dans le mandat; refus si ambigu. |
| C0 présenté comme résultat réel | Conclusions trompeuses. | Étiquetage explicite du mode à chaque écran/rapport; séparation stricte des preuves. |
| Valeur absente ou erreur convertie en zéro | Fausse assurance ou mauvaise décision. | Dictionnaire de signaux; zéro admis seulement comme observation avec support/unité/fenêtre. |
| Preuve ou log contient une donnée sensible | Divulgation, rétention ou partage non autorisé. | Minimisation; destination, accès et rétention approuvés avant collecte. |
| Arrêt/retour supposé sûr | Dommage ou action destructive. | Décrire le comportement et les limites; aucune commande/restore ni seuil non approuvés. |
| R5 ou C1 réutilisé par héritage | Dépassement des permissions. | `RAW_CODE_ONLY` strict; nouveau droit d’usage exact avant toute donnée. |
| Proposition historique prise pour une décision | Charge, rôle ou obligation inventé. | Conserver la fiche historique intacte; ne pas reprendre son estimateur ou ses hypothèses comme faits. |

## 9. Cas futurs candidats et statut

Les scénarios sont des contrôles à envisager avant tout code/essai autorisé. Ils ne constituent pas un plan de tests approuvé; aucun test produit n’est exécuté par cette documentation.

| ID local | Scénario futur | Oracle documentaire à faire approuver | Statut actuel |
|---|---|---|---|
| S6-T01 | Mandat absent, périmé ou incomplet | Refus avant toute action; raisons visibles; aucune entrée lue. | `BLOCKED` |
| S6-T02 | Cible/version différente de la décision | Aucun re-ciblage automatique; refus/arrêt selon mandat. | `NOT RUN` |
| S6-T03 | Mode C0 simulé vs batch réel ambigu | Mode explicite partout; aucune sortie simulée décrite comme réelle. | `NOT RUN` |
| S6-T04 | Donnée/fixture non permise ou provenance absente | Ne pas ouvrir/utiliser; état `BLOCKED` / `UNKNOWN`. | `BLOCKED` |
| S6-T05 | Échéance ou fenêtre dépassée | Pas de lancement/reprise hors mandat. | `NOT RUN` |
| S6-T06 | Erreur, timeout ou sortie partielle | État et arrêt selon mandat; pas de retry automatique ni de faux succès. | `NOT RUN` |
| S6-T07 | Limite de temps/ressources | Comparer uniquement à des seuils préapprouvés; sinon état `UNKNOWN`. | `NOT RUN` |
| S6-T08 | Demande de retry/reprise après arrêt | Aucune reprise sans nouvelle décision et mandat applicables. | `NOT RUN` |
| S6-T09 | Tentative réseau/listener ou action hors scope | Refus/arrêt selon le mandat; aucun scan de cible. | `NOT RUN` |
| S6-T10 | Retour de version demandé | Seulement vers la version et selon la procédure autorisées; pas de restauration implicite. | `NOT RUN` |
| S6-T11 | Rapport/preuve contient un champ hors périmètre | Minimiser/refuser selon la règle approuvée; aucune collecte ou diffusion automatique. | `NOT RUN` |
| S6-T12 | Preuve destinée à une audience non approuvée | Aucun partage; destination et droit vérifiés au préalable. | `NOT RUN` |
| S6-T13 (a–d) | Mesure absente, nulle, périmée ou en erreur | Distinguer `NO_DATA`, `UNKNOWN`, `STALE`, erreur et zéro observé. | `NOT RUN` |
| S6-T14 | Signal sans source, unité, support ou fenêtre | Conserver `UNKNOWN` ou omettre; ne pas inventer une valeur. | `NOT RUN` |
| S6-T15 | Arrêt/interruption en cours d’action | Signaler l’état partiel et le déclencheur; aucune complétion ou reprise implicite. | `NOT RUN` |

Les statuts produits actuels sont `BLOCKED` ou `NOT RUN` selon le sens; aucun `PASS` n’est attribué.

## 10. Critères de revue documentaire

Le paquet est prêt pour revue lorsque :

- la distinction avec P6 officielle et l’absence de P7 sont sans ambiguïté;
- le besoin de S6 post-P6 est indiqué comme une décision encore ouverte;
- modes documentaire, simulation, non-production et production sont séparés;
- préflight, arrêts, retour de version, preuves, observabilité et limites de sécurité sont couverts;
- les mesures et scénarios ne sont pas présentés comme vérifiés ou réalisés;
- les statuts `BLOCKED`, `NOT RUN` et `READY_FOR_USER_REVIEW` sont utilisés pour leurs objets respectifs;
- les estimations de la fiche historique ne sont pas promues au statut d’effort actuel;
- aucune activité produit ou inspection d’artefact R5 non-Markdown n’a été réalisée.

La validation de ce paquet documentaire ne lève aucune porte P5/P6/S6 produit. L’utilisateur a autorisé Sprint 7 documentaire seulement; après revue de Sprint 7, attendre les corrections ou instructions avant tout autre sprint documentaire. Aucune activité produit n’est autorisée sans mandat distinct.

## 11. Références et limites

- [PDF officiel v3.0](../../Documentation/CAHIER_DES_CHARGES_OFFICIEL_EM_MLOPS_DEPLOY.pdf), surtout Tableau 9 p. 14, section 9/livrables p. 15 et Tableau 10 p. 16.
- [Sprint 5 — préparation documentaire de P6, validée par l’utilisateur](../SPRINT_5/README.md).
- [Registre officiel P1–P6](../REGISTRE_AVANCEMENT_P1-P6.md).
- [Fiche S6 historique préservée](../SPRINT_6_DEMO_BATCH_NON_PROD_SECURITE.md).

La présente rédaction ne vérifie pas une cible, un modèle, une donnée, un coût, un rôle, une permission, une mesure ou un contrôle technique. Aucun artefact R5 non-Markdown n’a été ouvert, lu, hashé ou parsé; aucun test produit, service, déploiement ou action Git n’a été effectué.
