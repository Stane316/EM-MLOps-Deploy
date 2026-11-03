# R12 — Contrat API conceptuel, indépendant du transport

**État au :** 28 octobre 2026  
**Statut :** `IN PROGRESS — DOCUMENTATION ONLY / REVIEW REQUIRED`.  
**Autorisation :** DEC-052/053; base documentaire interne R1–R11 seulement.  
**Décisions :** aucune route, URL, méthode, protocole, format de sérialisation, identité, client ou intégration n’est choisi.

> Ce fichier décrit des **opérations logiques et règles de contrat**, non une API déployable. Il ne contient ni route, ni URL, ni exemple de requête HTTP, ni OpenAPI, ni code, ni endpoint réel. Les noms d’opération et champs sont des concepts à valider, pas des exigences métier approuvées. Aucun service n’est actif ou présumé.

## 1. Portée et principes

L’API est ici la frontière logique entre un consommateur hypothétique et les capacités décrites dans [R12 Architecture candidate](R12_ARCHITECTURE_CANDIDATE.md). La présente proposition couvre des références de ressources, des demandes de travail, des états, des décisions humaines et des erreurs. Elle ne prescrit pas de transport synchrone/asynchrone, d’authentification, de format physique, de route ou d’hébergement.

Principes :

1. **Autorisation avant action.** Toute opération lit ou modifie une ressource dans un scope, selon une décision d’autorisation vérifiée côté service. Une identité ou un rôle transmis librement dans le corps de la demande n’est pas une preuve d’identité.
2. **Références plutôt que payloads.** Transmettre des références logiques/versionnées et les références d’autorisation nécessaires; pas de données d’apprentissage, modèle binaire, secret, chemin local ou jeton dans une requête par défaut.
3. **Read vs command.** Une lecture ne change pas d’état. Une commande mutatrice est auditée, idempotente quand elle peut être répétée et soumise à des préconditions explicites.
4. **Tâche longue ≠ réponse longue.** Un run potentiel peut être accepté avec un reçu puis suivi séparément; acceptation ≠ exécution réussie, évaluation valide, approbation ou déploiement.
5. **Échec visible et sûr.** Les erreurs n’exposent ni existence d’un objet non visible, chemins, secrets, contenu de données, traces de pile, configuration ou détails d’infrastructure.
6. **Pas de permissions implicites.** Enregistrement d’une référence, autorisation d’audit, exécution, transfert, revue, promotion et serving sont des scopes distincts.

Les états proposés doivent rester cohérents avec [R6 — cycle d’états](../05_ML_TRACKING_ET_ARTEFACTS/R6_MODELE_ETATS_CYCLE_VIE.md) et le [workflow R6](../05_ML_TRACKING_ET_ARTEFACTS/R6_WORKFLOW_TRACKING_ARTEFACTS.md); les présents contrats ne les activent pas.

## 2. Acteurs et autorisations conceptuelles

Ce sont des **capacités de rôle à confirmer**, et non des postes, noms, permissions ou organisations connus. Aucun système RBAC/SSO, utilisateur, compte de service, tenant ou opérateur n’a été confirmé.

| Capacité candidate | Opérations possibles si le rôle est attribué | Interdictions/garde-fous candidats |
|---|---|---|
| `Reader` / lecteur | Lire les ressources et états visibles dans un scope autorisé. | Pas de création, mutation, export d’artefact ou décision. Filtrage par objet/scope, pas seulement par écran. |
| `Submitter` / auteur | Enregistrer une référence autorisée, soumettre une demande de run, demander une revue ou une annulation. | Ne peut pas augmenter son propre scope, forcer un mapping, définir son identité dans le payload, ni promouvoir en contournant les gates. |
| `Reviewer` / réviseur | Lire le dossier de revue et enregistrer une recommandation/observation si ce pouvoir est approuvé. | N’équivaut pas nécessairement à approbateur; séparation et rôle réel inconnus. |
| `Approver` / approbateur | Enregistrer une décision humaine limitée à une version et à un usage (démo ou autre scope expressément approuvé). | Aucune décision de production n’est inférée. Un score, hash, tag ou état d’outil ne peut pas se substituer à l’acteur habilité. |
| `Operator` / opérateur | Consulter états d’exécution, demander annulation/arrêt selon procédure autorisée. | N’autorise pas par lui-même l’accès aux données, l’exposition publique, un déploiement, un rollback ou un accès hors scope. |
| `ServiceIdentity` / identité de service | Tâche automatisée explicitement limitée aux ressources, actions et durée permises. | Pas d’identité partagée à privilège général; secret géré hors contrat de requête; portée/rotation/owner à définir. |
| `Administrator` / administrateur | Configurer le service ou les droits si un tel rôle existe et est approuvé. | Administration séparée de l’approbation métier; droits d’accès aux payloads non accordés par défaut. |

