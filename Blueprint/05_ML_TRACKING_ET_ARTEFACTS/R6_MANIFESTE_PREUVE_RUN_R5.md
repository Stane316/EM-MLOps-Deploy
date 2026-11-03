# Manifeste documentaire de preuve — run R5 assistant-side

**Version :** 1.1 — 28 octobre 2026  
**Statut :** `DOCUMENTARY ONLY` — fiche manuelle, non enregistrée dans MLflow, DVC ou un service. Un contrôle local non destructif de taille/SHA-256 a été autorisé séparément et a donné `MATCH` pour le rapport R5 et le JSON de paramètres seulement (`DEC-043`/`SRC-127–128`).  
**Portée :** run R5 assistant-side existant, documenté sous `SRC-117`; aucune nouvelle exécution.  
**Reprise documentaire :** `DEC-042` / `SRC-119`.

> **Limite essentielle :** les tailles et SHA-256 du CSV, du script et du preview restent repris des références antérieures et n’ont pas été recalculés. Seuls le rapport du run et le JSON de paramètres ont fait l’objet du contrôle séparé du 28-10-2026. Ce contrôle compare les octets aux valeurs déjà consignées; il ne constitue ni une attestation de provenance, ni une validation du contenu, ni un test de produit/outil ou un registre opérationnel.

## 1. Objet, méthode et limites

Cette fiche rassemble les références antérieures du run assistant-side autorisé sous `DEC-040` et consigne le contrôle ciblé autorisé ensuite par `DEC-043`. Elle n’altère aucun fichier R5, n’attribue aucun ID de run/registre R6 et ne déclare pas qu’un manifeste opérationnel existe.

Le 28-10-2026, seuls les octets des deux fichiers nommés ci-dessous — rapport R5 et JSON de paramètres — ont été lus en flux binaire pour compter leur taille et calculer SHA-256, puis comparés aux valeurs déjà consignées. Les deux résultats sont `MATCH` (SRC-127–128). Le CSV, le script, le preview et tout autre fichier R5 n’ont pas été ouverts ou hashés dans ce contrôle. Aucun JSON n’a été parsé, aucune valeur interprétée, aucun modèle chargé/désérialisé; aucun test de service/outil, installation, transfert ou ingestion n’a eu lieu.

La fiche ne démontre pas la provenance complète ou les droits amont, la sécurité, la reproductibilité indépendante, l’approbation des résultats, l’acceptation d’un modèle ou l’autorisation de publication. Une correspondance historique de SHA-256 ne prouve pas ces éléments.

## 2. Chaîne documentaire et fichiers référencés

Les chemins ci-dessous sont les chemins courants après la migration documentaire locale. Les anciennes localisations sont conservées dans `MANIFEST.md` et `R6_MATRICE_MIGRATION.csv`.

| Objet | Chemin courant | Taille déjà consignée | SHA-256 déjà consigné | Référence / rôle dans le run | État de vérification dans cette fiche |
|---|---|---:|---|---|---|
| CSV UCI exact, dataset 327 | [`13_DATASETS_ET_RESULTATS/R5_DATASET_UCI_327_API.csv`](../13_DATASETS_ET_RESULTATS/R5_DATASET_UCI_327_API.csv) | 800 200 octets | `35dd9aa6870643c292d68343d926869095292a7406d198305cae7435069b59c2` | `SRC-102` / `SRC-117`; seule entrée de données du scope assistant-side autorisé | Valeur reprise; non recalculée ici |
| Script d’évaluation raw-code-only v0.1.1 | [`12_SCRIPTS_ET_OUTILS/R5_SCRIPT_EVALUATION_RAW_CODE.py`](../12_SCRIPTS_ET_OUTILS/R5_SCRIPT_EVALUATION_RAW_CODE.py) | 28 972 octets | `6c58d5ea75f303432f32b762ffb06166953281e9848e8a97645e02c943b189f2` | `SRC-117`; code exécuté pour le run, sans modification du script | Valeur reprise; aucun rerun ni contrôle d’empreinte dans cette fiche |
| Preview de split seed12000 accepté | [`13_DATASETS_ET_RESULTATS/R5_RESULTATS_PREVIEW_SPLIT_ASSISTANT_SEED_12000.json`](../13_DATASETS_ET_RESULTATS/R5_RESULTATS_PREVIEW_SPLIT_ASSISTANT_SEED_12000.json) | 2 154 octets | `534c5ff618ff9db3a2cac28e343027e36f0a8b1373057e944283be4878fdaebd` | `SRC-114`/`SRC-115`, `DEC-039`/`SRC-117`; décrit le split accepté et ne représente pas à lui seul un run de modèle | Valeur reprise; non recalculée ici |
| Rapport du run assistant-side | [`13_DATASETS_ET_RESULTATS/R5_RESULTATS_RUN_ASSISTANT_20261028T001740Z.json`](../13_DATASETS_ET_RESULTATS/R5_RESULTATS_RUN_ASSISTANT_20261028T001740Z.json) | 10 397 octets | `201564be8e919a1e3d3c57a43c4924ceab4896108584dd11f02f05aec1eef812` | `SRC-117`; rapport existant du run autorisé par `DEC-040` | Contrôle local ciblé le 28-10 : taille et SHA-256 `MATCH` aux valeurs enregistrées (SRC-128); contenu non parsé |
| Paramètres numériques du modèle | [`13_DATASETS_ET_RESULTATS/R5_PARAMETRES_MODELE_ASSISTANT_20261028T001740Z.json`](../13_DATASETS_ET_RESULTATS/R5_PARAMETRES_MODELE_ASSISTANT_20261028T001740Z.json) | 4 399 octets | `09d282d81689314d590f5042c134a1cb9ef3c5d9feea5736874dbef65dbe9323` | `SRC-117`; paramètres numériques en JSON | Contrôle local ciblé le 28-10 : taille et SHA-256 `MATCH` aux valeurs enregistrées (SRC-128); JSON non parsé, modèle non chargé |

