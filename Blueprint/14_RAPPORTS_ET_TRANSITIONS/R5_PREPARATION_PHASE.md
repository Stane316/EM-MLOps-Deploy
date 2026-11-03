# Fiche de préparation R5 — Données, modèle, entraînement et évaluation — EM MLOps Deploy

**Mise à jour :** 28 octobre 2026  
**Statut actuel :** R5 incomplète ; CSV audité ; mapping de `result` toujours inconnu ; group-split accepté. `RAW_CODE_ONLY` demeure la seule portée. Après GO explicite DEC-040, le run R5-D/E a réussi côté assistant le 28-10-2026 (SRC-117); l’utilisateur accepte les chiffres uniquement pour documentation brute (SRC-129/DEC-044). Aucun run modèle sur le PC utilisateur. L’essai PC antérieur a été bloqué parce que `12000` était fourni comme chemin JSON.  
**Gates :** l’assistant n’accède pas au PC ; aucune installation, Colab/cloud, transfert ou autre donnée. NumPy PC est déclaré mais non vérifié. Le split seed12000 est accepté (SRC-115/DEC-039); le run assistant-side est autorisé et exécuté. L’acceptation documentaire ne vaut ni mapping sémantique, ni validation métier/de production, ni résolution des droits/provenance; ces gates restent ouverts/bloqués.  
**Séquence :** R6-A–F documentaire (DEC-034); spécifications R7 sous SRC-130/DEC-045, puis recherche publique read-only et recommandations conditionnelles sous SRC-131/DEC-046. R7 est `IN PROGRESS`; la première shortlist publique est produite et attend validation utilisateur; aucun composant choisi ni prototype/test/déploiement exécuté. R5 n’est pas clôturée.

## 1. Intitulé, objectif et raison d’être

- **Titre du Plan directeur :** R5 — Données, modèle, entraînement et évaluation.
- **Objectif :** définir une voie légitime, légère, mesurable et reproductible pour entraîner/évaluer une référence uniquement si toutes les autorisations requises sont en place.
- **Raison d’être :** les métriques dépendent de la provenance, des labels, du split et de l’adéquation des données ; une licence publique seule ne suffit pas à autoriser toute utilisation.
- **Contexte R3 :** C1/UCI Phishing Websites comme candidat de démonstration ; C0 synthétique indépendant comme repli possible, non généré.
- **Contexte R4 :** runner simple et MLflow OSS étaient en shortlist conditionnelle ; aucune stack n’est adoptée par cette fiche.

## 2. État réel des lots R5

| Lot | État | Limite / prochaine étape |
|---|---|---|
| **R5-A — provenance/autorisation** | Recherche documentaire partielle sur UCI, DOI, provenance déclarée et CC BY 4.0 ; utilisateur a autorisé `data.csv` pour audit puis, séparément, le DOCX UCI et l’article original pour consulter le codage cible. | Ni le DOCX ni l’article n’établissent le mapping cible du CSV actuel ; droits des sources amont, portée de publication et validation interne plus large non établis. |
| **R5-B — audit** | CSV audité dans l’espace isolé ; DOCX UCI et article original consultés séparément sous permissions limitées, sans copie locale de l’article. | Voir `../04-recherche-ml-et-donnees/AUDIT_FICHIER_UCI_API_DATA_CSV.md`. Aucun ARFF/ZIP ni autre dataset utilisé ; aucun mapping trouvé. |
| **R5-C — protocole** | L’utilisateur indique qu’il a été validé auprès du responsable métier/technique et confirme le group-split après audit. | Grouper par vecteur exact, préserver les conflits, aucune déduplication/réconciliation silencieuse. L’utilisateur autorise maintenant `RAW_CODE_ONLY` sur `-1`/`1` ; mapping sémantique inconnu, aucun claim phishing/légitime (SRC-112, DEC-036). |
| **R5-D — baseline/entraînement** | Après GO DEC-040, le script v0.1.1 a exécuté côté assistant la régression logistique L2 et la baseline majoritaire sur le CSV exact et le split seed12000 accepté; convergence en 9 itérations. | **RUN ASSISTANT-SIDE `SUCCEEDED`** (SRC-117); aucun paquet installé. Run assistant uniquement, pas sur le PC. L’essai PC antérieur a été bloqué par `--preview-report=12000`. |
| **R5-E — revue résultats** | Métriques calculées sur les codes opaques `-1`/`1`; rapport/paramètres sous `13_DATASETS_ET_RESULTATS/`; acceptées par l’utilisateur pour documentation seulement (SRC-129/DEC-044). | **REVUE DOCUMENTAIRE ACCEPTÉE, RAW_CODE_ONLY.** Test logistic: accuracy 0,9457; balanced accuracy brute 0,9439; log-loss 0,1456; confusion `[[644,46],[44,922]]` ordre `[-1,1]`. Aucun sens phishing/légitime, claim réel ou validation de production. |

## 3. Artefact autorisé et constats R5-B

