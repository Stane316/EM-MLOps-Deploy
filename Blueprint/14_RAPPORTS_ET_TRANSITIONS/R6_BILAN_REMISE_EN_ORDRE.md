# Bilan R6 — Audit et remise en ordre du workspace vers `Blueprint/`

**Date :** 28 octobre 2026  
**Statut de l’opération documentaire locale :** `PASS` pour l’audit, le déplacement/renommage, la préservation binaire initiale et la vérification des liens décrits ci-dessous.  
**Statut de la phase R6 globale :** `IN PROGRESS` — la remise en ordre n’est pas une clôture de R6. Les recherches restantes n’étaient pas exécutées à la date du bilan initial; une instruction distincte a ensuite autorisé leur reprise documentaire (DEC-042/SRC-119), documentée en section 9.  
**Aucune implémentation produit, publication GitHub, commit/push, compte, service, DNS, achat ou déploiement.**

## 1. Périmètre et méthode

La directive maîtresse utilisateur du 28-10-2026 (SRC-118/DEC-041) a remplacé le gate antérieur qui exigeait un GO séparé pour la migration locale. Elle autorise l’audit réel, le mapping, l’organisation de tous les travaux dans une racine unique `Blueprint/`, les déplacements/renommages documentaires, la mise à jour des références et liens, l’indexation et la validation. Au moment de ce bilan initial, elle n’autorisait pas les recherches R6 restantes/R7; une instruction distincte SRC-119/DEC-042 a ensuite repris les seules recherches et la documentation R6 (voir section 9). Publication GitHub, systèmes externes, implémentation produit et R7 restent hors périmètre.

L’audit a été réalisé en lecture seule avant les déplacements. L’inventaire précédent `R6_INVENTAIRE_PRE_MIGRATION.csv` fournit les chemins, tailles et SHA-256 de 63 ressources; il s’excluait lui-même. Le CSV a aussi été déplacé, donc 64 fichiers sources ont été déplacés au total. Le mapping complet est dans [`R6_MATRICE_MIGRATION.csv`](R6_MATRICE_MIGRATION.csv) et repris dans [`MANIFEST.md`](../MANIFEST.md). L’inventaire pré-migration est gardé comme instantané historique, pas comme inventaire courant.

## 2. État réel avant migration

- Racine observée : `/home/user/`, environ **52 MB** (`du -sh`); le snapshot du journal antérieur comptait **53 873 216 octets**. Aucune racine `Blueprint/` et aucun répertoire `.git`.
- Arborescence pré-migration : `data/raw/`, `docs/00-cadrage` à `docs/05-recherche-mlops`, `results/`, `scripts/`, `uploads/`.
- **64 fichiers** au total après les livrables d’audit précédents; le CSV de base recensait **63 ressources**. Pas de fichier non inventorié dans l’audit final antérieur; aucun doublon binaire exact détecté alors.
- Éléments significatifs classifiés : dataset UCI CSV exact, DOCX de caractéristiques, script R5, JSON de preview/run/paramètres, PDF de loi placé sous extension `.bin`, extrait texte dérivé, PNG de capture PC, registres et rapports R0–R6, prompt/source Blueprint fournis par l’utilisateur.
- Les deux documents textuels d’`uploads/`, la consolidation pré-R2 et l’analyse pré-R3 EM-AUTH gardent `PHASE_A_CONFIRMER` lorsque l’origine/portée de phase ne peut être établie. L’analyse EM-AUTH est archivée séparément de MLOps.
- L’inventaire et les QA d’avant migration attestent les valeurs pré-migration; ils ne sont pas présentés comme une QA de la nouvelle arborescence.

## 3. Cartographie et opérations effectivement réalisées

La classification a été faite par fonction, sans dossier par phase. Les noms connus suivent `R{PHASE}_{NOM_EXPLICITE}`; registres transversaux et points d’entrée gardent des noms stables. Aucun contenu n’a été fusionné ou écarté pour ancienneté ou duplication supposée.

