# R16 — Modèle de domaine détaillé (conceptuel)

**Version :** 1.1 · **Date :** 28 octobre 2026  
**Statut :** propositions conceptuelles `REVIEW REQUIRED`; MVP local batch recommandé conditionnellement; aucun modèle physique.  
**Base :** R12 BPL-110; cycle R6; R15-REQ-003–010, 012–013, 016, 020–021, 025; DEC-057/SRC-207 et SRC-217/DEC-058.

> Les classes, champs, cardinalités et états servent à examiner la recommandation MVP (scope unique, runner batch local et manifeste-first), pas à établir un schéma de base, un registre ou un modèle de données EM. Toutes les propositions restent non adoptées; R5 demeure `RAW_CODE_ONLY` et `result=-1/1` opaque.

## 1. Finalité et règles de modélisation

- Représenter prioritairement des **références, versions, décisions et preuves**, pas les payloads bruts.
- Garder séparés l’autorisation, la demande, l’exécution, le résultat, l’évaluation, la décision humaine, l’intention et l’action réelle.
- Un objet n’est créé comme preuve que si l’événement correspondant a réellement eu lieu ou si une simulation distincte autorisée est explicitement étiquetée.
- Une absence, valeur inconnue, zéro mesuré et erreur ont des états différents.
- Une modification de source/code/configuration/environnement/artefact entraîne une nouvelle révision; ne pas réécrire l’historique silencieusement.
- Les cardinalités sont conceptuelles; aucune base, table, partition, clé, format, index ou stockage n’est sélectionné.
- **Projection MVP recommandée :** `RunRequest` → `RunAttempt` autorisé → `EvaluationRecord`/`ArtifactReference` → `ReviewDecision` → `DeploymentIntent` batch local; toute exécution effective reste hors R16 et requiert une autorisation distincte.

## 2. Vocabulaire de domaine proposé

| Objet logique | Responsabilité | Ce que le terme n’autorise/prescrit pas |
|---|---|---|
| `Scope` | Périmètre logique de visibilité et gouvernance. | Pas de tenant, workspace ou organisation réelle confirmée. |
| `ActorRef` | Référence au principal humain/service résolu par une frontière d’identité. | Pas de rôle, compte ou identité validé. |
| `AuthorizationDecision` | Autorisation datée pour une action, un scope, des ressources, un mode, un opérateur et une période. | Pas une permission auto-déclarée ni un GO par la seule présence d’un ID. |
| `SourceReference` | Référence versionnée à une source autorisée. | Pas de contenu, chemin local, URL avec secret ou connecteur actif. |
| `DataReference` | Version/logique de jeu de données avec provenance/droits/mapping si vérifiés. | Pas de ligne, label, accès, traitement ou source supplémentaire. |
| `CodeRevision` | Référence immuable à une version de code. | Aucun repo EM identifié ou sélectionné. |
| `ConfigurationRevision` | Référence à des paramètres non secrets. | Pas de secret ni de configuration active. |
| `EnvironmentProfile` | Description abstraite d’un runtime et de contraintes. | Pas de machine, provider, cloud, région ou environnement réel. |
| `RunRequest` | Demande logique de travail avec références, mode et autorisation. | Demande ≠ exécution commencée ou droit d’exécuter. |
| `RunAttempt` | Enregistrement d’une tentative effective ou simulation autorisée, horodatée. | Ne pas fabriquer de run pour compléter un workflow. |
| `EvaluationRecord` | Résumé d’une mesure réellement produite, méthode, supports, limites et références. | Pas une décision métier, qualité de production ou mapping de `result`. |
| `ArtifactReference` | Référence d’un artefact versionné et parentage. | Hash ≠ sécurité, droit, provenance légale ou approbation. |
| `ModelCandidate` | Assemblage cohérent des références et d’un état de revue. | Pas un modèle ou registry existant. |
| `ReviewDecision` | Décision humaine d’une autorité vérifiée, liée à une version et un usage. | Pas de pouvoir interne confirmé; aucune décision automatique. |
| `DeploymentIntent` | Projet logique de déploiement batch local non-production, cible, conditions, owner et gates. | Ne déclenche pas d’action, service, DNS ou exposition; le batch est une recommandation conditionnelle, pas une cible choisie. |
| `AuditEvent` | Trace minimale d’un changement/décision si un mécanisme approuvé existe. | Pas de garantie append-only, horloge fiable, intégrité ou rétention. |
| `IntegrationBinding` | Relation future avec un système nommé, versionné, approuvé et possédé. | Pas d’intégration déduite d’un adaptateur ou d’un comparateur R10. |