**Fichier de modèle sérialisé :** aucun artefact binaire ou package de modèle sérialisé n’est établi par ces références. Le JSON de paramètres est un document de paramètres numériques; il n’est pas une preuve de fichier `pickle`, de package portable, d’artefact d’inférence ou de modèle enregistré dans un registry. Aucun modèle n’a été chargé.

## 3. Exécution réellement documentée

- **Autorisation :** GO distinct de l’utilisateur pour le run assistant-side sous `DEC-040`, reçu sous `SRC-116`; limité au CSV UCI exact, au script v0.1.1, au preview seed12000 accepté et aux codes cibles bruts.
- **Opérateur / environnement :** exécution côté assistant, le 28-10-2026 à 00:17:40 UTC, dans l’environnement de conversation; pas sur le PC de l’utilisateur. Python 3.13.16 et NumPy 2.3.5 sont consignés sous `SRC-117`. L’OS, l’architecture, le matériel et un verrouillage complet de toutes les dépendances ne sont pas consignés ici.
- **État reporté :** `model_run_status=SUCCEEDED`; régression logistique L2, Newton/IRLS, convergence rapportée en 9 itérations; baseline majoritaire sur le code brut `1`.
- **Split / cible :** seed12000, groupement sur les 30 caractéristiques, accepté par l’utilisateur (`SRC-115`/`DEC-039`). Le sens métier de `result` demeure `UNKNOWN`; `-1` et `1` sont uniquement des codes opaques (`RAW_CODE_ONLY`).
- **Métriques telles que déjà rapportées, non recalculées ici :** test accuracy 0,945652; balanced accuracy raw-code 0,943892; log-loss 0,145559; matrice de confusion vraies-lignes/prédites-colonnes dans l’ordre `[-1, 1]` : `[[644, 46], [44, 922]]`. Validation : accuracy 0,920024; balanced accuracy 0,919120; log-loss 0,176025. Consulter le rapport pour supports et contexte complets.
- **Correction de provenance :** le rapport indique `assistant_side_run` tout en conservant et expliquant un champ historique du script qui codait `record_type=local_user_run`; le script et son hash n’ont pas été modifiés après le run (`SRC-117`).

Les métriques sont des résultats du run historique sur les codes bruts seulement. Elles ne démontrent ni performance de détection phishing/légitime, ni généralisation, ni aptitude à un usage réel ou de production.

## 4. Évaluation des preuves et gaps ouverts

