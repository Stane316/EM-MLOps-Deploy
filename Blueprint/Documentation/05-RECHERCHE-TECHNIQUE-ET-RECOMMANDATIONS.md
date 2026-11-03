# Travaux préparatoires — recherche technique et recommandations

**Désignation historique :** livrable précédemment appelé « PARTIE II — recherche technique »; il est distinct de la PARTIE II du prompt global actuel, consacrée à la roadmap P1–P6.  
**Projet :** EM MLOps Deploy  
**Date de consultation des sources :** 3 novembre 2026  
**Statut :** recherche documentaire et recommandations proposées; elles ne constituent ni une nouvelle version du cahier des charges ni une décision d’implémentation.  
**Référence prioritaire :** [cahier des charges officiel v3.0](CAHIER_DES_CHARGES_OFFICIEL_EM_MLOPS_DEPLOY.pdf), inchangé.

> La recherche technique ci-dessous a été produite après autorisation antérieure et reste un travail préparatoire, non une phase active P1–P6. Le rapport PC utilisateur est maintenant reçu (3 novembre 2026) et ses valeurs rapportées sont résumées en §5; elles n’ont pas été vérifiées indépendamment. Le script PowerShell a été exécuté par l’utilisateur, mais ses sondes Python sont limitées et certaines chaînes sont mal encodées; ne pas le relancer. Les recommandations restent non adoptées, aucune dépendance n’a été installée et la résolution complète n’a pas été testée. La PARTIE II du prompt global actuel désigne la documentation de la roadmap P1–P6; voir le dossier P1 séparé. La PARTIE III n’est pas commencée.

## 1. Résultat en bref

| Sujet | Recommandation de recherche (non installée, non adoptée) |
|---|---|
| Python | **CPython standard 3.14.10** reste la recommandation de recherche, non adoptée. Le rapport PC liste Python 3.11/3.11.15 mais ses sondes sont incomplètes; Python 3.14 n’y est pas confirmé. Comparer 3.14 (versions candidates du mémo) à 3.11 (versions de bibliothèques adaptées à cette série) avant toute décision; ne remplacer aucun Python global et ne rien installer sans autorisation distincte. |
| Web | **Django 5.2.18 LTS**, dernier correctif observé de la branche 5.2 au 3 novembre 2026; reste conforme au choix du PDF plutôt que de suivre la branche majeure 6.1. |
| Inférence | **ONNX Runtime 1.31.1 CPU**, avec `CPUExecutionProvider`; aucun GPU, CUDA, service d’inférence hébergé ou accès réseau n’est nécessaire au parcours de référence. |
| Tracking | **MLflow OSS 3.17.2 complet** (pas `mlflow-skinny`, qui omet notamment serveur/UI et stockage SQL), backend SQLite local et artefacts locaux. La base de l’application et celle de MLflow restent séparées, comme prescrit par le PDF. |
| Données scientifiques | **NumPy 2.5.4**, **pandas 3.1.0**, **SciPy 1.18.1**, **scikit-learn 1.9.1**; versions de développement proposées : **pytest 9.1.1**, **Ruff 0.17.3**, **mypy 2.4.1**. Ces versions ont des métadonnées/wheels Python 3.14 adaptées aux Windows x64 et ARM64 consultés; la résolution complète des dépendances reste à confirmer dans le futur environnement virtuel. |
| Modèle de référence P4 | Le fichier `model.onnx` de `pirocheto/phishing-url-detection`, épinglé au commit **`44f3b19f705b52532e0aadf3d0d15dd892b8a2fb`**. Taille publiée : **23 547 864 octets**; SHA-256 publié : **`7ff77a089b1af78dc1d4d8b9056fdbe9b4791a71f7e484e0317655d05f2d22b3`**. Licence déclarée MIT. L’artefact n’a pas été téléchargé ni vérifié localement. |
| Données P4/P5 | Respecter les rôles du PDF : jeu Pirocheto associé au modèle de référence; **PhiUSIIL UCI ID 967** pour l’audit et l’évaluation; split par domaine, dédoublonnage et contrôles de fuite avant de calculer les résultats. |
| Extensions P6 | **RT-IoT2022 UCI ID 942** pour les flux réseau; **AIT-ADS Zenodo v1, record 8263181** pour les alertes synthétiques. SALAD peut rester un benchmark secondaire après audit des labels; GUIDE n’est pas retenu comme premier choix tant que les conditions d’usage/version de téléchargement ne sont pas clairement établies. |
| Exécution | Rester dans le cadre du PDF : poste local, CPU, serveur Django lié à `127.0.0.1`, CLI, SQLite et artefacts locaux. Pas de Kubernetes, cloud payant, API publique, crawling, DNS/HTTP sur les URL, promotion automatique ni action de remédiation. |

