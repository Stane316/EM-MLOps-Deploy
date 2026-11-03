# Bilan R6 — Tracking, artefacts, registre et provenance — EM MLOps Deploy

**Mis à jour :** 28 octobre 2026  
**Statut actuel :** R6-A à R6-F sont traitées au niveau documentaire; les sources MLflow/DVC ont été revalidées le 28-10 sous DEC-042/SRC-119–126. Une fiche documentaire manuelle de références R5 existe. Le contrôle local non destructif taille/SHA-256 du rapport R5 et du JSON paramètres a été autorisé séparément et a obtenu `MATCH` (DEC-043/SRC-127–128); aucun autre fichier R5 n’a été testé. Aucune implémentation, installation, adoption ou configuration d’outil. La migration documentaire locale vers `Blueprint/` (DEC-041/SRC-118) ne clôt pas R6. État R6 : `IN PROGRESS`.  
**Limite R5 à conserver :** le mapping sémantique du CSV UCI reste inconnu; `result` est `-1`/`1` sans sens métier. Les previews assistant-side et PC rapporté seed12000 concordent; split accepté (SRC-114/115, DEC-039). Après GO distinct DEC-040, le run R5-D/E a réussi côté assistant (SRC-117); l’utilisateur accepte les métriques brutes uniquement pour documentation `RAW_CODE_ONLY` (SRC-129/DEC-044). Cela n’établit ni performance phishing/légitime ni approbation du modèle. L’essai PC antérieur a été bloqué par un chemin JSON invalide; aucun run sur le PC. R6 ne s’étend qu’à la recherche et la documentation selon DEC-042; le run R5 séparé relève de DEC-040.

## 1. Portée et garde-fous

Le travail R6 s’est limité à schémas, procédures, comparaison documentaire, workflow proposé, contrôles candidats et revalidation publique officielle MLflow/DVC (SRC-119–126). Cette recherche de composants n’a pas recherché de source de mapping du target ni d’autre donnée R5. Aucun run fictif, statut d’approbation ou résultat n’a été inventé. Aucun outil MLOps ou environnement dédié n’a été installé, testé ou adopté. Aucun système interne n’a été consulté; aucun contrôle interne n’est présenté comme existant. Un run R5 distinct, explicitement autorisé par DEC-040, a été réalisé auparavant dans l’environnement assistant-side et est documenté sous SRC-117.

L’autorisation R6 documentaire (DEC-034) n’inclut pas d’entraînement, machine/code/dépendances, création de compte, transfert cloud, accès à un dépôt, déploiement ou approbation de production. Le run assistant-side R5 autorisé ensuite est strictement limité au CSV UCI exact, codes bruts et seed12000; aucune installation, PC, cloud ou publication.

## 2. État des lots

