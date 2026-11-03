# R16 — Spécification API conceptuelle (transport neutre)

**Version :** 1.1 · **Date :** 28 octobre 2026  
**Statut :** proposition logique `REVIEW REQUIRED`; recommandation batch/CLI locale conditionnelle, aucune API, route, service, intégration ou cible réelle sélectionnée.  
**Base :** R12 API conceptuelle BPL-109; R15-REQ-007, 009, 011–013, 016, 020, 025; DEC-057/SRC-207 et SRC-217/DEC-058.

> Ce document étend la discussion contractuelle R12 uniquement pour mieux soutenir la revue du dossier. Les opérations sont des capacités logiques, pas des endpoints ni des méthodes HTTP/RPC. Aucun transport, format de sérialisation, auth provider, route, schéma déployable ou exemple de requête machine-readable n’est choisi.

## 1. Objectifs et limites

L’API conceptuelle décrit, si une interface est ultérieurement retenue, comment des consommateurs autorisés pourraient consulter des références/états, déposer une demande, suivre une exécution et préparer une revue/intention. Elle favorise les références versionnées plutôt que les payloads.

**Recommandation cohérente avec le MVP :** pas d’API d’inférence réseau en première tranche; privilégier un batch/CLI local isolé, avec opérations de contrôle et revue seulement si une interface logicielle est ensuite justifiée. `CreateDeploymentIntent` demeure documentaire; une exécution réelle ne survient qu’après un mandat distinct.

R16 n’a créé ni service, route, compte, clé, token, code, OpenAPI, JSON Schema, API de prédiction ni intégration. Les rôles et opérations sont proposés seulement. Les limites, SLA, tailles, latences et quotas sont `UNKNOWN`.

### 1.1 Frontière MVP proposée

| Élément | Recommandation | Conditions / non-choix |
|---|---|---|
| Inférence | Batch/CLI local, pas de listener réseau. | Cible/owner/données/modèle et mandat futurs; pas d’exécution R16. |
| Contrat de contrôle | Garder les opérations logiques de référence, statut, revue et intention. | Transport/API réelle non sélectionné; ne pas créer de route à partir des noms abstraits. |
| Serving interactif | Hors périmètre par défaut; fallback FastAPI local privé seulement si un besoin synchrone est confirmé. | Revue dépendances/Starlette, identité, limites, test socket, health-check et rollback requis. |
| Repli si gates manquants | `BLOCKED` ou simulation C0 explicitement marquée. | La simulation n’est ni un run réel ni une démonstration de modèle valide. |

## 2. Principes de contrat

1. **Autorisation côté frontière de confiance.** Le principal est authentifié par un mécanisme à choisir; un champ `actor` dans le corps ne prouve pas l’identité.
2. **Scope objet + action.** Vérifier chaque opération, ressource, finalité, mode et version; refuser par défaut les actions non définies.
3. **Référence plutôt que contenu.** Aucune donnée brute, binaire de modèle, secret, URI signée, chemin utilisateur ou token dans les requêtes par défaut.
4. **Lecture distincte de commande.** Toute mutation a une précondition et une trace; commandes répétables sont idempotentes si le contrat réel le permet.
5. **Reçu ≠ résultat.** Une acceptation d’une demande n’est pas la preuve qu’un run a démarré ou réussi, qu’une évaluation est valable, qu’un approbateur a décidé ou qu’un modèle a été déployé.
6. **État exhaustif sans inférence.** `UNKNOWN`, `NO_DATA`, zéro mesuré, erreur, `NOT RUN`, `BLOCKED` et `SIMULATED` ne sont pas synonymes.
7. **Messages sûrs.** Pas de stack trace, donnée, secret, chemin, requête brute ou nom d’objet non visible dans les erreurs.

## 3. Acteurs/logique d’autorisation

| Capacité logique | Opérations potentiellement permises | Restriction candidate |
|---|---|---|
| `Reader` | Lire des références et statuts visibles. | Pas de mutation, export binaire ou décision. |
| `Submitter` | Enregistrer une référence autorisée, préparer/soumettre une demande, demander une revue. | Ne peut pas élargir son scope, définir son rôle, contourner les gates ou exécuter une promotion. |
| `Reviewer` | Examiner le dossier de preuve et demander une correction. | N’est pas nécessairement l’approbateur. |
| `Approver` | Enregistrer une décision liée à une version, une finalité et une durée. | Autorité à vérifier; aucune permission de production implicite. |
| `Operator` | Lire l’état, demander une annulation ou préparer une intention sous autorisation distincte. | Le titre ne confère aucun accès à une cible ou droit de déploiement. |
| `Administrator` / `ServiceIdentity` | Gestion de configuration ou traitement automatisé si retenu. | Scope, durée, propriétaire et privilège minimum; aucun compte actuel. |

Aucune de ces capacités n’est confirmée comme rôle d’entreprise, compte ou permission (Q-054/Q-060).

## 4. Opérations logiques proposées

Les noms sont descriptifs et ne correspondent à aucune route ou méthode réseau.

