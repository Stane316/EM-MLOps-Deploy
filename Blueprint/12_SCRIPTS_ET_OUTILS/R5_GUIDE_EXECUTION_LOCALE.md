# Guide d’exécution locale R5 — codes bruts uniquement

**Mis à jour :** 28 octobre 2026  
**Statut :** script inchangé v0.1.1; previews assistant-side et PC rapporté seed12000 concordants; split accepté (SRC-114/115, DEC-039). Après GO DEC-040, un run assistant-side a réussi le 28-10-2026; le rapport et les paramètres sont `13_DATASETS_ET_RESULTATS/R5_RESULTATS_RUN_ASSISTANT_20261028T001740Z.json` et `13_DATASETS_ET_RESULTATS/R5_PARAMETRES_MODELE_ASSISTANT_20261028T001740Z.json` (SRC-117). Ce run n’a pas été exécuté sur le PC utilisateur. Le premier essai PC d’entraînement avait été bloqué car `12000` avait été saisi comme chemin `--preview-report`. Ce guide conserve la commande pour une éventuelle exécution contrôlée par l’utilisateur sur son PC; l’assistant n’y accède pas. `result` reste sémantiquement inconnu; seuls les codes opaques `-1`/`1` sont permis. R7 reste préparatoire.  
**Script :** [`12_SCRIPTS_ET_OUTILS/R5_SCRIPT_EVALUATION_RAW_CODE.py`](R5_SCRIPT_EVALUATION_RAW_CODE.py), version `0.1.1`. SHA-256 du fichier livré : `6c58d5ea75f303432f32b762ffb06166953281e9848e8a97645e02c943b189f2`.  
**Dépendance :** NumPy existant uniquement ; le script n’installe rien et n’appelle aucun service externe.

## 1. Portée autorisée et limites

- L’unique entrée admise est le fichier exact UCI API `data.csv` du dataset 327 : <https://archive.ics.uci.edu/static/public/327/data.csv>.
- SHA-256 attendu : `35dd9aa6870643c292d68343d926869095292a7406d198305cae7435069b59c2` ; taille attendue : **800 200 octets**. Le script vérifie les deux valeurs et les comptes de l’audit R5-B. Il s’arrête si l’un diffère, sans accepter de substitut silencieux.
- `result` est traité exclusivement comme deux codes opaques `-1` et `1`. Aucun ne sera appelé « phishing » ou « légitime » ; aucun mapping n’est inféré ou chargé depuis un autre fichier.
- Les lignes sont regroupées selon leur vecteur exact de 30 caractéristiques. Un groupe entier, y compris tout groupe à codes conflictuels, reste dans une seule partition ; aucune ligne n’est supprimée ni corrigée.
- Le premier passage ne fait qu’une **prévisualisation agrégée** du split. Aucun entraînement ou métrique n’est effectué dans ce mode. L’entraînement demande une seconde commande explicite, après revue humaine de la prévisualisation.
- Le script n’effectue aucune requête réseau et ne téléverse aucun fichier. Les sorties sont écrites sur le PC de l’utilisateur. Pas de Colab, cloud, endpoint, publication ou accès distant.
- Les résultats sur ce jeu éducatif ancien ne démontreront ni une performance réelle de détection de phishing, ni une aptitude à la production.

## 2. Prérequis — ne rien installer

Les sorties du PC communiquées auparavant indiquaient Python 3.11.9 et NumPy 2.2.1, mais elles sont déclaratives et n’ont pas été vérifiées par l’assistant. Le script utilise NumPy ainsi que la bibliothèque standard Python ; `scikit-learn`, SciPy, pandas, Git et Jupyter ne sont pas requis.

Vérifier localement :

**Windows PowerShell**

```powershell
py -3.11 --version
py -3.11 -c "import numpy; print(numpy.__version__)"
```

**macOS/Linux**

```bash
python3.11 --version
python3.11 -c 'import numpy; print(numpy.__version__)'
```

Si Python ou NumPy manque, **arrêter**. Ce guide n’autorise pas l’installation d’un package. Ne lance pas `pip install`, `uv add` ou un installateur ; demande une autorisation distincte si une installation est nécessaire.

## 3. Préparer les deux fichiers sur le PC