- L’utilisateur a sélectionné/autorisé le **seul UCI API `data.csv`**, URL exacte `https://archive.ics.uci.edu/static/public/327/data.csv`, pour l’audit R5-B puis un run `RAW_CODE_ONLY` sous DEC-040, exécuté côté assistant (SRC-117). Toute exécution locale par l’utilisateur reste sous son contrôle. Cela n’autorise pas d’autres données/artefacts, mapping sémantique, accès distant, installation de paquets, transfert cloud ou publication.
- Copie CSV : `13_DATASETS_ET_RESULTATS/R5_DATASET_UCI_327_API.csv`, 800 200 octets ; SHA-256 `35dd9aa6870643c292d68343d926869095292a7406d198305cae7435069b59c2`.
- L’utilisateur a ensuite autorisé séparément le DOCX officiel `Phishing Websites Features.docx` pour examiner features/`result` ; copie `02_RECHERCHE_ET_SOURCES/R5_SOURCE_DESCRIPTION_FONCTIONNALITES_UCI_327.docx`, 38 995 octets, SHA-256 `f6f9326f45659a7b5ef947fa744cec2c379dbea17de56d34436312407faca43c` (SRC-104). Il décrit les features mais ne donne pas le mapping des codes `-1`/`1`.
- Après une nouvelle autorisation spécifique (DEC-032), l’article original des auteurs a été consulté en ligne dans sa version acceptée sur le dépôt officiel University of Huddersfield (notice `https://eprints.hud.ac.uk/id/eprint/16229/`, texte `https://eprints.hud.ac.uk/id/eprint/16229/1/The_7th_ICITST_2012_Conference_-An_Assessment_of_Features_Related_to_Phishing_Websites_using_an_Automated_Technique.pdf`, SRC-105). Il décrit des règles de features/une collecte de 2 500 URL dans son contexte, mais ne définit pas le mapping de `result` pour le CSV UCI actuel ; aucune copie locale n’a été conservée.
- Lecture en Python 3.13.16 avec bibliothèque standard dans l’espace de travail isolé de la conversation ; **pas sur le HP de l’utilisateur**, pas de Colab et aucun paquet installé. Provenance des fichiers : `13_DATASETS_ET_RESULTATS/R5_PROVENANCE_DONNEES.md`.
- 11 055 lignes × 31 colonnes (30 caractéristiques + `result`) ; aucune cellule vide ou non entière, aucune ligne mal formée. Codes bruts `result`: `-1` = 4 898 ; `1` = 6 157. **Aucun sens métier n’est attribué à ces codes.**
- 5 206 répétitions excédentaires de lignes complètes ; 5 785 vecteurs distincts ; 64 vecteurs de caractéristiques sont associés aux deux codes cibles (357 lignes). Le preview seed12000 assistant-side et le preview PC rapporté concordent; le split a été accepté, puis utilisé par le run assistant-side autorisé (DEC-040/SRC-117).
- Aucun champ URL brut ou identifiant d’observation trouvé dans le CSV. Cela ne permet pas de conclure à l’absence de risque privacy/provenance dans les données sources.
- `Phishing Websites Features.docx` a été téléchargé et consulté sous permission spécifique ; l’article original a été consulté séparément en ligne sur le dépôt officiel University of Huddersfield (SRC-105), sans copie locale. Les artefacts de données Huddersfield (ARFF/fichiers de dataset) et le ZIP UCI n’ont pas été consultés ni téléchargés. Le mapping cible ne sera pas extrapolé d’une source secondaire.

## 4. Questions R5 et gates encore ouverts

1. **Mapping / sémantique :** le DOCX officiel et l’article original ne mappent pas `-1`/`1` au `result` du CSV actuel ; l’utilisateur n’a pas de document exact (SRC-106). L’utilisateur autorise exclusivement le mode brut `-1`/`1` (SRC-112/DEC-036), sans aucun claim phishing/légitime ; l’évaluation sémantique demeure bloquée.
2. **Groupes et conflits :** previews assistant-side et PC rapporté seed12000 concordent; le JSON assistant-side est [`13_DATASETS_ET_RESULTATS/R5_RESULTATS_PREVIEW_SPLIT_ASSISTANT_SEED_12000.json`](../13_DATASETS_ET_RESULTATS/R5_RESULTATS_PREVIEW_SPLIT_ASSISTANT_SEED_12000.json). L’utilisateur a accepté le split après revue (SRC-115/DEC-039); tailles, supports et conflits restent consignés. Ce split exact a ensuite été utilisé pour le run assistant-side autorisé sous DEC-040 (SRC-117).
3. **Environnement / machine :** l’assistant exécute dans son propre environnement selon SRC-113/DEC-037 ; n’accède pas au PC. L’utilisateur rapporte Python 3.11.9/NumPy 2.2.1 et a exécuté le preview localement ; versions PC non vérifiées indépendamment. Aucune installation ; si NumPy manque, arrêter.
4. **Exécution :** le preview assistant-side et le preview PC rapporté concordent ; le split est accepté (SRC-114/115, DEC-039). Après GO assistant-side DEC-040, R5-D/E a réussi et les métriques raw-code-only sont dans `13_DATASETS_ET_RESULTATS/` (SRC-117). L’utilisateur accepte les chiffres pour documentation seulement (SRC-129/DEC-044), sans sens métier ni approbation; les droits/provenance amont restent à résoudre. L’essai PC antérieur a été bloqué car `12000` remplaçait le chemin `r5_outputs/r5_split_preview_20261027T232143Z/split_preview.json`. Aucun accès distant ni run sur le PC par l’assistant.
5. **Services/diffusion :** aucun transfert vers Colab/cloud, service externe, publication ou partage de données/artefacts sans accord distinct.
6. **Confidentialité et droits amont :** distinguer licence CC BY 4.0, autorisation raw-code-only, droits amont et éventuelles permissions internes ; aucune conformité globale n’est déduite de la licence.

