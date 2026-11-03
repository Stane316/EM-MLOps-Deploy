# Preuves d’expérience modèle — R5 — EM MLOps Deploy

**Statut : run R5-D/E autorisé et réussi côté assistant (DEC-040/SRC-117); métriques acceptées par l’utilisateur pour documentation `RAW_CODE_ONLY` uniquement (SRC-129/DEC-044).**  
**Date de mise à jour :** 28 octobre 2026  
**Phase R5 :** `RAW_CODE_ONLY` sur les codes opaques `-1`/`1`, sans interprétation phishing/légitime. Le preview PC a été rapporté réussi et le split seed12000 est accepté (SRC-114/115, DEC-039). Le run assistant-side v0.1.1 a réussi sur le même CSV/split; aucun run sur le PC de l’utilisateur, aucun accès distant, aucune installation ou publication. Le mapping sémantique et les droits/provenance amont restent inconnus; l’acceptation documentaire ne vaut ni claim métier ni approbation. R7 dispose de spécifications sous SRC-130/DEC-045 et d’une recherche publique read-only/shortlist conditionnelle sous SRC-131/DEC-046; aucun composant ni test EM MLOps n’est sélectionné/exécuté.  
**Rapport et paramètres :** [`13_DATASETS_ET_RESULTATS/R5_RESULTATS_RUN_ASSISTANT_20261028T001740Z.json`](../13_DATASETS_ET_RESULTATS/R5_RESULTATS_RUN_ASSISTANT_20261028T001740Z.json) et [`13_DATASETS_ET_RESULTATS/R5_PARAMETRES_MODELE_ASSISTANT_20261028T001740Z.json`](../13_DATASETS_ET_RESULTATS/R5_PARAMETRES_MODELE_ASSISTANT_20261028T001740Z.json).

## 1. Résumé des éléments exécutés et non exécutés

| Élément | Résultat / statut |
|---|---|
| Fichier audité | `13_DATASETS_ET_RESULTATS/R5_DATASET_UCI_327_API.csv`, UCI dataset 327, export API `data.csv` |
| Document primaire UCI | `02_RECHERCHE_ET_SOURCES/R5_SOURCE_DESCRIPTION_FONCTIONNALITES_UCI_327.docx`, 38 995 octets ; SHA-256 `f6f9326f45659a7b5ef947fa744cec2c379dbea17de56d34436312407faca43c` (SRC-104). Décrit les features, mais ne définit pas la cible `result` ni le mapping `-1`/`1`. |
| Article original des auteurs | Version acceptée consultée en ligne dans le dépôt officiel University of Huddersfield, notice `https://eprints.hud.ac.uk/id/eprint/16229/`, texte `https://eprints.hud.ac.uk/id/eprint/16229/1/The_7th_ICITST_2012_Conference_-An_Assessment_of_Features_Related_to_Phishing_Websites_using_an_Automated_Technique.pdf` (SRC-105; DEC-032). Décrit les règles de features et une collecte de 2 500 URL dans son contexte, mais ne donne pas le codage `-1`/`1` de `result` pour le CSV UCI actuel ; aucune copie locale conservée. |
| Permission / portée | L’utilisateur autorise `RAW_CODE_ONLY` sur `-1`/`1` et les contrôles comparatifs assistant-side (SRC-112–114, DEC-036–037); accepte le split (SRC-115/DEC-039); puis donne un GO explicite au run assistant-side avec métriques brutes (SRC-116/DEC-040). Il accepte ensuite les chiffres rapportés pour documentation uniquement (SRC-129/DEC-044). |
| Taille / empreinte | 800 200 octets ; SHA-256 `35dd9aa6870643c292d68343d926869095292a7406d198305cae7435069b59c2` |
| Téléchargement | **Effectué** depuis `https://archive.ics.uci.edu/static/public/327/data.csv` le 27-10-2026 sous l’autorisation R5-B. |
| Audit structurel | **Effectué** dans l’espace de travail isolé de la conversation avec Python 3.13.16 et la bibliothèque standard `csv`. 11 055 × 31 ; 30 caractéristiques + `result`; aucune cellule vide ou non entière. Voir `AUDIT_FICHIER_UCI_API_DATA_CSV.md`. |
| Codes bruts de la cible | `result`: `-1` 4 898 lignes ; `1` 6 157 lignes. Leur sens phishing/légitime **n’est pas attribué**. |
| Doublons / conflits | 5 206 répétitions complètes excédentaires ; 2 614 groupes de vecteurs répétés ; 64 vecteurs ont les deux codes de cible (357 lignes). |
| Preview du split | **EXÉCUTÉ CÔTÉ ASSISTANT et, selon SRC-114, sur PC utilisateur ; seed 12000, script v0.1.1, preview seulement ; comptes concordants.** Groupes train/validation/test : 4050/868/867; lignes : 7711/1688/1656; supports `-1`/`1` : train 3407/4304, validation 801/887, test 690/966; conflits : 44/8/12. JSON assistant-side [`13_DATASETS_ET_RESULTATS/R5_RESULTATS_PREVIEW_SPLIT_ASSISTANT_SEED_12000.json`](../13_DATASETS_ET_RESULTATS/R5_RESULTATS_PREVIEW_SPLIT_ASSISTANT_SEED_12000.json); fichier PC non transféré. L’utilisateur a accepté le split (SRC-115/DEC-039), puis donné un GO distinct (DEC-040). |
| Jeu synthétique C0 | `NOT RUN` — repli documentaire non généré. |
| PC de l’utilisateur | Inventaire fourni par l’utilisateur : HP ProBook 450 G5, Windows 11 Pro x64, i5-8250U 4C/8T, RAM 23,86 Go, UHD 620, 25,5 Go libres, Python 3.11.9 par `py`, CPython 3.11.15 via uv ; NumPy/pandas/Jupyter présents, `scikit-learn` et SciPy absents dans l’environnement interrogé ; Git 2.53.0. Sorties déclaratives, non vérifiées indépendamment (SRC-103). |
| Machine utilisée pour l’audit | Espace de travail isolé de l’agent — **pas le PC de l’utilisateur** ; aucun Colab ou service externe. |
| Installation / code / entraînement | Aucun paquet installé. Script v0.1.1 exécuté côté assistant en `--preview-only`, puis en `--confirm-split-and-train` après DEC-040; le preview PC rapporté concorde. L’essai PC antérieur a été bloqué par `--preview-report=12000`; aucun accès distant ni run assistant sur le PC. |
| Run assistant-side | `SUCCEEDED`, 2026-10-28T00:17:40Z; Python 3.13.16, NumPy 2.3.5; script SHA-256 `6c58d5ea75f303432f32b762ffb06166953281e9848e8a97645e02c943b189f2`; preview SHA-256 `534c5ff618ff9db3a2cac28e343027e36f0a8b1373057e944283be4878fdaebd`. Rapport : [`13_DATASETS_ET_RESULTATS/R5_RESULTATS_RUN_ASSISTANT_20261028T001740Z.json`](../13_DATASETS_ET_RESULTATS/R5_RESULTATS_RUN_ASSISTANT_20261028T001740Z.json). |
| Modèle / paramètres | Régression logistique binaire L2, NumPy Newton/IRLS, `C=1.0`, 9 itérations, convergence `true`; baseline majoritaire brut = code `1`. Paramètres JSON : [`13_DATASETS_ET_RESULTATS/R5_PARAMETRES_MODELE_ASSISTANT_20261028T001740Z.json`](../13_DATASETS_ET_RESULTATS/R5_PARAMETRES_MODELE_ASSISTANT_20261028T001740Z.json). |
| Métriques / empreinte de modèle | `RAW_CODE_ONLY`; test logistic accuracy 0,945652, balanced accuracy 0,943892, log-loss 0,145559; matrice (vrai lignes, prédit colonnes, ordre `[-1,1]`) `[[644,46],[44,922]]`; supports 690/966. Validation logistic accuracy 0,920024, balanced accuracy 0,919120, log-loss 0,176025. Tous ces chiffres portent sur les codes opaques; mapping `UNKNOWN`. L’artefact est une configuration de paramètres JSON (pas de pickle). |

