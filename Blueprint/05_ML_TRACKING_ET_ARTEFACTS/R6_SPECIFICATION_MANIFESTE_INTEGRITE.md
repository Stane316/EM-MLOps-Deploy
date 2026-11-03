# Manifeste d’artefact et procédure d’intégrité — R6-B

**Statut :** spécification/procédure documentaire R6; aucun manifeste ou registre R6 technique/opérationnel créé, aucun outil testé et aucun artefact chargé/déplacé dans R6. Une fiche documentaire manuelle des références R5 existe désormais sous [`R6_MANIFESTE_PREUVE_RUN_R5.md`](R6_MANIFESTE_PREUVE_RUN_R5.md); elle n’implémente pas la présente procédure. Les JSON du run R5 assistant-side restent des preuves séparées (SRC-117).  
**Version proposée :** 0.1.0 — 27 octobre 2026.  
**Références :** [R6_SCHEMA_METADATA.md](R6_SCHEMA_METADATA.md), `SRC-102`, `SRC-107`, `SRC-109`.

## 1. Objet et frontières

Le manifeste relie un **artefact déterminé** à son identité binaire, sa source/parent, sa permission et son emplacement logique. Il ne doit pas contenir les observations, features ligne par ligne, labels individuels, credentials, secrets ou chemins personnels.

Une empreinte SHA-256 peut servir à comparer deux contenus binaires. **Elle ne prouve pas** : qui a produit le fichier, si la source est authentique, si l’usage est autorisé, si la licence couvre les droits amont, si le contenu est sûr/inoffensif, si l’artefact a été audité ou si un décideur l’a approuvé. Ces preuves et décisions doivent rester des références distinctes.

## 2. Contrat minimal proposé

| Champ | Type / règle | But |
|---|---|---|
| `manifest_schema_version` | version fixe | Permet d’interpréter le contrat qui décrit le manifeste. |
| `artifact_id` | identifiant opaque et stable | Référence logique, sans nom de personne, machine ou chemin local. |
| `artifact_type` | enum contrôlée | Ex. source dataset, code snapshot, configuration, environnement, modèle, rapport, split manifest. |
| `display_name` | texte court | Nom de fichier/document sans chemin personnel ni donnée d’observation. |
| `artifact_version` | chaîne ou version immuable | Version éditoriale ou numéro de version de registre ; ne pas inventer si inconnu. |
| `media_type` | type MIME ou `UNKNOWN` | Format déclaré, à comparer à l’extension et au contenu si inspection autorisée. |
| `size_bytes` | entier exact ou `UNKNOWN` | Taille binaire, non substituée par une taille arrondie de fiche. |
| `sha256` | 64 caractères hexadécimaux, ou `UNKNOWN` | Empreinte recalculée sur les octets exacts ; doit mentionner le moment et l’outil/méthode de calcul. |
| `source_ref` / `parent_artifact_ids` | SRC/DOI/référence de registre | Notice externe ou artefact parent ; chaîne de dérivation si connue. |
| `retrieved_or_created_at_utc` | horodatage UTC effectif | Date de récupération/création ; `UNKNOWN` si non consignée. |
| `authorization_ref` et `authorization_scope` | DEC/permission, périmètre exact | Distingue audit, entraînement, partage, transfert et publication. |
| `license_claim` | mention et source | Transcription de la licence déclarée, non validation juridique. |
| `storage_ref` | identifiant logique contrôlé | Résolution réelle côté stockage à accès contrôlé ; jamais une URL signée, un secret ou un chemin `HOME`. |
| `classification`, `owner_role`, `retention_ref` | valeur approuvée ou `UNKNOWN` | Catégorie, responsable et règle de conservation ; validation interne requise. |
| `integrity_check` | méthode, date, résultat observé | Distingue `NOT_RUN`, `MATCH`, `MISMATCH`, `NOT_APPLICABLE`. Un résultat `MATCH` ne signifie pas « provenance vérifiée ». |
| `signature_or_attestation_ref` | référence ou `NOT_PRESENT` | Option future pour une signature/attestation vérifiable ; ne pas prétendre qu’elle existe si non mise en place. |

Aucun schéma n’est rendu obligatoire aujourd’hui. Les champs et les enums sont une proposition à valider avant toute implémentation.

## 3. Procédure documentaire candidate (non exécutée en R6)

1. **Autoriser le transfert/traitement prévu.** Vérifier que la permission couvre la source exacte et le mouvement vers le stockage cible. En l’absence de permission, conserver seulement une référence textuelle publique déjà autorisée.
2. **Identifier l’artefact.** Consigner l’origine déclarée, le nom/version, le type, le propriétaire de la source, la licence revendiquée et le scope de permission. Séparer faits, hypothèses et inconnues.
3. **Calculer le digest sur les octets exacts** à l’entrée et relever la taille en octets. Utiliser une implémentation standard et documenter sa version/commande dans le journal de preuve ; ne pas publier de chemin de machine.
4. **Vérifier après copie/déplacement.** Recalculer le digest à la destination autorisée ; une différence devient `MISMATCH` et bloque l’usage jusqu’à explication.
5. **Créer un nouvel ID pour une transformation.** Conversion, nettoyage, suppression, encodage ou empaquetage produit un nouvel artefact, avec son propre digest et références de parent. Ne pas écraser le fichier source.
6. **Limiter l’accès et protéger le manifeste.** Le manifeste doit respecter la même classification et les mêmes contrôles que les métadonnées qu’il révèle ; ne pas inclure credentials, variables d’environnement secrètes, lignes de données ou URI signées.
7. **Séparer l’intégrité des autres portes.** Effectuer séparément les revues de provenance, droits/licences, confidentialité, sûreté, approbation et adéquation métier. Le hash ne remplace aucune d’elles.
8. **Fixer la rétention et la suppression.** Associer une règle et un owner approuvés, puis tracer la destruction des copies/caches lorsqu’elle est autorisée et requise.

