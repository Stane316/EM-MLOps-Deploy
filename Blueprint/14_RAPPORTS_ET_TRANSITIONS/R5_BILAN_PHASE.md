# Bilan R5 — Données, modèle, entraînement et évaluation — EM MLOps Deploy

**Mis à jour :** 28 octobre 2026  
**Statut :** R5 incomplète ; audit R5-B achevé ; split seed12000 accepté (SRC-115/DEC-039). `RAW_CODE_ONLY` (`-1`/`1`) demeure la seule interprétation autorisée; aucun sens phishing/légitime n’est attribué. Après le GO distinct DEC-040, le run modèle a réussi **côté assistant** le 28-10-2026 (SRC-117); l’utilisateur accepte les chiffres déjà rapportés uniquement pour documentation raw-code-only (SRC-129/DEC-044). L’essai PC antérieur a été bloqué parce que `12000` avait été fourni comme chemin JSON. Aucun accès au PC, installation, transfert, publication ou déploiement. Le mapping sémantique et les droits/provenance amont restent inconnus ou à revoir.  
**Séquencement :** R6-A–F documentaire seulement (DEC-034). R7 spécifications documentaires sous DEC-045; recherche publique read-only/shortlist conditionnelle sous DEC-046; aucun composant sélectionné ni prototype/test/déploiement exécuté.  
**Gate :** le run assistant-side R5-D/E a été autorisé par DEC-040 et terminé avec `model_run_status=SUCCEEDED`; la revue documentaire des métriques brutes est résolue mais R5 reste ouverte jusqu’à la résolution des autres réserves de provenance/mapping. `--preview-report` doit recevoir le vrai chemin de `split_preview.json`, jamais `12000`. Le guide PC est fourni; l’assistant n’a pas exécuté sur le PC utilisateur.

## 1. État des lots

| Lot | Résultat actuel | Statut / limite |
|---|---|---|
| **R5-A — source, provenance, licence, autorisation** | Métadonnées UCI, DOI, provenance déclarée et CC BY 4.0 documentés. L’utilisateur a autorisé l’API `data.csv` pour R5-B, puis distinctement le DOCX UCI et l’article original des auteurs pour vérifier le mapping. | **Partiellement satisfait.** Ni le DOCX ni l’article n’établissent le mapping de `result` dans le CSV actuel ; droits amont, provenance par ligne et consentements éventuels restent à examiner. |
| **R5-B — audit du fichier exact** | CSV sélectionné, téléchargé, haché et audité structurellement dans l’espace isolé de la conversation ; rapport : [R5_AUDIT_CSV_UCI_327.md](../13_DATASETS_ET_RESULTATS/R5_AUDIT_CSV_UCI_327.md). Le DOCX UCI et l’article original ont aussi été consultés sous permissions distinctes, sans les traiter comme données. | **Audit structurel effectué.** Duplications et conflits détectés. Aucun audit juridique complet ni comparaison aux ARFF effectués. |
| **R5-C — protocole** | L’utilisateur indique que le protocole général a été validé auprès du responsable métier/technique et confirme la règle de groupe issue de l’audit. | **Protocole de groupement confirmé.** Chaque vecteur exact de 30 features reste dans un seul split ; conflits préservés. Sens métier des codes `result` encore inconnu. |
| **R5-D — baseline / entraînement** | Après GO explicite DEC-040, le script v0.1.1 a exécuté côté assistant la régression logistique L2 NumPy et la baseline majoritaire sur le split groupé seed12000 accepté; convergence en 9 itérations. | **RUN ASSISTANT-SIDE `SUCCEEDED`** (SRC-117); aucune installation. L’exécution est dans le sandbox assistant, pas sur le PC utilisateur. Le script et son hash n’ont pas été modifiés. |
| **R5-E — résultats / revue** | Métriques calculées uniquement sur les codes opaques `-1`/`1`; rapport et paramètres JSON sous `13_DATASETS_ET_RESULTATS/`. Exemple test logistic: accuracy 0,9457; balanced accuracy brute 0,9439; log-loss 0,1456; matrice `[[644,46],[44,922]]` en ordre `[-1,1]`. L’utilisateur accepte ces chiffres pour documentation raw-code-only (SRC-129/DEC-044). | **REVUE DOCUMENTAIRE ACCEPTÉE, RAW_CODE_ONLY.** Ce ne sont pas des métriques phishing/légitime; aucune revendication de performance réelle/production. Les autres gates R5 (mapping/droits/provenance) restent ouverts/bloqués. Aucun run PC par l’assistant; NumPy PC non vérifié. |