## 3. Modèle conceptuel des relations

```mermaid
classDiagram
    class Scope
    class ActorRef
    class AuthorizationDecision
    class SourceReference
    class DataReference
    class CodeRevision
    class ConfigurationRevision
    class EnvironmentProfile
    class RunRequest
    class RunAttempt
    class EvaluationRecord
    class ArtifactReference
    class ModelCandidate
    class ReviewDecision
    class DeploymentIntent
    class AuditEvent
    class IntegrationBinding

    Scope "1" --> "0..*" AuthorizationDecision : scope
    ActorRef "1" --> "0..*" AuthorizationDecision : acteur autorisé
    Scope "1" --> "0..*" SourceReference : références visibles
    SourceReference <|-- DataReference
    SourceReference <|-- CodeRevision
    SourceReference <|-- ConfigurationRevision
    SourceReference <|-- EnvironmentProfile
    Scope "1" --> "0..*" RunRequest : demandes
    RunRequest "1" --> "0..*" RunAttempt : tentatives effectives
    RunRequest --> "1..*" SourceReference : entrées/version exactes
    RunRequest --> "1" AuthorizationDecision : autorisation requise
    RunAttempt "1" --> "0..*" EvaluationRecord : évaluations mesurées
    RunAttempt "1" --> "0..*" ArtifactReference : sorties référencées
    ArtifactReference "0..*" --> "0..*" SourceReference : parentage
    ModelCandidate --> "1..*" ArtifactReference : version/artefacts
    ModelCandidate --> "0..*" ReviewDecision : revue/version/scope
    ModelCandidate --> "0..*" DeploymentIntent : intentions conditionnelles
    Scope --> "0..*" AuditEvent : événements minimisés
    Scope --> "0..*" IntegrationBinding : liens éventuels
```

**Explication du diagramme.** `Scope` contraint la visibilité. Une décision d’autorisation relie un acteur à un scope; les rôles ne sont pas des propriétés que le client peut inventer. `SourceReference` est un concept parent pour les révisions d’entrée. Un `RunRequest` référence les versions et l’autorisation, mais peut ne jamais produire de `RunAttempt`; un blocage ou `NOT RUN` ne requiert donc pas de pseudo-objet. Une tentative peut référencer des évaluations réellement mesurées et des artefacts; un `ModelCandidate` rassemble un jeu de versions exactes, des décisions de revue et des intentions. Il n’existe pas de relation automatique entre évaluation et approbation, ni entre intention et déploiement. Les cardinalités sont des propositions, à revoir avec le workflow réel.

## 4. Attributs possibles et contraintes

| Entité | Attributs logiques possibles | Contraintes / inconnues |
|---|---|---|
| `AuthorizationDecision` | Réf, action, ressources/scope, finalité, mode, acteur, début/expiration, restrictions, révocation, preuve. | Autorité, format, stockage et délai inconnus; R16 ne crée aucune décision. |
| `SourceReference` | Réf, type, version immuable, provenance, parent, date d’observation. | Pas d’URL secrète/chemin personnel; la source doit être autorisée et visible. |
| `DataReference` | Réf, version, schéma déclaré, mapping-status, classification, droit, owner, rétention. | `RAW_CODE_ONLY` conservé; aucun label inféré; aucune ligne stockée dans le dossier. |
| `CodeRevision` | Réf, dépôt logique, commit/version, licence et revue si connue. | Aucun dépôt interne établi; comparateurs R10 ne sont pas choix d’implémentation. |
| `RunRequest` | Réf, workload, refs exactes, mode, autorisation, auteur résolu, date reçue. | Aucun run produit par R16; workload et transport non décidés. |
| `RunAttempt` | Réf, parent request, état, début/fin réellement mesurés, corrélation, raison sûre. | N’existe que si une tentative a réellement ou simulativement eu lieu sous permission. |
| `EvaluationRecord` | Réf, méthode/version, split, métriques/supports, target status, fenêtres, limites. | Pas de métrique si `NOT RUN`/`BLOCKED`; aucun résultat R5 réinterprété. |
| `ArtifactReference` | Réf, type, version, parents, taille/hash si mesurés, store-ref opaque, permission. | Le store n’est pas choisi; hash ne prouve pas innocuité ou provenance. |
| `ModelCandidate` | Réf logique, versions parentales, état de cycle, références d’évaluation/revue. | Aucun candidat réel n’est créé par ce modèle. |
| `ReviewDecision` | Réf, version/scope, résultat, acteur habilité, date, raison minimisée, expiry/revocation. | Autorité et mécanisme historique à décider. |
| `DeploymentIntent` | Réf, candidat/version, cible logique, mode, owner, gates, durée, plan d’arrêt/rollback. | Cible/owner inconnus; aucune action déclenchée. |
| `AuditEvent` | Type, ressource, principal, date, avant/après, corrélation, référence de preuve. | Source de temps, immutabilité, accès et retention inconnus. |

