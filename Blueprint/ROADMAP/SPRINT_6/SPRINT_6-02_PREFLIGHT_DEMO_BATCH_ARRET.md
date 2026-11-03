# Sprint 6-02 — Préflight, démonstration batch et arrêt
## Spécification documentaire — aucun essai ou run exécuté

**État :** `VALIDATED_BY_USER` le 3 novembre 2026 comme documentation; toute action produit reste `BLOCKED` / `NOT RUN`.  
**Portée :** décrire les décisions et contrôles qui seraient requis avant une éventuelle démonstration batch complémentaire; ne pas constituer un runbook exécutable.

## 1. Limite avec la démonstration P6

Le Tableau 9, p. 14 du PDF officiel inclut déjà une démonstration dans P6 — Extensions et finalisation — qui dépend de P5. Cette fiche ne produit pas une deuxième démonstration, ne complète pas le livrable P6 par défaut et ne crée pas une phase P7. Un éventuel S6 batch ne peut être considéré qu’après une décision établissant le besoin distinct, les prérequis P5/P6 pertinents et le mandat exact.

Le mode actuel est documentaire. Aucun C0 simulé ni batch réel non-production n’a été exécuté ou autorisé par le feu vert documentaire de l’utilisateur.

## 2. Checklist documentaire de préflight futur

Le préflight peut refuser l’action. Un contrôle positif ne constitue jamais à lui seul une autorisation de démarrer.

| Bloc | Élément à établir avant toute activité autorisée | Si absent, contradictoire ou périmé |
|---|---|---|
| Besoin | Décision expliquant pourquoi un complément à P6 est nécessaire et quel résultat limité est recherché. | `REVIEW REQUIRED`; ne pas lancer. |
| P5/P6 | Preuves des prérequis produits réellement livrés et pertinents à l’activité. | `BLOCKED`; ne pas déduire des documents qu’ils sont réalisés. |
| Mandat | Décision datée, action exacte, cible/version, mode, fenêtre, portée et personne autorisée. | Refus avant accès/action. |
| Cible | Environnement identifié et qualifié par le décideur; frontière non-production comprise. | `UNKNOWN`; pas d’accès, inspection ou run. |
| Mode | C0 synthétique ou batch réel, séparé de toute étape documentaire. | Mode ambigu : ne pas exécuter; ne pas présenter une simulation comme réelle. |
| Entrées | Fichier/fixture exact, provenance, droits, finalité et autorisation applicable. | Aucune lecture, copie, transformation ou utilisation. |
| Actions | Liste explicite des actions permises/interdites et des effets possibles. | Aucun comportement par défaut supposé. |
| Fenêtre/limites | Période, durée et ressources autorisées, avec seuils décidés et méthode d’observation. | Pas de seuil inventé; bloquer si la limite ne peut être surveillée. |
| Réseau | Périmètre réseau/listeners et dépendances approuvés. | Aucune route, écoute, requête ou service; arrêt si une dépendance hors scope apparaît. |
| Arrêt | Déclencheurs, procédure approuvée, personne à notifier et traitement d’un état partiel. | Aucun lancement si l’arrêt ne peut pas être décrit avant. |
| Retour | Version/configuration précédente précise et méthode de retour non destructive, si nécessaire. | Pas de modification; aucun backup/restore ou rollback présumé. |
| Preuves | Champs, minimisation, destination, accès, rétention et suppression approuvés. | Pas de collecte, stockage, transfert ou partage réel. |
| Tests | Scénarios et oracles préalables, mandat distinct et preuve de test attendue. | Tous les tests restent `BLOCKED` / `NOT RUN`. |

Les notions « documents présents », « préflight rempli », « contrôle vérifié » et « action autorisée » doivent garder des statuts distincts. Une checklist complétée ne déclenche pas automatiquement un run.

## 3. Modes et étiquetage futurs

| Mode | Étiquetage minimal à définir | Limite de conclusion |
|---|---|---|
| Documentaire | `DOCUMENTATION ONLY — AUCUNE EXÉCUTION PRODUIT` | Ne prouve ni runner, ni cible, ni contrôle opérationnel. |
| Simulation C0 | `SIMULATION — DONNÉES SYNTHÉTIQUES — PAS UN RÉSULTAT RÉEL` | Ne prouve pas une performance ML, un résultat réel ou le comportement d’un environnement. |
| Batch réel non-production | Mode, cible, version, fenêtre et mandat exacts à afficher dans les supports autorisés. | Ne constitue pas un déploiement, une recette globale ou une preuve de sécurité. |
| Production | Aucun support/action dans le présent paquet. | Hors scope; nouvelle instruction et analyse distincte requises. |

Aucun mode n’est sélectionné pour une démonstration future. Le nom « non-production » ne suffit pas à démontrer une isolation ou l’absence d’impact.

## 4. Règles d’arrêt proposées