| Lot | Livrable / résultat documentaire | Statut / limite |
|---|---|---|
| **R6-A — métadonnées** | [R6_SCHEMA_METADATA.md](../05_ML_TRACKING_ET_ARTEFACTS/R6_SCHEMA_METADATA.md) et [R6_SCHEMA_METADATA.json](../05_ML_TRACKING_ET_ARTEFACTS/R6_SCHEMA_METADATA.json) définissent les champs source/version/hash, tâche/target, code, environnement, split, preprocessing, modèle, évaluation, lineage, revue et rétention. | **Proposition 0.1.0** ; non approuvée comme policy et non implémentée. `UNKNOWN`/`NOT_RUN` explicitement différenciés ; pas d’exemple/run fictif. JSON vérifié syntaxiquement par la bibliothèque standard seulement, sans validateur de schéma externe. |
| **R6-B — manifeste / intégrité** | [R6_SPECIFICATION_MANIFESTE_INTEGRITE.md](../05_ML_TRACKING_ET_ARTEFACTS/R6_SPECIFICATION_MANIFESTE_INTEGRITE.md) propose champs, procédure d’entrée/re-hash, chaîne parentale et limites du SHA-256. | **Spécification documentaire, non opérationnelle**; aucun registre/manifest technique R6, signature ou transfert. La fiche [`R6_MANIFESTE_PREUVE_RUN_R5.md`](../05_ML_TRACKING_ET_ARTEFACTS/R6_MANIFESTE_PREUVE_RUN_R5.md) référence les hashes historiques; le rapport et le JSON paramètres ont passé un contrôle local limité taille/SHA-256 (`MATCH`, DEC-043/SRC-128). Aucun autre fichier R5 vérifié. Aucun artefact package/modèle promu ou enregistré. Un hash ne prouve ni provenance, licence, sûreté ou autorisation. |
| **R6-C — états du registre** | [R6_MODELE_ETATS_CYCLE_VIE.md](../05_ML_TRACKING_ET_ARTEFACTS/R6_MODELE_ETATS_CYCLE_VIE.md) sépare cycle de vie, exécution et autorisation ; définit états, transitions et portes humaines. | **Modèle candidat, non activé** ; aucun ID modèle/run, statut de registre ou transition réelle. Autorités/owners internes inconnus (Q-031). |
| **R6-D — options outils** | [R6_COMPARAISON_OUTILS_TRACKING.md](../05_ML_TRACKING_ET_ARTEFACTS/R6_COMPARAISON_OUTILS_TRACKING.md) compare manifest + stockage contrôlé, MLflow OSS et DVC (comparateur documentaire existant, avec Studio/GTO pour des capacités registry). | **Recommandation conditionnelle uniquement** : manifeste comme socle conceptuel ; MLflow si besoin collaboratif validé ; DVC si versioning Git-native, pipeline ou Model Registry Studio/GTO répond à un besoin établi. Sources releases/licences/sécurité/tests/CI/formats revalidées le 28-10 (SRC-120–126); Q-040 garde ouvert le statut de l’échec CI DVC. Aucun outil sélectionné, installé ou testé. |
| **R6-E — workflow** | [R6_WORKFLOW_TRACKING_ARTEFACTS.md](../05_ML_TRACKING_ET_ARTEFACTS/R6_WORKFLOW_TRACKING_ARTEFACTS.md) relie autorisation, source, code/env, run, évaluation, artefact, revue et rétention avec branches `BLOCKED/NOT_RUN`. | **Processus documentaire seulement**; aucun système R6 ni run R6 n’a été exécuté. Le run R5 assistant-side distinct est réel (SRC-117); métriques acceptées pour documentation `RAW_CODE_ONLY` uniquement (SRC-129/DEC-044); le mapping sémantique reste inconnu. |
| **R6-F — sécurité/exploitation** | [R6_SECURITE_EXPLOITATION.md](../07_CYBERSECURITE_ET_SUPPLY_CHAIN/R6_SECURITE_EXPLOITATION.md) documente least privilege, séparation, stockage, secrets, logs, formats, rétention, backup/restore, incident et preuves à obtenir. | **Contrôles candidats** ; aucun test, audit ou constat interne. Risques `RSK-041–045` et `RSK-050` suivis ; questions opérationnelles `Q-031–033` ouvertes. |

## 3. Décisions de conception provisoires

- Tout enregistrement futur doit séparer `lifecycle_state`, `run_status` et `authorization_scope`.
- Les valeurs inconnues restent `UNKNOWN`/`null` ; ne pas transformer l’absence de source R5 en mapping par convention.
- Les manifestes privilégient ID logique, taille/type/hash et références ; aucun chemin personnel, secret, URL signée ou ligne de données.
- Les changements de données/code/config/environnement/modèle créent une version liée à ses parents ; l’empreinte seule ne prouve pas la provenance.
- Les états `APPROVED_FOR_DEMO` et `APPROVED_FOR_PRODUCTION` exigent des réviseurs, une portée et des décisions distinctes ; un alias/tag/score n’est pas une approbation.
- DVC est un comparateur de versioning Git-native et de Model Registry via DVC Studio/GTO; ses Git tags/étapes ne constituent pas, par eux-mêmes, une approbation organisationnelle. L’option de stockage/Studio n’est pas choisie.