Les valeurs `UNKNOWN`, `NOT PROVIDED`, `NO DATA` et absence de champ ne doivent pas être fusionnées sans contrat de données explicite. Une absence ne vaut ni `false`, ni zéro, ni approbation.

## 5. Axes d’état et machine à états

Les axes proposés par R6/R12 sont conservés séparément. R16 ne crée pas de nouvelle énumération produit.

### 5.1 Cycle candidat modèle (R6; recommandé pour le MVP, non adopté)

```mermaid
stateDiagram-v2
    [*] --> DRAFT
    DRAFT --> READY_FOR_EVALUATION : préconditions vérifiées
    DRAFT --> BLOCKED : gate absent
    READY_FOR_EVALUATION --> BLOCKED : permission/référence manquante
    READY_FOR_EVALUATION --> EVALUATED : exécution autorisée + preuve
    READY_FOR_EVALUATION --> REJECTED : décision de refus
    EVALUATED --> PENDING_REVIEW : dossier/version complet
    PENDING_REVIEW --> APPROVED_FOR_DEMO : décision habilitée, scope limité
    PENDING_REVIEW --> REJECTED : refus motivé
    PENDING_REVIEW --> BLOCKED : preuve/précondition absente
    APPROVED_FOR_DEMO --> [*] : usage de démo seulement
    state "APPROVED_FOR_PRODUCTION — non accessible dans R16" as PROD
```

**Explication.** Le graphe reprend la proposition R6/R12 et constitue le cycle recommandé pour examiner le MVP batch local; il reste non adopté. Les transitions exigent preuves et autorité vérifiée; `APPROVED_FOR_DEMO` ne vaut pas déploiement ni autorisation générale. L’état production n’est pas accessible. Les noms/règles restent à valider; aucune transition n’a été testée.

### 5.2 État d’exécution

Les valeurs candidat R6/R12 sont `NOT_RUN`, `RUNNING`, `SUCCEEDED`, `FAILED`, `BLOCKED`, `SIMULATED`. `SUCCEEDED` décrit au plus une tâche technique observée; il ne prouve pas l’exactitude du modèle, l’approbation ou le service actif. `QUEUED`, `CANCEL_REQUESTED` et `CANCELLED` restent des extensions à examiner, non adoptées.

### 5.3 Décision/autorisation et mode

Une décision humaine, un état d’autorisation et un mode d’exécution sont des axes distincts. Le mode recommandé, s’il est autorisé, est `RÉEL NON-PRODUCTION` pour un batch local sans endpoint; `DOCUMENTAIRE`, `SIMULATION SYNTHÉTIQUE` et `PRODUCTION` restent distincts. Le mode est une recommandation, pas une capacité en place; aucune simulation ou action réelle n’a eu lieu.

## 6. Séquences conceptuelles

### 6.1 Demande et évaluation future sous mandat

```mermaid
sequenceDiagram
    actor S as Submitter hypothétique
    participant P as Policy/contrôle logique
    participant C as Coordination future non choisie
    participant W as Worker éventuel
    participant R as Reviewer/Approver hypothétique
    S->>P: demande + références + autorisationRef
    P->>P: vérifier droits, versions, mode et préconditions
    alt gate absent
        P-->>S: BLOCKED / aucune tentative
    else mandat valide futur
        P->>C: demande acceptée sous portée autorisée
        C->>W: travail limité (si phase autorisée)
        W-->>C: état/mesures réellement produits
        C-->>S: reçu/état/références/limites
        S->>R: soumission d'un dossier exact
        R-->>S: décision humaine séparée
    end
```

**Explication.** Le chemin illustre la logique, pas une exécution actuelle. La branche de blocage ne crée pas un run factice. La branche worker n’existe qu’après une nouvelle autorisation et une architecture approuvée. Les mesures sont réelles uniquement si elles sont produites et annotées; le Reviewer/Approver demeure hypothétique.