| Opération logique | Type | Contrat candidat et résultat conceptuel | Garde-fou |
|---|---|---|---|
| `ReadScopeSummary` | Lecture | Résumé des objets/états visibles dans un scope. | Ne révèle pas les objets hors scope; valeur manquante ne devient pas zéro. |
| `ListResourceReferences` | Lecture/paginée | Références autorisées (données, code, config, environnement, run, artefact). | Pagination cursor opaque et filtres allowlistés si une API est choisie; tailles non fixées. |
| `RegisterReference` | Commande | Enregistrer des métadonnées minimales et une référence/version. | Ne lit/import pas automatiquement le contenu; preuve de provenance/droit requise. |
| `SubmitRunRequest` | Commande, potentiellement longue | Soumettre des références, type de travail, mode et autorisation. | Peut être refusée/bloquée; le reçu n’est ni lancement ni résultat. R16 n’exécute rien. |
| `ReadRunStatus` | Lecture | État logique, timestamps réellement mesurés, catégorie d’erreur sûre et références de preuve. | Aucun pseudo-run; `NOT_RUN`/`BLOCKED` n’ont pas de métrique résultat. |
| `RequestRunCancellation` | Commande conditionnelle | Demander une annulation si la capacité est validée. | Best-effort; pas de promesse d’arrêt instantané; état terminal doit être relu. |
| `ReadArtifactMetadata` | Lecture | Métadonnées autorisées d’un artefact, sans binaire par défaut. | Pas de droit implicite de télécharger, charger, exécuter, déplacer ou publier. |
| `SubmitForReview` | Commande | Soumettre un candidat/version et son dossier de preuves. | `PENDING_REVIEW` seulement si les transitions R6 sont approuvées; aucune promotion automatique. |
| `RecordReviewDecision` | Commande sensible | Enregistrer décision, portée, version, acteur vérifié, date et raison minimisée. | Autorité et séparation des fonctions; append/history/retention à décider. |
| `CreateDeploymentIntent` | Planification/commande | Documenter candidat, cible proposée, owner, mode, gates, durée, arrêt et rollback. | Ne déclenche aucun déploiement, endpoint, DNS ou action réseau. |
| `RequestNonProductionBatchExecution` | Commande privilégiée, conditionnelle | Demander une exécution batch locale/non-production d’un candidat/version exacts après contrôle de l’autorisation, de l’owner, de la cible et du mode. | Opération logique non exposée; `BLOCKED` par défaut en l’absence de mandat. N’autorise ni endpoint, ni réseau, ni démarrage par R16. |
| `ReadAuditEvents` | Lecture restreinte | Lire une portion minimisée des événements visibles. | Accès lui-même contrôlé/audité; aucune source d’audit interne examinée. |

Une API d’inférence, téléchargement direct, gestion d’identité, administration générale ou configuration d’intégration n’est pas incluse par défaut. Le batch/CLI local recommandé n’exige pas par lui-même d’API d’inférence.

## 5. Schémas abstraits (non physiques)

### 5.1 Enveloppe logique de commande

| Champ conceptuel | Rôle | Validation à prévoir si contrat adopté |
|---|---|---|
| `contractVersion` | Version de contrat logique. | Compatibilité/dépréciation documentées; format à décider. |
| `requestRef` | Référence opaque corrélable côté client. | Pas d’information personnelle ou secret encodé. |
| `idempotencyKey` | Empêcher les doublons de commande répétée. | Scope/expiration/stockage à décider; même clé + autre contenu doit être un conflit explicite. |
| `correlationRef` | Corréler une demande et son résultat. | Générée ou validée à la frontière; pas identité d’acteur. |
| `principal` | Résolu à la frontière d’identité. | Ne jamais accepter une simple valeur transmise par le client comme autorité. |
| `authorizationRef` | Référence à un mandat et à son périmètre. | Présence de l’ID ne vaut pas preuve; validité et scope sont vérifiés séparément. |

### 5.2 `RunRequest` conceptuel

Une demande hypothétique ne contiendrait que des références vérifiables et le contexte minimal.

| Élément | Règle candidate |
|---|---|
| `workloadKind` | Entraînement/évaluation/packaging éventuels, liste à valider selon besoin et mandat. |
| `inputRefs[]` | Références immuables, finalité, droits, classification et owner requis. Pas de lignes de données. |
| `codeRef` / `configurationRef` | Révisions exactes; pas de secret ni de référence privée contenant un token. |
| `environmentRef` | Description déclarative, pas provisionnement d’un environnement. |
| `executionMode` | `SIMULATION` ou futur `RÉEL NON-PRODUCTION` après autorisation séparée; production non spécifiée. |
| `targetMappingStatus` | `RAW_CODE_ONLY` ou `UNKNOWN` ne permet aucune interprétation métier; R5 `result=-1/1` reste opaque. |
| `authorizationRef` | Doit correspondre à l’action, ressource, mode, opérateur, durée et limites. Sinon `BLOCKED`/refus. |
| `requestedLimits` | Ne peut élargir une limite décidée par un owner; valeurs numériques à établir par un mandat futur. |

### 5.3 Réponses abstraites

