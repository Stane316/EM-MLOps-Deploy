# Comparaison des options de traçabilité et de registre — R6-D

**Statut :** comparaison documentaire ; aucun outil installé, exécuté, testé, acheté, configuré ou adopté.  
**Consultation initiale :** 27 octobre 2026. **Revalidation officielle :** 28 octobre 2026 (SRC-119–126).  
**Sources :** documentation officielle MLflow (SRC-107, SRC-120–122), DVC (SRC-108, SRC-123–126), OWASP (SRC-109) et shortlist documentaire R4 (SRC-081–095). Les releases, la documentation « latest » et les pages de dépôt sont des instantanés datés, non une garantie de compatibilité ou de support futur.

## 1. Question et méthode

Comparer des options pour relier source/version, code/environnement, exécution, artefact, revue et décision d’usage, **sans** les confondre avec une plateforme interne déjà approuvée.

- **Manifest + stockage contrôlé** : baseline minimale, sans produit supplémentaire ; le contrôle d’accès vient du stockage/procédé effectivement gouverné.
- **MLflow OSS** : candidat de tracking et de Model Registry déjà présent dans la shortlist R4, à réévaluer documentairement.
- **DVC OSS** : comparateur déjà dans le périmètre documentaire, pertinent pour versionner données/modèles et relier des changements au code via Git. La revalidation confirme aussi des fonctions de registre de modèles dans l’écosystème DVC Studio/GTO (versions et étapes de cycle de vie matérialisées par Git tags). Cela ne constitue pas, à lui seul, une décision d’approbation humaine. Aucun candidat supplémentaire n’est ajouté.

La comparaison initiale portait sur les pages officielles au 27-10-2026; les releases, dépôts, docs courantes, sécurité et CI ont été revalidés le 28-10-2026 (SRC-119–126). Aucun benchmark, audit de sécurité, essai de compatibilité, test de service ou calcul de coût interne n’a été fait. Les pages « latest » et les branches principales évoluent; les snapshots de CI ne valent pas une analyse de version publiée.

## 2. Comparaison synthétique