### Ordre de vérification recommandé

`autorisation → source/version → digest entrée → inspection permise → digest après transfert → droits/confidentialité/sûreté → revue humaine`

La signature numérique peut aider à lier une identité de signataire au contenu signé, si la clé et la chaîne de confiance sont gérées. Une signature, comme un hash, ne prouve pas que le signataire avait les droits nécessaires ou que l’artefact est sûr.

## 4. Référence factuelle du fichier R5 déjà audité — pas un manifeste R6

Le dossier R5 enregistre que l’export UCI `data.csv` audité sous `DEC-029` faisait **800 200 octets**, SHA-256 `35dd9aa6870643c292d68343d926869095292a7406d198305cae7435069b59c2` (`SRC-102`). La permission couvrait téléchargement et audit structurel R5-B. La provenance par ligne, les droits amont, l’usage pour entraînement, publication ou transfert ne sont pas établis. **Cette référence récapitulative n’est pas une inscription dans un registre d’artefacts, pas un modèle/run, et n’élargit pas la permission R5-B.**

L’utilisateur indique ne pas disposer d’un document exact établissant le mapping de `result`; les codes restent bruts. Après acceptation du split seed12000 et GO DEC-040, un run R5 assistant-side a réussi (SRC-117) et a produit métriques ainsi que `run_report.json` et `model_parameters.json`. Le contrôle local distinct DEC-043/SRC-127–128 a recalculé taille/SHA-256 pour ces deux fichiers seulement et obtenu `MATCH`; aucun autre artefact R5 n’a été contrôlé. L’utilisateur accepte désormais les métriques déjà rapportées uniquement pour documentation `RAW_CODE_ONLY` (SRC-129/DEC-044), sans mapping métier ni approbation du modèle. Ces éléments restent hors registre ou manifeste R6 technique/opérationnel; la fiche manuelle `R6_MANIFESTE_PREUVE_RUN_R5.md` n’est pas un système de tracking. Aucun package de modèle prêt au déploiement, modèle promu ou hash de modèle enregistré dans un registre R6 n’est établi. Le JSON preview distinct demeure `NOT_RUN` pour l’entraînement qu’il décrit; il n’est pas un artefact de modèle.

## 5. Exclusions obligatoires proposées

- Exemples de lignes, valeurs de target par observation, identifiants d’URL/clients, données personnelles ou secrets.
- Chemins privés, nom d’utilisateur, hostname/serial machine, adresses internes, tokens, clés et URL présignée.
- « `sha256` prouve la provenance », « licence vérifiée », « sécurité confirmée » ou « approuvé » sur la seule base d’un digest.
- Artefact de modèle, scan ou signature fictifs ; aucun enregistrement de run inventé.
- Hash d’un dossier non normalisé sans convention de canonicalisation ; la procédure doit définir exactement quels octets sont couverts.

## 6. Critères d’acceptation pour une future implémentation

- Les entrées et champs requis sont versionnés et validés selon le schéma R6-A.
- Un second calcul indépendant ou une vérification de destination démontre l’identité binaire, sans confondre ce contrôle avec la provenance.
- Les permissions sont vérifiées pour la source **et** l’emplacement/transfert.
- Les manifestes sont protégés contre écrasement et accès non autorisé ; les secrets et chemins privés sont absents.
- Les changements, corrections, erreurs et suppressions sont traçables ; les règles de rétention/backup ont un owner.

**État R6-B :** spécification et procédure non exécutées. Aucun outil, stockage, manifeste opérationnel, signature, contrôle, test de restauration ou flux réel n’a été adopté ou testé. Voir Q-032–Q-033 et `SECURITE_EXPLOITATION_R6.md`.

## 7. Addendum — empreintes DVC et fiche documentaire R5 (28 octobre 2026)

La documentation officielle DVC revalidée indique que les fichiers `.dvc` suivent les données avec MD5 comme algorithme pris en charge pour le tracking courant; certaines sorties externes/remote utilisent ETag ou checksum spécialisé (SRC-124). Ces mécanismes ne remplacent pas le champ SHA-256 de cette spécification, ne constituent pas une signature et ne prouvent ni la provenance, ni les droits, ni une approbation. Si DVC était un jour choisi, cette distinction devrait rester explicite dans toute passerelle ou manifeste.

`R6_MANIFESTE_PREUVE_RUN_R5.md` est une fiche manuelle qui reprend les références/empreintes antérieures et consigne un contrôle ciblé autorisé séparément par `DEC-043`. Le rapport R5 et le JSON de paramètres ont chacun obtenu `MATCH` pour taille et SHA-256 le 28-10-2026 (SRC-128). Aucun hash n’a été calculé pour le CSV, le script ou le preview dans ce test. Il s’agit d’une vérification d’identité binaire limitée, non d’un test de produit/outil, d’une preuve de provenance ou d’un manifeste technique R6. Aucun fichier de modèle sérialisé ou enregistrement de modèle MLflow/DVC n’est établi.