**Contexte PC reçu après la recherche initiale :** le rapport utilisateur liste deux entrées Python de la série 3.11, dont CPython 3.11.15 fourni par uv; les sondes ne confirment pas entièrement chaque interpréteur et aucun inventaire de paquets n’a été réalisé. La pile candidate ci-dessus visait Python 3.14. Il faut donc comparer/figer un couple Python-dépendances compatible avant une installation future; aucune version n’est adoptée ici.

**Portée de ces recommandations :** les versions ci-dessus sont des candidats précis observés à la date de recherche, pas un fichier de verrouillage de dépendances. Le PDF demande de revalider et figer les versions au début de l’implémentation. Aucun paquet, modèle ou jeu de données n’a été installé ou téléchargé dans cette mission.

## 2. Versions et compatibilité

| Composant | Version proposée au 03-11-2026 | Vérification et justification |
|---|---:|---|
| CPython | 3.14.10 standard, x64 ou ARM64 | Python.org liste 3.14.10 comme stable. Django 5.2 prend en charge Python 3.14 depuis 5.2.8; la table officielle de Django 5.2 ne va pas jusqu’à Python 3.15. Choix prudent : construction CPython standard/GIL, pas une construction free-threaded. Le rapport PC liste Python 3.11/3.11.15 et ne confirme pas 3.14; la cible doit être décidée avant toute installation. |
| Django | 5.2.18 | Version stable de correctif de la branche LTS prévue au cahier; PyPI indique Python 3.10–3.14. La série 5.2 reçoit des correctifs de sécurité jusqu’en avril 2028 selon le cycle LTS indiqué dans le cahier/documentation. Ne pas remplacer par Django 6.1 sans décision de modification du choix du PDF. |
| NumPy / pandas / SciPy | 2.5.4 / 3.1.0 / 1.18.1 pour Python 3.14 | Wheels CPython 3.14 Windows x64 et ARM64 observées; pandas 3.1 requiert NumPy >=2.0.2, satisfait par NumPy 2.5.4; SciPy 1.18.1 est candidate pour la dépendance de scikit-learn. Si Python 3.11 est retenu, NumPy 2.5.4/SciPy 1.18.1 sont incompatibles; NumPy 2.4.6/SciPy 1.17.0 sont des alternatives publiées compatibles Python >=3.11, non installées et non résolues avec toute la pile. |
| scikit-learn | 1.9.1 | Exige Python >=3.11; wheels CPython 3.14 Windows x64 et ARM64 observées. Ses dépendances déclarées comprennent NumPy, SciPy, Narwhals, joblib et threadpoolctl; il faut figer la résolution complète ensemble. |
| ONNX Runtime | 1.31.1 CPU | Wheels `cp314` Windows x64 et ARM64 observées. Installer le paquet CPU `onnxruntime`, pas le paquet GPU; le guide officiel utilise `CPUExecutionProvider`. |
| MLflow | 3.17.2 complet | Dernier correctif observé et Python >=3.10 selon les métadonnées des paquets. La documentation de démarrage recommande une URI SQLite locale telle que `sqlite:///mlflow.db`. Le paquet `mlflow-skinny` est trop limité pour être le seul paquet d’une installation qui a besoin du serveur/UI et du backend SQL. |
| Tests / qualité | pytest 9.1.1; Ruff 0.17.3; mypy 2.4.1 | Versions stables observées, déclarées compatibles avec Python 3.14; ce sont des outils locaux gratuits, sans compte ou service en ligne requis. Le fournisseur CI demeure à identifier comme le demande le PDF. |