## 5. Ressources PC déclarées

Selon les sorties PowerShell fournies par l’utilisateur (SRC-103, non vérifiées indépendamment) : HP ProBook 450 G5 ; Windows 11 Pro x64, version 10.0.26300, build 26300 ; Intel Core i5-8250U, 4 cœurs/8 threads ; RAM 23,86 Go ; Intel UHD 620 ; 25,5 Go libres ; Python 3.11.9 par `py`, autre CPython 3.11.15 via uv ; NumPy 2.2.1, pandas 2.2.3, Jupyter 1.1.1 ; scikit-learn/SciPy absents de l’environnement interrogé ; Git 2.53.0.

Ce profil semble adapté à des références tabulaires CPU simples, sans besoin manifeste de GPU ; ce n’est pas un benchmark du PC. L’assistant a exécuté le script dans son propre environnement, pas sur le HP. L’inventaire PC/NumPy reste déclaratif. Aucun package ne sera installé ; si NumPy manque localement, l’exécution s’arrête. Les commandes en lecture seule sont archivées sous `../04-recherche-ml-et-donnees/COMMANDES_INVENTAIRE_PC_POWERSHELL.md`.

## 6. Protocole de travail et critères de sortie

Le protocole général R5-C est déclaré validé ; l’utilisateur confirme le group-split et la conservation des conflits (DEC-031). Chaque vecteur exact de 30 caractéristiques reste dans une seule partition ; pas de split par lignes ni de déduplication/réconciliation silencieuse. Le script prévisualise un split 70/15/15 au niveau groupe (arrondi entier) et rapporte parts de lignes/supports. L’utilisateur choisit la graine, examine les agrégats et arrête si le split n’est pas défendable. Le mapping sémantique de `result` reste inconnu ; la voie autorisée est uniquement raw-code-only.

Critères de sortie R5 :

- provenance/licence/permission et limites clairement documentées ;
- target représenté uniquement par les codes bruts `-1`/`1`, sans mapping phishing/légitime ;
- split groupé et contrôle de fuite justifiés ; conflits préservés ;
- modèle/métriques uniquement s’ils sont réellement produits sous un GO traçable par l’utilisateur ou l’assistant, puis revus ; aucune métrique inventée ou claim de production ;
- bilan/preuves synchronisés après le run; Q-038 est résolue pour l’acceptation documentaire `RAW_CODE_ONLY` (SRC-129/DEC-044), mais R5 reste ouverte tant que les réserves de mapping, droits/provenance et autres gates ne sont pas résolues. Tout run PC éventuel reste entièrement contrôlé par l’utilisateur; l’assistant n’y accède pas.

Références : `../04-recherche-ml-et-donnees/PLAN_ENTRAINEMENT_EVALUATION.md`, `STRATEGIE_DATASET_MODELE_DEMO.md`, `PREUVES_EXPERIENCE_MODELE.md`, `BILAN_R5.md`, `GUIDE_EXECUTION_LOCALE_R5.md` et `12_SCRIPTS_ET_OUTILS/R5_SCRIPT_EVALUATION_RAW_CODE.py`.

## 7. Hors périmètre / prochaines phases

Aucune donnée interne, alerte réelle, URL live, donnée client, corpus autre, transfert cloud, modèle déployé ou action cyber. R6-A–F est livrée au niveau documentaire ; voir le bilan et la fiche R6 courants. Les spécifications documentaires R7 sont rédigées sous SRC-130/DEC-045; la recherche publique comparative/shortlist conditionnelle a été autorisée sous SRC-131/DEC-046. R7 est `IN PROGRESS`; la première shortlist publique conditionnelle est produite et attend validation utilisateur; aucun composant choisi ni prototype/test/déploiement exécuté. R5 ne sera pas `COMPLETE` avant résolution des réserves de mapping sémantique, droits/provenance et autres gates. La revue Q-038 est résolue uniquement pour l’acceptation documentaire des métriques brutes (SRC-129/DEC-044); toute exécution PC éventuelle reste contrôlée par l’utilisateur.