| Critère | Manifest versionné + stockage contrôlé | MLflow OSS | DVC OSS + écosystème Studio/GTO (comparateur existant) |
|---|---|---|---|
| **Ce que l’option apporte** | Structure explicite pour source, autorisation, taille/hash, versions, code, environnement, résultats et revue ; objets déposés dans un emplacement contrôlé choisi séparément. | API/UI Tracking pour runs, paramètres, métriques, temps et artifacts ; Model Registry avec lineage, versioning, tags, annotations et aliases. | Versioning Git des métadonnées et de petits pointeurs; fichiers data/modèle via cache/remotes; pipelines/expériences/métriques. DVC Studio expose un Model Registry utilisant les métadonnées `artifacts` de `dvc.yaml` et GTO/Git tags pour versions/étapes. |
| **Provenance / liens** | Lisibles et auditables par humains si les owners maintiennent la chaîne parent/source ; pas d’automatisation sans processus complémentaire. | Lien run–modèle et artifacts facilité par le service ; nécessite configuration et discipline des champs. | Git + métadonnées DVC relient versions de data/code/modèles; le registre Studio peut résoudre un artefact à une révision Git. Les blobs volumineux demandent un remote/stockage et des credentials configurés. |
| **États et approbations** | Peut formaliser l’état et la justification dans un log append-only ; les mécanismes de rôles, immutabilité et contrôles doivent être conçus/assurés par le stockage. | Versions/aliases/tags facilitent l’organisation ; aucune alias ou étape de l’outil ne constitue par elle-même une approbation métier. RBAC/auth sont optionnels/configurables et dépendent de la version. | DVC Studio/GTO peut versionner et affecter des étapes via Git tags; ces tags/étapes sont des métadonnées de cycle de vie, pas une preuve automatique qu’un owner habilité a approuvé le passage demo→production. Aucun processus/contrôle d’accès interne n’est établi. |
| **Artefacts / stockage** | Le fichier reste séparé du manifeste ; choix local ou hébergé à confirmer. La procédure de transfert/hash doit être définie. | Stores backend et artifacts distincts ; configuration locale par défaut, puis DB/stockage distant selon le déploiement. Cette complexité exige propriétaire, ACL, credentials, backups et architecture. | Fichiers de métadonnées dans Git, contenu de grande taille dans cache/remote. Les remotes peuvent être locaux, on-prem ou cloud et requièrent un choix de stockage/identité. |
| **Accès / sécurité** | Le document seul n’offre aucun contrôle d’accès ; hérite des ACL, sauvegardes, rétention, journaux et séparation du système de stockage. | La doc présente basic auth/RBAC configurable et sécurité du serveur ; configuration explicite nécessaire. Le service peut servir les artifacts avec des credentials communs : revoir qui accède réellement aux fichiers. | Le remote et Git ont des permissions et credentials propres ; un remote externe entraîne revue fournisseur, région, rétention et permission de transfert. Aucune permission n’est implicite. |
| **Charge opérationnelle** | Faible en logiciel, mais élevée en discipline manuelle : validations, conflits, append-only, rôles et suppression doivent être portés par le processus. | Moyenne à élevée : serveur éventuel, backend, artifact store, auth/RBAC, upgrade, sauvegarde, observabilité et owner. | Moyenne : Git, cache, configuration remote, credentials, GC/cleanup et flux de partage/pull/push à gouverner. |
| **Échelle / collaboration** | Adequate à un petit nombre d’artefacts et d’acteurs si l’emplacement est fiable ; risque d’édition concurrente et de faible requêtabilité. | Offre UI/API collaborative par tracking server ; demande un serveur/backend/artifact store et gestion d’accès. | Collaboration intégrée aux pratiques Git et stockage versionné ; peut s’insérer dans des pipelines/expériences et demander plusieurs services/outils. |
| **Risque de surdimensionnement ici** | Bas au départ, mais un manifest maison peut recréer un système de registry si les besoins se multiplient. | Risque de déployer une plateforme avant validation des owners, volumes, identité, backend et rétention. | Risque d’introduire cache/remotes/credentials alors qu’aucune destination ou transfert n’est autorisé/choisi. |
| **Fit documentaire au besoin R6** | Bon socle conceptuel pour définir le contrat avant de choisir un outil. | Candidat si besoin confirmé de recherche de runs, collaboration, lineage et UI/API de registry. | Option complémentaire si le problème prioritaire devient versionner de grands fichiers data/modèles avec leur code et reproduire des pipelines. |
| **Adoption actuelle** | **Aucune** ; format et emplacement non validés. | **Aucune** ; shortlist conditionnelle R4, docs reconsultées seulement. | **Aucune** ; comparateur documentaire existant, toujours non sélectionné. |

## 3. Faits documentés et limites

### MLflow OSS

La documentation MLflow décrit le Tracking comme API/UI pour enregistrer des paramètres, versions de code, métriques et fichiers d’artefact ; la documentation du Model Registry décrit versions, lineage, tags, annotations et aliases (SRC-107). Le serveur peut utiliser des stores backend/artifacts distincts ; les valeurs locales constituent une configuration initiale, pas une politique de stockage recommandée pour une équipe. Authentification et permissions doivent être configurées, et la version précise doit être vérifiée au moment de l’usage.

**Limites :** documentation éditeur ; aucun service évalué. Elle n’établit pas la compatibilité avec l’IT EM, l’emplacement des fichiers, la région, la rétention, la sécurité, le budget, la disponibilité des administrateurs ou les autorisations internes. Un serveur accessible n’équivaut pas à un registre approuvé.

### DVC OSS

Les docs DVC présentent le suivi de versions data/modèles via métadonnées Git, les contenus volumineux dans cache/stockage distant, les pipelines/expériences, ainsi que des capacités de Model Registry dans DVC Studio/GTO (SRC-108, précisé par SRC-124). C’est pertinent si les besoins de versioning de fichiers/pipelines ou de cycle de vie Git-native sont confirmés.

