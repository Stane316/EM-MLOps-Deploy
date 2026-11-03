# R16 — Spécification UX/UI conceptuelle

**Version :** 1.1 · **Date :** 28 octobre 2026  
**Statut :** recommandation documentaire `REVIEW REQUIRED / CONDITIONAL`; aucun parcours critique, utilisateur ou rôle approuvé.  
**Base :** R13 BPL-111–113; R15-REQ-018/019; DEC-057/SRC-207 et SRC-217/DEC-058.  
**Limites :** aucune UI, maquette Figma, design system, frontend, compte, session utilisateur ou test d’accessibilité.

> Les acteurs, parcours, modules et libellés sont des hypothèses de conception. Aucun utilisateur n’a été contacté ou testé. WCAG 2.2 reste une référence candidate et non une déclaration de conformité ou une obligation locale établie.

## 1. But de l’expérience candidate

Rendre lisible ce qui est connu, proposé, bloqué, non exécuté, simulé, mesuré, évalué, décidé ou opérationnel. L’expérience doit empêcher un lecteur d’inférer une réussite métier, une approbation ou un déploiement à partir d’un badge, d’un score, d’une absence d’erreur, d’un run simulé ou d’une valeur nulle.

La première décision UX n’est pas le choix d’une esthétique : il faut confirmer les utilisateurs, leurs tâches, leur pouvoir, les modalités, l’audience, la langue et le périmètre (Q-059–064). **Recommandation de modalité (non approuvée) :** CLI locale + rapport lisible pour la revue humaine comme choix par défaut du MVP étroit; l’inférence/exécution demeure batch/CLI locale et séparée. Une surface de revue interne légère, limitée aux références/états/preuves/décision et à la préparation d’une intention, ne sera envisagée que si des reviewers et tâches confirmés justifient l’interaction. Les comparaisons pondérées donnent 84/100 à CLI + rapport, 66 à une UI locale minimale et 58 à une UI web interne; les scores sont documentaires, non empiriques. Aucun bouton d’action réelle n’est actif dans R16.

## 2. Acteurs candidats et confiance

| Capacité | Tâche possible | Statut |
|---|---|---|
| `Reader` | Lire résumé/version/état/preuve dans un scope. | Non confirmé. |
| `Submitter` | Préparer une demande ou référence. | Non confirmé. |
| `Reviewer` | Examiner preuve, méthode, limites. | Non confirmé. |
| `Approver` | Décider sur une version et un usage spécifiques. | Non confirmé; pouvoir à prouver. |
| `Operator` | Suivre un état et répondre au moyen d’un runbook autorisé. | Non confirmé; aucun runbook/service/astreinte. |
| `Administrator` | Gérer configuration/droits si cette capacité est retenue. | Non confirmé; aucun IdP ni compte. |

Le texte du rôle à l’écran n’accorde pas de permission. Le service hypothétique doit vérifier l’identité et la portée indépendamment de l’interface. La séparation des fonctions reste réservée à la direction/owners.

## 3. Architecture de l’information candidate

Les sections suivantes sont des catégories possibles de navigation, non une décision de produit ou de menu :

1. **Vue d’ensemble** — synthèse des travaux/références visibles et de leurs modes/états.
2. **Références** — sources, code, configuration et environnements sous forme de références versionnées; aucun accès au contenu par défaut.
3. **Travaux / runs** — demande, état d’exécution, date mesurée, méthode, preuve et limites.
4. **Candidats / artefacts** — provenance, versions parentes et métadonnées autorisées; pas de téléchargement implicite.
5. **Revue** — éléments manquants, demande de changement, décision humaine et scope.
6. **Intentions de déploiement** — cible candidate, owner, mode, préconditions et rollback; aucun bouton d’exécution dans ce concept.
7. **Signaux / audit** — données et événements autorisés, couverture et fraîcheur affichées.

Aucune catégorie ne présume un module backend existant; les catégories d’écran décrivent une alternative conceptuelle, non le canal MVP par défaut. La navigation peut être retirée si le besoin métier confirmé ne la justifie pas.

| Priorité de conception proposée | Éléments visibles | Exclusion |
|---|---|---|
| MVP conditionnel | CLI locale + rapport de run/provenance lisible; revue humaine distincte. | Aucun endpoint d’inférence en ligne, action automatique, lancement de production ou signal opérationnel non vérifié. |
| Alternative UI locale | Surface légère de consultation/revue seulement si tâche, reviewer et owner sont confirmés et autorisés. | Score comparatif 66/100; aucune UI, accessibilité ou test utilisateur en R16. |
| Évolution seulement après besoin | Recherche multi-runs, alertes, console multi-équipe, service synchrone. | Pas dans le MVP par défaut; nécessite owners, identité, accessibilité, réseau et critères dédiés. |