Ces éléments sont des **recommandations R6** non approuvées par le directeur ou des owners internes.

## 4. État factuel / hypothèses / inconnues

- **Faits de cette phase :** utilisateur a explicitement lancé R6-A–F documentaire (DEC-034), puis autorisé les recherches officielles R6 restantes seulement (DEC-042/SRC-119); il indique ne pas disposer d’un document exact pour le mapping de `result` (SRC-106). Sources initiales MLflow/DVC/OWASP/Python : SRC-107–110; revalidation releases/licences/sécurité/tests/CI/formats MLflow/DVC : SRC-120–126.
- **Fait R5 hérité :** CSV UCI audité pour R5-B ; hash/taille SRC-102. Previews assistant-side et PC rapporté seed12000 concordent; split accepté; le run assistant-side R5 autorisé sous DEC-040 a réussi (SRC-117), avec métriques raw-code-only. L’essai PC antérieur a été bloqué par le chemin JSON invalide (SRC-114); aucun run PC par l’assistant.
- **Recommandations :** contrat de métadonnées minimal, manifeste, gates humaines, contrôles candidats et shortlist conditionnelle manifest/MLflow/DVC.
- **Hypothèses :** rôle de data owner, réviseur sécurité, mainteneur registry ou opérateur ne sont pas confirmés.
- **Inconnues internes :** Q-031 (rôles/autorité), Q-032 (emplacement/stockage/IAM/backup), Q-033 (classification/champs/logs/rétention). Les pages publiques ne prouvent pas des capacités internes.

## 5. Livrables et registres synchronisés

- R6-A : [R6_SCHEMA_METADATA.md](../05_ML_TRACKING_ET_ARTEFACTS/R6_SCHEMA_METADATA.md), [R6_SCHEMA_METADATA.json](../05_ML_TRACKING_ET_ARTEFACTS/R6_SCHEMA_METADATA.json)
- R6-B : [R6_SPECIFICATION_MANIFESTE_INTEGRITE.md](../05_ML_TRACKING_ET_ARTEFACTS/R6_SPECIFICATION_MANIFESTE_INTEGRITE.md), [R6_MANIFESTE_PREUVE_RUN_R5.md](../05_ML_TRACKING_ET_ARTEFACTS/R6_MANIFESTE_PREUVE_RUN_R5.md) — fiche documentaire des références existantes, non manifest technique/test.
- R6-C : [R6_MODELE_ETATS_CYCLE_VIE.md](../05_ML_TRACKING_ET_ARTEFACTS/R6_MODELE_ETATS_CYCLE_VIE.md)
- R6-D : [R6_COMPARAISON_OUTILS_TRACKING.md](../05_ML_TRACKING_ET_ARTEFACTS/R6_COMPARAISON_OUTILS_TRACKING.md)
- R6-E : [R6_WORKFLOW_TRACKING_ARTEFACTS.md](../05_ML_TRACKING_ET_ARTEFACTS/R6_WORKFLOW_TRACKING_ARTEFACTS.md)
- R6-F : [R6_SECURITE_EXPLOITATION.md](../07_CYBERSECURITE_ET_SUPPLY_CHAIN/R6_SECURITE_EXPLOITATION.md)
- Préparation : [R6_PREPARATION_PHASE.md](R6_PREPARATION_PHASE.md)
- Pilotage : `SRC-106–110`, `SRC-119–129`, `DEC-034/042–044`, `Q-030–033`, `Q-038/040`, `RSK-041–045/050`; revue documentaire Q-038 bornée à `RAW_CODE_ONLY`; droits/provenance amont dans `Q-021`.

## 6. QA documentaire de phase