1. Comme tu as récupéré tout le workspace, conserve l’arborescence : le script est dans `12_SCRIPTS_ET_OUTILS\R5_SCRIPT_EVALUATION_RAW_CODE.py` et le CSV que tu as téléchargé est à la racine sous `data.csv`. Lance les commandes ci-dessous depuis la racine `EM MLops Deploy`; ne cherche pas le script directement à la racine.
2. **Vérifie que ta copie locale est la v0.1.1** (la v0.1.0 avait un bug d’arrondi corrigé). Depuis cette racine, `Get-FileHash -Algorithm SHA256 '.\12_SCRIPTS_ET_OUTILS\R5_SCRIPT_EVALUATION_RAW_CODE.py'` doit afficher `6c58d5ea75f303432f32b762ffb06166953281e9848e8a97645e02c943b189f2`. Sous macOS/Linux, `sha256sum ./12_SCRIPTS_ET_OUTILS/R5_SCRIPT_EVALUATION_RAW_CODE.py` doit afficher le même hash. Si le hash diffère, arrête et remplace le script par la version 0.1.1 du workspace avant toute exécution.
3. Si tu préfères un dossier indépendant, tu peux copier le script à côté de `data.csv` et enlever `12_SCRIPTS_ET_OUTILS\` de la commande. Le script ne télécharge aucune donnée.

**Windows PowerShell** — depuis le dossier de travail :

```powershell
Invoke-WebRequest -Uri 'https://archive.ics.uci.edu/static/public/327/data.csv' -OutFile '.\data.csv'
(Get-Item '.\data.csv').Length
Get-FileHash -Algorithm SHA256 '.\data.csv'
```

**macOS/Linux** :

```bash
curl -fL 'https://archive.ics.uci.edu/static/public/327/data.csv' -o data.csv
wc -c < data.csv
sha256sum data.csv
```

La taille doit être `800200` octets et le SHA-256 doit être celui indiqué en section 1. Le script répète ces contrôles avant tout split. Si une vérification échoue, ne modifie pas les valeurs attendues dans le script et ne cherche pas un autre fichier : arrête-toi et demande une revue.

## 4. Choisir et consigner une graine avant le split

La graine `12000` a été rapportée comme choix utilisateur et sert au preview assistant-side de comparaison (SRC-113). Pour le même résultat sur le PC, conserve-la exactement ; ne change pas la graine pour améliorer un futur score.

**PowerShell :**

```powershell
$Seed = 12000
```

**macOS/Linux :**

```bash
SEED=12000
```

Si `12000` n’était pas la graine voulue, arrête-toi et fais corriger/consigner ce choix avant de comparer ou d’entraîner.

## 5. Étape obligatoire — prévisualiser et revoir le split

**PowerShell :**

```powershell
py -3.11 .\12_SCRIPTS_ET_OUTILS\R5_SCRIPT_EVALUATION_RAW_CODE.py --csv .\data.csv --seed $Seed --preview-only
```

**macOS/Linux :**

```bash
python3.11 ./12_SCRIPTS_ET_OUTILS/R5_SCRIPT_EVALUATION_RAW_CODE.py --csv ./data.csv --seed "$SEED" --preview-only
```

Cette étape revérifie le fichier et l’audit, puis crée un répertoire local `r5_outputs/r5_split_preview_.../` contenant uniquement `split_preview.json` (résumé agrégé, sans lignes ou identifiants). La commande affiche le dossier de sortie : conserve le chemin du fichier `split_preview.json`, qui sera obligatoire pour l’étape d’entraînement. Aucun modèle ni score n’est calculé.

Pour comparaison, un preview réellement produit par l’assistant avec le script `0.1.1`, le même CSV hashé et la graine `12000` est conservé ici : [`13_DATASETS_ET_RESULTATS/R5_RESULTATS_PREVIEW_SPLIT_ASSISTANT_SEED_12000.json`](../13_DATASETS_ET_RESULTATS/R5_RESULTATS_PREVIEW_SPLIT_ASSISTANT_SEED_12000.json). C’est un aperçu agrégé, pas un entraînement ni un résultat de modèle.

Le 28-10-2026, l’utilisateur rapporte son preview PC réussi dans `r5_outputs/r5_split_preview_20261027T232143Z`; les comptes correspondent au JSON assistant-side. Aucun fichier PC n’a été transféré au workspace. L’essai PC d’entraînement a été bloqué parce que la graine `12000` était saisie comme chemin de `--preview-report`. L’utilisateur a ensuite accepté le split (SRC-115/DEC-039) et donné un GO distinct pour un run côté assistant (DEC-040), exécuté avec succès (SRC-117). Cela n’a pas exécuté sur le PC de l’utilisateur.

Si Python affiche `can't open file ... R5_SCRIPT_EVALUATION_RAW_CODE.py`, le script ne s’est pas lancé et aucun preview n’a été créé : depuis la racine du workspace, utilise le chemin `12_SCRIPTS_ET_OUTILS\R5_SCRIPT_EVALUATION_RAW_CODE.py`. Le chemin JSON PC rapporté est `r5_outputs/r5_split_preview_20261027T232143Z/split_preview.json` (pas `12000`). Le split est accepté (SRC-115/DEC-039). DEC-040 autorise le run assistant-side seulement; cela n’exécute aucune commande sur ton PC. Vérifie le fichier avec `Test-Path $PreviewReport`; cette section décrit une action locale sous ton contrôle, sans accès distant ni transfert de résultat au workspace.

