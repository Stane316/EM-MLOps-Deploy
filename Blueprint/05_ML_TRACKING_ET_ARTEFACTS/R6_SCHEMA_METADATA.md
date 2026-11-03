# Schéma de métadonnées — R6-A — EM MLOps Deploy

**Version de proposition :** 0.1.0 — 27 octobre 2026  
**Statut :** document de conception, non approuvé comme politique interne ; non implémenté et non testé.  
**Périmètre :** métadonnées d’une expérience, d’un candidat modèle ou d’un artefact — jamais les données d’observation elles-mêmes.

## 1. Principes de conception

1. **Identité et provenance séparées.** SHA-256, taille et type identifient un contenu binaire ; ils ne prouvent ni l’origine, ni la licence, ni la sûreté, ni l’autorisation d’usage, ni l’approbation.
2. **Statuts explicites.** `NOT_RUN`, `BLOCKED` et `SIMULATED` décrivent l’exécution ; ils ne sont pas des métriques ou des états d’approbation.
3. **Valeurs inconnues conservées comme inconnues.** Ne pas remplir un champ manquant par inférence ; utiliser `null`, un statut `UNKNOWN` ou l’absence du champ, selon la définition ci-dessous.
4. **Minimisation.** Ne pas enregistrer d’exemples de lignes, d’identifiants de personnes, de données d’entrée, de secrets, de chemins personnels, d’IP machine, de tokens ou d’URL signées.
5. **Références logiques.** Les liens vers sources, dépôts et artefacts sont des identifiants contrôlés et non des chemins locaux (`C:\Users\…`) ou des URI contenant des secrets.
6. **Séparation des permissions.** L’autorisation d’auditer une source n’est pas une autorisation de l’entraîner, de la copier dans un registre ou de la transmettre à un service.
7. **Évolutivité avec compatibilité.** Versionner le schéma ; ne pas changer silencieusement la signification d’un champ utilisé par un ancien enregistrement.

Le contrat machine-readable proposé est [R6_SCHEMA_METADATA.json](R6_SCHEMA_METADATA.json). Il définit les types, mais les règles conditionnelles ci-dessous restent obligatoires même si un validateur JSON Schema ne les exprime pas toutes.

## 2. Dictionnaire des champs

| Groupe / champ | Type | Requisité proposée | Définition / validation |
|---|---|---|---|
| `schema_version` | chaîne | Toujours | Version du contrat de métadonnées, indépendante de la version du modèle. |
| `record_id` | chaîne opaque | Toujours pour un enregistrement réel | Identifiant non signifiant ; ne pas y encoder nom de personne, machine, client ou donnée. Aucun ID de run n’est attribué par ce document. |
| `record_type` | enum | Toujours | `experiment`, `model_candidate`, `artifact` ou `review_event`. Un événement de revue n’est pas un run. |
| `lifecycle_state` | enum | Toujours | État de gouvernance proposé dans `REGISTRE_ETATS_R6.md`; aucune valeur `APPROVED_*` sans revue humaine documentée. |
| `run_status` | enum | Toujours pour une expérience/candidat | `NOT_RUN`, `RUNNING`, `SUCCEEDED`, `FAILED`, `BLOCKED` ou `SIMULATED`. Une simulation reste explicitement distincte d’un run réel. |
| `created_at_utc`, `updated_at_utc` | date-heure ISO 8601 UTC | Créé / mise à jour réelle | Heure effective, pas une date reconstituée ; `updated_at_utc` peut rester nul tant qu’il n’existe pas. |
| `purpose`, `owner_role` | texte court | Selon le type | Objet et rôle responsable (ex. « data owner »), sans nom personnel ou information confidentielle. |
| `source.source_ref` | référence (`SRC-…`, DOI ou identifiant approuvé) | Toujours pour artefact/expérience | Référence à une notice source ; ne pas confondre citation avec vérification indépendante. |
| `source.artifact` | objet | Toujours si une entrée pointe un fichier | Nom/version/format/taille/SHA-256 et ID logique ; pas de contenu brut ni de chemin privé. Toute transformation crée un nouvel artefact et un lien parent. |
| `source.authorization_ref`, `authorization_scope` | référence + texte contrôlé | Toujours | Décision d’accès et portée exacte : consultation, audit, entraînement, transfert, publication, etc. Conserver les permissions séparément. |
| `source.license_label` | texte ou nul | Si connu | Étiquette provenant d’une source identifiée ; ne vaut pas conclusion sur droits amont ou confidentialité. |
| `task.task_type`, `target_column` | texte/enum | Expérience/candidat | Tâche et champ cible réellement utilisé. |
| `task.target_mapping_status` | enum | Expérience/candidat | `UNKNOWN`, `VERIFIED_PRIMARY`, `RAW_CODE_ONLY` ou `NOT_APPLICABLE`. |
| `task.observed_target_codes` | liste de chaînes | Si observés | Codes bruts distincts ; n’y associer aucun sens métier sans source primaire liée à cette représentation/version. |
| `task.mapping_source_ref`, `semantic_classes`, `positive_class` | référence/liste/chaîne ou nul | Seulement si vérifié | Source primaire qui établit le mapping et libellés de classe ; absents/nuls si mapping inconnu ou si seuls les codes bruts sont utilisés. |
| `code.repository_ref`, `commit_sha`, `config_sha256` | référence logique / hash | Run exécuté | Dépôt ou export contrôlé, commit immuable et digest de configuration ; aucun token, remote privé ou URL d’authentification. |
| `environment.python_version`, `platform`, `dependency_lock_sha256` | chaîne/hash | Run exécuté | Versions exactes et empreinte du lockfile ; éviter identifiants uniques de poste. |
| `environment.container_digest`, `hardware_profile` | chaîne/nul | Si applicable | Digest image immutable et classe de matériel (CPU/GPU/RAM catégorisés), sans serial, hostname, adresse réseau ou chemin d’utilisateur. |
| `split.status`, `strategy`, `group_key`, `seed` | enum/texte/entier/nul | Run d’apprentissage/évaluation | État du split, méthode, clé de groupement et seed ; aucun ID de ligne ou vecteur n’est copié dans le manifeste. |
| `split.requested_ratios`, `actual_supports`, `assignment_manifest_sha256` | objet/liste/hash | Après split autorisé | Distinguer objectifs des valeurs calculées ; ne consigner les supports qu’après mesure réelle. L’empreinte du fichier d’affectation ne doit pas exposer ses lignes. |
| `preprocessing` | liste d’opérations versionnées | Si appliqué | Transformations, version, champs d’entrée schématiques et portée du fit ; tout transformateur appris doit être ajusté sur train uniquement. |
| `model.algorithm`, `framework`, `parameters_sha256` | texte/version/hash | Run entraîné | Décrire modèle/config sans inventer d’algorithme ou de paramètre avant run. Un digest peut protéger la confidentialité d’un fichier de paramètres, mais n’est pas une preuve de sûreté. |
| `model.artifact_ref`, `serialization_format` | ID logique/enum | Seulement si artefact créé | Référence de manifeste et format ; préciser le niveau de confiance avant tout chargement. |
| `evaluation.status`, `metrics` | enum/liste | Toujours ; métriques conditionnelles | `NOT_RUN`/`BLOCKED` implique aucune métrique. Une métrique sémantique exige un mapping vérifié ; sinon n’utiliser que des codes bruts explicitement autorisés et les étiqueter comme tels. |
| `lineage.parent_record_ids` | liste d’IDs | Si dérivé | Liens vers data, code, environnement, run, évaluation et artefact parents ; ne pas supposer la chaîne si elle n’est pas documentée. |
| `review` | objet | Avant approbation | Rôle du réviseur, décision, portée et motif ; jamais d’approbation automatique sur un seuil ou un score seul. |
| `retention` | objet | Avant stockage réel | Classe de données, règle de rétention/suppression et responsable ; politique interne à confirmer. |

