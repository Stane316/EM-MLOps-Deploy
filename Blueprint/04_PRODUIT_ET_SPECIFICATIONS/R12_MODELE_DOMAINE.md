# R12 — Modèle de domaine logique (MLOps générique)

**État au :** 28 octobre 2026  
**Statut :** `IN PROGRESS — DOCUMENTATION ONLY / REVIEW REQUIRED`.  
**Autorisation :** DEC-052/053; cadrage générique et technologie-neutre à partir des éléments déjà présents.  
**Décisions :** aucun modèle physique, schéma de base, champ obligatoire, identifiant de production, enum définitif ou système de stockage choisi.

> Ce document propose un vocabulaire et des relations pour discuter d’un cycle MLOps générique. Les objets, champs et rôles ne sont pas confirmés comme processus métier ou données EM Consulting. Il ne décrit pas C1/C0 comme exigences, n’ajoute pas de label, ne crée pas de registre, run ou modèle, et ne spécifie aucun stockage. R5 reste strictement `RAW_CODE_ONLY`; `result=-1/1` demeure opaque.

## 1. Règles de modélisation

- Le domaine décrit des **références, versions, intentions et décisions** avant de décrire des payloads. Les données et binaires sont hors modèle logique par défaut.
- Les objets réels exigent un owner, un but, une permission, une classification et une règle de rétention appropriés. Si un fait n’est pas vérifié, il reste `UNKNOWN` ou n’est pas renseigné.
- Identité, permission, exécution, résultat technique, évaluation, approbation et déploiement sont des concepts distincts.
- Une version est immuable après enregistrement. Une modification de données, code, configuration, environnement ou artefact crée une nouvelle référence/version liée à ses parents.
- Les noms et enums sont candidats; ils ne remplacent pas les états proposés dans [R6 — modèle d’états](../05_ML_TRACKING_ET_ARTEFACTS/R6_MODELE_ETATS_CYCLE_VIE.md). Aucune transition n’est activée en R12.
- Le cycle générique n’affirme pas un usage de production, une inférence, une tâche client, un multi-tenant, une intégration active ou un type de modèle précis.

## 2. Vocabulaire du domaine

| Terme logique candidat | Définition candidate | Ce qu’il ne signifie pas / statut |
|---|---|---|
| `Scope` | Limite logique de visibilité, gouvernance et parentage d’objets. | N’implique pas un espace de travail, un tenant, une organisation ou une isolation active. Modèle d’organisation inconnu. |
| `ActorRef` | Référence à un principal humain ou de service résolu par une frontière d’identité. | N’est pas un nom d’utilisateur fourni dans une requête ni un rôle confirmé. |
| `AuthorizationDecision` | Décision datée et bornée qui permet/interdit une action sur une ressource, un usage et un environnement. | Champ ou trace conceptuels; ne vaut pas permission existante et ne transforme pas une documentation en autorisation d’exécution. |
| `SourceReference` | Référence logique à une source ou version de contenu autorisée (données, code, configuration ou environnement). | Pas le contenu lui-même, pas un URL tokenisé, chemin local ou connecteur actif. |
| `DataReference` | Descripteur d’un jeu/version, schéma, provenance, droits et classification si établis. | Ne stocke aucune ligne et ne crée aucune autorisation de collecte, copie, entraînement, transfert ou publication. |
| `CodeRevision` | Référence immuable à une révision source (commit/version logique), si un dépôt approuvé existe. | Aucun dépôt EM n’est identifié/actif; un comparateur R4/R10 n’est pas le repo du projet. |
| `ConfigurationRevision` | Référence vers paramètres non secrets qui influencent le travail. | Les secrets ne sont ni des champs, ni contenus de configuration transmis; gestion séparée si approuvée. |
| `EnvironmentProfile` | Description déclarative de runtime/dépendances/ressources pour un travail. | Ne désigne pas un host, provider, région, container, machine ou environnement connu. |
| `RunRequest` | Demande de traiter des références selon un workload/mode et une autorisation. | Demande ≠ run démarré, ou permissions supplémentaires. Aucun run demandé dans R12. |
| `RunAttempt` | Enregistrement d’une exécution effective ou simulation explicitement étiquetée. | Aucun faux ID ou run vide ne doit être créé pour que le modèle « paraisse complet ». Aucun run R12. |
| `EvaluationRecord` | Résumé d’évaluation relié à un run, un split, une méthode et des supports/limites mesurés. | N’est pas une approbation métier, preuve de qualité de production ni mapping de labels. Aucun nouveau résultat R5. |
| `ArtifactReference` | Référence versionnée à un artefact et métadonnées de type/taille/empreinte si réellement mesurés. | Hash ne prouve pas provenance, droits, sûreté, absence de malware ou approbation. Pas de stockage choisi. |
| `ModelCandidate` | Assemblage conceptuel d’un modèle identifié et de ses références parentales, évaluation et état de revue. | « Candidate » n’équivaut pas à un modèle créé, registry ou artefact disponible. |
| `ReviewDecision` | Décision humaine liée à une version exacte, une portée (ex. usage délimité), un décideur habilité et une date/motif. | Aucun pouvoir d’approbation ou rôle interne n’est établi. |
| `DeploymentIntent` | Proposition/plan de déploiement liant un candidat, une cible envisagée, des conditions et gates. | Ne lance ni déploiement, ni service, ni changement DNS/réseau, ni serving. Pas de cible confirmée. |
| `DeploymentRelease` | Objet futur pour décrire une mise en production réelle, si besoin approuvé. | Hors des décisions R12; aucune release n’existe ou n’est autorisée. |
| `IntegrationBinding` | Déclaration future d’une interface exacte vers un système externe/interne, avec owner, version, direction, scope et statut. | Une mention de système ou un adaptateur architectural n’établit pas son existence, sa connexion ni son autorisation. Aucun binding ici. |
| `AuditEvent` | Événement append-only conceptuel sur création, changement de statut, autorisation ou revue. | N’implique pas journal inviolable, horodatage fiable, rétention ou stockage actif. |