- `docs/00-cadrage` → `01_CONTEXTE_PROJET` et `14_RAPPORTS_ET_TRANSITIONS`.
- `docs/01-pilotage` → registres transversaux `00_GOUVERNANCE`, `02_RECHERCHE_ET_SOURCES`, `03_EXIGENCES_ET_DECISIONS`; l’ancien index a été préservé sous `99_ARCHIVE/` et un nouvel `INDEX.md` racine est créé.
- `docs/02-recherche-metier` → `01_CONTEXTE_PROJET`, `03_EXIGENCES_ET_DECISIONS`, `04_PRODUIT_ET_SPECIFICATIONS`, `14_RAPPORTS_ET_TRANSITIONS`.
- `docs/03-recherche-gouvernance` → `02_RECHERCHE_ET_SOURCES`, `03_EXIGENCES_ET_DECISIONS`, `07_CYBERSECURITE_ET_SUPPLY_CHAIN`, rapports R2/R3; le PDF `.bin` a été nommé `.pdf` d’après sa signature réelle, sans altérer son contenu.
- `docs/04-recherche-ml-et-donnees` et artefacts autorisés → `05_ML_TRACKING_ET_ARTEFACTS`, `12_SCRIPTS_ET_OUTILS`, `13_DATASETS_ET_RESULTATS`, `14_RAPPORTS_ET_TRANSITIONS`.
- `docs/05-recherche-mlops` → fonctions recherche/sources, tracking, sécurité et rapports; les anciens audit/convention/plan d’une migration pré-directive sont conservés sous `99_ARCHIVE/` avec leurs statuts historiques.
- `data/raw/` → `13_DATASETS_ET_RESULTATS` pour le CSV et sa provenance; le DOCX de description est classé comme source sous `02_RECHERCHE_ET_SOURCES`.
- `results/` → JSON distincts, nommés et conservés sous `13_DATASETS_ET_RESULTATS`; aucun JSON n’a été fusionné avec un autre.
- `scripts/` → `12_SCRIPTS_ET_OUTILS`; le script v0.1.1 n’a pas été édité et conserve son hash.
- `uploads/` → sources clairement marquées `PHASE_A_CONFIRMER`; le screenshot PC est préservé comme pièce historique, pas comme résultat de run.
- Le mapping individuel ancien→nouveau, les identifiants, phases/fonctions, tailles et empreintes finales figurent dans la matrice de migration et le manifeste. Le changelog consigne chaque type d’opération.

**Intégrité au moment du déplacement :** les 63/63 fichiers couverts par l’inventaire pré-migration ont conservé leur taille et SHA-256 lors du déplacement; le CSV d’inventaire lui-même a été conservé comme instantané. Ensuite, les cibles Markdown ont été réécrites dans les liens locaux; l’empreinte après cette mise à jour est enregistrée dans la matrice finale. Les artefacts binaires/JSON/scripts n’ont pas été réécrits pour corriger leurs champs historiques de chemin; leur provenance de génération est conservée et les nouveaux chemins sont reliés par le manifeste.

## 4. Organisation actuelle et points d’entrée

La racine `Blueprint/` contient maintenant `README.md`, `INDEX.md`, `STATUS.md`, `MANIFEST.md`, `CHANGELOG.md`, `.gitignore` et les dossiers fonctionnels de `00_GOUVERNANCE` à `14_RAPPORTS_ET_TRANSITIONS`, plus `99_ARCHIVE`. Chaque dossier comporte un `README.md` indiquant sa fonction, ses principaux contenus, liens, limites et états. Les sous-archives EM-AUTH et les documents historiques sont séparés et expliqués.

Les statuts admis et la distinction entre fait, hypothèse, question, recommandation, décision réservée et inconnu sont définis dans [`GOUVERNANCE_STATUTS.md`](../00_GOUVERNANCE/GOUVERNANCE_STATUTS.md). Le manifeste identifie chaque ressource par un ID stable, son statut réel, sa preuve, ses dépendances, sa date/version, son chemin courant, son ancien chemin et ses restrictions de diffusion.