## 4. Parcours candidats

| ID | But utilisateur hypothétique | Étapes essentielles | Blocage à communiquer |
|---|---|---|---|
| UX-01 — comprendre un cycle | Distinguer les objets, leur état et le mode. | Résumé → version → état/date/source → preuve/limite. | Aucune donnée visible ne prouve qu’il n’existe rien hors scope. |
| UX-02 — préparer une demande | Vérifier sources, code, configuration, mode, cible et autorisation. | Formulaire conceptuel → validation des références → résumé avant soumission. | Toute porte non satisfaite empêche l’action; pas de défaut silencieux. |
| UX-03 — suivre un travail | Comprendre reçu vs en cours vs résultat final. | Reçu → lecture du même ID → résultat/proof/supports. | Timeout inconnu = relire la même demande avant retry. |
| UX-04 — examiner une preuve | Examiner version, protocole, support, limites et statut. | Dossier → éléments présents/manquants → commentaire/recommandation. | Simulation ≠ run; `SUCCEEDED` technique ≠ modèle valide. |
| UX-05 — prendre une décision | Décider uniquement si l’autorité est vérifiée. | Résumé d’effets → aucune sélection présumée → justification et scope. | Rôle non autorisé, version obsolète ou preuve manquante = pas de décision. |
| UX-06 — préparer une intention batch | Comprendre les gates de l’exécution batch locale candidate. | Version → cible locale candidate → owner/mode/durée → arrêt/retour → revue. | Intention ≠ action; aucun lancement; batch ne vaut pas service en ligne. |
| UX-07 — lire un signal | Distinguer santé, silence et mesure absente. | Signal → source/fraîcheur/fenêtre/support → prochaine action permise. | `NO_DATA` et `STALE` ne sont ni zéro ni état sain. |

Aucune tâche n’a de fréquence, priorité métier, persona ni validation utilisateur. L’ordre ci-dessus est une organisation de discussion; le MVP proposé ne devient une priorité de livraison qu’après décision métier.

## 5. Maquettes textuelles (non interactives)

### 5.1 Résumé de cycle

```text
[MODE : DOCUMENTATION / SIMULATION / RÉEL NON-PRODUCTION / PRODUCTION*]
[ÉTAT : PROPOSÉ | BLOQUÉ | NON EXÉCUTÉ | EN COURS | ÉVALUÉ | INCONNU]
Objet/version : [référence exacte]        Mis à jour : [date réellement mesurée ou INCONNU]
Source / code / configuration / environnement : [références visibles]
Preuve : [document / rapport / aucune donnée]
Limites : [support, méthode, durée, exclusions, statut de revue]
Prochaine étape autorisée : [action documentaire] / [aucune — décision requise]
*Production est non approuvée dans le cadre actuel.
```

### 5.2 Dossier de version pour revue

```text
Version + provenance  |  Données / droits / mapping  |  Code + configuration
Environnement / mode  |  Run + état                  |  Méthode + supports
Artefact référencé    |  Limites / écarts             |  Décisions humaines
[Recommander / demander changement / refuser] — aucune option sélectionnée par défaut
```

### 5.3 Intention de déploiement (aucune action réelle)

```text
INTENTION DOCUMENTAIRE — PAS D’EXÉCUTION
Candidat/version : [exact]     Mode : [batch local / à valider]
Cible : [INCONNUE / candidate]  Owner/opérateur : [À DÉSIGNER]
Autorisation : [ABSENTE = BLOQUÉ]  Durée / arrêt / retour : [À VALIDER]
Portes ouvertes : [liste non sensible]
Action disponible : consulter les préconditions / demander une revue
Aucun bouton « Déployer » ou endpoint n’est actif.
```

Ces blocs servent à discuter le sens des informations; ils ne sont pas des écrans implémentés ni une décision de design system.

## 6. Langage des états, erreurs et confirmations