## 3. Relations conceptuelles

```text
Scope (conceptuel, sans présumer tenant)
 ├── AuthorizationDecision* ── ActorRef (acteurs hypothétiques)
 ├── SourceReference* ── DataReference / CodeRevision / ConfigurationRevision
 │                         / EnvironmentProfile (références versionnées)
 ├── RunRequest* ── refs d’entrée exactes + AuthorizationDecision
 │       └── RunAttempt* (un ou plusieurs si des tentatives réelles sont justifiées)
 │             ├── EvaluationRecord* (uniquement pour une mesure réellement effectuée)
 │             └── ArtifactReference* ── parentage/provenance
 └── statut de demande possible : NOT_RUN / BLOCKED (sans créer un RunAttempt ou EvaluationRecord)
 │                         └── ModelCandidate (assemblage logique d’une version)
 │                               ├── ReviewDecision* (scope/version/réviseur)
 │                               └── DeploymentIntent* (aucune exécution implicite)
 ├── IntegrationBinding* (aucun actif par défaut)
 └── AuditEvent* (événements minimisés, règle de conservation à décider)
```

`*` exprime une relation conceptuelle de zéro ou plusieurs objets, non un cardinal physique choisi. Aucune base/table, relation SQL, partition, index, clé étrangère, transaction ou stratégie de stockage n’est prescrite.

### Cardinalités et parentage candidats

- Un `RunRequest` référence exactement les révisions nécessaires à la tâche qu’il demande; une entrée absente ou ambigüe doit bloquer plutôt que pointer vers « latest » implicitement.
- Un `RunAttempt` appartient à une demande logique, mais chaque retry effectif est distinguable; les effets/entrées d’une répétition doivent être bornés et idempotents quand possible.
- Un `EvaluationRecord` réfère à un run/split/méthode exacts; deux évaluations différentes ne sont pas écrasées en une seule valeur.
- Un `ArtifactReference` peut avoir plusieurs références parentes; un changement de contenu crée un nouveau digest/version et ne réécrit pas l’ancienne référence.
- Un `ModelCandidate` rassemble une version cohérente et sa preuve; une décision `ReviewDecision` porte sur cette version et son usage, pas sur le nom générique d’un modèle.
- Un `DeploymentIntent` désigne une version et une cible candidate; une approbation de démo ne produit pas une release et ne propage pas automatiquement l’approbation à la production.

## 4. Attributs possibles — sans schéma physique