## 2. Artefacts et portées autorisées

### CSV UCI audité

- Artefact : UCI API `data.csv`, `https://archive.ics.uci.edu/static/public/327/data.csv`, dataset ID 327, DOI `10.24432/C51W2X` (SRC-096, SRC-102).
- L’utilisateur a autorisé ce seul CSV pour téléchargement/audit R5-B (DEC-029), puis une évaluation/entraînement **uniquement sur les codes opaques `-1`/`1`**. Il exécute lui-même sur son PC et demande aussi des contrôles assistant-side (DEC-036/037). Cela n’autorise aucun autre dataset/format, mapping sémantique, transfert cloud, publication ou accès distant de l’assistant au PC.
- Copie déjà auditée : `13_DATASETS_ET_RESULTATS/R5_DATASET_UCI_327_API.csv`, taille 800 200 octets, SHA-256 `35dd9aa6870643c292d68343d926869095292a7406d198305cae7435069b59c2`. Conservée sans modification ; voir [`R5_PROVENANCE_DONNEES.md`](../13_DATASETS_ET_RESULTATS/R5_PROVENANCE_DONNEES.md). Le script PC vérifie la même empreinte et n’utilise pas cette copie workspace.

### Document UCI officiel de description

- L’utilisateur a ensuite autorisé spécifiquement le téléchargement/la lecture du document `Phishing Websites Features.docx`, dataset 327, limitée à la description des features et au codage de `result` (DEC-031).
- URL : `https://archive.ics.uci.edu/ml/machine-learning-databases/00327/Phishing%20Websites%20Features.docx`.
- Copie : `02_RECHERCHE_ET_SOURCES/R5_SOURCE_DESCRIPTION_FONCTIONNALITES_UCI_327.docx`, 38 995 octets ; SHA-256 `f6f9326f45659a7b5ef947fa744cec2c379dbea17de56d34436312407faca43c` (SRC-104).
- Lecture en Python 3.13.16 avec `zipfile` et `xml.etree`, bibliothèque standard ; aucun paquet installé et aucun code du document exécuté. Le texte expose des descriptions/règles de caractéristiques, mais **ne définit pas `result` comme cible ni ne relie les codes `-1`/`1` aux classes métier**. Des règles qualitatives propres aux features qui utilisent les mots « phishing »/« legitimate » ne prouvent pas l’encodage du target.
- Ce DOCX est de la documentation, pas un deuxième fichier de données. Les URL d’exemple et les coordonnées d’auteurs qu’il contient n’ont pas été repris dans les livrables.

### Article original des auteurs (SRC-105)

- Sur autorisation distincte de l’utilisateur (DEC-032), l’article `An Assessment of Features Related to Phishing Websites using an Automated Technique` a été consulté en ligne dans sa version acceptée sur le dépôt officiel University of Huddersfield : notice `https://eprints.hud.ac.uk/id/eprint/16229/`, texte `https://eprints.hud.ac.uk/id/eprint/16229/1/The_7th_ICITST_2012_Conference_-An_Assessment_of_Features_Related_to_Phishing_Websites_using_an_Automated_Technique.pdf`. La notice IEEE est `https://ieeexplore.ieee.org/document/6470857`.
- Le papier décrit des règles de caractéristiques et une collecte de 2 500 URL dans son contexte expérimental ; il ne donne pas le mapping numérique `-1`/`1` de `result` du CSV UCI actuel (11 055 lignes), ni une preuve que son jeu expérimental correspond à cet export.
- Aucune copie locale de l’article n’a été conservée ; aucun artefact secondaire n’a servi à inférer le mapping. Les libellés qualitatifs du papier ne sont pas transposés aux codes bruts.