| État / situation | Libellé candidat | Message/action sûre | À éviter |
|---|---|---|---|
| Proposition | `PROPOSÉ — NON APPROUVÉ` | « Aucune action réelle n’a été exécutée. » | Badge de réussite ou vert isolé. |
| Précondition absente | `BLOQUÉ` | Indiquer la catégorie de gate et le rôle à consulter s’il est connu. | Conseiller un contournement/retry. |
| Aucun run | `NON EXÉCUTÉ` | « Aucun résultat n’est disponible pour cette référence. » | Zéro, échec ou fiche de run fictive. |
| Simulation | `SIMULÉ — PAS UN RÉSULTAT RÉEL` | Décrire données synthétiques et limites si autorisées ultérieurement. | `PASS`, réel ou déployé. |
| Valeur inconnue | `INCONNU` | « Aucune valeur vérifiée n’est disponible. » | 0, faux, non ou conforme. |
| Aucune mesure | `AUCUNE DONNÉE` | Indiquer fenêtre/source non reçue et limites de visibilité. | Zéro ou santé. |
| Zéro mesuré | `0` + unité, source, dénominateur et fenêtre | Montrer la complétude de la source. | « Aucun événement » sans couverture. |
| Erreur d’observation | `ERREUR DE MESURE` | Séparer erreur de collecte et état de l’opération. | Réécrire l’erreur en échec métier. |
| Mesure obsolète | `OBSOLET / NON ACTUALISÉ` | Montrer la dernière date réellement observée. | Présenter comme état courant. |
| Timeout | `ISSUE NON CONFIRMÉE` | Relire la même référence/clé avant nouvelle commande. | Soumettre une seconde mutation à l’aveugle. |
| Ressource cachée | `INTROUVABLE OU NON VISIBLE` si nécessaire | Corriger une référence visible ou suivre le processus de droit. | Confirmer l’existence hors scope. |
| Version modifiée | `ÉTAT MODIFIÉ — RELIRE` | Charger la version actuelle et comparer. | Écraser silencieusement. |

Les états doivent utiliser un libellé textuel, icône éventuelle et placement cohérent; la couleur ne porte jamais le sens à elle seule. Une confirmation sensible récapitule version, mode, objet, effet attendu et autorisation avant action; elle ne remplace jamais cette autorisation.

## 7. États vides et accessibilité

- Une liste vide signifie « aucun objet visible avec ces filtres dans ce scope », pas « aucun objet n’existe ».
- Les erreurs de champ indiquent le champ, le problème et le moyen de correction; pas de texte brut sensible.
- Un statut dynamique devrait être annoncé sans déplacer le focus de façon inattendue, si une technologie web est finalement choisie.
- Prévoir navigation clavier, focus visible, ordre logique, titres/labels associés, contraste/zoom, messages d’erreur et état textuel; vérifier uniquement les critères applicables après choix de juridiction, niveau, technologie et plateforme.
- WCAG 2.2 (W3C Recommendation du 12-12-2024, SRC-202) et WAI-ARIA APG (guide non normatif, SRC-204) restent des références candidates; aucune UI, mesure de contraste, test AT ou conformité n’existe.
- Aucun test avec utilisateurs/personnes concernées ne sera lancé sans permission, consentement, protocole et minimisation séparés (ACC-003 reste `BLOCKED`).

## 8. Erreurs et comportement de récupération

Rendre l’état précis, les faits vérifiés, l’impact connu et la prochaine action permise. Pour un accès refusé, la récupération suit une procédure validée; pour un batch bloqué, afficher les préconditions sans activer d’action réelle. Pour les valeurs de performance/ML, afficher source, fenêtre, méthode, classe/mapping si autorisé et support. Ne jamais présenter une estimation comme une mesure observée.

## 9. Responsive, langue et identité

Aucune plateforme, navigateur, format de date, langue d’interface, locale, marque, thème, logo, palette ou identité EM n’est retenue. Le français des documents ne prouve pas la langue de l’UI. L’expérience mobile/tactile n’est pas un besoin approuvé. Les décisions Q-062–064 doivent être traitées avant spécification de composants finaux.

## 10. Revue UX et critères de sortie

La revue future devrait vérifier avec des propriétaires nommés : compréhension mode/état, libellés, erreurs, rôles, tâche critique, effet/confirmation, usages clavier/AT et gestion des données. Pour le MVP proposé, la tâche prioritaire est de produire un rapport de run compréhensible puis de consigner la décision humaine; l’interface de présentation reste CLI/rapport par défaut, et la tâche/modalité doivent être confirmées. Les résultats seront associés à un protocole autorisé et aux critères applicables; les commentaires n’équivalent pas à une attestation globale de conformité.

Critères de sortie candidats (R15-REQ-018/019/021) : chaque mode/statut doit être compris sans couleur seule; un utilisateur autorisé distingue intention, simulation et batch réel; aucune action n’est accessible sans autorité vérifiée; critères WCAG applicables à confirmer puis vérifier avec revue automatisée et manuelle. Rien de cela n’a été testé ni approuvé dans R16.

**État présent :** aucune personne contactée, aucun parcours critique validé, aucun test d’utilisabilité, aucune UI, aucun compte Figma, aucune capture ou observation. R15-REQ-018/019 restent non approuvées; R14 `ACC-001` et `ACC-002` restent `NOT RUN`, `ACC-003` reste `BLOCKED`.