| Entité | Attributs logiques éventuels | Règle/problème à trancher |
|---|---|---|
| `Scope` | `scopeRef`, libellé administratif, statut | Définition du périmètre/tenant/organisation, visibilité, gouvernance et autorité; `UNKNOWN`. |
| `AuthorizationDecision` | `decisionRef`, action, ressource/scope, finalité, mode/environnement, acteur autorisé, validité/expiration, preuve, réviseur | Référence à l’autorisation réelle, qui la produit, révocation/expiration, conservation et confidentialité; aucune décision réelle à enregistrer par R12. |
| `SourceReference` | `sourceRef`, type, version immuable, origin/provenanceRef, date d’observation, parentRef | Identifiant logique sans URL contenant secret; méthode de vérification de version et permissions de référence. |
| `DataReference` | `dataRef`, version, schéma déclaré, taille/empreinte si mesurées, classification, droits/provenance status, retention class | Taille/hash identifient une représentation seulement; la classification et les droits doivent être confirmés par un owner. Exclure les lignes et labels individuels. |
| `CodeRevision` | `codeRef`, dépôt logique, commit, statut de revue | Pas de chemin privé ou URL avec credential; repo exact, owner, licence et statut d’usage non confirmés. |
| `ConfigurationRevision` | `configRef`, version, empreinte, allowlist des paramètres | Pas de secret; champs et confidentialité selon policy; format inconnu. |
| `EnvironmentProfile` | `environmentRef`, runtime/dependency lock refs, OS class, resources envelope | Aucune version ou ressource réelle n’est présumée; noms de machines/numéros de série/IP à exclure. |
| `RunRequest` | `requestRef`, workload kind, refs, mode, authorizationRef, idempotencyKey reference, time received, requested limits | Ne pas accepter un actor/role autonome; autorisation côté serveur. Modes et types de workload à valider. |
| `RunAttempt` | `attemptRef`, requestRef, execution status, started/ended time, correlationRef, failure category, outputRefs | Timestamps réellement mesurés; failure message sûr; aucun ID/état si le run n’existe pas. |
| `EvaluationRecord` | `evaluationRef`, method/version, dataset/split ref, metric summaries, supports, target mapping status, limits | Pas de métrique si `NOT_RUN`/`BLOCKED`; mapping opaque; métriques contextuelles et supports obligatoires. |
| `ArtifactReference` | `artifactRef`, media/type, version, parentRefs, size/hash if measured, storageRef opaque, confidence/approval references | Hash ≠ provenance/scan/permission; storageRef ne résout pas un backend à R12. Ne pas embarquer un URI signé. |
| `ModelCandidate` | `candidateRef`, model version, artifactRef, source refs, lifecycle state, reviewRefs | État R6 proposé; aucun candidat actuel ne doit être inventé. |
| `ReviewDecision` | `decisionRef`, `candidateRef/version`, outcome, scope, actor principal, rationale code, timestamp, expiry/revocation ref | Pouvoir et séparation à valider; motif minimisé; auditabilité/immutabilité non prouvées. |
| `DeploymentIntent` | `intentRef`, candidateRef, targetRef logique, mode, owner role, conditions/gates, decisionRef, rollback reference | Cible/owner/domaine/réseau inconnus; intention n’exécute rien. Pas de release R12. |
| `IntegrationBinding` | système logique, contract/version, direction, data classes, allowed operations, status, owner, auth ref | Aucun système actif présumé; doit être explicitement approuvé et testé lors d’une phase séparée. |
| `AuditEvent` | eventRef, type, resourceRef, actor principal, occurredAt, correlationRef, prior/new state, scope, evidence ref | Heure source, append-only, accès, minimisation et rétention à décider; ne pas logger payloads/secrets. |

`UNKNOWN` peut être représenté par une valeur absente, un état explicite ou un statut de qualification à définir. Le format final doit éviter qu’une absence soit interprétée comme `false`, zéro ou « validé ».

## 5. Axes d’état et cycle de vie proposé

Le modèle R6 rappelle que l’état de cycle, l’état d’exécution et l’état d’autorisation sont séparés. R12 s’aligne sur cette distinction plutôt que de fusionner tous les états dans un seul enum.

### 5.1 État de cycle de vie d’un candidat modèle

Le graphe déjà proposé en R6 est conservé comme **référence candidate** :