Les exemples ci-dessous sont des déclencheurs candidats à faire approuver; ils ne sont pas des seuils ou des procédures activés.

- cible, version, fenêtre ou mode ne correspond pas au mandat;
- permission, provenance, mapping ou entrée non conforme ou incertaine;
- limite de temps/ressources atteinte, si une limite a été décidée;
- erreur, timeout, sortie partielle ou état impossible à interpréter;
- tentative réseau/listener, ressource hors scope ou accès non prévu;
- différence entre le mode affiché et l’action réellement autorisée;
- preuve, rapport ou destination non approuvés;
- instruction d’arrêt d’une personne nommée dans le mandat.

**Comportement candidat à décider avant tout essai :** arrêter uniquement selon la procédure autorisée; ne pas relancer/retry automatiquement; ne pas effacer ou restaurer d’état; conserver seulement la preuve minimale autorisée; signaler l’incident selon la voie décidée; ne pas reprendre sans nouvelle décision appropriée. Si la méthode d’arrêt elle-même est incertaine ou potentiellement destructive, ne pas lancer.

## 5. Retour de version et reprise

Dans ce dossier, « retour » désigne au plus une proposition future de revenir à une version de code/configuration connue dans un environnement expressément autorisé. Il ne signifie pas restauration de données, de service ou de production.

Avant une activité qui pourrait requérir un retour, le décideur devrait préciser la version de départ, la version candidate, les modifications permises, le critère d’arrêt, la procédure et la preuve de retour. Si l’un de ces éléments manque, l’action reste bloquée. Le test d’un mécanisme de retour est lui-même un test produit soumis à un mandat distinct.

Aucune commande n’est fournie ou sélectionnée. Backup/restore, suppression, récupération de service, modification de production et reprise automatique sont hors scope. Après arrêt, toute reprise requiert une nouvelle décision; un run partiel n’est pas déclaré complet.

## 6. Scénarios futurs candidats — non exécutés

| ID local | Scénario | Résultat attendu à définir avant essai | Statut actuel |
|---|---|---|---|
| S6-T01 | Mandat absent, expiré ou incomplet | Refus avant accès/action; raison visible. | `BLOCKED` |
| S6-T02 | Cible/version différente | Pas de re-ciblage ou de continuation automatique. | `NOT RUN` |
| S6-T03 | Fenêtre non ouverte ou dépassée | Aucun lancement/reprise hors fenêtre. | `NOT RUN` |
| S6-T04 | Mode documentaire/C0/réel ambigu | Refus ou retour au mode documentaire; aucune simulation déguisée. | `NOT RUN` |
| S6-T05 | Entrée non permise, manquante ou provenance inconnue | Ne pas lire/utiliser; état `BLOCKED` / `UNKNOWN`. | `BLOCKED` |
| S6-T06 | Timeout, erreur ou sortie partielle | Statut exact, arrêt selon procédure; aucun faux `PASS`. | `NOT RUN` |
| S6-T07 | Limite de ressource ou durée | Comparer seulement aux seuils préapprouvés; sinon rester `UNKNOWN`. | `NOT RUN` |
| S6-T08 | Demande de retry/reprise après arrêt | Aucun retry/reprise automatique; décision nouvelle requise. | `NOT RUN` |
| S6-T09 | Déclencheur réseau ou action hors portée | Refus/arrêt selon mandat, sans investigation active de cible. | `NOT RUN` |
| S6-T10 | Retour de version demandé | Seulement à la version/processus approuvés; pas de restauration implicite. | `NOT RUN` |
| S6-T12 | Preuve destinée à une audience non approuvée | Aucun partage ou publication. | `NOT RUN` |

Les cas ne constituent pas une stratégie R14 approuvée. Les tests produit restent `BLOCKED` ou `NOT RUN`; aucun `PASS` n’est revendiqué.

## 7. Porte de sortie de la fiche

La fiche est prête pour revue documentaire. Toute action future reste bloquée tant que le besoin post-P6, les preuves de prérequis, l’autorité, la cible, le mode, les entrées, les limites, l’arrêt, les preuves et le mandat de test ne sont pas décidés. La validation de cette fiche ne vaut pas autorisation opérationnelle.

`RAW_CODE_ONLY` reste strict : ne pas ouvrir, lire, hasher ou parser les artefacts R5 non-Markdown. Aucun dataset, modèle, fixture ou code n’a été consulté ou créé.

## Références

- [PDF officiel v3.0](../../Documentation/CAHIER_DES_CHARGES_OFFICIEL_EM_MLOPS_DEPLOY.pdf) — Tableau 9 p. 14; planning et déploiement ultérieur p. 15.
- [Document maître Sprint 6](SPRINT_6.md).
- [Fiche historique S6 préservée](../SPRINT_6_DEMO_BATCH_NON_PROD_SECURITE.md).