## 2. Limites et portes avant toute suite

1. **Sens du target :** le DOCX UCI et l’article original ne définissent pas le mapping `-1`/`1` du CSV actuel ; l’utilisateur ne dispose pas d’un document exact (SRC-106). L’utilisateur autorise désormais exclusivement les métriques raw-code-only ; aucun mapping ou claim phishing/légitime (SRC-112/DEC-036).
2. **Split / conflits :** le preview agrégé seed12000 est accepté (SRC-115/DEC-039); 64 groupes conflictuels restent dans une seule partition, aucune ligne supprimée. Après GO DEC-040, ce même split a été vérifié et utilisé par le run assistant-side; ses comptes et supports figurent dans le rapport.
3. **Exécution :** l’assistant a exécuté `--preview-only`, puis `--confirm-split-and-train` après GO explicite; `model_run_status=SUCCEEDED` (SRC-117). L’utilisateur rapporte un preview PC réussi (SRC-114), mais aucun run modèle n’a été exécuté par l’assistant sur son PC. Le premier essai d’entraînement avait été bloqué par `--preview-report=12000`. Pas d’installation, Colab, cloud, transfert, accès distant ou publication.
4. **R5-C :** protocole général validé et group-split confirmé par l’utilisateur (DEC-028/031).
5. **Service externe / publication :** aucun transfert, publication ou partage de données/modèle n’est inclus.
6. **Séquence R6/R7 :** R6-A–F documentaire (DEC-034); R7 spécifications sous DEC-045 puis recherche publique conditionnelle sous DEC-046. Cela ne clôt pas R5, ne sélectionne aucun composant et n’autorise aucun test, accès cible ou déploiement R7.

## 3. Livrables et traçabilité du run

