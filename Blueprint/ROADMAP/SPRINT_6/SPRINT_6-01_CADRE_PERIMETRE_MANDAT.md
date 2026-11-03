# Sprint 6-01 — Cadre, périmètre et mandat
## Préparation documentaire uniquement

**État :** `VALIDATED_BY_USER` le 3 novembre 2026 comme document; aucune décision d’exécution n’est prise.  
**Portée :** clarifier si un travail supplémentaire après P6 est utile, puis lister les décisions qui seraient nécessaires avant une éventuelle activité.  
**Interdit par le présent dossier :** accès, donnée, fixture, modèle, code, installation, test, mesure, compte, service, achat, transfert, publication et déploiement.

## 1. Place de Sprint 6 dans la roadmap

Le cahier des charges officiel v3.0 définit les phases **P1–P6 seulement**. Au Tableau 9, p. 14, P6 — Extensions et finalisation — dépend de P5, dure 4 semaines indicatives et comprend déjà la préparation CI/CD/monitoring, la documentation et une démonstration en plus des extensions RT-IoT2022/AIT-ADS. Le déploiement contrôlé est situé après le planning (p. 15).

Par conséquent, la correspondance retenue est :

| Élément | Statut et relation |
|---|---|
| Sprint 5 documentaire | Prépare P6 officielle; documentation validée par l’utilisateur le 3 novembre 2026. La validation ne prouve pas P6 produit. |
| Sprint 6 documentaire | Préparation complémentaire, non définie par le PDF; aucune phase P7 n’est créée. Le besoin après P6 reste à établir. |
| Ancienne fiche S6 racine | Proposition historique préservée; ses rôles, estimation, portée et contrôles ne sont pas automatiquement adoptés. |

La première décision à prendre en revue est donc : **quel besoin reste après le livrable de démonstration déjà prévu en P6?** Si aucun besoin distinct n’est établi, le complément peut être reporté, réduit à une mise à jour documentaire de P6 ou déclaré non nécessaire. Aucune branche opérationnelle n’est présumée.

## 2. Demande et objet à préciser

Une éventuelle activité additionnelle devrait exprimer un résultat vérifiable et limité, par exemple une préparation de démonstration batch non-production ou une définition d’arrêt/observabilité qui n’est pas déjà couverte par la préparation P6. Ces exemples sont des options de discussion, pas des choix faits.

| Champ de décision | Question à trancher | Défaut si non décidé |
|---|---|---|
| Besoin post-P6 | Quel problème demeure après P6 officiel? Pourquoi un lot additionnel est-il nécessaire? | S6 complémentaire non justifié; rester documentaire ou clore sans action. |
| Résultat attendu | S’agit-il d’un support, d’un protocole documentaire, d’une simulation autorisée ou d’un run réel? | Aucun résultat opérationnel; mode documentaire seulement. |
| Non-duplication | Quel livrable P6 existant est complété, et en quoi le résultat proposé est distinct? | Ne pas dupliquer ou déclarer un livrable P6 comme un S6 nouveau. |
| Acceptation | Qui décide de la suffisance du document ou du résultat futur? | Décision d’acceptation `UNKNOWN`; pas de `PASS`. |
| Ressources et calendrier | Quelles ressources, quelle fenêtre et quel effort seraient nécessaires? | Ressources, durée, effort et coût `UNKNOWN`. |

## 3. Modes possibles — séparation stricte

| Mode | Définition documentaire | Précondition éventuelle | Statut courant |
|---|---|---|---|
| Documentation | Rédaction/revue de plans, décisions et critères. | Instruction de l’utilisateur pour le document visé. | Autorisé pour ce paquet. |
| Simulation C0 | Parcours synthétique, distinct de données et sorties réelles. | Autorisation séparée sur les fixtures exactes et leur exécution. | `NOT RUN`; non autorisée par ce dossier. |
| Batch réel non-production | Action sur un environnement et une version précis, sans présumer faible risque. | Preuves P5/P6 pertinentes, mandat exact, données/usage approuvés, tests autorisés et stop planifié. | `BLOCKED`; aucune cible identifiée. |
| Production ou service continu | Service exposé, trafic/client, listener ou promotion vers la production. | Nouvelle instruction et cadrage distincts; hors du présent paquet. | Exclu et non autorisé. |