Toutes les règles de permission sont `PROPOSÉES`. Les responsables/approbateurs, séparation des fonctions, recours, délégations et procédure d’urgence sont inconnus (Q-008, Q-031, Q-054). Les droits sont à la fois **fonctionnels** (opération permise) et **objet/scope** (ressource visible/modifiable); un rôle global ne remplace pas le contrôle au niveau de l’objet.

## 3. Catalogue d’opérations logiques

Les identifiants ci-dessous sont des noms descriptifs de contrat. Ils ne correspondent pas à des routes, méthodes HTTP, RPC ou endpoints existants.

| Nom logique | Type | Effet attendu | Autorisation candidate | Comportement conditionnel |
|---|---|---|---|---|
| `ReadScopeSummary` | Lecture | Retourner un résumé d’état des ressources visibles. | `Reader` ou capacité équivalente. | Ne pas retourner ressources non visibles; données agrégées minimisées. |
| `ListResourceReferences` | Lecture paginée | Lister des références de données, code, configuration, environnement, runs et artefacts visibles. | `Reader`. | Pagination opaque/cursor; filtres autorisés par allowlist; pas de découverte de ressource cachée. |
| `RegisterReference` | Commande mutatrice | Enregistrer des métadonnées et une référence logique/versionnée à une source ou artefact. | `Submitter`; décision de stockage et droit d’indexer requis. | N’importe pas le payload. Idempotente par requête; validation des permissions, version, provenance déclarée et champs minimisés. |
| `SubmitRunRequest` | Commande longue / éventuellement asynchrone | Demander un travail conceptuel sur des références explicites. | `Submitter` + décision couvrant source/code/config/env, mode et action demandés. | Peut être refusée/bloquée; un reçu d’acceptation ne vaut pas début/réussite. Aucun run ne peut être lancé par cette documentation. |
| `ReadRunStatus` | Lecture | Retourner l’état logique, les dates mesurées et les messages d’état minimisés d’un run. | `Reader` autorisé sur l’objet. | Représenter `UNKNOWN`, `BLOCKED`, `NOT RUN`, absence de mesure ou retard sans les confondre avec zéro/succès. |
| `RequestRunCancellation` | Commande mutatrice | Demander l’arrêt d’un travail encore actif, si la fonction est choisie. | `Submitter` propriétaire ou `Operator` explicitement autorisé. | Annulation best-effort; état final distinct. Pas de promesse d’arrêt instantané ou d’effets annulés. La fonction reste à valider avec R6. |
| `ReadArtifactMetadata` | Lecture | Retourner métadonnées autorisées d’un artefact, sans servir le binaire par défaut. | `Reader` ayant permission d’objet. | La lecture des métadonnées ne confère pas le droit de télécharger, charger, exécuter, transférer ou utiliser l’artefact. |
| `SubmitForReview` | Commande mutatrice | Soumettre un candidat/version précis et son dossier de preuves à une revue. | `Submitter`; références et preuves requises présentes. | La soumission crée `PENDING_REVIEW` uniquement si le modèle R6 est validé; pas de promotion automatique. |
| `RecordReviewDecision` | Commande sensible | Enregistrer approbation, refus ou demande de modification, sa portée et son motif. | Acteur réellement habilité; identité venant de la frontière de confiance. | Chaque décision reste liée à la version, à la portée d’usage et à la date; l’historique ne doit pas être silencieusement remplacé. Le mécanisme de persistance/historique reste à valider; la production exige un gate séparé non couvert ici. |
| `CreateDeploymentIntent` | Commande de planification | Enregistrer une intention documentée reliant artefact/version, cible candidate, owner, conditions et décision requise. | `Submitter` + données de scope; reviewer/approver pour statut ultérieur. | Ne déclenche ni déploiement, ni endpoint, ni modification de cible. Cible et owner inconnus; pas d’intention réelle créée. |
| `ReadAuditEvents` | Lecture à privilège encadré | Lire un sous-ensemble de l’historique d’audit selon une finalité. | `Reviewer`, `Operator` ou `Administrator` spécifiquement habilité. | Accès minimisé, filtré et lui-même auditable; aucun journal interne disponible/consulté. |