## 3. Règles de validation conditionnelle

- Si `run_status` est `NOT_RUN` ou `BLOCKED`, aucune valeur de métrique, aucun artefact modèle ni identifiant de run ne doit être présent comme résultat réel.
- Si `target_mapping_status = UNKNOWN`, `semantic_classes` et `positive_class` restent nuls/absents ; aucun label `phishing` ou `légitime` ne peut être déduit de codes numériques.
- Si `target_mapping_status = RAW_CODE_ONLY`, les codes et métriques éventuelles doivent être présentés exclusivement sous leurs codes bruts et avec une autorisation de run séparée. Cela ne résout pas l’interprétation métier.
- Si aucun split n’a été créé, `split.status = NOT_CREATED` ; seed, supports et hash d’affectation sont nuls/absents. Ne pas simuler un split.
- `APPROVED_FOR_DEMO` et `APPROVED_FOR_PRODUCTION` requièrent des réviseurs, une portée et des preuves distinctes ; un statut d’outil, un alias, un hash ou un score ne vaut pas cette approbation.
- Les références de stockage visibles dans un export sont logiques ; la résolution vers des chemins privés ou des coffres secrets se fait hors du manifeste, sous contrôle d’accès.

## 4. État de référence R5 — pas un enregistrement de run

Le CSV UCI autorisé pour R5-B est décrit par le SHA-256 et la taille consignés dans l’audit R5 (`SRC-102`). Les codes observés de `result` sont `-1` et `1`, mais l’utilisateur indique ne pas disposer d’un document exact établissant leur codage. Dans un futur enregistrement, `target_mapping_status` devra donc rester `UNKNOWN` ou `RAW_CODE_ONLY` jusqu’à une décision/source appropriée. **Aucun record R6, run, modèle, split ou métrique n’est créé par cette fiche.**

## 5. Portée et limites

C’est un contrat candidat à revoir avec le propriétaire des données, l’IT/sécurité et le décideur métier. Aucune base de données, registre, stockage, compte, format d’export ou système interne n’a été inspecté ou adopté. Les politiques de rétention, rôles et classes de confidentialité restent `INCONNU` ; voir Q-031–Q-033. Le schéma ne constitue ni une garantie de reproductibilité parfaite, ni une autorisation de traitement, ni une preuve de conformité.