## 5. Résultats QA post-migration — snapshot antérieur à la reprise documentaire (28-10-2026)

QA finale non destructive effectuée après migration, mise à jour des registres, création de l’index, manifeste, plan, bilan et README fonctionnels :

- **91 fichiers** sous `Blueprint/`, dont **78 Markdown**; 16 dossiers fonctionnels/archives au premier niveau et une sous-archive EM-AUTH. Aucun fichier ou dossier de travail ne reste hors de `Blueprint/`; les anciens répertoires ont été supprimés seulement après vérification qu’ils étaient vides. Aucun `.git` n’existe.
- **261 liens Markdown locaux** vers **83 cibles distinctes**, **0 lien local cassé**; **7 liens externes** repérés et non testés. Le contrôle porte sur les liens Markdown inline, pas sur l’accessibilité des sources externes ou toutes les chaînes de chemin en texte/code.
- **123 tableaux Markdown**, **1 340 rangées non séparatrices**; contrôle de largeur léger : **0 rangée incohérente**.
- `R6_MATRICE_MIGRATION.csv` contient **64 lignes ancien→nouveau**; ses 64 tailles/SHA-256 finaux sont vérifiés contre les fichiers présents. Les **63/63** entrées du snapshot pré-migration avaient déjà passé taille/hash lors du déplacement. À la fin des mises à jour de liens/contenu, **27/64** fichiers restent byte-identiques au snapshot; les autres ont des empreintes finales distinctes consignées, en raison des changements de liens/références et synchronisations consignés.
- À ce snapshot avant la reprise documentaire, `MANIFEST.md` recensait **91 ressources**, IDs `BPL-001`–`BPL-091` sans trou; les 90 fichiers autres que le manifeste avaient taille/SHA-256. La reprise a ensuite ajouté `BPL-092` pour la fiche documentaire R5; voir la mise à jour actuelle en section 9. L’empreinte du manifeste lui-même reste exclue pour éviter l’auto-référence.
- Les quatre JSON parse syntaxiquement (`R6_SCHEMA_METADATA`, preview R5, rapport de run, paramètres); l’AST du script R5 v0.1.1 parse sans exécution. Les six hashes de référence CSV, DOCX, script, preview, run report et paramètres concordent avec SRC-102/104/117.
- Aucun doublon binaire exact détecté dans les fichiers courants. Les chemins JSON `source_path`/`split_preview_path` restent ceux du run d’origine; ils n’ont pas été réécrits.
- Fichier juridique PDF : signature PDF 1.3, taille **51 227 149 octets**, SHA-256 `7586c59389515f148d960f4ca97f24fb11c625743dbcadcdba96f9c11c97be6f`; le renommage de `.bin` à `.pdf` n’a pas changé son contenu. Cette taille est signalée dans le manifeste et le fichier est exclu de Git par défaut.
- Le `.gitignore` exclut le CSV UCI, les JSON de résultats/paramètres, les sources utilisateur, le DOCX, le PDF/extrait et l’archive. Cela est une précaution locale, pas une autorisation de publier les fichiers restants.

**Limites QA :** ces contrôles valident le classement, l’intégrité au déplacement et la cohérence des liens/IDs/fichiers, non les droits, licences, présence de données sensibles, exactitude intégrale du contenu, sécurité interne, accessibilité des liens externes, machine PC, conformité juridique ou acceptation métier.

## 6. État prouvé de R6 au moment du bilan initial — snapshot avant SRC-119

> Cette section décrit l’état de migration avant la reprise documentaire du 28-10-2026 sous DEC-042/SRC-119. L’état courant est résumé en section 9.

### Faits confirmés