Une éventuelle API de prédiction/inférence, de téléchargement de modèle, de gestion d’identités ou de configuration d’intégrations n’est pas proposée par défaut. Elle exige un besoin, un consommateur, un threat model, une cible et des décisions supplémentaires.

## 4. Contrat logique des requêtes et réponses

### 4.1 Contexte commun de requête

| Champ candidat | Règle proposée | Limite/validation |
|---|---|---|
| `contractVersion` | Identifie le contrat logique compris par le client. | Format/version non fixé; serveur peut refuser une version non prise en charge. |
| `requestId` | Identifiant opaque attribué par l’émetteur pour corréler la demande, si nécessaire. | Ne doit pas contenir un nom, une donnée, un secret ou un chemin. Le service assigne son propre ID d’opération. |
| `idempotencyKey` | Requis pour les commandes mutatrices répétables ou pouvant être retentées. | Portée par acteur/opération/scope; durée de conservation à définir. Même clé + payload équivalent → même opération; même clé + payload différent → conflit. |
| `correlationId` | Valeur opaque de corrélation traversant le plan logique et les workers éventuels. | Peut être créé côté service; aucun contenu sensible encodé. Ne doit pas remplacer une identité. |
| `principal` / `actor` | Résolu à partir du mécanisme d’identité approuvé par le serveur. | Ne jamais accepter comme assertion d’autorité une valeur fournie dans le corps. Identité/protocole non choisis. |
| `receivedAt` | Horodatage d’acceptation produit par le service, si le service existe. | UTC, source horloge et précision à décider; ne pas accepter comme vérité l’horloge cliente. |

### 4.2 Demande conceptuelle de run

`RunRequest` est un **objet de contrat candidat**, pas une requête de production ni un schéma machine-readable. Les références précises et leur vérification restent obligatoires avant toute exécution autorisée.

| Élément | Rôle conceptuel | Règle candidate |
|---|---|---|
| `scopeRef` | Portée logique de visibilité et de gouvernance. | Modèle d’organisation/tenant non décidé; ne pas supposer le multi-tenant. |
| `workloadKind` | Type de tâche : préparation, entraînement, évaluation ou packaging, si ces fonctions sont retenues. | Liste finale dépend du cas métier/R5–R6; aucune fonction n’est active. |
| `inputRefs[]` | Références/version exactes aux entrées et données. | Références only; permissions, provenance, classification et droits sont vérifiés séparément. |
| `codeRef` | Version de code/commit logique. | Doit pointer vers une source autorisée; pas d’URL de dépôt privé/credential dans le payload. |
| `configurationRef` | Paramètres/version de configuration autorisés. | Pas de secret ou de token. Les champs acceptés doivent être allowlistés. |
| `environmentRef` | Profil d’exécution déclaré. | Ne crée ni machine, environnement, conteneur, compte ou cloud. Version/ressource doivent rester non spécifiées si inconnues. |
| `targetDescriptor` | Référence au champ/objectif si connu. | `mappingStatus` candidat: `UNKNOWN`, `RAW_CODE_ONLY`, `VERIFIED_PRIMARY`, `NOT_APPLICABLE`. Si `UNKNOWN` ou `RAW_CODE_ONLY`, aucune sémantique de classe ni classe positive ne peut être inférée; R5 reste strict `RAW_CODE_ONLY` et `result=-1/1` opaque. |
| `executionMode` | Distinguer `SIMULATED` d’un éventuel `CONTROLLED_NONPRODUCTION`. | `CONTROLLED_NONPRODUCTION` n’est recevable que si une autorisation séparée couvre action, machine, entrée et owner. `PRODUCTION` ne fait pas partie de ce contrat candidat. Mode effectif R12 : documentation seulement, aucune tâche soumise/exécutée. |
| `authorizationRef` | Référence à la décision écrite et à sa portée. | Champ absent/invalide/hors scope → `BLOCKED`/refus; présence du champ ne crée pas l’autorisation. |
| `requestedLimits` | Réduction de la portée demandée (si supportée). | Le client ne peut jamais augmenter quotas, privilèges ou budgets approuvés; limites serveur inconnues. |