Un `OperationReceipt` éventuel retourne une référence opaque, un état de demande, une date serveur réellement mesurée et une corrélation. Une réponse `RunSummary` peut contenir référence de run, état, références d’entrée/code/configuration/environnement, mesures réellement obtenues avec unité/méthode/support/fenêtre, artefacts référencés et limites. Si aucun run ne s’est produit, aucun résultat n’est inventé.

## 6. États et erreurs

Les axes restent distincts : (a) cycle de vie du modèle, (b) exécution du travail, (c) autorisation, (d) décision humaine, (e) mode. Les états d’exécution candidats déjà documentés en R6/R12 incluent `NOT_RUN`, `RUNNING`, `SUCCEEDED`, `FAILED`, `BLOCKED`, `SIMULATED`. `SUCCEEDED` ne signifie ni qualité validée, ni approbation, ni déploiement. `QUEUED`, `CANCEL_REQUESTED` et `CANCELLED` ne sont pas adoptés.

| Code d’erreur logique (candidate) | Signification | Récupération sûre |
|---|---|---|
| `INVALID_REQUEST` | Format/champ ou combinaison invalide. | Corriger; aucune répétition inchangée. |
| `UNAUTHENTICATED` / `FORBIDDEN` | Identité ou droit insuffisant. | Suivre la procédure approuvée; ne pas suggérer de contourner un rôle. |
| `NOT_FOUND_OR_NOT_VISIBLE` | Absent ou hors scope. | Réponse indifférenciée si nécessaire pour éviter l’énumération. |
| `POLICY_BLOCKED` | Autorisation ou précondition manque. | Lever la porte par décision documentée; pas de retry aveugle. |
| `CONFLICT` / `PRECONDITION_FAILED` | Version ou état changé/incompatible. | Relire les références et prendre une décision explicite. |
| `IDEMPOTENCY_CONFLICT` | Une clé a été réutilisée pour un autre contenu. | Traiter comme nouvelle intention seulement après revue humaine. |
| `LIMIT_REACHED` / `RATE_LIMITED` | Limite atteinte. | Valeurs et `retryAfter` seulement après décision de capacité. |
| `DEPENDENCY_UNAVAILABLE` | Une dépendance logique n’a pas répondu. | Retry borné uniquement si contrat idempotent et politique approuvée. |
| `TIMEOUT_OUTCOME_UNKNOWN` | L’issue d’une mutation n’est pas connue. | Rechercher la même référence/clé avant nouvelle commande. |
| `INTERNAL_ERROR` | Défaillance inattendue. | Corrélation sûre; pas de trace interne ni retry systématique. |

Ces chaînes sont des vocabulaires conceptuels, pas des codes existants ni un format normatif. Aucune table de mapping HTTP/gRPC n’est produite.

## 7. Sécurité et exploitation contractuelles

- Authentifier et autoriser chaque objet/action; séparer lecture, soumission, décision et intention.
- Valider entrées par allowlist, limiter tailles/concurrence/temps au niveau du serveur après définition par owner; aucun chiffre n’est inféré de prix cloud.
- Références utilisateur/URI ne déclenchent pas de lecture réseau arbitraire; la validation d’egress et les protections SSRF seraient déterminées en architecture réelle.
- Secrets hors requête/journaux; messages expurgés; audit minimal avec source, principal vérifié, décision et date mesurée si l’architecture le permet.
- Pour les mutations, version attendue/conflit explicite; pas d’écrasement silencieux.
- Transport, version de contrat, pagination, notifications, authentification, limite, SLA, stockage, rétention et retry sont tous `DÉCISION RÉSERVÉE`.

## 8. Matrice de traçabilité et portes

| R15 | Réponse de ce contrat | Gate/décision requise |
|---|---|---|
| 007–008 | Références versionnées, reçu distinct du résultat, idempotence/retry conceptuels. | Owner workflow, outil, versions et protocole approuvés. |
| 009, 012 | Rôles/logique d’autorisation et décision humaine séparés. | Q-054/Q-060; autorités et IdP à désigner. |
| 010, 013 | Mode et états distincts; aucune valeur inférée. | Aligner les enums avec R6/R8/R14 avant contrat testable. |
| 011 | Opérations conceptuelles seulement; aucune route ou payload normatif. | Transport, schéma, service, owner, tests et cible inconnus. |
| 014–015 | Sécurité/supply chain comme gate, pas scan réalisé. | Mandat et composants exacts; nouvelle autorisation avant scan. |
| 020–021 | Preuve liée aux critères/statuts et décision formelle. | Dépôt de preuve, owner et signataire à confirmer. |
| 016/022 | Intention et demande logique d’exécution batch restent séparées; cible locale non-production conditionnelle. | Owner, ressource, runbook et autorisation réels restent inconnus. |
| 025 | Pas de route ou service actif; opérations réelles hors mandat. | Toute action produit requiert autorisation distincte. |

**Suite :** si une décision approuve une API, produire un contrat versionné à partir d’un cas d’usage, d’un transport, d’une frontière de confiance, d’une identité et d’une cible autorisés. Cela n’est ni autorisé ni planifié automatiquement par R16.