Références principales : [versions CPython Windows](https://www.python.org/downloads/windows/), [FAQ Django 5.2](https://docs.djangoproject.com/en/5.2/faq/install/), [correctifs Django 5.2](https://pypi.org/project/Django/5.2.18/), [installation ONNX Runtime Python](https://onnxruntime.ai/docs/get-started/with-python.html), [scikit-learn 1.9.1](https://pypi.org/project/scikit-learn/1.9.1/), [NumPy 2.5.4](https://pypi.org/project/numpy/2.5.4/), [pandas 3.1.0](https://pypi.org/project/pandas/3.1.0/), [SciPy 1.18.1](https://pypi.org/project/scipy/1.18.1/), [MLflow 3.17.2](https://pypi.org/project/mlflow/3.17.2/), [configuration MLflow locale](https://mlflow.org/docs/latest/ml/getting-started/running-notebooks/), [pytest 9.1.1](https://pypi.org/project/pytest/9.1.1/), [Ruff 0.17.3](https://pypi.org/project/ruff/0.17.3/), [mypy 2.4.1](https://pypi.org/project/mypy/2.4.1/).

## 3. Modèle et fichiers épinglés

### 3.1 Modèle de référence

- Dépôt public non gated : [`pirocheto/phishing-url-detection`](https://huggingface.co/pirocheto/phishing-url-detection).
- Révision immuable relevée dans l’API Hugging Face : **`44f3b19f705b52532e0aadf3d0d15dd892b8a2fb`** (révision du 1er décembre 2023).
- Fichier à considérer pour P4 : [`model.onnx` à cette révision](https://huggingface.co/pirocheto/phishing-url-detection/resolve/44f3b19f705b52532e0aadf3d0d15dd892b8a2fb/model.onnx).
- Métadonnées Hub : **23 547 864 octets**, SHA-256 **`7ff77a089b1af78dc1d4d8b9056fdbe9b4791a71f7e484e0317655d05f2d22b3`**. Vérifier ce SHA-256 après un futur téléchargement autorisé; l’empreinte publiée n’est pas une vérification du fichier local.
- Le README décrit un LinearSVM binaire, déclare la licence MIT, recommande ONNX plutôt que pickle et montre une inférence CPU dont l’indice de probabilité `1` est présenté comme la classe phishing. Les scores du modèle publiés par l’auteur **ne sont pas des résultats EM MLOps Deploy** et ne doivent pas être réutilisés comme tels, conformément au PDF.

**Écart de métadonnées à préserver :** la carte/`config.json` du dépôt identifie encore `model.pkl` comme fichier/format par défaut et signale `inference: false`, alors que le README recommande `model.onnx` et que ce fichier ONNX existe. Le choix de format reste aligné sur le PDF (ONNX seulement), mais le contrat exact de l’artefact doit être confirmé lors de P4 : entrées/sorties ONNX, ordre des classes et exécution sans requête réseau. Cela nécessite une vérification locale ultérieure de l’artefact exact; elle n’a pas été effectuée ici. **Ne pas charger `model.pkl`.**

### 3.2 Dataset Pirocheto associé

- Dépôt : [`pirocheto/phishing-url`](https://huggingface.co/datasets/pirocheto/phishing-url), licence CC BY 4.0; commit observé : **`1375d450d4540205ac11781b807249c9509739cd`**.
- Carte : 11 430 URLs, 87 caractéristiques, jeu équilibré annoncé, splits train/test aléatoires. Les unités sont des exemples de classification d’URL; la source décrit 56 variables URL, 24 variables de contenu de page et 7 issues de services externes.
- Fichiers Parquet au commit : `data/train.parquet` (**788 989 octets**, SHA-256 `79a776a41e7f5c8a51d24ec6802284887fbdee296c5e09e8d881fc6c4852cc43`) et `data/test.parquet` (**430 668 octets**, SHA-256 `8131f6e48b58136dac0222b419104d19d7d47938483d0a458403113750222a07`). Ces métadonnées proviennent de l’API du dépôt; aucun fichier n’a été téléchargé.
- Réserve : la carte de données comporte des métadonnées incohérentes (`pretty_name: TabNetone`, `size_categories: n<1K`) avec le texte et le nombre de lignes indiqués ailleurs. Vérifier les colonnes et le mapping de labels sur la copie future. Le split aléatoire fourni ne remplace pas le protocole par domaine requis pour l’évaluation PhiUSIIL.

## 4. Jeux de données, unités et recommandation d’usage

| Jeu / version consultée | Unité observée et labels | Taille / licence / décision proposée |
|---|---|---|
| **PhiUSIIL, UCI ID 967** | Une URL et sa page Web associée par ligne; **1 = légitime, 0 = phishing**. Ignorer `FILENAME`. | 235 795 instances, 54 caractéristiques; ZIP **14,7 MB**, CSV **54,2 MB**; CC BY 4.0. Candidat de référence P5 conformément au PDF. La page UCI n’expose pas un numéro de version de fichier immuable : au futur téléchargement, consigner date, nom exact et SHA-256, puis conserver l’original. |
| **RT-IoT2022, UCI ID 942** | Une observation de flux réseau bidirectionnel; `Attack_type` indique l’activité/classe, incluant normal et différents types d’attaque. Ce n’est ni une ligne paquet ni une URL. | 123 117 instances, 83 caractéristiques; ZIP **3,3 MB**, fichier décompressé **52,2 MB**; CC BY 4.0. Extension P6 du PDF; vérifier les comptages par classe avant toute évaluation. |
| **AIT Alert Data Set / AIT-ADS, Zenodo 8263181, v1** | Une alerte IDS issue de Suricata, Wazuh ou AMiner. `labels.csv` fournit les intervalles temporels des phases d’attaque par scénario; ce n’est pas d’emblée une étiquette indépendante sur chaque alerte. | 2 655 821 alertes synthétiques, huit scénarios; `ait_ads.zip` **96 202 946 octets** et `labels.csv` **3 703 octets**; CC BY 4.0 confirmée dans les métadonnées Zenodo. La décompression complète représente environ 2,8 GB d’après la liste des fichiers : commencer par un scénario borné comme le recommande le PDF. |
| **SALAD, Zenodo 18912306, v1** | Une alerte SOC; cibles distinctes disponibles, notamment `is_malicious`, `triage_decision` et `priority_score`. Ne pas confondre classification, triage et priorisation. | 2 778 424 alertes dérivées de CIC-IDS2017 et UNSW-NB15; jeux train/validation/test; total publié **920,8 MB**; CC BY 4.0. Benchmark secondaire uniquement, après audit de provenance/labels, conformément à la réserve du PDF. |
| **Microsoft GUIDE (Kaggle)** | Hiérarchie evidence → alert → incident. Les grades de triage sont au niveau incident; la priorisation est un classement relatif dans une file d’organisation. | Plus d’un million d’incidents avec labels de triage et environ 1,6 million d’alertes; le fichier Kaggle `GUIDE_Test.csv` consulté fait **1,09 GB**. La description annonce CDLA-Permissive-2.0, tandis que le champ Kaggle affiche « Other (specified in description) ». Maintenir le gate du PDF : ne pas l’utiliser avant clarification documentée des conditions et épinglage de la version exacte. |

Liens primaires : [PhiUSIIL UCI](https://archive.ics.uci.edu/dataset/967/phiusiil+phishing+url+dataset), [RT-IoT2022 UCI](https://archive.ics.uci.edu/dataset/942/rt-iot2022), [AIT-ADS Zenodo](https://zenodo.org/records/8263181) et [API des métadonnées AIT](https://zenodo.org/api/records/8263181), [SALAD Zenodo v1](https://zenodo.org/records/18912306) et [API des métadonnées SALAD](https://zenodo.org/api/records/18912306), [fiche Microsoft GUIDE sur Kaggle](https://www.kaggle.com/datasets/Microsoft/microsoft-security-incident-prediction).

### Conséquence sur les mesures

- Conserver des résultats séparés par **unité** : URL, flux réseau, alerte, incident ou classement dans une file. Ne pas présenter une métrique agrégée entre ces tâches hétérogènes.
- Pour la tâche phishing sur PhiUSIIL, appliquer d’abord le protocole du PDF : groupes de domaines gardés ensemble, doublons/fuites contrôlés, transformations ajustées sur train seulement, holdout temporel seulement si des dates fiables existent.
- Rapporter Macro-F1, précision et rappel par classe, PR-AUC et matrice de confusion. **Macro-F1 ≥ 0,90 est une cible prévisionnelle du PDF, ajustable après audit**, pas un résultat ni un seuil définitivement accepté. L’accuracy seule ne suffit pas.
- Pour les alertes, définir d’abord si le label porte sur l’alerte, l’incident ou la file; documenter le mapping exact et préserver le label source. Pour RT-IoT2022, définir avant modèle ce qui est « normal » et vérifier les comptages de `Attack_type`.

## 5. Faisabilité sur le PC déclaré

**Rapport système fourni par l’utilisateur — valeurs rapportées, non vérifiées indépendamment :** Windows 11 Professionnel 26H2 affiché/build 26300 (64 bits); HP ProBook 450 G5; Intel Core i5-8250U (4 cœurs/8 processeurs logiques); 23,86 GiB de RAM installés et 3,11 GiB disponibles au moment de la collecte; Intel UHD Graphics 620; volume C: NTFS 237,62 GiB au total, 17,5 GiB libres. Le rapport liste Python 3.11 et CPython 3.11.15 via uv, mais les sondes standards des interpréteurs sont indisponibles. Le rapport ne montre aucun volume externe; aucun ne doit être supposé disponible. Le canal exact de Windows et les paquets installés restent inconnus.

- Le modèle ONNX de référence et les fichiers PhiUSIIL/Pirocheto sont de taille modeste par rapport aux valeurs rapportées, mais seulement 17,5 GiB libres sur C: et 3,11 GiB de RAM disponibles au moment du relevé. La collecte n’établit pas l’espace réellement nécessaire à l’environnement et aux caches. La faisabilité d’installation/exécution n’est donc pas confirmée; revérifier l’état courant avant toute action autorisée. **Aucune durée d’entraînement ou performance n’est affirmée** sans mesure réelle, exigée par le cahier.
- Les versions complètes d’AIT-ADS ou SALAD tiennent théoriquement dans l’espace indiqué, mais le volume décompressé, les caches et les sorties MLflow comptent aussi. Pour AIT-ADS, le PDF recommande un scénario limité; GUIDE est un téléchargement d’au moins 1,09 GB pour le seul fichier test aperçu et son usage reste à clarifier.
- Aucun GPU n’est exigé par le chemin de référence CPU. Les informations GPU ne sont recueillies qu’à titre descriptif.
- Recommandation d’organisation ultérieure : code, environnement virtuel et SQLite sur un volume interne stable; dataset volumineux/archives et artefacts peu fréquents ne peuvent aller sur un disque externe qu’après confirmation de son existence, de sa lettre, de son système de fichiers et de l’espace disponible. Le rapport ne présente aucun disque externe. Ne pas installer de dépendances maintenant.

Le rapport `EM_MLOPS_DIAGNOSTIC_20261103_111832.json`, produit par la collecte locale et transmis par l’utilisateur, déclare les valeurs du tableau ci-dessus. Le rapport est un signal utile mais non une vérification indépendante du script : les sondes Python sont incomplètes, aucun inventaire de paquets n’est fourni et le texte comporte des caractères français mal encodés. Il n’établit ni le canal exact de Windows, ni l’existence d’un disque externe, ni la compatibilité de la pile complète. Le script n’a pas été exécuté dans le workspace agent et n’a pas été validé par un parseur PowerShell; l’utilisateur a fourni un rapport issu de son exécution locale. Ne pas relancer l’ancienne version. Si une nouvelle mesure devient nécessaire, fournir d’abord une procédure revue, exacte, en lecture seule, avec commande, emplacement et portée.

## 6. Décisions non résolues par la recherche seule

1. **Poste réel :** le rapport utilisateur décrit déjà Windows/build, architecture, CPU, RAM, C: et entrées Python. Restent à confirmer si une décision en dépend : canal exact Windows, versions/architectures exactes des interpréteurs, état courant de la RAM et du disque, éventuel volume externe. Le rapport ne fournit pas d’inventaire de paquets; ne pas relancer l’ancienne version du script.
2. **Artefact ONNX en pratique :** la page publique révèle une contradiction entre le README et les métadonnées/configuration du dépôt; seuls les octets du modèle épinglé, leur métadonnée ONNX et un contrôle hors réseau ultérieurs pourront confirmer le contrat et l’absence d’appels réseau. Aucun modèle n’a été téléchargé ou exécuté.
3. **Instantané UCI :** UCI fournit un identifiant de dataset et le nom/taille du fichier, pas un commit immuable de ce fichier dans la fiche consultée. Il faut enregistrer SHA-256 et date quand un téléchargement sera séparément autorisé.
4. **CI :** aucun dépôt GitHub, compte, runner ni budget n’est établi. Le PDF demande d’identifier le fournisseur; rester local pour l’instant. La documentation GitHub indique des runners standards gratuits pour les dépôts publics, alors que les dépôts privés ont des quotas selon le plan et une facturation possible au-delà; ce n’est pas une preuve qu’un compte/dépôt existe ni un choix de fournisseur.
5. **GUIDE :** la page Kaggle et sa description n’ont pas le même libellé de licence; le gate du PDF demeure. Pas besoin de prendre une décision personnelle pour poursuivre les données déjà retenues par le cahier.
6. **Intégration des dépendances :** les wheels et métadonnées de versions candidates ont été examinés pour Python 3.14 x64/ARM64; le poste utilisateur liste Python 3.11/3.11.15. Aucun environnement complet n’a été résolu/validé pour l’un ou l’autre. NumPy 2.5.4/SciPy 1.18.1 ne conviennent pas à Python 3.11; NumPy 2.4.6/SciPy 1.17.0 sont des alternatives documentées, mais l’ensemble doit encore être résolu. Le verrouillage se fera seulement après décision et autorisation distincte.

## 7. Actions expressément non effectuées

- Aucun téléchargement de modèle ou de dataset; aucune requête de téléchargement déclenchée.
- Aucun `pip install` de dépendance produit ou sur le PC de l’utilisateur; aucune création de `.venv`.
- Aucun entraînement, test produit, benchmark, démarrage Django/MLflow, déploiement ou CI.
- Aucun dépôt Git/GitHub, accès, compte, secret, PR ou push créé/utilisé.
- Aucun changement du PDF officiel; aucune modification d’exigence; aucune implémentation applicative.
- L’utilisateur a transmis un rapport JSON issu de son exécution Windows du script. L’agent n’a pas exécuté le script sur le PC et ne l’a pas validé avec un parseur PowerShell; le rapport indique des sondes Python incomplètes et un encodage dégradé. Ne pas relancer cette ancienne version. PowerShell n’est pas disponible dans le workspace agent pour une validation par parseur.
- Les artefacts R5 non-Markdown n’ont pas été ouverts, hachés ou analysés; `result=-1/1` reste opaque.

## 8. Sources consultées (pages primaires ou pages de dépôt)

Les versions/pages ont été consultées le 3 novembre 2026. Les pages sont susceptibles d’évoluer; les identifiants de commit et DOIs ci-dessus sont indiqués là où une version immuable est disponible.

- Cahier officiel : [PDF v3.0](CAHIER_DES_CHARGES_OFFICIEL_EM_MLOPS_DEPLOY.pdf), notamment §3–§8 et §11–§12.
- Python : [releases Windows](https://www.python.org/downloads/windows/); [documentation venv Python 3.14](https://docs.python.org/3.14/library/venv.html); [Python 3.11.18](https://www.python.org/downloads/release/python-31118/) (version de sécurité publiée le 25 octobre 2026, sans installateur officiel Windows selon la page consultée).
- Django : [compatibilité Python 5.2](https://docs.djangoproject.com/en/5.2/faq/install/); [Django 5.2.18 sur PyPI](https://pypi.org/project/Django/5.2.18/); [notes 5.2.8 — support Python 3.14](https://docs.djangoproject.com/en/5.2/releases/5.2.8/).
- MLflow : [MLflow 3.17.2](https://pypi.org/project/mlflow/3.17.2/); [démarrage local avec SQLite](https://mlflow.org/docs/latest/ml/getting-started/running-notebooks/); [distinction `mlflow-skinny`](https://pypi.org/project/mlflow-skinny/3.17.2/).
- Inférence/ML : [ONNX Runtime Python](https://onnxruntime.ai/docs/get-started/with-python.html) et [version PyPI 1.31.1](https://pypi.org/project/onnxruntime/1.31.1/); [scikit-learn 1.9.1](https://pypi.org/project/scikit-learn/1.9.1/); [NumPy 2.5.4](https://pypi.org/project/numpy/2.5.4/) et [NumPy 2.4.6](https://pypi.org/project/numpy/2.4.6/); [pandas 3.1.0](https://pypi.org/project/pandas/3.1.0/); [SciPy 1.18.1](https://pypi.org/project/scipy/1.18.1/) et [SciPy 1.17.0](https://pypi.org/project/scipy/1.17.0/). Les variantes 2.4.6/1.17.0 documentent le scénario Python 3.11 et ne valent pas résolution complète.
- Qualité : [pytest 9.1.1](https://pypi.org/project/pytest/9.1.1/); [Ruff 0.17.3](https://pypi.org/project/ruff/0.17.3/); [mypy 2.4.1](https://pypi.org/project/mypy/2.4.1/).
- Modèle : [carte du modèle](https://huggingface.co/pirocheto/phishing-url-detection); [métadonnées API avec blobs](https://huggingface.co/api/models/pirocheto/phishing-url-detection?blobs=true); [fichier ONNX à la révision retenue](https://huggingface.co/pirocheto/phishing-url-detection/blob/44f3b19f705b52532e0aadf3d0d15dd892b8a2fb/model.onnx).
- Dataset Pirocheto : [carte](https://huggingface.co/datasets/pirocheto/phishing-url); [arbre API au commit retenu](https://huggingface.co/api/datasets/pirocheto/phishing-url/tree/1375d450d4540205ac11781b807249c9509739cd?recursive=true&expand=false).
- UCI : [PhiUSIIL ID 967](https://archive.ics.uci.edu/dataset/967/phiusiil+phishing+url+dataset); [RT-IoT2022 ID 942](https://archive.ics.uci.edu/dataset/942/rt-iot2022).
- Alertes/incidents : [AIT-ADS Zenodo v1](https://zenodo.org/records/8263181) et [API AIT](https://zenodo.org/api/records/8263181); [SALAD Zenodo v1](https://zenodo.org/records/18912306) et [API SALAD](https://zenodo.org/api/records/18912306); [Microsoft GUIDE/Kaggle](https://www.kaggle.com/datasets/Microsoft/microsoft-security-incident-prediction).
- CI, non sélectionnée : [facturation et quotas GitHub Actions](https://docs.github.com/en/actions/concepts/billing-and-usage).