```text
DRAFT ──préconditions prouvées──> READY_FOR_EVALUATION
  │                                      │
  ├──incertitude──> BLOCKED <────────────┘
  ├──refus────────> REJECTED
                                         │ run réel autorisé + preuve
                                         v
                                      EVALUATED
                                         │ dossier lié
                                         v
                                  PENDING_REVIEW
                                    /       |       \
                         approbation      refus     prérequis manquant
                               |            |              |
                               v            v              v
                      APPROVED_FOR_DEMO  REJECTED       BLOCKED
                               |
                   usage limité; aucune transition automatique
                               |
                 déprécier/archiver selon policy

APPROVED_FOR_PRODUCTION = état futur distinct et conditionnel,
jamais atteint par simple passage depuis APPROVED_FOR_DEMO.
```

Les noms, conditions et transitions ci-dessus restent proposés par R6 (`R6_MODELE_ETATS_CYCLE_VIE.md`), pas adoptés par une entreprise. `APPROVED_FOR_PRODUCTION` reste inatteignable dans l’autorisation actuelle; il représente uniquement une question de conception future.

### 5.2 État d’exécution

Valeurs proposées en R6 : `NOT_RUN`, `RUNNING`, `SUCCEEDED`, `FAILED`, `BLOCKED`, `SIMULATED`. Une simulation n’est pas une exécution réelle; `SUCCEEDED` ne signifie ni modèle valide, ni approuvé, ni déployé. `QUEUED`, `CANCEL_REQUESTED` et `CANCELLED` sont de possibles états supplémentaires à examiner si les besoins d’asynchronisme/annulation le justifient; ils ne sont pas adoptés.

### 5.3 État d’autorisation

Une référence d’autorisation doit être qualifiée par l’action, les objets, le scope, l’environnement, l’opérateur, la durée, les exclusions, la preuve et toute condition de révocation. Les valeurs conceptuelles `NOT_CHECKED`, `AUTHORIZED_FOR_SCOPE`, `EXPIRED`, `REVOKED`, `BLOCKED` pourraient être étudiées; elles ne sont pas une enum approuvée et ne peuvent pas remplacer la vérification réelle.

### 5.4 Décision humaine

Une décision porte sur une version exacte et une portée d’usage, dispose d’un acteur dont l’autorité est vérifiée, d’une date/motif et éventuellement d’expiration/retrait. Les outcomes possibles à discuter : `APPROVED_FOR_DEMO`, `REJECTED`, `CHANGES_REQUESTED`; toute décision de production requiert un processus et des preuves séparés. Un score, test, signature, hash, alias, tag ou résultat d’automatisation ne peut pas produire cette décision automatiquement.

## 6. Invariants métier candidats

1. **Référence exacte.** Toute demande de travail relie des versions exactes de data/code/config/env; la référence implicite « latest » est interdite dans une preuve reproductible.
2. **Permission avant accès.** Un lien source/stockage et une empreinte ne constituent pas une permission d’ouvrir, télécharger, traiter, réexécuter, transférer ou publier.
3. **Aucun pseudo-objet.** Ne pas créer de `RunAttempt`, `ModelCandidate`, `ArtifactReference`, métrique ou décision lorsque le travail n’a pas eu lieu. `NOT RUN/BLOCKED` doit rester un statut du suivi documentaire, sauf si une demande d’enregistrement autorisée existe réellement.
4. **Échec et absence séparés.** `NO_DATA`, erreur de mesure, `NOT_RUN`, `BLOCKED`, valeur zéro mesurée et échec d’exécution sont des états distincts.
5. **Version immuable.** Toute modification du contenu crée une nouvelle version; le lien parent est conservé; l’historique de refus/révision ne disparaît pas silencieusement.
6. **Résultat sans sémantique inventée.** R5 reste `RAW_CODE_ONLY`; `result=-1/1` ne reçoit aucun label sémantique. Une métrique numérique ne vaut pas preuve métier.
7. **Approbation humaine séparée.** Revue, approbation de démo, approbation de production, intention et release sont différentes. Aucun statut ne les induit automatiquement.
8. **Intention ≠ action.** Un `DeploymentIntent` n’exécute pas de déploiement, modification DNS, création de compte, exposition ou service.
9. **Minimisation des attributs.** Les entités ne contiennent pas de secrets, tokens, chemins personnels, payloads bruts, URL signées, identifiants de ligne ou exemples de données sans justification et autorisation distinctes.
10. **Tiers explicites.** Une intégration ne peut exister en modèle opérationnel qu’avec owner, système exact, version/contrat, flux, permission, statut et preuve; une boîte « adapter » conceptuelle ne suffit pas.
11. **Audit à démontrer.** Un événement logique ne garantit pas un journal append-only, une heure fiable, une preuve non altérable ou une rétention; ces propriétés nécessitent une décision et une vérification.