Examine les nombres et proportions de **groupes et de lignes**, les supports des deux codes bruts dans chaque partition et le nombre de groupes conflictuels. Les groupes sont triés de manière déterministe, puis répartis aléatoirement avec la graine choisie : cible 70/15/15 au niveau des groupes, sans casser un groupe. La répartition en lignes peut différer puisque les tailles de groupes varient. Le script n’effectue pas de stratification et ne décide pas si la répartition réelle est métier/techniquement défendable.

- Si une partition n’a pas les deux codes bruts, le script s’arrête avant le modèle.
- Si les proportions/supports observés ne sont pas défendables, si tu as un doute sur les 64 groupes conflictuels, ou si le split n’est pas raisonnablement proche de l’objectif, **ne lance pas l’étape suivante**. Transmets seulement le résumé agrégé utile pour demander une décision ; ne transmets pas de lignes ou de valeurs de caractéristiques.
- Le split est accepté (SRC-115/DEC-039) et le run assistant-side a été autorisé/exécuté sous DEC-040/SRC-117. La commande ci-dessous est une exécution distincte sur ton PC, sous ton contrôle; l’assistant n’accède pas à la machine et ne l’exécutera pas à distance.

## 6. Run local optionnel — commande sur le PC de l’utilisateur

Le run assistant-side a déjà été autorisé/exécuté sous DEC-040, mais il n’a ni touché ni exécuté de commande sur le PC. Si tu choisis d’effectuer aussi un run local, c’est toi qui lances la commande ci-dessous dans ton environnement; l’assistant ne peut pas y accéder. Réutilise **le même** CSV exact, la graine `12000`, le chemin local du preview rapporté et le script v0.1.1. Le script vérifie taille/hash du CSV, seed, comptes, partitions et hash du script avant d’entraîner.

**PowerShell :**

```powershell
$PreviewReport = Read-Host 'Chemin du split_preview.json que tu viens de revoir'
py -3.11 .\12_SCRIPTS_ET_OUTILS\R5_SCRIPT_EVALUATION_RAW_CODE.py --csv .\data.csv --seed $Seed --preview-report $PreviewReport --confirm-split-and-train
```

**macOS/Linux :**

```bash
read -r -p 'Chemin du split_preview.json que tu viens de revoir : ' PREVIEW_REPORT
python3.11 ./12_SCRIPTS_ET_OUTILS/R5_SCRIPT_EVALUATION_RAW_CODE.py --csv ./data.csv --seed "$SEED" --preview-report "$PREVIEW_REPORT" --confirm-split-and-train
```

Le mode explicitement confirmé :

- garde les 64 groupes conflictuels ensemble, sans les arbitrer ou les supprimer ;
- apprend un encodage one-hot des caractéristiques uniquement à partir de train ;
- calcule un baseline constant de classe majoritaire et une régression logistique L2 (NumPy, `C=1.0` fixé, sans recherche d’hyperparamètres) ;
- calcule les métriques sur train, validation et test, uniquement pour `-1` et `1`. La validation n’est pas utilisée pour choisir/tuner le modèle ; le test ne doit pas servir à ajuster modèle, seuil, graine ou prétraitement ;
- s’arrête sans annoncer de score si les vérifications du CSV/split échouent ou si le solveur ne converge pas.