QA locale non destructive exécutée le 27-10-2026 après la synchronisation R6, avec Python standard library seulement ; aucun paquet installé :

- **45 fichiers Markdown** parcourus sous `docs/` ; **138 liens Markdown locaux vérifiés, 0 cible cassée**.
- **91 tableaux Markdown** détectés hors blocs de code ; **0 rangée de largeur incohérente**.
- `schema_metadata_r6.json` : **JSON syntaxiquement valide** par le parseur standard `json` de Python. Aucun validateur externe JSON Schema n’a été installé ou utilisé ; la conformité sémantique complète du schéma n’est donc pas certifiée.
- Registres continus, sans doublons : `SRC-001–110`, `DEC-001–034`, `Q-001–033`, `RSK-001–045` ; **0 référence d’identifiant locale non enregistrée** (les lignes indiquant le prochain identifiant ont été distinguées des citations).
- Contrôle binaire des deux fichiers R5 déjà autorisés : CSV `data.csv` 800 200 octets, SHA-256 `35dd9aa6870643c292d68343d926869095292a7406d198305cae7435069b59c2` — PASS ; DOCX UCI 38 995 octets, SHA-256 `f6f9326f45659a7b5ef947fa744cec2c379dbea17de56d34436312407faca43c` — PASS.

**Limites de la QA :** les liens externes n’ont pas été récupérés/testés ; aucun droit amont, rôle, IAM, stockage, contrôle interne, sécurité, performance, comportement d’outil ou politique n’a été validé. La QA porte sur la cohérence documentaire et la syntaxe JSON, pas sur l’approbation interne ou la conformité.

**Conclusion de la QA du 27-10-2026 (antérieure à SRC-129) :** R6 documentaire A–F est rédigée et sa QA de phase a passé; aucun outil MLOps n’a été adopté/configuré. Pour R5, previews assistant-side et PC rapporté seed12000 concordent; split accepté (SRC-115/DEC-039); après GO DEC-040, le run assistant-side a réussi (SRC-117), avec métriques alors en attente de revue. L’essai PC antérieur a été bloqué et aucun run sur le PC n’a eu lieu. Mapping sémantique et droits amont restent ouverts; Q-038 et les décisions internes sur owners, emplacement, rétention et approbations restaient alors ouvertes (Q-021, Q-031–033). La revue Q-038 a depuis été résolue uniquement pour la documentation `RAW_CODE_ONLY` (SRC-129/DEC-044); les autres gates demeurent. R7 reste préparation documentaire; toute implémentation ultérieure requiert une nouvelle autorisation.

## 7. Audit documentaire du workspace — snapshot avant directive maîtresse (historique)

> Cette section consigne l’état historique avant la directive SRC-118/DEC-041. Les chemins et le statut « migration non appliquée » ci-dessous décrivaient la photographie pré-migration; ils ne décrivent plus l’arborescence courante.

Le 28-10-2026, un audit structurel du workspace et une proposition de normalisation vers `Blueprint/` ont été préparés dans les quatre livrables R6 correspondants. L’utilisateur a approuvé l’architecture/convention comme base et fixé le traitement des sources/données (SRC-115/DEC-038); il a ensuite choisi de garder le preview assistant-side dans `results/` hors Blueprint/Git et les historiques pré-R2/pré-R3 à leurs chemins actuels, distincts (SRC-116). Le mapping final et un GO de migration restent requis (Q-037); aucune migration, aucun déplacement, renommage, fusion, suppression ou publication n’a été effectué. Le run R5 assistant-side exécuté sous DEC-040/SRC-117 est une activité séparée, sans lien avec l’autorisation de migration. Cette gouvernance documentaire ne clôt aucune phase et ne lance pas le développement produit.

## 8. QA structurelle Blueprint — photographie pré-migration du 28 octobre 2026 (historique)

