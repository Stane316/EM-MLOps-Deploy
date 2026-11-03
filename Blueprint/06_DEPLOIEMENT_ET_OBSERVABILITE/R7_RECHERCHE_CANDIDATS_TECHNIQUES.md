# R7 — Recherche technique publique et shortlist conditionnelle

**Date :** 28 octobre 2026  
**Statut :** recherche publique autorisée sous SRC-131/DEC-046; shortlist/recommandations initiales à valider par l’utilisateur. Aucune technologie n’est sélectionnée. Aucun dépôt cloné, dépendance installée, modèle chargé, code produit, service, endpoint, test, déploiement ou rollback réel n’a été exécuté.  
**Périmètre de cette note :** documentation officielle en lecture seule et preuves publiques de code/tests/releases. Cela identifie des exemples documentés, pas une ressource ou un service appartenant à EM Consulting.

## 1. Résultat exécutif

La recherche confirme qu’il existe des exemples publics concrets de bout en bout à examiner :

- **BentoML** documente une API locale, ses probes de santé, des tests unitaires/intégration/Cloud et, sur **BentoCloud**, les révisions, le trafic canary et le rollback.
- **KServe 0.21.0** est la piste publique la plus complète parmi les options Kubernetes examinées pour des canary RawDeployment : la release inclut le partage pondéré HTTPRoute (PR #5912), avec assertions de tests pour création/promotion/rollback. Le candidat n’est pertinent que si l’entreprise possède déjà un cluster Kubernetes compatible, Gateway API/HTTPRoute et les owners nécessaires.
- **MLflow** offre un serveur local testable avec `/invocations`, `/ping`, `/health` et `/version`, ainsi qu’un Model Registry à versions/alias. Un alias est un pointeur mutable : sa réaffectation n’est pas en soi la preuve d’un rollback du trafic d’un service déjà lancé.
- **FastAPI** permet de construire et tester un contrat HTTP léger; `TestClient` exerce l’application en mémoire, sans connexion TCP/socket réelle. FastAPI, seul, n’est ni un Model Registry ni un système de promotion/rollback.

**Recommandation : ne pas désigner de gagnant avant la confirmation de la plateforme disponible.** Si un Kubernetes d’entreprise avec Gateway API existe et est maintenu, examiner KServe **0.21.0 ou ultérieur épinglé et vérifié** en premier pour le rollback trafic canary. Si aucun cluster n’est disponible mais qu’un service managé externe est acceptable, comparer BentoML/BentoCloud en deuxième. Si MLflow existe déjà ou est adopté après le gate R6, évaluer son serveur local comme chemin de smoke test du modèle. FastAPI serait une couche d’API minimale seulement, avec le déploiement et le rollback confiés à une plateforme à confirmer.

Ces recommandations sont **conditionnelles**, non une sélection ni une décision d’architecture. Aucun endpoint de l’entreprise n’a été découvert ou interrogé.

## 2. Exemples publics techniques repérés

| Candidat | Prototype/service documenté | Endpoint et health-check documentés | Tests publiés | Promotion / rollback documentés | Ce que cela ne prouve pas |
|---|---|---|---|---|---|
| **BentoML** | `@bentoml.service` + `@bentoml.api`; `bentoml serve` lance un serveur local, par défaut sur `localhost:3000`. | Route d’API tirée du nom de méthode (ex. `/summarize`); `/livez`, `/readyz`, `/healthz`. | Exemple d’intégration : le test démarre le processus `bentoml serve`, appelle l’API avec un client HTTP, vérifie la réponse puis arrête le processus. La doc inclut aussi un exemple E2E créant et supprimant un déploiement Cloud. | BentoCloud documente les révisions, rollback d’une révision précédente et Canary Deployments avec pondération/routage. Les commandes de rollback visent BentoCloud. | Aucun de ces exemples n’a été exécuté ici. Un rollback Cloud documenté ne prouve pas que le même contrôle existe dans un déploiement auto-hébergé. Compte, région, accès, coûts, données, exposition et disponibilité de BentoCloud ne sont pas approuvés. |
| **MLflow** | `mlflow models serve` lance un serveur local, sous réserve d’un **MLflow Model** réellement construit/enregistré. | `POST /invocations`; `GET /ping`, `/health`, `/version`. La doc montre des requêtes locales de test. | La doc montre un appel de smoke test avec des données d’exemple; ce n’est pas un test exécuté par nous ni une preuve sur le modèle R5. | Le Model Registry documente les versions et alias mutables. Pour un serveur MLflow auto-hébergé, le Model Registry exige un backend store adossé à une base de données. Le basculement d’alias est une opération de registry, pas une preuve de changement atomique du trafic ou de rollback testé du serveur déjà actif. | Les deux JSON R5 connus (rapport et paramètres) ne démontrent pas l’existence d’un artefact modèle sérialisé prêt à servir. Aucun registre ou backend MLflow interne n’est confirmé. Un alias ne remplace ni un contrôleur de déploiement ni une restauration testée. |
| **KServe 0.21.0+** | `InferenceService` Kubernetes avec version stable et canary; `spec.canary` pour les variantes RawDeployment; règles HTTPRoute pondérées ajoutées dans v0.21 via PR #5912. | Le service reçoit une URL/route Kubernetes; le routage est lié à Gateway API/HTTPRoute et à la configuration du cluster. Les exemples utilisent `kubectl`. | La release v0.21 liste des tests E2E de cycle de vie canary; PR #5912 décrit des assertions create/promote/rollback et rapporte une vérification manuelle sur CRC. Ce sont les rapports du projet amont, non des tests relancés ici. | PR #5912 injecte des backendRefs pondérés et garde route/hostname stables à la promotion; la release v0.21 contient ce changement et un correctif ultérieur de readiness. Le rollback rapporté consiste à retirer/configurer la canary selon le manifeste. | L’environnement Kubernetes, Gateway API, permissions, stockage modèle, runtime, route et opérateurs sont inconnus ici. La documentation officielle v0.20 consultée comporte encore un passage « serverless seulement »; elle ne doit pas être appliquée à RawDeployment v0.21 sans vérifier la version et le chemin de déploiement exacts. |
| **FastAPI** | Framework Python pour construire des API; serveur Uvicorn et image conteneur documentés. | Routes HTTP définies par l’application; il faut définir explicitement les probes/health-checks utiles au service. | `TestClient` permet des assertions `pytest`, mais la documentation précise qu’il n’ouvre pas de connexion HTTP/socket réelle. | Pas de registry, canary, promotion ou rollback ML intégré; ces opérations relèvent d’un système externe à identifier. | Un test `TestClient` ne prouve pas le démarrage d’un processus, un endpoint écoutant sur le réseau, une image déployée ou une restauration. |

## 3. Vérification des sources KServe et limite de version

La documentation web KServe versionnée 0.20 sur la stratégie canary indique que `canaryTrafficPercent` est limité au mode Serverless/Knative. Parallèlement, le PR officiel KServe #5672, inclus dans v0.20, ajoute `spec.canary` pour créer des déploiements RawDeployment, mais son descriptif signale que le partage HTTPRoute n’était pas encore inclus dans ce changement. Le PR #5912 ajoute ensuite le partage des backendRefs HTTPRoute pour RawDeployment; la page de release officielle v0.21.0 répertorie #5912. Le PR #5912 décrit aussi des tests de routage et une vérification manuelle sur CRC.

**Conséquence :** ne pas copier un ancien YAML `canaryTrafficPercent` dans un RawDeployment ni supposer qu’un `spec.canary` crée à lui seul le routage attendu. Pour une évaluation future, vérifier le manifeste, la version KServe épinglée, le mode de déploiement, la Gateway API/HTTPRoute, le statut du canary et les poids effectifs. Aucun manifeste n’est appliqué ici.

Sources officielles : [canary v0.20](https://kserve.github.io/website/docs/model-serving/predictive-inference/rollout-strategies/canary), [PR #5672](https://github.com/kserve/kserve/pull/5672), [release v0.21.0](https://github.com/kserve/kserve/releases/tag/v0.21.0), [PR #5912](https://github.com/kserve/kserve/pull/5912), [CRD/API KServe](https://kserve.github.io/website/docs/reference/crd-api). Voir SRC-138–140 pour les dates et limites.

## 4. Évaluation conditionnelle

### Priorité A — KServe 0.21.0+, seulement si Kubernetes/Gateway API existe déjà

**Pourquoi le garder en tête :** parmi les sources consultées, c’est le chemin qui documente le plus directement des révisions canary, des poids de trafic, des routes stables et un rollback de canary sur la plateforme d’inférence. Le support RawDeployment HTTPRoute est confirmé dans la release v0.21, pas seulement inféré de la page v0.20.

**Coût/risque d’adoption :** élevé si aucun cluster n’existe déjà. Il faut confirmer version KServe et Kubernetes, Gateway API et contrôleur, type d’Ingress/HTTPRoute, stockage accessible, runtime compatible, IAM/secrets, quotas CPU/RAM, télémétrie et opérateurs. Aucune de ces conditions n’est confirmée. Ne pas installer un cluster juste pour valider cette préférence sans choix/autorisation distincts.

### Priorité B — BentoML, avec choix explicite du mode d’hébergement

**Pourquoi le garder en tête :** chemin pédagogique lisible de service local → test HTTP → health-checks → déploiement Cloud → révisions/canary/rollback.

**Dépendance à clarifier :** les commandes de rollback/canary documentées sont des fonctions BentoCloud. Les Services peuvent aussi être packagés en conteneurs pour d’autres environnements, mais l’opération de rollback y dépendra alors de l’orchestrateur retenu. L’acceptation d’un compte/fournisseur cloud, région, transfert de modèle/données, token, coûts et exposition n’est pas connue.

### Priorité C — MLflow Serving, si R6 établit une chaîne existante/adoptée

**Pourquoi le garder en tête :** format modèle standardisé, URI de version, endpoint d’inférence local et checks `/ping`/`/health`. Adapté à un smoke test isolé après validation du vrai artefact modèle et de sa signature d’entrée.

**Limite :** la capacité Serving ne prouve pas à elle seule la gouvernance de promotion/rollback. L’alias mutable peut orienter un chargement ultérieur vers une autre version; il faut définir si le serveur actif relit l’alias ou si une nouvelle révision/recréation est nécessaire, puis tester cette procédure dans la cible approuvée. Aucun artefact modèle ni backend store n’est confirmé ici.

### FastAPI — brique de prototype, pas solution R7 complète

**Pourquoi le garder en réserve :** une surface HTTP minimale et facile à tester en mémoire peut valider le contrat de requête/réponse, si l’artefact est chargeable et que le besoin est un wrapper léger.

**Limite :** c’est à l’équipe d’assembler la validation d’entrée, le chargement, la readiness, l’authentification, l’image, les logs, la promotion, le trafic canary, l’arrêt et le rollback via des composants d’exploitation distincts. Ne pas le présenter comme possédant des mécanismes de rollback natifs.

## 5. État des preuves et limites du mandat

- **Trouvé :** des prototypes, endpoints, services, tests et procédures de déploiement/rollback sont décrits publiquement par les mainteneurs (et, pour KServe #5912, des tests/validation manuelle sont rapportés dans le PR amont).
- **Non trouvé :** aucun endpoint, service ou environnement interne EM Consulting, aucune identité/owner, aucun cluster, registre, région, domaine, URL d’entreprise ou artefact modèle réel autorisé.
- **Non exécuté :** aucune commande de ces sources, clone, installation, build, test local, requête HTTP, lancement de serveur, test KServe, déploiement ou rollback. Les exemples `localhost`, `example.com`, chemins cloud, noms et sorties dans les sources restent des exemples publiés, pas nos résultats.
- **Blocage modèle :** les JSON R5 déjà contrôlés sont un rapport et des paramètres; ils ne prouvent pas une archive `MLmodel`, `pickle`, `joblib`, Bento ou autre artifact sérialisé et versionné prêt à servir. `result` reste `RAW_CODE_ONLY`, `-1`/`1` opaques; aucune interprétation métier n’est ajoutée.
- **Autorisation actuelle (DEC-046) :** recherche publique approfondie, comparaison et recommandation. Elle ne donne pas la cible, l’opérateur, le modèle, le réseau, les données, la fenêtre, les permissions d’accès ni la commande de rollback. Elle ne doit donc pas être lue comme un feu vert à un endpoint/service/déploiement réel.

## 6. Gate de décision proposé

Avant un prototype ou un test d’implémentation, demander à l’utilisateur/propriétaire compétent de confirmer dans le registre :

1. La piste retenue (KServe 0.21+, BentoML local/BentoCloud, MLflow, FastAPI + orchestrateur, ou autre) et la version épinglée; l’approbation reste à enregistrer.
2. Le type de première preuve : test en mémoire seulement, prototype local/offline sans réseau avec entrées synthétiques, endpoint non-production fermé, ou autre. Un choix ne vaut pas autorisation de production.
3. L’artefact exact autorisé et sa provenance/hash, plus le schéma/contrat d’entrée. En l’absence d’artefact, autoriser explicitement un stub synthétique et le marquer comme tel — pas de métrique ou résultat réel.
4. Si une cible réelle est envisagée : owner/acteur, environnement, compte via canal autorisé, identité et permissions, données, réseau/exposition, fenêtre, tests autorisés/interdits, critères d’arrêt et procédure de nettoyage. Ne pas transmettre de secret dans la conversation.
5. Avant toute opération touchant une cible : autorisation écrite bornée à la cible/version/durée/opération; pour un déploiement réel, accord de l’owner et plan d’arrêt/rollback distinct. Aucune étape vers production n’est implicite.

Les réponses aux questions Q-001, Q-031–Q-033, Q-041 et aux gates R6/R11 restent nécessaires. Jusqu’à validation, le seul état revendicable est **shortlist documentaire conditionnelle, aucun prototype/service/endpoint/test exécuté**.

## Addendum du 28-10-2026 — clarification d’infrastructure utilisateur

Après la recherche R7, l’utilisateur confirme qu’aucun des éléments d’infrastructure discutés dans la shortlist — Kubernetes/Gateway API, BentoCloud, registre/backend MLflow — n’est actuellement en place, et qu’aucun candidat n’est retenu (SRC-141). Cette déclaration ne constitue pas un inventaire indépendant de tout autre système et ne prouve pas qu’une cible, un owner ou un artefact de modèle existe. La shortlist reste documentaire et sans sélection; Q-041 reste ouverte pour toute décision future. Aucun test, installation, prototype ou accès cible ne s’en déduit.## 7. Références enregistrées

Les sources officielles consultées sont enregistrées sous SRC-131–SRC-140 dans [`REGISTRE_SOURCES.md`](../02_RECHERCHE_ET_SOURCES/REGISTRE_SOURCES.md). Les recommandations présentes sont des orientations de recherche, non une décision de composant ou d’architecture (DEC-046).