## 7. Rôles, permission et séparation de responsabilités

| Action du domaine | Capacité à nommer | Séparation/contrôle à valider | État réel |
|---|---|---|---|
| Créer une référence ou soumettre une demande | `Submitter` candidat | Permis limité à un scope et une finalité; pas d’accès automatique au contenu. | Inconnu. |
| Exécuter ou annuler un travail | `Operator` ou identité de service scoped | Opérateur, autorisation, environnement, charge et journaux de l’action. | Pas de service/runner/exécution R12. |
| Voir données/artefacts | `Reader`/owner data | Contrôle de visibilité par objet, pas un accès global implicite. | Inconnu. |
| Examiner un candidat | `Reviewer` | Accès minimal au dossier, conflit d’intérêts éventuel, preuve exacte. | Inconnu. |
| Approuver démo/production | `Approver` habilité distinct si requis par gouvernance | Mandat, date, version, usage, conditions/expiration, audit et possibilité de retrait. | Aucun approbateur confirmé. |
| Gérer droits/intégrations | `Administrator`/owner système | Administration séparée de décision métier; changements auditables. | Aucun admin/IdP/intégration confirmé. |
| Accepter un risque résiduel | Autorité nommée par la direction | Risque, preuve, mitigation, durée, revue et date d’expiration documentés. | Aucune autorité ni acceptation établie (Q-043). |

Ce tableau est un vocabulaire de conception, non un organigramme. Les rôles R8/R9 restent hypothétiques; les fonctions R12 n’impliquent pas qu’une même personne ou équipe existe.

## 8. Frontières de confiance appliquées aux entités

- **Acteurs → commandes :** le principal est résolu par identité approuvée; scopes et droits contrôlés au niveau de la ressource/action. Identité, authentification et policy engine sont non décidés.
- **Références d’entrée → traitement :** data/code/config/env sont traités comme références non fiables jusqu’à vérification; aucune lecture ou exécution implicite depuis une URI fournie par client.
- **Run/control plane → worker potentiel :** séparer commande/état de l’exécution; limiter privilèges, ressources, réseau et secrets; la présence/technique d’un runner est non décidée.
- **Worker → artifact store logique :** associer version/digest mesurés et provenance séparée; destination, accès, chiffrement, backup et rétention non décidés.
- **Candidat → revue/promotion :** un objet immuable et une décision séparée; approbateur réel et signature/trace non établis.
- **Intent → cible éventuelle :** validation explicite de cible/owner/réseau/permissions avant toute action; pas de propagation d’intention vers un runtime.
- **Intégration → système tiers :** relation non active tant que contrat, direction de données, auth, erreurs, limites, owner et approbation ne sont pas prouvés.

Ces frontières sont alignées sur R9 comme hypothèses de revue (Q-043/RSK-055) et sur R8/R11 pour les signaux et les responsabilités encore inconnus. Elles ne décrivent pas un réseau, une topologie ou un fournisseur existant.

## 9. Événements et cohérence — options réservées

Des noms comme `RunRequested`, `RunBlocked`, `RunStarted`, `RunFinished`, `ArtifactRecorded`, `ReviewDecisionRecorded` et `DeploymentIntentCreated` peuvent servir de vocabulaire d’événement. Ils ne désignent pas une queue, un bus, une stratégie d’event sourcing ni une intégration opérationnelle.