**Limites :** registry Studio, remote/local, configuration, credentials et transfert sont des décisions distinctes. Les docs ne prouvent pas une gouvernance humaine, des rôles internes, une autorisation d’usage ou une approbation métier; un Git tag/stage n’en tient pas lieu. Le partage automatique peut exiger Git remote, DVC remote et DVC Studio.

### Manifest + stockage contrôlé

Il s’agit d’un pattern de conception, pas d’un logiciel ou d’une assurance. Un document correct sans ACL, backup, restauration, rétention, journal et owner n’offre pas de contrôle opérationnel. Un stockage « contrôlé » doit être identifié et prouvé ; aucun emplacement n’est connu dans le projet.

## 4. Orientation recommandée — non approuvée

**Recommandation de conception pour un futur MVP mono-projet :** conserver le manifeste versionné et un emplacement explicitement autorisé comme socle minimal de traçabilité ; ne considérer MLflow OSS que si le besoin de recherche collaborative/lineage/registry justifie son backend et son exploitation ; conserver DVC comme option si le versioning Git-native de fichiers/pipelines ou le Model Registry via Studio/GTO répond à un besoin établi et si les dépendances de partage/stockage sont acceptables. Un registre humain et une chaîne d’approbation demeurent nécessaires quelle que soit l’option.

Cette recommandation n’autorise ni une stack, ni un stockage particulier, ni un transfert, ni l’installation, ni un test. Le directeur/IT/propriétaire des données doit confirmer besoins, architecture, owners, permissions, régions, rétention, coût total et security gates avant une sélection.

## 5. Décisions nécessaires avant un éventuel test/adoption

- Propriétaire et rôles de création, revue, approbation, révocation ; distinction `APPROVED_FOR_DEMO` / `APPROVED_FOR_PRODUCTION` (Q-031).
- Emplacement, backend, identité/service accounts, chiffrement, sauvegardes, restauration, région et accès (Q-032).
- Classification des champs, logging, rétention/suppression et procédure d’audit (Q-033).
- Définition des preuves d’un run R5 ; mapping sémantique de `result` reste inconnu. Un run R5 assistant-side raw-code-only est réel et réussi sous DEC-040/SRC-117; l’utilisateur accepte les chiffres rapportés uniquement pour documentation `RAW_CODE_ONLY` (SRC-129/DEC-044). R5 n’est pas close en raison des autres gates, et aucun run n’a été enregistré/stocké dans un outil MLOps R6.
- Décision formelle de stack après inventaire interne ; version/release compatible à revalider.

**R6-D :** comparaison documentaire livrée ; aucune option adoptée/essayée. **R6-D ne commence pas l’installation** ; l’autorisation reste documentaire seulement.

## 6. Addendum — revalidation officielle et critères R6 (28 octobre 2026)

Cette mise à jour complète les sources SRC-107/108 et corrige les limites de la comparaison initiale, sans modifier les artefacts R5 ni créer un service. Consultation Web/GitHub en lecture seule; aucun dépôt cloné, paquet installé, binaire téléchargé, outil lancé ou avis de vulnérabilité exhaustivement recherché.

### Versions, dépôt, licence, tests et sécurité publiés