Une simulation ne démontre ni performance ML ni comportement réel. Une action non-production ne vaut pas déploiement. Aucun résultat ne doit mélanger des étapes simulées et réelles.

## 4. Champs minimaux d’une éventuelle demande

Le formulaire documentaire futur devrait inclure, sans préremplir par supposition :

1. décision et date; objectif et lien avec le livrable P6 correspondant;
2. mode exact (documentation, C0 ou réel non-production), cible/environnement et version;
3. entrées exactes, source, provenance, licence applicable, finalité et permission nouvelle;
4. actions autorisées, actions interdites, fenêtre, limites de ressources et critères d’arrêt;
5. frontières réseau, privilèges, dépendances et effets potentiels;
6. audience, support, éléments de preuve, destination, personnes autorisées, rétention et suppression;
7. cas de tests et oracles approuvés avant toute modification ou essai, avec autorisation distincte;
8. responsables de la décision et de l’action, et procédure de signalement;
9. critères de sortie, statut en cas d’échec, blocage, interruption ou données manquantes.

Une réponse partielle couvre uniquement les champs nommés. Tant qu’un élément indispensable est inconnu, l’activité dépendante reste `BLOCKED`.

## 5. Gouvernance et rôles

L’ancienne fiche S6 attribue la décision au Directeur et l’exécution au stagiaire/porteur sous instruction. Cette répartition est ici conservée comme **proposition historique à confirmer**, non comme nouvelle décision de gouvernance. Aucun troisième rôle, opérateur ou observateur n’est ajouté.

Avant tout travail opérationnel, la décision doit nommer l’autorité d’approbation, la personne autorisée à agir, les personnes ayant accès aux preuves et le canal de remontée. L’agent ou le document ne s’auto-autorise pas et ne choisit pas la cible, les droits, la fenêtre ou les seuils.

## 6. Questions locales à résoudre

| ID | Question | Réponse de repli |
|---|---|---|
| S6-Q01 | Quel besoin additionnel existe après P6 et sa démonstration prévue? | Aucun travail produit supplémentaire. |
| S6-Q02 | Quel livrable P6 ne couvre pas déjà le résultat recherché? | Marquer le complément redondant ou `REVIEW REQUIRED`. |
| S6-Q03 | Quelle audience et quel support sont visés? | Aucun partage ni diffusion. |
| S6-Q04 | Quelle cible/version et quelle fenêtre seraient en scope? | Cible `UNKNOWN`; pas d’accès. |
| S6-Q05 | Les entrées sont-elles synthétiques ou réelles, et quelle permission exacte les couvre? | Aucune entrée utilisée; C1 bloqué sans permission nouvelle. |
| S6-Q06 | Quelle personne décide, quelle personne agirait et qui conserverait les preuves? | Responsabilités non attribuées; aucun essai. |
| S6-Q07 | Quel effort, délai et coût sont requis, si le complément est accepté? | `UNKNOWN`; aucune estimation historique adoptée. |

Les IDs S6-Q sont locaux à ce dossier et n’ajoutent pas d’entrées aux registres centraux.

## 7. Porte d’arrêt

Une revue documentaire peut conclure `REVIEW REQUIRED`, `DEFERRED`, `NO-GO` ou « complément non nécessaire » sans lancer une activité. Les décisions de ce document ne lient pas le Directeur et ne valent ni approbation d’une cible, ni mandat, ni acceptation du risque.

L’utilisateur a validé la documentation Sprint 6 et autorisé la documentation Sprint 7 seulement. Cette décision ne réalise pas P5/P6 produit; `RAW_CODE_ONLY` reste inchangé et aucun artefact R5 non-Markdown ne doit être ouvert, lu, hashé ou parsé.

## Références

- [PDF officiel v3.0](../../Documentation/CAHIER_DES_CHARGES_OFFICIEL_EM_MLOPS_DEPLOY.pdf) — Tableau 9 p. 14; planning et déploiement ultérieur p. 15.
- [Dossier Sprint 5/P6 validé comme documentation](../SPRINT_5/README.md).
- [Fiche Sprint 6 historique, préservée](../SPRINT_6_DEMO_BATCH_NON_PROD_SECURITE.md).