| Question de cohérence | Option conceptuelle | À décider après preuve/contrainte |
|---|---|---|
| Source d’état de référence | Écriture contrôlée avec version de ressource et journal séparé, ou événements append-only. | Cohérence requise, volumes, auditabilité, persistance, coût/owner. Aucun backend connu. |
| Publication de job | Appel direct pour travail borné, ou outbox/queue pour tâche longue. | Latence, charge, besoin de reprise, capacité d’exploitation. Pas de queue choisie. |
| Retry | Réutiliser les références immuables et dédupliquer par idempotency key. | Étendue de retry, compteur, backoff et terminalité. Pas de garantie « exactly once ». |
| Annulation | Demande best-effort avec état de fin séparé. | Tâches interruptibles, nettoyage, effets secondaires et owner. Aucune exécution réelle. |
| Événement d’audit | Journal minimisé avec acteur, action, scope, version, décision et temps mesuré. | Immutabilité, source de temps, accès, retention et traitement des erreurs. Aucun audit log actif. |
| Conflits d’écriture | Contrôle optimiste via version token, ou verrou si exigences justifiées. | Fréquence de concurrence et besoin de sérialisation. Mécanisme physique non choisi. |

## 10. Traçabilité vers les exigences et risques déjà consignés

| Élément de modèle | Traçabilité existante | Justification dans le périmètre courant | Limite/gate |
|---|---|---|---|
| Source/code/env/run/évaluation/artefact reliés | R3 `O-01`, `O-02`; R6 workflow et modèle de métadonnées | Soutenir la provenance et la répétabilité proposées; conserver versions exactes. | R6 n’est pas opérationnel; Q-031–Q-033 ouverts. |
| Revue humaine distincte de l’évaluation | R3 `O-04`; R6 cycle de vie; R7 promotion | Empêcher qu’un score ou un outil entraîne une approbation automatique. | Aucun réviseur/approbateur réel identifié (Q-031). |
| Référence d’autorisation et scope | R1 besoins/inventaire; matrices R2; RSK-046; RSK-049 | Maintenir data/code/machine/transfert/publication séparés. | Permission réelle et owner sont inconnus; la présence d’une référence ne crée pas de permission. |
| États de collecte et mesures | R8 `R8_REGISTRE_SIGNAUX.md`, `RSK-054` | Distinguer mesure, absence, retard, erreur et estimation. | Aucun signal ou outil réel; Q-042 ouverte. |
| DeploymentIntent sans exécution | R7 workflow, Q-001, RSK-051–053; R11 Q-049–051 | Représenter plan/gates sans cible ou opération non autorisée. | Aucun endpoint, domaine, owner, support ou environnement choisi. |
| Intégration explicite et adaptateur | R4 comparateurs; R10 Q-044/045; RSK-064/067 | Distinguer un candidat public, une intégration proposée et un système actif. | Aucun système exact/contrat/credential autorisé en R12. |
| Identifiants opaques et données minimisées | R6 metadata/security; R9 hypothèses et TB; RSK-041/043 | Limiter fuite par référence, logs ou privilèges. | Classification/rétention et stockage non confirmés (Q-032/033). |
| Acteurs génériques et scope | R1, Q-008, RSK-064/066 | Décrire capacités sans déclarer des rôles/tenants internes. | Audience/owner et modèle org à confirmer avant R13. |

## 11. Décisions réservées et suite

Les questions R12 créées dans le registre :

- **Q-053 —** cas/portée, acteurs et frontière de produit approuvés;
- **Q-054 —** rôle d’identité, permissions, délégations et séparation des responsabilités;
- **Q-055 —** systèmes/integrations exacts, contrat, sens des flux, données, auth, owner et statut;
- **Q-056 —** volumes, délais, quotas, concurrence, retries, idempotence, annulation et exigences de fiabilité;
- **Q-057 —** vocabulaire/entités/états retenus, lien avec R6 et autorité de décision;
- **Q-058 —** stratégie future de persistance, immutabilité, versionnage, pagination, rétention et audit.

Ces questions sont ouvertes ou bloquées et ne sont pas résolues par le présent modèle. Les priorités et répondants doivent être attribués par le commanditaire/owners; R12 ne présume pas qu’une architecture peut être finalisée sans ces faits.

**Aucun ADR n’est créé.** Le modèle ne choisit pas entre module unique/services séparés, appel synchrone/queue, relationnel/document/object store, event log/table mutable, tenant/scope ou composants intégrés/managés. Une ADR sera pertinente seulement après décision réelle, autorité identifiée et contraintes suffisantes. Aucun changement de système, schéma physique, code, API réelle, dépôt ou intégration n’est produit dans R12.