> Les comptes et chemins de cette section proviennent de l’ancienne arborescence et constituent une référence d’avant déplacement. La QA post-migration est consignée en section 9 et dans `R6_BILAN_REMISE_EN_ORDRE.md`.

Contrôle non destructif après synchronisation R5/R6 et ajout des deux artefacts du run. Aucun paquet n’a été installé; le run R5 décrit ci-dessous a eu lieu séparément sous DEC-040, et aucun entraînement n’a été relancé pendant cette QA.

- Workspace : **64 fichiers**, dont **50 Markdown sous `docs/`**. L’inventaire CSV contient **63 ressources** (58 fichiers du snapshot de base + 3 livrables d’audit + 2 artefacts du run) et s’exclut lui-même; les 63/63 chemins, tailles et SHA-256 concordent.
- Liens Markdown locaux inline : **179**, **58 cibles distinctes**, **0 cible cassée**; 7 liens externes repérés mais non testés. Contrôle léger; il n’inclut pas toutes les références en texte/code/JSON/script.
- Tables : 99 rangées de séparation détectées, **0 incohérence de largeur** dans les lignes adjacentes contrôlées par le parseur léger.
- Identifiants : séries continues sans doublon ni trou — `SRC-001–117`, `DEC-001–040`, `Q-001–038`, `RSK-001–048`.
- Quatre JSON — `schema_metadata_r6.json`, le preview R5, `run_report.json` et `model_parameters.json` — parse syntaxique standard PASS. `model_run_status=NOT_RUN` ne vaut que pour le preview; le rapport séparé décrit un run R5 `SUCCEEDED`. AST du script R5 PASS sans runtime pendant cette QA.
- SHA-256 vérifiés : CSV R5 `35dd9aa6870643c292d68343d926869095292a7406d198305cae7435069b59c2`; DOCX R5 `f6f9326f45659a7b5ef947fa744cec2c379dbea17de56d34436312407faca43c`; script `6c58d5ea75f303432f32b762ffb06166953281e9848e8a97645e02c943b189f2`; preview `534c5ff618ff9db3a2cac28e343027e36f0a8b1373057e944283be4878fdaebd`; run report `201564be8e919a1e3d3c57a43c4924ceab4896108584dd11f02f05aec1eef812`; paramètres `09d282d81689314d590f5042c134a1cb9ef3c5d9feea5736874dbef65dbe9323`.
- Aucun doublon binaire exact détecté dans les ressources non inventaire; les recouvrements de contenu restent non comparés/à examiner avant toute fusion.

**Limites :** QA de chemins Markdown locaux, tailles/hashes, JSON et structures seulement; aucun lien externe, droit/licence, contenu métier complet, secret, sécurité, PC utilisateur, politique interne ou déploiement n’est validé. Les comptes 159, 163 et 170 sont historiques; 179 est le compte courant selon le parseur léger décrit ci-dessus.


## 9. Addendum — état après migration locale et avant reprise des recherches (snapshot du 28 octobre 2026)

> Le point d’arrêt ci-dessous décrit l’état immédiatement après la migration et avant la nouvelle instruction utilisateur SRC-119/DEC-042. Voir la section 10 pour la mise à jour courante.

La directive maîtresse utilisateur SRC-118/DEC-041 a autorisé l’audit, le mapping ancien→nouveau et la migration locale après l’audit. Les 64 fichiers sources recensés ont été déplacés/renommés sous l’unique racine fonctionnelle `Blueprint/`; les 63 ressources de l’inventaire pré-migration ont conservé taille et SHA-256 au moment du déplacement. L’instantané inventaire, les chemins historiques et la correspondance individuelle sont conservés dans [`R6_MATRICE_MIGRATION.csv`](R6_MATRICE_MIGRATION.csv), `MANIFEST.md` et `CHANGELOG.md`. Les liens locaux et les empreintes finales ont été vérifiés dans le bilan dédié [`R6_BILAN_REMISE_EN_ORDRE.md`](R6_BILAN_REMISE_EN_ORDRE.md). Aucun contenu n’a été fusionné; le PDF `.bin` a été renommé selon son format réel; l’analyse EM-AUTH est restée séparée.