**Environnement des lectures initiales :** les contrôles de fichiers et le DOCX ont été traités dans l’espace isolé de la conversation, pas sur le HP de l’utilisateur; l’article a été consulté en ligne via le dépôt officiel. Aucun Colab/service externe ni installation. Un run assistant-side distinct a été exécuté ensuite sous DEC-040; aucun run sur le PC par l’assistant.

## 3. Résultats R5-B sur le CSV

| Contrôle | Résultat |
|---|---:|
| Lignes | 11 055 |
| Colonnes | 31 (30 caractéristiques + `result`) |
| Cellules vides | 0 |
| Valeurs non entières / malformées | 0 |
| Lignes de largeur incorrecte | 0 |
| Codes bruts dans `result` | `-1`: 4 898 (44,31 %) ; `1`: 6 157 (55,69 %) |
| Vecteurs distincts de 30 features | 5 785 |
| Lignes complètes uniques (features + target) | 5 849 |
| Groupes entièrement identiques | 2 637 groupes ; 5 206 répétitions excédentaires |
| Groupes de vecteurs répétés | 2 614 groupes ; 7 884 lignes au total dans ces groupes |
| Vecteurs avec les deux codes de cible | 64 groupes ; 357 lignes |
| Champs littéraux URL/domaine/identifiant dans le CSV | Aucun détecté ; les cellules du CSV sont numériques |

### Limites d’interprétation

- Les codes `-1` et `1` **ne sont pas associés à phishing/légitime**. Ni la description officielle UCI ni l’article original des auteurs ne donnent le mapping de `result` pour le CSV UCI actuel ; l’utilisateur indique ne disposer d’aucun document exact. L’utilisateur a maintenant choisi explicitement l’évaluation `RAW_CODE_ONLY` : des métriques sur les deux codes bruts sont permises, sans claim sémantique. Aucun mapping ne sera recherché dans un autre fichier/source pour ce run.
- Le CSV n’a ni clé de source, ni horodatage, ni identifiant par observation ; la provenance des lignes ne peut pas être reconstituée depuis ce fichier seul.
- L’absence d’URL brute dans le CSV ne prouve pas la licéité de la collecte, l’absence de consentement requis ou l’absence de tout risque privacy amont.
- Le CSV n’a pas été comparé aux ARFF ni à l’ancienne route UCI. L’écart historique (2 456 dans un aperçu indexé contre 11 055 dans la fiche courante) n’établit pas que `.old.arff` contient ces lignes (SRC-100).
- CC BY 4.0 et les permissions limitées de téléchargement/lecture ne constituent pas une revue des droits amont, une approbation d’entraînement ou une autorisation de publication (SRC-098).

## 4. Protocole R5-C confirmé — groupes et prévention de fuite

L’utilisateur indique que le protocole R5-C a été validé auprès du responsable métier/technique et confirme, après prise en compte de l’audit (DEC-031), la règle suivante :

1. définir les groupes à partir de la signature exacte des 30 caractéristiques ; chaque vecteur complet reste dans **une seule** partition ;
2. garder ensemble les lignes des 64 groupes conflictuels, sans déduplication ni réconciliation silencieuse des cibles ;
3. viser 70/15/15 au niveau groupe seulement si faisable ; le script exige une graine choisie/consignée, génère d’abord une prévisualisation agrégée et ne lance pas de modèle dans ce mode ;
4. l’utilisateur a examiné et accepté le split seed12000 (SRC-115/DEC-039); les parts groupes/lignes, supports bruts et conflits restent consignés. En cas de nouvelle objection ou de modification de partition, arrêter et demander une décision métier/technique avant tout entraînement.