| Domaine | Ce que la chaîne documentaire établit | Ce qu’elle n’établit pas / porte actuelle |
|---|---|---|
| Source | Identité déclarée du CSV UCI exact, taille/hash historiques, autorisation limitée et référence de provenance. | Droits/licence amont applicables à chaque usage, chaîne de provenance complète et autorisation de diffusion restent à revoir. |
| Code et environnement | Version v0.1.1, hash historique du script, versions Python/NumPy rapportées. | Commit immuable, lockfile/SBOM, image/digest d’environnement, OS/matériel complets, compatibilité indépendante ou reproduction par un tiers. |
| Run et métriques | Rapport JSON et statut/mesures transcrits sous `SRC-117`; l’utilisateur accepte les chiffres uniquement comme documentation `RAW_CODE_ONLY` (SRC-129/DEC-044); preview et run réel restent distingués. | Aucun identifiant de run R6, backend de tracking ou registre; mapping sémantique inconnu; revue documentaire limitée ≠ approbation du modèle. |
| Artefact | JSON de paramètres numériques, chemin/taille/hash historiques. | Aucun package/binaire de modèle, signature, artefact de déploiement ou modèle enregistré; aucun chargement/désérialisation. |
| Target | Utilisation strictement `RAW_CODE_ONLY`. | Mapping sémantique `-1`/`1` toujours `UNKNOWN`; ne pas inférer de labels métier. |
| Gouvernance/exploitation | Workflow et états candidats documentés dans les livrables R6. | Owners/approbateurs `Q-031`, stockage/IAM/backup/région `Q-032`, métadonnées/logs/rétention `Q-033` inconnus ou `BLOCKED/REVIEW REQUIRED`; aucun contrôle interne présumé. |

## 5. Résultat du contrôle local autorisé — 28 octobre 2026

**Autorisation :** confirmation utilisateur distincte sous `SRC-127`, enregistrée `DEC-043`.  
**Méthode :** Python standard library `hashlib`; lecture binaire en flux des deux chemins autorisés, comptage des octets et calcul SHA-256; comparaison exacte aux tailles/hashes déjà inscrits dans cette fiche. Aucun autre chemin R5 n’a été ouvert ou hashé. Aucun JSON parsé, aucune modification, installation ou appel de service.

| Fichier contrôlé | Taille mesurée = référence | SHA-256 mesuré = référence | Résultat |
|---|---:|---|---|
| `R5_RESULTATS_RUN_ASSISTANT_20261028T001740Z.json` | 10 397 = 10 397 octets | `201564be8e919a1e3d3c57a43c4924ceab4896108584dd11f02f05aec1eef812` = référence | **MATCH** |
| `R5_PARAMETRES_MODELE_ASSISTANT_20261028T001740Z.json` | 4 399 = 4 399 octets | `09d282d81689314d590f5042c134a1cb9ef3c5d9feea5736874dbef65dbe9323` = référence | **MATCH** |

Résultat consigné sous `SRC-128`. Le test démontre uniquement que les octets présents à ces deux chemins correspondent aux références de taille/SHA-256 antérieurement enregistrées au moment du contrôle. Il ne démontre pas la provenance, les droits, le sens du target, la sûreté ou l’approbation; il ne constitue pas un test du logiciel/format, un registre opérationnel ou une vérification globale de tous les artefacts R5.

## 6. Statut et limites restantes

- Cette fiche demeure un **index documentaire manuel**; le contrôle ciblé ne crée pas un manifeste R6 opérationnel, un ID de run/model, une attestation ou un enregistrement MLflow/DVC.
- Le contrôle est `MATCH` pour le rapport et le JSON de paramètres seulement. Le CSV, le script, le preview et les autres fichiers n’ont pas été vérifiés dans ce test; les empreintes qui les concernent restent des références antérieures.
- Aucun run R5 n’a été relancé; aucun modèle chargé/désérialisé, aucune installation, transmission vers un service/stockage distant, publication ou action opérationnelle R7 n’a été effectuée. La recherche publique read-only R7, autorisée séparément sous DEC-046, est documentée dans `../06_DEPLOIEMENT_ET_OBSERVABILITE/R7_RECHERCHE_CANDIDATS_TECHNIQUES.md`; elle n’a pas touché aux artefacts R5.
- Q-038 est résolue uniquement pour l’acceptation documentaire des chiffres `RAW_CODE_ONLY` (SRC-129/DEC-044); cela ne valide pas le mapping, les droits, la provenance ou le modèle. L’utilisateur autorise la préparation d’une recommandation de test, mais aucun outil, environnement ou périmètre précis n’est défini.
- R6 reste `IN PROGRESS`; R6-D est documentée et le contrôle limité de deux fichiers a passé, mais la traçabilité opérationnelle et les gates de gouvernance/droits ci-dessus empêchent de déclarer R6 `PASS`.

Références principales : `SRC-102`, `SRC-114` à `SRC-117`, `SRC-127`–`SRC-129`, `DEC-039`, `DEC-040`, `DEC-043`–`DEC-044`, `Q-021`, `Q-031` à `Q-033`, `Q-038`, `RSK-042`; voir aussi [`R6_BILAN_PHASE.md`](../14_RAPPORTS_ET_TRANSITIONS/R6_BILAN_PHASE.md) et [`R6_COMPARAISON_OUTILS_TRACKING.md`](R6_COMPARAISON_OUTILS_TRACKING.md).