**Statut au snapshot : R6 `IN PROGRESS`, pas `PASS`.** Les livrables documentaires A–F existent, mais aucun outil/registre n’a été installé ou testé, aucun manifeste R6 opérationnel n’a été instancié, et le critère de traçabilité éprouvée d’une version test depuis l’expérience jusqu’à son artefact n’est pas encore pleinement démontré. Les questions Q-031–033 et la revue utilisateur Q-038 restent ouvertes; à cet instant, les recherches restantes R6 étaient `NOT RUN`. R7 reste `NOT STARTED` techniquement. La migration locale `PASS` est une opération distincte et n’autorise pas la suite.

Aucun dépôt Git, commit, push, service, compte, DNS, achat, publication ou déploiement n’a été créé. Les éléments nécessitant une revue de droits/taille/confidentialité sont exclus par `.gitignore`; aucune validation de publication n’est donnée. Le point d’arrêt alors indiqué a été levé uniquement pour la recherche et la documentation R6 par DEC-042/SRC-119; aucune autorisation R7 n’en découle.

## 10. Reprise des recherches R6 et état courant — 28 octobre 2026

### Travaux autorisés et réalisés

L’instruction utilisateur SRC-119/DEC-042 a autorisé uniquement la vérification des sources officielles/repositories MLflow et DVC, la comparaison aux critères R6 et la synchronisation documentaire. Les sources additionnelles SRC-120–126 sont inscrites au registre; elles couvrent releases, licences, security pages, tests/CI, formats, stores, options de tracking/registry, DVC remotes et stewardship. Aucun candidat supplémentaire n’a été ajouté.

La comparaison R6-D et le document sécurité R6-F ont été actualisés. La revalidation précise notamment que MLflow 3.17.2 est la release affichée comme la plus récente consultée (21-10-2026), avec RBAC/permissions récentes documentées mais non activées par défaut; DVC 3.67.1 est la release affichée comme la plus récente consultée (31-03-2026), son dépôt canonique étant `treeverse/dvc`. DVC Studio/GTO offre des capacités de Model Registry et de cycle de vie via Git tags; cela ne prouve pas une approbation humaine. Le run DVC main #18190 a échoué; les seuls détails vérifiés sont des échecs visibles de jobs lint sur trois systèmes, sans cause racine ni résultats de test établis (Q-040). La comparaison détaillée et les limites sont dans [`R6_COMPARAISON_OUTILS_TRACKING.md`](../05_ML_TRACKING_ET_ARTEFACTS/R6_COMPARAISON_OUTILS_TRACKING.md).

Une fiche [`R6_MANIFESTE_PREUVE_RUN_R5.md`](../05_ML_TRACKING_ET_ARTEFACTS/R6_MANIFESTE_PREUVE_RUN_R5.md) rassemble les chemins, tailles et SHA-256 précédemment enregistrés du CSV, du script, du preview, du rapport et des paramètres. Un contrôle local distinct a ensuite recalculé taille/SHA-256 pour le rapport et le JSON de paramètres seulement, avec résultat `MATCH` (DEC-043/SRC-127–128); les empreintes des trois autres fichiers restent des références historiques. La fiche n’est ni un manifeste technique ni une instance de registry. Les JSON de résultats/paramètres se trouvent maintenant dans `13_DATASETS_ET_RESULTATS/`; l’ancien chemin `results/` n’est plus le chemin courant.

### Réconciliation des critères de sortie