**Preview groupé seed12000 :** généré côté assistant et rapporté réussi sur le PC utilisateur (SRC-114); comptes concordants. L’utilisateur a accepté ce split (SRC-115/DEC-039). Le JSON assistant-side [`13_DATASETS_ET_RESULTATS/R5_RESULTATS_PREVIEW_SPLIT_ASSISTANT_SEED_12000.json`](../13_DATASETS_ET_RESULTATS/R5_RESULTATS_PREVIEW_SPLIT_ASSISTANT_SEED_12000.json) a été déplacé localement dans `Blueprint/13_DATASETS_ET_RESULTATS/` sous DEC-041; le fichier reste exclu de Git par défaut. Le placement antérieur dans `results/` hors Blueprint/Git sous SRC-116 est historique. Après le GO distinct DEC-040, le run assistant-side R5-D/E a été exécuté avec ce preview; validation des empreintes/comptes/script : PASS. Aucun JSON du PC n’a été transféré et aucun run n’a eu lieu sur son PC.

## 5. Ressources PC rapportées par l’utilisateur

| Ressource | Valeur fournie |
|---|---|
| Modèle | HP ProBook 450 G5, x64 |
| OS | Windows 11 Pro x64, version 10.0.26300, build 26300 ; PowerShell 5.1 |
| CPU | Intel Core i5-8250U, 4 cœurs / 8 threads, fréquence max rapportée 1 800 MHz |
| RAM | 23,86 GB rapportés ; barrettes 16 GB + 8 GB DDR4-2400 |
| GPU | Intel UHD Graphics 620 ; mémoire GPU non rapportée |
| C: | 237,6 GB total, 25,5 GB libres |
| Python par `py` par défaut | 3.11.9 x64 ; CPython 3.11.15 via uv également présent |
| Paquets visibles | NumPy 2.2.1, pandas 2.2.3, Jupyter 1.1.1 ; `scikit-learn` et `scipy` absents dans l’environnement interrogé |
| Git | 2.53.0.windows.1 |

Ces informations sont déclarées par l’utilisateur et non vérifiées indépendamment (SRC-103). Elles suggèrent qu’un modèle tabulaire simple serait léger sur CPU, sans besoin manifeste de GPU, mais ce n’est pas un benchmark. Le PC n’a pas été utilisé par l’assistant ; le preview a été exécuté dans l’environnement assistant sur la copie hashée du CSV déjà autorisée. Le script n’exige que NumPy dans l’environnement d’exécution, n’installe rien et s’arrête si NumPy manque ; l’utilisateur a choisi de l’exécuter lui-même sur PC et demande aussi les contrôles assistant-side (SRC-112/113, DEC-036/037).

## 6. Gates encore ouverts

1. **Sens sémantique du target :** le DOCX UCI et l’article original (SRC-104–105) n’établissent pas le mapping de `result`; l’utilisateur confirme ne disposer d’aucun document exact (SRC-106). L’évaluation `RAW_CODE_ONLY` est toutefois explicitement autorisée (SRC-112/DEC-036) : uniquement codes `-1`/`1`, sans prétendre phishing/légitime. Toute évaluation sémantique demeure hors périmètre jusqu’à une nouvelle source/autorisation.
2. **R5-A — provenance/droits amont :** la chaîne de provenance, les droits des sources amont et la portée de diffusion restent à confirmer avec le responsable compétent ; la licence ne suffit pas à prouver ces faits.
3. **R5-D — exécution :** le run assistant-side est terminé sous DEC-040/SRC-117 sur l’unique CSV autorisé, seed12000, preview accepté, script v0.1.1; validation du preview PASS. Aucun accès distant au PC ni installation. Le test d’entraînement PC antérieur a été bloqué correctement par `--preview-report=12000`; le guide conserve le vrai chemin JSON local.
4. **R5-E — résultats/revue :** métriques raw-code-only produites sous `13_DATASETS_ET_RESULTATS/`; `model_run_status=SUCCEEDED`, convergence. L’utilisateur les accepte pour documentation uniquement (SRC-129/DEC-044); aucune interprétation sémantique, revendication phishing, approbation du modèle ou clôture R5 n’en découle.
5. **Colab/publication :** aucun transfert cloud, endpoint, publication ou partage de données/modèle n’est inclus.
6. **R6/R7 :** R6-A–F est livrée au niveau documentaire (DEC-034). Les spécifications R7 sont sous SRC-130/DEC-045; la recherche publique comparative/read-only et la shortlist conditionnelle ont été autorisées sous SRC-131/DEC-046. R7 est en recherche seulement; aucun composant n’est choisi et aucun prototype, test de service ou déploiement n’a été exécuté.