Réponse conceptuelle `OperationReceipt` : `operationRef` opaque, `requestRef`, `correlationId`, statut de soumission (`ACCEPTED`, `BLOCKED`, `REJECTED` comme valeurs candidates), état de run courant, date serveur et prochaine lecture/attente logique. Un reçu peut indiquer seulement la prise en compte; il ne donne aucun résultat ou identifiant réel aujourd’hui.

### 4.3 Résultat et évaluation

Une éventuelle réponse `RunSummary` contient des références de source/code/env, un état, des timestamps réellement mesurés, une raison d’échec non sensible, des références d’artefacts, et les métriques effectivement calculées avec unité, dénominateur/support, méthode, version et limites. Aucune métrique ne peut être fabriquée lorsqu’un run n’a pas eu lieu; une simulation doit être étiquetée comme telle.

Pour les labels/cibles, ne pas inclure de classe sémantique, mapping ou « résultat métier » sans source primaire reliée à la représentation exacte. Le champ `result=-1/1` est opaque dans le dossier R5. Toute métrique `RAW_CODE_ONLY` est étiquetée explicitement comme telle et ne décrit pas la qualité d’un détecteur de phishing/légitime.

## 5. États, asynchronisme, idempotence et cohérence

### 5.1 États

R6 propose séparément l’état de cycle de vie, l’état d’exécution et l’état d’autorisation. L’API doit éviter de les aplatir en un `status` ambigu. Pour l’exécution, les valeurs R6 documentées sont `NOT_RUN`, `RUNNING`, `SUCCEEDED`, `FAILED`, `BLOCKED`, `SIMULATED`; `SUCCEEDED` n’équivaut pas à approuvé. Un état `QUEUED`, `CANCEL_REQUESTED` ou `CANCELLED` serait une extension candidate à revoir avec R6, et n’est pas adopté par ce contrat.

### 5.2 Tâches longues

- Pour une tâche courte et bornée, réponse immédiate est possible seulement après définition d’un budget de délai/volume.
- Pour entraînement, évaluation, packaging ou autre tâche de durée inconnue/longue, le pattern proposé est : **soumission → reçu → lecture de statut → résultat final**. Le transport, la queue et le canal de notification restent non choisis.
- Le statut peut être éventuellement cohérent; le contrat doit distinguer « reçu », « planifié », « en cours », « terminal » et « inconnu ». Pas de nombre fictif ou de `0` lorsque la mesure manque.
- L’annulation est une demande best-effort et doit répondre si le travail est arrêté, déjà terminé, ou non interruptible; comportement final à harmoniser avec R6.

### 5.3 Idempotence et retries

- Toute commande mutatrice répétable reçoit une clé d’idempotence. À répétition de la même clé et du même contenu canonique, restituer la même opération/ressource plutôt que de créer un doublon.
- Même clé pour un contenu différent produit un conflit visible; aucune substitution silencieuse.
- L’idempotence empêche certaines duplications de soumission; elle ne garantit pas une exécution distribuée « exactly once ».
- En cas de timeout dont le résultat est inconnu, le client consulte l’opération par `requestRef`/clé avant de soumettre une nouvelle commande.
- Ne réessayer automatiquement que les erreurs transitoires explicitement marquées; backoff, jitter, nombre maximal d’essais et durée doivent être bornés par une policy qui n’est pas définie à R12.
- Un retry de worker est sûr seulement si les entrées et versions sont immuables, les effets secondaires évités ou dédupliqués et les mêmes permissions encore valides. Après expiration d’autorisation, le job devient `BLOCKED` plutôt que de réutiliser un privilège.