| Sujet | MLflow | DVC | Limite d’interprétation |
|---|---|---|---|
| Release affichée comme la plus récente consultée | **3.17.2**, datée du 21-10-2026 (SRC-120). | **3.67.1**, datée du 31-03-2026 (SRC-123). Le dépôt canonique est maintenant `treeverse/dvc`; le lien historique `iterative/dvc` mène au projet sous la gouvernance lakeFS/Treeverse (SRC-125–126). | Ce sont des instantanés des pages releases au 28-10-2026; ne pas les confondre avec une version testée dans l’environnement projet. |
| Licence du dépôt | Apache-2.0 (SRC-122). | Apache-2.0 (SRC-125). | La licence du dépôt ne constitue pas un inventaire des licences transitives, ni une validation des droits relatifs aux données/artifacts. |
| Security disclosure | Une politique publique de divulgation coordonnée est publiée; le dépôt indique un processus de signalement et une politique de versions supportées (SRC-122). | La page GitHub consultée ne détecte pas de `SECURITY.md` ni de politique de sécurité publiée; elle n’affichait pas d’avis publiés (SRC-125). | « Aucun avis affiché »/« pas de fichier détecté » ne signifie pas absence de vulnérabilité ou de processus hors page; pas d’audit/CVE exhaustif effectué. |
| Tests / CI | Les consignes de contribution préconisent `pytest`; la page Actions montrait une activité de workflows le 28-10, notamment des checks Python/UI/plateformes. Aucun décompte complet des succès/échecs n’a été établi (SRC-122). | Les docs contribution et `pyproject.toml` indiquent une suite basée sur `pytest` et des dépendances de test. Le run planifié public #18190 du 28-10 a échoué globalement; annotations visibles : jobs de lint Ubuntu/macOS/Windows en échec (`exit 1`). Les logs détaillés exigent une connexion; l’état de la matrice de tests et la cause racine ne sont pas établis (SRC-125). | Le run DVC porte sur la branche principale/commit `56e5982`, pas une exécution de la release 3.67.1. Ne pas présenter cet échec de lint comme preuve d’un défaut de la release ni comme un résultat de test complet. Suivi requis avant toute éventuelle sélection (Q-040). |

### Capacités et formats pertinents

- **MLflow :** Tracking relie runs, paramètres, métriques, code/version déclarée et artifacts; le Model Registry offre versions/lineage/annotations/aliases. Les métadonnées du backend et les fichiers de l’artifact store sont distincts; un Model Registry en production requiert un backend de base de données. Une valeur locale par défaut n’est ni une politique ni un stockage interne approuvé (SRC-121).
- **Sécurité MLflow :** la documentation courante présente RBAC depuis 3.13; les permissions explicites `DENY` et les niveaux de permission par sous-ressource depuis 3.17. Basic Auth est une option à activer explicitement, avec secret CSRF et mot de passe initial administrateur à définir (aucun mot de passe par défaut; minimum documenté de 12 caractères); le middleware réseau (Host/DNS rebinding, CORS, framing) est décrit depuis 3.5 pour le serveur FastAPI/Uvicorn par défaut. Rien ne prouve que ces mesures seraient activées/configurées dans un futur déploiement; la configuration et l’identité restent à valider (SRC-121).
- **Formats MLflow :** les docs présentent des options « pickle-free » comme expérimentales/évolutives; l’intégration scikit-learn avec `skops` demande une revue des types de confiance. Cela n’établit aucun format compatible/validé pour le modèle R5 et aucun modèle n’a été chargé ou testé (SRC-121).
- **DVC et formats/registre :** les fichiers `.dvc`, `dvc.yaml` et `dvc.lock` sont des fichiers YAML; `dvc.yaml` peut déclarer pipelines, paramètres, métriques, plots et `artifacts`. Les fichiers de paramètres documentés incluent YAML, JSON, TOML et Python; métriques/plots utilisent des fichiers structurés. Les artefacts de type `model` sont exposés par le Model Registry de DVC Studio; les versions/étapes du cycle de vie sont représentées avec Git tags/GTO. Ceci corrige la formulation initiale de la section 3 : DVC ne se limite pas à un simple versioning de blobs, mais son registre Studio/GTO n’est pas, par lui-même, un processus d’approbation organisationnelle (SRC-124).
- **DVC — échanges et stockage :** les expériences restent par défaut à l’endroit où elles ont été exécutées et ne sont pas poussées automatiquement. Le partage automatique exige un remote Git, un remote DVC pour les gros artifacts et un projet DVC Studio; `dvc studio login` établit le partage/jeton. DVC ne fournit ni ne choisit un stockage unique : droits, credentials, région, rétention et transferts restent des décisions séparées (SRC-124). Aucun partage ou remote n’a été utilisé.
- **DVC — empreintes :** les fichiers `.dvc` utilisent MD5 comme algorithme de hash pris en charge pour le tracking local usuel; certains outputs externes/remote ont ETag ou checksum spécifique. Ce mécanisme DVC n’est pas une empreinte SHA-256 attestée ni une signature et ne remplace pas l’exigence SHA-256 du projet (SRC-124).
- **R5 :** le rapport et le JSON de paramètres existants documentent un run assistant-side réel et ses paramètres numériques; ils n’établissent ni un package de modèle sérialisé, ni un modèle binaire à déployer, ni un record MLflow/DVC. `RAW_CODE_ONLY` reste obligatoire et `target_mapping_status=UNKNOWN`; aucun mapping de `-1`/`1` n’est inféré.