- R6-A à R6-F disposent de documents de conception, schémas, workflow, comparaison et contrôles candidats; ils sont référencés au manifeste.
- Le run R5 assistant-side autorisé par DEC-040 a réussi (SRC-117) avec le seul CSV UCI retenu et les codes opaques `-1`/`1`. Son rapport/paramètres sont conservés; le script n’a pas été relancé ou modifié.
- Le workspace de travail est maintenant dans une racine fonctionnelle unique `Blueprint/`; aucune publication GitHub n’a eu lieu.
- La tâche locale de migration documentaire satisfait ses critères de déplacement/intégrité et de liens listés en section 5.

### Limites, inconnues et travaux non exécutés

- La présence du rapport et des paramètres du run R5 **ne prouve pas à elle seule** qu’une version de test est traçable dans un processus R6 de tracking/registre jusqu’à son artefact, avec gouvernance, transitions, accès, rétention et validation appropriés.
- Aucun outil de tracking/registry n’a été installé, configuré, exécuté, testé ou adopté; aucun manifeste opérationnel de version/run R6 n’a été instancié (`MANIFEST.md` reste un registre documentaire de ressources); aucun backend/store interne n’a été inspecté.
- Les Q-031 à Q-033 restent ouvertes (owners/approbateurs; stockage/IAM/backup/région; classification/logs/rétention). La revue des résultats R5 reste `REVIEW REQUIRED` (Q-038); le mapping sémantique de `result` reste `INCONNU`.
- Au moment du bilan initial, les recherches R6 restantes, y compris toute nouvelle revue d’outils/repos/version, n’étaient **pas exécutées**; elles ont été reprises ultérieurement selon DEC-042/SRC-119 (section 9). Aucun travail R7 n’est commencé; seule la fiche préparatoire existe.

**Conclusion R6 :** `IN PROGRESS`, pas `PASS` de phase. La migration documentaire est un résultat autonome `PASS`; elle ne vaut ni une preuve opérationnelle R6, ni une clôture de phase, ni une autorisation de R7.

## 7. Restrictions GitHub et de publication

`.gitignore` exclut par défaut les données, JSON de résultats/paramètres, PDF/texte juridique local, DOCX, capture historique, archives et sources utilisateur susceptibles de nécessiter une revue. Aucun dépôt Git n’a été créé ou utilisé. Avant toute intégration future : revue explicite des droits amont, attribution, confidentialité, contenu de l’extrait, taille du PDF (~51 MB), données/paramètres, captures, secrets, propriété intellectuelle, visibilité et autorisation du propriétaire. Aucune publication n’est incluse dans le présent bilan.

## 8. Point d’arrêt initial (avant SRC-119)

Le bilan et le plan détaillé [`R6_PLAN_DIRECTEUR_R6_A_R16.md`](R6_PLAN_DIRECTEUR_R6_A_R16.md) ont été remis pour revue. À ce point précis, il fallait attendre l’utilisateur avant de reprendre la recherche R6 ou de commencer R7. Le gate de recherche R6 a ensuite été levé uniquement pour la recherche et la documentation sous DEC-042/SRC-119 (section 9). Le PC, les systèmes d’entreprise, les tests locaux/manifeste-hash, la publication et R7 restent soumis à leurs propres autorisations.

## 9. Actualisation documentaire R6 — 28 octobre 2026

L’utilisateur a explicitement repris les recherches restantes de R6, limitées à la recherche publique et à la documentation (SRC-119/DEC-042), puis a autorisé séparément le test local ciblé sur deux fichiers R5 (SRC-127/DEC-043). Les sources publiques sont enregistrées en `SRC-120`–`SRC-126`, et le test en `SRC-128`. Le compte rendu est dans [`R6_BILAN_PHASE.md`](R6_BILAN_PHASE.md) et [`R6_COMPARAISON_OUTILS_TRACKING.md`](../05_ML_TRACKING_ET_ARTEFACTS/R6_COMPARAISON_OUTILS_TRACKING.md).