### 5.4 Concurrence et pagination

Les modifications sensibles peuvent exiger une précondition de version (`expectedVersion` logique) pour empêcher qu’une revue ou une mise à jour écrase une modification concurrente. `versionToken`/ETag n’est qu’une alternative de contrat; ni un mécanisme ni un stockage sont choisis. Les listes devraient être paginées avec cursor opaque, taille maximale serveur et tri stable; valeurs numériques de limites `UNKNOWN` jusqu’à décision.

## 6. Erreurs et comportement de reprise

Format logique d’erreur candidat : `code`, `safeMessage`, `retryable`, `correlationId`, `fieldIssues` allowlistées, `retryAfter` si justifié. Aucun stack trace, secret, chemin local, SQL, token, payload, valeur de label ou nom d’objet non visible ne doit être rendu.

| Code logique candidat | Interprétation | Retry/recours proposé |
|---|---|---|
| `INVALID_REQUEST` | Champ absent, type ou combinaison de champs invalide. | Corriger la demande; ne pas retenter sans changement. Erreur de champ limitée et expurgée. |
| `UNAUTHENTICATED` | Contexte d’identité valide manquant/expiré. | Renouveler selon le mécanisme approuvé; aucune identité précise n’est choisie. |
| `FORBIDDEN` | Acteur identifié mais action/scope non autorisés. | Pas de retry automatique; demander la bonne autorité, ne pas révéler quelle permission manque si cela expose des détails. |
| `NOT_FOUND_OR_NOT_VISIBLE` | Ressource absente ou non visible. | Réponse volontairement indifférenciée si nécessaire pour limiter l’énumération. |
| `POLICY_BLOCKED` | Une précondition, permission, classification ou décision requise manque. | Reprise après preuve/décision; pas de contournement par changement de rôle client. |
| `CONFLICT` / `PRECONDITION_FAILED` | Version, état ou transition incompatible. | Relire l’état, faire une nouvelle demande explicite; ne pas fusionner un changement sensible silencieusement. |
| `IDEMPOTENCY_CONFLICT` | Clé réutilisée pour un autre contenu. | Utiliser une nouvelle clé uniquement pour une nouvelle demande intentionnelle. |
| `LIMIT_REACHED` / `RATE_LIMITED` | Quota, concurrence, taille ou rythme atteint. | Retenter au-delà du délai indiqué seulement si autorisé; limites et `retryAfter` demeurent à définir. |
| `DEPENDENCY_UNAVAILABLE` | Une dépendance logique n’est pas disponible. | Retry borné si opération idempotente; état et corrélation traçables. Aucun système aval n’est présumé. |
| `TIMEOUT_OUTCOME_UNKNOWN` | La réponse n’est pas reçue et l’état de l’opération peut être inconnu. | Interroger d’abord le même `operationRef`/`idempotencyKey`; ne pas recréer aveuglément. |
| `CANCEL_TOO_LATE` | La tâche est terminale ou non interruptible. | Lire le statut final; aucun résultat n’est effacé. |
| `INTERNAL_ERROR` | Défaillance inattendue. | Référence de corrélation seulement; message sûr. Retry uniquement si le contrat la marque temporaire. |

Ces codes sont une proposition de vocabulaire, non des codes d’erreur existants. Mapping vers HTTP/gRPC/queues, détails légaux, journalisation, politique de retry et comportement de redaction restent réservés.

## 7. Limites, validation et sécurité du contrat