Le rapport issu d’un éventuel run local est écrit sur le PC dans `r5_outputs/r5_raw_code_run_.../run_report.json`. Les paramètres locaux sont enregistrés dans `model_parameters.json` comme nombres JSON (pas de `pickle`, pas de binaire exécutable). Le rapport contient : empreinte/taille du CSV, graine, comptes du split, empreinte/version du script, validation du preview fourni, versions Python/NumPy, configuration, matrice de confusion ordonnée `[-1, 1]`, accuracy, balanced accuracy sur les codes, précision/rappel/F1 par code et log-loss `1` vs `-1`. Il ne contient pas de prédictions ligne par ligne ni le chemin absolu du CSV.

## 7. Après le run — revue et partage minimal

1. Vérifie le statut de fin, l’empreinte et les comptes du rapport ; confirme que les deux codes sont toujours traités comme inconnus sémantiquement.
2. Ne retune pas sur le test et ne présente aucun score comme performance « phishing/légitime », preuve de cybersécurité ou aptitude à un déploiement réel.
3. Pour demander une revue R5, partage **seulement** les agrégats pertinents du `run_report.json` (support par partition, métriques brutes, seed, version/empreinte, informations de convergence). N’envoie pas le CSV, les lignes, les caractéristiques individuelles, les chemins locaux, ni `model_parameters.json` sauf demande distincte et approbation appropriée.
4. Si un échec survient — SHA différent, NumPy absent, split non défendable, données inattendues, erreur de convergence ou d’écriture — arrête-toi. Ne contourne pas le garde-fou et ne réessaie pas avec d’autres données/paramètres pour forcer un résultat ; partage le message d’erreur en retirant les chemins personnels si nécessaire.

## 8. Méthode et limites connues

- Split : partition aléatoire groupée sur signatures exactes de 30 caractéristiques ; 70/15/15 visé au niveau groupe après arrondi entier ; pas de split par lignes ni stratification. Les groupes conflictuels restent intacts.
- Baselines : majoritaire et régression logistique régularisée. Le one-hot traite les valeurs entières observées comme catégories, sans inférer leur ordre ou signification. Les valeurs nouvelles éventuelles en validation/test sont rapportées comme compte agrégé et encodées par un bloc tout-zéro pour la caractéristique concernée.
- Modèle : implémentation NumPy locale de Newton/IRLS avec recherche de pas et vérification de convergence. Les paramètres sont fixes, pas optimisés sur validation/test. Aucune courbe PR/AP n’est calculée par ce script.
- Un CSV sans identifiant source ni temps ne permet pas une validation temporelle ni une estimation de généralisation vers des sites ou menaces du monde réel. La provenance amont, les droits et la représentativité ne sont pas résolus par le code.
- R7 reste **préparation seulement** : aucun prototype, endpoint, service, déploiement, promotion ou test R7 n’est autorisé par cette tâche.

### État après le run assistant-side

- Les previews v0.1.1 seed12000 assistant-side et PC rapporté (SRC-114) concordent; le split est accepté (SRC-115/DEC-039). Le chemin JSON PC rapporté reste `r5_outputs/r5_split_preview_20261027T232143Z/split_preview.json`.
- Le run assistant-side a été explicitement autorisé (DEC-040) et réussi (SRC-117); voir [R5_RESULTATS_RUN_ASSISTANT_20261028T001740Z.json](../13_DATASETS_ET_RESULTATS/R5_RESULTATS_RUN_ASSISTANT_20261028T001740Z.json) et [R5_PARAMETRES_MODELE_ASSISTANT_20261028T001740Z.json](../13_DATASETS_ET_RESULTATS/R5_PARAMETRES_MODELE_ASSISTANT_20261028T001740Z.json). L’assistant n’a exécuté aucun modèle sur le PC.
- Les résultats restent raw-code-only et attendent la revue de l’utilisateur; le mapping sémantique demeure inconnu. Un éventuel run local est entièrement sous le contrôle de l’utilisateur et n’est pas requis pour modifier le statut du run assistant-side.