- MLflow : release 3.17.2 affichée comme la plus récente consultée (21-10-2026), licence Apache-2.0, policy de divulgation publique, consignes pytest/CI; docs courantes décrivent Tracking/Registry, backend de base de données pour le Registry, RBAC depuis 3.13, `DENY`/permissions par sous-ressource depuis 3.17 et options d’authentification/sécurité réseau à configurer.
- DVC : release 3.67.1 affichée comme la plus récente consultée (31-03-2026), dépôt canonique `treeverse/dvc` après transfert de stewardship et licence Apache-2.0; capacités DVC Studio/GTO Model Registry et lifecycle Git tags documentées. La page Security ne détecte pas de `SECURITY.md` ni d’avis publics affichés. Le run planifié main #18190 du 28-10 a échoué; seules les annotations des jobs lint multi-OS sont vérifiées; journaux/tests/cause racine restent inconnus (Q-040). Aucun constat d’absence de vulnérabilité ni conclusion sur la release 3.67.1 n’en découle.
- DVC utilise MD5 pour le tracking usuel `.dvc`, avec checksums/ETag spécialisés selon sortie; ceci ne remplace pas les SHA-256 documentés ni une signature. Les remotes, Git/Studio, credentials et transferts n’ont pas été utilisés.
- Les critères de sortie R6 sont réconciliés dans le bilan de phase : droits/provenance amont `BLOCKED/REVIEW REQUIRED`; code/environnement partiels; run rapporté mais sans ID de tracker; paramètres JSON présents, aucun package/binaire de modèle; Q-038 résolue uniquement pour l’acceptation documentaire `RAW_CODE_ONLY` (SRC-129/DEC-044), Q-031–033 `BLOCKED/UNKNOWN` ou `REVIEW REQUIRED`.

La fiche [`R6_MANIFESTE_PREUVE_RUN_R5.md`](../05_ML_TRACKING_ET_ARTEFACTS/R6_MANIFESTE_PREUVE_RUN_R5.md) rassemble les références antérieurement enregistrées pour le CSV, le script, le preview, le rapport et les paramètres. Sous autorisation distincte `DEC-043/SRC-127`, le rapport R5 (10 397 octets) et le JSON de paramètres (4 399 octets) ont chacun été contrôlés par lecture binaire locale; taille et SHA-256 correspondent aux références antérieures (`MATCH`, SRC-128). Aucun autre fichier R5 n’a été ouvert/hashé; aucun JSON n’a été parsé ni modèle chargé. Ce contrôle n’établit que l’identité binaire de ces deux fichiers. Le chemin courant des JSON R5 est `13_DATASETS_ET_RESULTATS/`, non l’ancien `results/`.

**État au moment du snapshot pré-SRC-131 : R6 `IN PROGRESS`, recherche documentaire R6-D réalisée; le contrôle local ciblé de deux fichiers a passé.** R5 reste `RAW_CODE_ONLY` et `-1`/`1` opaques; Q-038 est résolue uniquement pour l’acceptation documentaire des chiffres bruts (SRC-129/DEC-044). Q-031–033 et les droits/provenance amont restent `BLOCKED/UNKNOWN` ou `REVIEW REQUIRED` par les autorités compétentes. SRC-130/DEC-045 autorisent la préparation documentaire R7; ses spécifications initiales sont rédigées, mais R7 demeure `NOT STARTED` au niveau technique. R6/R11 et Q-001/Q-031–033 restent des dépendances; aucun outil/cible/composant n’est approuvé. Aucune recherche R7 produit-spécifique, aucun test opérationnel, rerun, chargement/désérialisation, installation, stockage distant, ingestion dans un service, accès PC, publication ou déploiement n’a eu lieu. La migration locale demeure `PASS` comme opération indépendante.

Après ajout des deux spécifications R7, `MANIFEST.md` recense **94 ressources** (`BPL-001`–`BPL-094`), dont `BPL-093`/`094` pour le workflow et le plan/matrice. La synchronisation des empreintes porte sur 24 documents Markdown modifiés seulement; aucun fichier R5 de données, CSV/DOCX, JSON de résultat/paramètres, script ou modèle n’est inclus. Le contrôle distinct DEC-043/SRC-127–128 reste limité au rapport et au JSON de paramètres, tous deux `MATCH`; ces deux empreintes ne sont pas recalculées ici. `MANIFEST.md` reste exclu de sa propre empreinte.