### Évaluation des critères de sortie R6 face aux preuves actuelles

| Critère R6 | Preuve disponible | Écart / état actuel |
|---|---|---|
| Source/version/permission | CSV exact, référence utilisateur et SHA-256 déjà consignés dans SRC-102/SRC-117 et QA antérieure. | Provenance/droits amont et licence applicables au run restent à revue; le hash ne les établit pas. **PARTIEL / REVIEW REQUIRED.** |
| Code et environnement reproductibles | Script v0.1.1 et son SHA-256, Python 3.13.16, NumPy 2.3.5 consignés. | Pas de commit immuable, lockfile/SBOM complet, digest d’environnement, OS/matériel complet ou preuve de reproductibilité indépendante. **PARTIEL.** |
| Run et évaluation liés | Rapport JSON identifie l’exécution du 28-10-2026 00:17:40 UTC, split seed12000 accepté, métriques/supports raw-code-only; revue utilisateur acceptée pour documentation seulement (Q-038/SRC-129/DEC-044). | Aucun ID de tracking/registry R6; le mapping sémantique reste inconnu et aucun claim métier n’est autorisé. **PARTIEL — traçabilité R6/target sémantique non établis.** |
| Artefact et intégrité | JSON de paramètres numériques et références/hashes sous SRC-117; rapport et paramètres contrôlés localement `MATCH` aux tailles/SHA-256 antérieurs (DEC-043/SRC-128). | Contrôle limité à ces deux fichiers; les autres artefacts ne sont pas vérifiés par ce test. Aucun package, modèle sérialisé, signature ou registry. **IDENTITÉ BINAIRE `MATCH`; traçabilité opérationnelle non démontrée.** |
| Revue et approbation d’usage | Modèle d’états R6 proposé; séparation approbation démo/production documentée. | Owners/approbateurs non confirmés (Q-031); aucune décision humaine ou statut d’approbation n’est créé. **BLOCKED / REVIEW REQUIRED.** |
| Stockage, IAM, logs et rétention | Exigences candidates R6-F. | Aucun backend ou système interne vérifié; Q-032/Q-033 restent ouvertes. **BLOCKED / UNKNOWN.** |

### Conclusion opérationnelle de l’addendum

Les sources officielles revalidées donnent une comparaison plus précise, mais ne modifient pas le statut R6 : **R6-D — recherche documentaire : COMPLETE; R6 global : `IN PROGRESS`**. La fiche documentaire référence les preuves R5 déjà enregistrées; le contrôle de taille/SHA-256 du rapport et du JSON paramètres a obtenu `MATCH` (DEC-043/SRC-127–128). Ce contrôle limité ne constitue ni un registre opérationnel, ni un test d’outil/produit, ni une preuve de provenance ou d’approbation. Q-038 est résolue uniquement pour la revue documentaire `RAW_CODE_ONLY`; Q-031–033, droits/provenance amont et la traçabilité opérationnelle restent `BLOCKED/REVIEW REQUIRED` ou `UNKNOWN`. Q-040 reste une diligence si DVC demeure candidat. L’utilisateur autorisait la préparation d’une recommandation de test R6, mais aucun outil/environnement/périmètre n’était défini; aucun test précis, installation, transfert, stockage distant, rerun ou chargement de modèle n’a eu lieu dans cette reprise. La recherche publique R7 a été autorisée plus tard par DEC-046 et est documentée séparément; aucune opération d’implémentation R7 n’est exécutée.