Aucune limite numérique n’est déduite du benchmark R11; les exemples de prix n’indiquent ni capacité ou quota ni SLA. Les plafonds à décider avant tout service sont : taille et nombre de références par requête; taille/type de fichiers si l’upload est choisi; longueur des filtres; cadence de lecture; requêtes par acteur/scope; concurrence/queue; durée d’un job; budget CPU/GPU/mémoire; storage, rétention et taille de réponse; fréquence et nombre de retries. Valeurs, rôle qui les fixe et comportement de dépassement sont `UNKNOWN`.

Avant toute réalisation future :

- vérifier identité et permission pour chaque opération/objet, scope, décision et accès binaire; refuser par défaut les actions non définies;
- normaliser et valider le contrat; limiter les types/formats et déduire la sémantique des référentiels côté service, pas du client;
- utiliser pagination et réponses bornées; empêcher l’énumération d’objets; secrets et tokens dans un gestionnaire externe approuvé, jamais dans logs/erreurs;
- auditer les commandes sensibles sans payload privé; garder corrélation, identité fiable, décision/portée, résultat et horodatage mesuré;
- appliquer les limites et timeouts avant de lire/transformer des données ou de lancer un worker;
- ne pas exposer de configuration d’intégration, de téléchargement direct, de fonction administrative ou de mode production sans exigence et owner approuvés.

## 8. Versionnement, compatibilité et intégrations

- Le contrat doit être versionné et documenter les règles d’ajout, retrait et dépréciation; une même version ne doit pas changer silencieusement le sens d’un champ ou état.
- Négociation/version de transport, encodage, pagination, format d’erreur, webhook/notification, SLA, authentification, signature et résilience restent des décisions futures.
- Les intégrations éventuelles (identity, contrôle de version/CI, tracking/registry, stockage, secrets, monitoring, build ou cible d’inférence) doivent être derrière des adaptateurs logiques distincts. Une intégration n’existe que lorsqu’un système exact, version/contrat, direction de données, permission/credential, owner et erreur de dépendance ont été confirmés.
- `IntegrationBinding` futur peut documenter nom logique, statut (`PROPOSED`, `APPROVED`, `DISABLED` comme candidats), scope, version de contrat et owner; aucun binding n’est créé ici. Aucun connecteur, service tiers ou dépôt n’est présumé actif.

## 9. Traçabilité, décisions ouvertes et suite

| Source documentaire / risque | Élément de contrat | Preuve ou arbitrage futur |
|---|---|---|
| R6 workflow et états (BPL-052/BPL-049) | Références versionnées, statuts séparés, reçus et revue humaine. | Valider l’alignement final et les transitions avec le propriétaire R6; aucun registre actif. |
| R3 `O-01/O-02/O-04` | Relier entrée/code/env/run/évaluation/artefact/décision; répéter avec contrôle; séparer la promotion. | Revoir les objectifs métier; aucun seuil ni cas d’usage spécifique n’est créé par R12. |
| R7 workflow et Q-001 | `CreateDeploymentIntent` uniquement; pas de commande de déploiement. | Owner, cible, environnement, exposition et autorisation à confirmer. |
| R9 frontière API/identité/worker/dépendances | AuthN/AuthZ, réponse sûre, minimisation, audit, limites et adaptateurs. | Revue du threat model avec acteurs/frontières réels avant implementation; R9 reste documentaire. |
| R11 et Q-047–Q-052 | Limites de capacité/coût/support non numériques et explicites. | Inventaire, budget, quotas, TCO, opérateur, domaine et SLA non connus; aucun prix devient quota. |
| RSK-064–RSK-068 | Ne pas confondre contrat logique, modèle hypothétique, intégration ni run réel. | Revue du scope et des décisions avant R13; pas d’ADR tant qu’aucun choix réel n’est fait. |

Questions ajoutées : Q-053–Q-058 (cas/portée, identité/rôles, systèmes/intégrations, NFR/limites, cycle d’état, versionnement/persistance). Elles s’ajoutent sans résoudre Q-001, Q-031–Q-033 ou Q-046–Q-052.

**Aucun ADR n’est créé.** Il n’existe pas de choix final entre transports, patterns de sync/async, modules, identité, formats, integrations, versionnage ou stockage; les options restent des alternatives.