**QA structurelle documentaire au snapshot pré-DEC-046 (28-10-2026), après spécifications initiales R7 :** 81 fichiers Markdown; 294 liens Markdown locaux vers 86 cibles distinctes, 0 cible manquante; 7 liens externes (6 URL distinctes) non testés; 122 tableaux, 0 incohérence de largeur. Séquences continues, sans trou ni doublon : `SRC-001–130`, `DEC-001–045`, `Q-001–040`, `RSK-001–053`, `BPL-001–094`. Les prochains IDs sont `SRC-131` et `DEC-046`; les avis de prochain identifiant ne sont pas des références orphelines. Les liens ont été vérifiés par existence sans ouvrir les cibles. Les empreintes BPL des 24 Markdown modifiés correspondent; aucun artefact R5 non-Markdown n’a été lu, parsé ou hashé pendant cette synchronisation/QA. Les deux fichiers du contrôle antérieur demeurent `MATCH`; leurs empreintes n’ont pas été recalculées ici. Aucun outil, modèle ou système interne n’a été exécuté ou vérifié; R7 technique reste `NOT STARTED`.

## 10. Addendum R7 — recherche publique technique autorisée (28-10-2026)

L’instruction SRC-131/DEC-046 lève le gate antérieur de recherche composant-spécifique, mais uniquement pour la consultation publique read-only, la comparaison et les recommandations conditionnelles à valider par l’utilisateur. La première comparaison FastAPI, BentoML/BentoCloud, MLflow Serving et KServe est enregistrée dans `06_DEPLOIEMENT_ET_OBSERVABILITE/R7_RECHERCHE_CANDIDATS_TECHNIQUES.md`, avec les références SRC-132–140. Aucun composant, modèle prêt à servir, propriétaire, plateforme ou cible interne n’est confirmé; Q-041 et les gates Q-001/Q-031–Q-033/R6/R11 restent ouverts.

La réconciliation KServe distingue explicitement l’ancien canary Serverless/documentation v0.20, `spec.canary` RawDeployment introduit en v0.20, puis le partage HTTPRoute RawDeployment publié dans v0.21.0 via PR #5912. Les tests de cycle de vie/rollback et la validation manuelle CRC mentionnés sont ceux rapportés par les mainteneurs amont; ils n’ont pas été exécutés pour EM MLOps. Aucun dépôt n’a été cloné, aucun outil installé, code ou modèle lancé, test créé/exécuté, endpoint/service ouvert, compte/cible accédé, donnée transférée ou déploiement/rollback fait.

**État courant :** R6 demeure `IN PROGRESS`; R7 est `IN PROGRESS` pour la remise/validation d’une shortlist publique seulement. Aucun composant n’est sélectionné. La validation utilisateur est attendue avant toute nouvelle étape; même une sélection ne vaut pas autorisation de prototype ou d’action sur une cible réelle.

**QA documentaire finale après DEC-046 (28-10-2026) :** 82 fichiers Markdown dans `Blueprint/` (incluant l’archive), 302 liens Markdown locaux vers 87 cibles distinctes, 0 cible manquante; 12 liens externes identifiés/non testés; 123 tableaux, 0 incohérence de largeur. Les séquences sont continues, sans doublon ni trou : `SRC-001–140`, `DEC-001–046`, `Q-001–041`, `RSK-001–053`, `BPL-001–095`. Les seuls numéros hors registre sont les avis explicites de prochain identifiant `SRC-141`/`DEC-047`. Les empreintes sont synchronisées pour 30 ressources Markdown modifiées; `MANIFEST.md` est exclu de sa propre empreinte. Aucun artefact R5 non-Markdown n’a été ouvert, hashé ou parsé dans cette synchronisation/QA; le contrôle antérieur DEC-043/SRC-127–128 reste limité aux deux JSON déjà autorisés, sans recalcul.