- Script inchangé : [`12_SCRIPTS_ET_OUTILS/R5_SCRIPT_EVALUATION_RAW_CODE.py`](../12_SCRIPTS_ET_OUTILS/R5_SCRIPT_EVALUATION_RAW_CODE.py), version `0.1.1`, SHA-256 `6c58d5ea75f303432f32b762ffb06166953281e9848e8a97645e02c943b189f2`. Parsing AST PASS; exécuté d’abord en preview-only, puis en mode entraînement après DEC-040.
- Guide PC : [R5_GUIDE_EXECUTION_LOCALE.md](../12_SCRIPTS_ET_OUTILS/R5_GUIDE_EXECUTION_LOCALE.md) — chemins corrigés, commande de preview et commande de run; le PC reste hors d’accès de l’assistant.
- Preview seed12000 : [`13_DATASETS_ET_RESULTATS/R5_RESULTATS_PREVIEW_SPLIT_ASSISTANT_SEED_12000.json`](../13_DATASETS_ET_RESULTATS/R5_RESULTATS_PREVIEW_SPLIT_ASSISTANT_SEED_12000.json), SHA-256 `534c5ff618ff9db3a2cac28e343027e36f0a8b1373057e944283be4878fdaebd`; split accepté SRC-115/DEC-039.
- Rapport assistant-side : [`13_DATASETS_ET_RESULTATS/R5_RESULTATS_RUN_ASSISTANT_20261028T001740Z.json`](../13_DATASETS_ET_RESULTATS/R5_RESULTATS_RUN_ASSISTANT_20261028T001740Z.json), SHA-256 `201564be8e919a1e3d3c57a43c4924ceab4896108584dd11f02f05aec1eef812`.
- Paramètres JSON : [`13_DATASETS_ET_RESULTATS/R5_PARAMETRES_MODELE_ASSISTANT_20261028T001740Z.json`](../13_DATASETS_ET_RESULTATS/R5_PARAMETRES_MODELE_ASSISTANT_20261028T001740Z.json), SHA-256 `09d282d81689314d590f5042c134a1cb9ef3c5d9feea5736874dbef65dbe9323`.
- **Métadonnée à signaler :** le script v0.1.1 écrit `record_type=local_user_run` en dur. Pour ne pas attribuer à tort ce run au PC, le rapport a été corrigé après génération en `assistant_side_run`; le champ original et une note de provenance sont conservés. Le script et son hash n’ont pas été modifiés.

## 4. Résultats du run assistant-side autorisé

| Élément | Résultat consigné |
|---|---|
| Autorisation et portée | DEC-040/SRC-116, 28-10-2026; assistant-side seulement, CSV UCI API exact, split accepté seed12000, script v0.1.1; codes bruts uniquement. |
| Exécution | `SUCCEEDED`; 2026-10-28 00:17:40 UTC; environnement Python 3.13.16 / NumPy 2.3.5; run assistant-side, pas sur le PC utilisateur. Aucun paquet installé. |
| Entrées vérifiées | CSV 800 200 octets, SHA-256 `35dd9aa6870643c292d68343d926869095292a7406d198305cae7435069b59c2`; preview seed12000 validé `PASS`, SHA-256 `534c5ff618ff9db3a2cac28e343027e36f0a8b1373057e944283be4878fdaebd`; script SHA-256 `6c58d5ea75f303432f32b762ffb06166953281e9848e8a97645e02c943b189f2`. |
| Modèle | Régression logistique binaire L2, NumPy Newton/IRLS, `C=1.0`, `max_iter=100`, convergence `true` en 9 itérations; one-hot appris sur train; baseline majoritaire brut = code `1`. |
| Test — logistique | Supports bruts `-1/1`: 690/966; accuracy 0,945652; balanced accuracy over raw codes 0,943892; log-loss 0,145559; matrice (lignes vraies, colonnes prédites, ordre `[-1,1]`) `[[644,46],[44,922]]`. Par code: rappel `-1` 0,933333; rappel `1` 0,954451. |
| Validation — logistique | Supports bruts `-1/1`: 801/887; accuracy 0,920024; balanced accuracy over raw codes 0,919120; log-loss 0,176025. |
| Train — logistique | Supports bruts `-1/1`: 3407/4304; accuracy 0,943717; balanced accuracy over raw codes 0,941935; log-loss 0,136167. |
| Limites | Ces scores mesurent uniquement la prédiction des codes opaques `-1`/`1`; mapping `UNKNOWN`. Ils ne mesurent pas la détection phishing/légitime, ne démontrent pas une performance réelle et ne justifient aucun déploiement. Le test ne doit pas servir à retuner. L’utilisateur accepte les chiffres pour documentation `RAW_CODE_ONLY` seulement (SRC-129/DEC-044); aucun sens métier, validation de modèle ou clôture R5 n’en découle. |
| PC utilisateur | Aucune exécution modèle par l’assistant sur le PC; NumPy du PC non vérifié indépendamment. Le guide est fourni séparément; aucun fichier PC n’a été transféré. |

**Règle de preuve :** les chiffres ci-dessus sont des métriques calculées réellement après un run autorisé; ils ne sont pas sémantisés. Ils ne doivent pas être renommés en « score phishing » ou interprétés comme validation métier ou approbation de production. `NOT RUN`, `BLOCKED` et `SIMULÉ` restent des statuts distincts.