| Élément de preuve | État au 28-10-2026 | Conséquence |
|---|---|---|
| Source/version/permission | Références et empreintes rassemblées; droits/provenance amont non établis. | `BLOCKED/REVIEW REQUIRED` par l’autorité compétente; hash ≠ provenance/licence/permission. |
| Code/environnement | Script v0.1.1, hash et versions Python/NumPy documentés; environnement complet et reproductibilité indépendante manquent. | Partiel. |
| Run/évaluation | Rapport JSON du run assistant-side `SUCCEEDED`; mesures strictement raw-code-only, acceptées par l’utilisateur pour documentation seulement (SRC-129/DEC-044). | Pas d’ID de tracker R6; le mapping reste `UNKNOWN`; acceptation documentaire ≠ approbation du modèle. |
| Artefact/intégrité | Paramètres numériques JSON; aucun package/binaire de modèle établi. Rapport et paramètres : taille/SHA-256 `MATCH` aux références antérieures par contrôle local DEC-043/SRC-128. | Contrôle limité à deux fichiers; les autres artefacts ne sont pas vérifiés par ce test. Aucun package, modèle sérialisé, signature ou registry. |
| Revue/approbation | États candidats R6-C documentés, pas de décision humaine inscrite. | `BLOCKED/REVIEW REQUIRED`; Q-031 ouverte. |
| Stockage/logs/rétention | Exigences candidates, aucun service/politique interne observé. | `BLOCKED/UNKNOWN`; Q-032/Q-033 ouvertes. |

La réconciliation complète de chaque critère figure dans le tableau « Évaluation des critères de sortie R6 » de [`R6_COMPARAISON_OUTILS_TRACKING.md`](../05_ML_TRACKING_ET_ARTEFACTS/R6_COMPARAISON_OUTILS_TRACKING.md).

### Statut et limites de vérification

- **R6-D — recherche comparative publique :** livrée/documentée. **R6-B — spécification :** documentaire; contrôle local taille/SHA-256 `MATCH` pour deux fichiers seulement, sans manifeste technique/opérationnel. **R6 global : `IN PROGRESS`, non `PASS`.**
- Q-038 est résolue uniquement pour l’acceptation documentaire des métriques `RAW_CODE_ONLY` (SRC-129/DEC-044); le mapping reste `UNKNOWN` et aucun claim métier/modèle n’en découle. Q-031–033 restent `BLOCKED/UNKNOWN` ou `REVIEW REQUIRED`; droits/provenance amont restent `BLOCKED/REVIEW REQUIRED`; Q-040 est une diligence CI DVC si l’outil restait candidat.
- Le seul contrôle SHA-256 des artefacts R5 de cette reprise porte sur le rapport R5 et le JSON de paramètres, les deux `MATCH` aux références antérieures sous DEC-043/SRC-128; ces empreintes n’ont pas été recalculées pendant la QA finale. Aucun autre fichier R5 de données/modèle n’a été hashé/testé; aucun entraînement/rerun, installation, chargement/désérialisation, transfert, stockage distant, service, publication ou déploiement n’a été effectué. Aucun accès au PC. Au snapshot, SRC-130/DEC-045 autorisaient les spécifications R7 documentaires et l’implémentation/test restaient `NOT STARTED`; une instruction ultérieure SRC-131/DEC-046 a autorisé uniquement la recherche publique read-only/shortlist conditionnelle. Aucun prototype, test ou déploiement EM MLOps n’a été exécuté.
- **QA documentaire après synchronisation R7 :** 81 fichiers Markdown; 294 liens locaux vers 86 cibles, aucune cible manquante; 122 tableaux, aucune largeur incohérente; séquences d’IDs continues `SRC-001–130`, `DEC-001–045`, `Q-001–040`, `RSK-001–053`, `BPL-001–094`. Les empreintes des 24 documents Markdown modifiés correspondent aux lignes BPL; `MANIFEST.md` reste exclu de sa propre empreinte. Aucun artefact R5 non-Markdown n’a été hashé pendant cette QA; les deux JSON du contrôle antérieur ne sont pas rehashés. Cela ne constitue aucun test opérationnel R6 ou R7.