### 6.2 Intention de déploiement sans exécution

```mermaid
sequenceDiagram
    actor O as Submitter/Operator hypothétique
    participant D as Domaine logique
    participant A as Autorité future à nommer
    participant T as Cible future (hors portée)
    O->>D: créer une intention documentaire/versionnée
    D-->>O: intention + gates + statut non exécuté
    D->>A: décision requise pour action distincte
    A-->>D: approbation explicite ou refus (si mandat futur)
    Note over D,T: R16 ne contacte pas la cible et ne déclenche aucun déploiement
```

**Explication.** Une intention est un document logique, pas une commande de déploiement. Le mode recommandé est batch/CLI local non-production, mais la cible n’est pas connue, ni jointe ou contactée. Une éventuelle exécution serait une `RunAttempt` distincte, après décision datée et autorisation couvrant cible/version/opérateur/actions; elle ne découle pas de l’intention ni de l’approbation documentaire.

## 7. Invariants candidats

1. Chaque demande pointe vers des références exactes et immuables; pas de `latest` implicite dans une preuve reproductible.
2. Une référence, un hash ou une permission déclarée ne vaut pas autorisation d’ouvrir, traiter, copier, exécuter, transférer ou publier.
3. `NOT RUN` et `BLOCKED` ne créent aucun `RunAttempt` ou résultat de modèle.
4. Valeur nulle mesurée, absence de données, mesure ancienne, erreur et échec d’exécution sont distincts.
5. Toute évaluation est reliée à sa source, split, méthode, support, seuil approuvé et limites; à défaut, le succès métier n’est pas déterminé.
6. `result=-1/1` demeure opaque; aucune classe/sens métier n’est inférée.
7. Une approbation est humaine, attribuée et liée à une version et à un scope; un score/test/tag/hash ne décide pas automatiquement.
8. L’intention ne déploie rien; une exécution batch ne crée pas un endpoint permanent; l’approbation de démo ne se propage pas à la production.
9. Les secrets, payloads, lignes individuelles, chemins personnels et URLs signées ne sont pas des attributs par défaut.
10. Une intégration n’est considérée active qu’avec système exact, contrat/version, owner, données, droits, sens du flux et preuve.
11. Un audit log n’est dit inviolable/append-only ou complet que si ces propriétés sont spécifiées et prouvées séparément.

## 8. Rôles et séparation conceptuels

| Action | Capacité candidate | Séparation à envisager | État réel |
|---|---|---|---|
| Référencer/soumettre | `Submitter` | Source et permission vérifiées; pas de droit d’exécution implicite. | Inconnu. |
| Exécuter/arrêter | `Operator` / identité scoped | Owner, mandat, environnement, limites et preuve. | Aucun runner/service. |
| Lire | `Reader` | Scope objet, finalité et classification. | Inconnu. |
| Examiner | `Reviewer` | Accès minimal, conflits/séparation à définir. | Inconnu. |
| Décider | `Approver` habilité | Version, scope, preuve, date, révocation/expiration. | Aucun approbateur nommé. |
| Admin | `Administrator` | Séparer privilège technique de décision métier. | Aucun IdP/admin connu. |
| Accepter un risque | Autorité de direction | Décrire risque, traitement, durée, limites, preuve et revue. | Aucun risque résiduel accepté. |

## 9. Lien vers les autres documents

- Contrat API conceptuel : [`R16_SPECIFICATION_API_CONCEPTUELLE.md`](R16_SPECIFICATION_API_CONCEPTUELLE.md).
- UX/parcours : [`R16_SPECIFICATION_UX_UI.md`](R16_SPECIFICATION_UX_UI.md).
- Architecture logique : [`R16_ARCHITECTURE_BACKEND.md`](R16_ARCHITECTURE_BACKEND.md).
- Traceabilité des 25 exigences : [`R16_MATRICE_TRACEABILITE.md`](R16_MATRICE_TRACEABILITE.md).
- Recommandations pondérées, conditions et décisions : [`R16_DECISIONS_ET_PORTES.md`](R16_DECISIONS_ET_PORTES.md).

Le profil MVP recommandé reste à valider; les entités et transitions ne créent pas de nouvel ID d’exigence. Aucun ADR, schéma physique, base, compte, identité, environnement, API ou flux actif n’est créé.