## 7. Livrables et QA

- [R5_STRATEGIE_DATASET_DEMO.md](../13_DATASETS_ET_RESULTATS/R5_STRATEGIE_DATASET_DEMO.md)
- [R5_PLAN_EVALUATION_CODE_BRUT.md](../05_ML_TRACKING_ET_ARTEFACTS/R5_PLAN_EVALUATION_CODE_BRUT.md)
- [R5_AUDIT_CSV_UCI_327.md](../13_DATASETS_ET_RESULTATS/R5_AUDIT_CSV_UCI_327.md)
- [R5_PREUVES_EXPERIENCE_MODELE.md](../05_ML_TRACKING_ET_ARTEFACTS/R5_PREUVES_EXPERIENCE_MODELE.md) — run assistant-side documenté; chiffres raw-code-only acceptés pour documentation limitée, sans mapping métier ni approbation
- [R5_GUIDE_EXECUTION_LOCALE.md](../12_SCRIPTS_ET_OUTILS/R5_GUIDE_EXECUTION_LOCALE.md) et [`12_SCRIPTS_ET_OUTILS/R5_SCRIPT_EVALUATION_RAW_CODE.py`](../12_SCRIPTS_ET_OUTILS/R5_SCRIPT_EVALUATION_RAW_CODE.py) — instructions/outil pour PC utilisateur et contrôles assistant-side; preview assistant-side et run assistant-side exécutés, aucun run PC par l’assistant.
- [`13_DATASETS_ET_RESULTATS/R5_RESULTATS_PREVIEW_SPLIT_ASSISTANT_SEED_12000.json`](../13_DATASETS_ET_RESULTATS/R5_RESULTATS_PREVIEW_SPLIT_ASSISTANT_SEED_12000.json) — preview agrégé accepté, seed12000, `model_run_status=NOT_RUN` (preview record), conservé sous `Blueprint/13_DATASETS_ET_RESULTATS/` et exclu de Git par défaut.
- [`13_DATASETS_ET_RESULTATS/R5_RESULTATS_RUN_ASSISTANT_20261028T001740Z.json`](../13_DATASETS_ET_RESULTATS/R5_RESULTATS_RUN_ASSISTANT_20261028T001740Z.json) — rapport réel du run assistant-side autorisé (DEC-040), métriques `RAW_CODE_ONLY`; voir aussi [`13_DATASETS_ET_RESULTATS/R5_PARAMETRES_MODELE_ASSISTANT_20261028T001740Z.json`](../13_DATASETS_ET_RESULTATS/R5_PARAMETRES_MODELE_ASSISTANT_20261028T001740Z.json).
- [R5_PREPARATION_PHASE.md](R5_PREPARATION_PHASE.md)
- [R6_PREPARATION_PHASE.md](R6_PREPARATION_PHASE.md) — suivi des lots R6-A–F documentaires ; voir aussi [R6_BILAN_PHASE.md](R6_BILAN_PHASE.md)
- [R7_PREPARATION_PHASE.md](R7_PREPARATION_PHASE.md) — préparation R7 seulement ; aucun déploiement/test lancé.
- Registres actualisés : SRC-096–117 et SRC-129, DEC-026–040 et DEC-044, Q-021/Q-022/Q-028–038, RSK-026, RSK-036–048. Q-038 est résolue uniquement pour l’acceptation documentaire des chiffres `RAW_CODE_ONLY`; les identifiants ne signifient ni mapping sémantique ni approbation.
- **QA documentaire post-consultation de l’article — PASS (27-10-2026)** : 38 fichiers Markdown sous `docs/`, 99 liens locaux valides, 84 tableaux Markdown valides et sans largeur incohérente ; 0 référence locale brisée et 0 identifiant de registre manquant. Séquences continues sans doublon SRC-001–105 / DEC-001–033 / Q-001–030 / RSK-001–040. Les tailles et empreintes du CSV/DOCX concordent avec le README et le registre ; aucune copie locale de l’article n’est revendiquée. Cette QA ne valide pas les liens externes, les droits amont, l’inventaire PC, ni un résultat de modèle.
- **QA post-demande R5/R7 — PASS (27-10-2026, avant SRC-112)** : 46 fichiers Markdown, 140 liens locaux valides, 93 tableaux sans rangée incohérente ; JSON R6-A syntaxiquement valide avec Python standard library ; registres continus SRC-001–111 / DEC-001–035 / Q-001–036 / RSK-001–046, sans doublons ni références ID absentes ; hashes/tailles du CSV et du DOCX conformes. Cette QA est historique et ne couvre pas les mises à jour suivantes.
- **QA statique antérieure à l’exécution du preview — PASS (27-10-2026, historique)** : 47 fichiers Markdown sous `docs/`, 153 liens et 98 tableaux alors vérifiés ; script v0.1.0 AST parse. Cette photo précède la découverte du bug d’arrondi et la correction v0.1.1 ; elle n’est pas la QA courante.
- **QA finale post-preview — PASS (27-10-2026)** : 47 Markdown sous `docs/` (50 workspace), 163 liens locaux / 0 cassé, 102 tableaux / 0 largeur incohérente ; JSON R6-A parse ; script AST PASS ; registres continus sans doublon/référence manquante SRC-001–113 / DEC-001–037 / Q-001–036 / RSK-001–046. Rerun `--preview-only` identique au rapport enregistré hors horodatage ; seed12000, groupes 4050/868/867, lignes 7711/1688/1656, `model_run_status=NOT_RUN`. SHA-256 CSV `35dd9aa6870643c292d68343d926869095292a7406d198305cae7435069b59c2`, script v0.1.1 `6c58d5ea75f303432f32b762ffb06166953281e9848e8a97645e02c943b189f2`, preview `534c5ff618ff9db3a2cac28e343027e36f0a8b1373057e944283be4878fdaebd`. Cette QA ne valide ni entraînement/métrique, PC/NumPy, droits amont, sécurité/performance, liens externes ou contrôles internes.

**Conclusion :** le mapping sémantique demeure `UNKNOWN`; seule la voie raw-code `-1`/`1` est autorisée. L’assistant a corrigé l’arrondi de v0.1.0 en v0.1.1; le preview seed12000 est reproductible, les comptes PC rapportés concordent et le split est accepté (SRC-115/DEC-039). Après GO séparé DEC-040, le run assistant-side a réussi (SRC-117), avec résultats bruts conservés sous `13_DATASETS_ET_RESULTATS/`. L’utilisateur accepte ces chiffres uniquement pour documentation raw-code-only (SRC-129/DEC-044); ils ne représentent pas une performance phishing/légitime. Droits amont, mapping et validation interne demeurent ouverts/bloqués. Aucun run n’a été effectué sur le PC utilisateur. R5 reste incomplète; R7 dispose de spécifications documentaires sous SRC-130/DEC-045 et recherche publique comparative/read-only sous SRC-131/DEC-046. R7 est `IN PROGRESS`; la première shortlist publique conditionnelle attend validation utilisateur; aucun composant n’est sélectionné ni exécuté.
