# Audit du fichier UCI API `data.csv` — R5-B

**Audit effectué :** 27 octobre 2026 ; **statut actualisé :** 28 octobre 2026  
**Statut :** audit structurel R5-B achevé; previews assistant-side et PC rapporté seed12000 concordants (SRC-114), split accepté (SRC-115/DEC-039). Après GO distinct DEC-040, un run assistant-side a réussi et calculé des métriques `RAW_CODE_ONLY` (SRC-117), acceptées pour documentation seulement (SRC-129/DEC-044). Mapping `result` toujours inconnu; l’essai PC antérieur a été bloqué par `--preview-report=12000`. Aucun accès distant au PC ni run sur son PC par l’assistant. R6-A–F documentaire; R7 spécifications sous DEC-045 et shortlist publique conditionnelle sous DEC-046, en attente validation utilisateur; aucun composant ou test sélectionné.  
**Autorisation :** l’utilisateur a explicitement validé par écrit `https://archive.ics.uci.edu/static/public/327/data.csv` comme artefact principal et autorisé son téléchargement ainsi que l’audit local R5-B le 27-10-2026.  
**Cadre d’exécution :** espace de travail isolé de la conversation (pas le HP ProBook de l’utilisateur), Python 3.13.16, bibliothèque standard Python (`csv`), sans installation de paquets ; aucun Colab ni autre service externe utilisé. Après permissions distinctes, le document primaire UCI `Phishing Websites Features.docx` et l’article original des auteurs (version acceptée, dépôt officiel University of Huddersfield) ont été consultés, tous deux uniquement pour rechercher le mapping de `result` ; aucun des deux ne l’établit pour le CSV actuel. Aucune copie locale de l’article n’a été conservée ; détails ci-dessous.

## 1. Provenance de l’artefact audité

| Champ | Valeur |
|---|---|
| Référentiel | UCI Machine Learning Repository, *Phishing Websites*, dataset ID 327 |
| DOI | `10.24432/C51W2X` |
| URL directe autorisée | `https://archive.ics.uci.edu/static/public/327/data.csv` |
| Licence affichée pour le dataset | CC BY 4.0 (SRC-096, SRC-098) |
| Fichier reçu | `13_DATASETS_ET_RESULTATS/R5_DATASET_UCI_327_API.csv` |
| Taille | 800 200 octets |
| SHA-256 | `35dd9aa6870643c292d68343d926869095292a7406d198305cae7435069b59c2` |
| Modification | aucune ; fichier conservé tel que reçu pour l’audit |

L’API metadata UCI associe cette URL au dataset 327 et annonce 11 055 instances, 30 variables de caractéristiques, cible `result` et aucune valeur manquante (SRC-096). L’artefact CSV **n’a pas été comparé** aux fichiers ARFF ; leur équivalence n’est pas établie.

## 2. Résultats de contrôle structurel

| Contrôle | Résultat | Interprétation / limite |
|---|---:|---|
| Lignes de données | 11 055 | Correspond au nombre annoncé par l’API metadata UCI. |
| Colonnes | 31 | 30 colonnes de caractéristiques et une colonne nommée `result`, comme indiqué dans les métadonnées. |
| Lignes de largeur incorrecte | 0 | Toutes les lignes lues ont 31 champs. |
| Cellules vides | 0 | Aucune cellule vide détectée. |
| Valeurs non entières / non numériques | 0 | Chaque cellule de données a pu être interprétée comme un entier. |
| Colonnes de caractéristiques avec 2 valeurs distinctes | 22 | Les valeurs restent bornées à −1/1, sauf `redirect` dont la plage observée est 0/1. |
| Colonnes de caractéristiques avec 3 valeurs distinctes | 8 | Valeurs observées bornées à −1/0/1. Aucun dictionnaire sémantique n’est inféré ici. |
| Champ littéral URL, domaine, hôte ou identifiant d’observation | Aucun dans l’en-tête | Les noms sont des variables dérivées (par ex. `url_length`) ; aucune URL ou chaîne brute n’a été trouvée parmi les cellules de ce CSV. Cela n’établit ni le consentement/provenance amont, ni l’absence d’autres risques juridiques. |

### Target — valeurs brutes seulement

La colonne `result` contient uniquement deux codes numériques :

| Code brut | Nombre | Part |
|---|---:|---:|
| `-1` | 4 898 | 44,31 % |
| `1` | 6 157 | 55,69 % |

**La correspondance de ces codes à “phishing” ou “légitime” demeure inconnue.** L’utilisateur a explicitement autorisé le mode `RAW_CODE_ONLY` : une évaluation peut comparer les codes opaques `-1` et `1`, sans classe métier, classe positive sémantique ou claim phishing/légitime (SRC-112, DEC-036). Ne pas inférer de mapping à partir d’une source secondaire ou d’un autre fichier.

## 3. Doublons et risque de fuite

L’audit par `csv` a comparé les 30 caractéristiques et la cible, sans supprimer ni modifier de lignes.

- **5 849** lignes complètes distinctes (30 caractéristiques + cible).
- **2 637** groupes de lignes complètement identiques (même vecteur de caractéristiques et même code `result`) ; **5 206 lignes excédentaires** au-delà d’une ligne par groupe.
- **5 785** vecteurs de caractéristiques distincts (en ignorant `result`).
- **2 614** groupes de vecteurs de caractéristiques apparaissent plusieurs fois ; ils couvrent 7 884 lignes.
- **64 vecteurs de caractéristiques** sont associés aux deux codes `result` ; ces groupes conflictuels couvrent **357 lignes**.

### Conséquence pour la méthode

Un split aléatoire au niveau des lignes n’est **pas acceptable** pour évaluer ce fichier : des vecteurs de caractéristiques identiques pourraient se retrouver à la fois dans train et test, donnant des métriques excessivement optimistes. Pour un éventuel run autorisé :

1. former un groupe avec la signature exacte des 30 caractéristiques ;
2. conserver chaque groupe entièrement dans un seul split, y compris les 64 groupes où les codes diffèrent ;
3. ne pas dédupliquer ou résoudre les conflits sans règle justifiée et approuvée ;
4. viser 70/15/15 **au niveau groupe** après arrondi entier et rapporter aussi proportions en lignes et supports par code ;
5. prévisualiser d’abord le split agrégé ; si les proportions/supports ou les conflits ne permettent pas de défendre l’évaluation, ne pas lancer l’entraînement et demander une décision.

Un preview groupé a été créé côté assistant avec seed 12000, script v0.1.1; le JSON agrégé est conservé dans [`13_DATASETS_ET_RESULTATS/R5_RESULTATS_PREVIEW_SPLIT_ASSISTANT_SEED_12000.json`](R5_RESULTATS_PREVIEW_SPLIT_ASSISTANT_SEED_12000.json). Ce preview ne lance pas d’entraînement. Le script trie les signatures exactes, les mélange selon la graine choisie et ne stratifie pas. Le split a ensuite été accepté (SRC-115/DEC-039), puis le run assistant-side distinct DEC-040 a réussi (SRC-117). Voir [R5_GUIDE_EXECUTION_LOCALE.md](../12_SCRIPTS_ET_OUTILS/R5_GUIDE_EXECUTION_LOCALE.md) pour le guide PC; l’assistant n’a pas exécuté sur le PC.

## 4. Provenance, confidentialité et limites de l’audit

- Le CSV ne contient pas de champ littéral d’URL, de domaine ou d’identifiant, et toutes ses cellules auditées sont entières. Cette observation réduit le risque de manipulation directe d’URL **dans ce fichier précis**, mais ne prouve ni l’origine licite de chaque caractéristique ni l’absence de tout risque amont.
- Le fichier n’expose pas d’identifiant de source, de date par observation ou de clé permettant de retrouver un enregistrement dans les archives de collecte ; la provenance au niveau de chaque ligne ne peut donc pas être vérifiée avec ce CSV seul.
- Aucune valeur, ligne ou groupe n’a été corrigé, filtré ou supprimé.
- La licence CC BY 4.0 et l’autorisation écrite de télécharger/auditer ne remplacent pas une confirmation des droits sur les sources amont ni une autorisation ultérieure de publication/transfert.
- Le texte du fichier a été analysé comme données CSV ; aucun code du fichier n’a été exécuté.

## 5. Sources primaires supplémentaires autorisées — document UCI et article original

Après une permission séparée de l’utilisateur, le fichier officiel UCI `Phishing Websites Features.docx` a été téléchargé et consulté ; il n’est pas un fichier de données :

| Champ | Valeur |
|---|---|
| URL | `https://archive.ics.uci.edu/ml/machine-learning-databases/00327/Phishing%20Websites%20Features.docx` |
| Copie | `02_RECHERCHE_ET_SOURCES/R5_SOURCE_DESCRIPTION_FONCTIONNALITES_UCI_327.docx` |
| Taille / SHA-256 | 38 995 octets ; `f6f9326f45659a7b5ef947fa744cec2c379dbea17de56d34436312407faca43c` |
| Lecture | Extraction texte OOXML avec Python standard `zipfile` et `xml.etree`; pas d’installation et aucun code du document exécuté. |

Le texte décrit les caractéristiques et leurs règles qualitatives. **Il n’expose pas le nom de la cible `result` comme variable encodée ni une correspondance entre `-1`/`1` et `phishing`/`legitimate`.** Les mentions de catégories « phishing » ou « legitimate » dans des règles individuelles de caractéristiques ne prouvent pas l’encodage de la colonne cible. Les exemples URL et contacts présents dans le document n’ont pas été repris.

### Article original des auteurs — consultation autorisée séparément (SRC-105)

L’utilisateur a ensuite autorisé la consultation de l’article original `An Assessment of Features Related to Phishing Websites using an Automated Technique`, exclusivement pour vérifier le codage de `result` (DEC-032). La version acceptée a été lue en ligne sur le dépôt officiel de l’Université de Huddersfield :

- Notice institutionnelle : `https://eprints.hud.ac.uk/id/eprint/16229/`.
- Texte intégral accepté : `https://eprints.hud.ac.uk/id/eprint/16229/1/The_7th_ICITST_2012_Conference_-An_Assessment_of_Features_Related_to_Phishing_Websites_using_an_Automated_Technique.pdf`.
- Notice éditeur IEEE : `https://ieeexplore.ieee.org/document/6470857` (la page publique expose des métadonnées, un résumé et une partie du texte ; la version complète consultée provient du dépôt institutionnel).

Le papier traite des règles de caractéristiques et décrit une collecte expérimentale de 2 500 URL dans son contexte. **Il ne documente pas l’encodage numérique `-1`/`1` de la colonne `result` du CSV UCI actuel à 11 055 lignes et n’établit pas que son jeu expérimental est identique à ce CSV.** Les libellés qualitatifs « phishing »/« legitimate » du papier ne peuvent donc pas être transposés aux codes observés. Aucune source secondaire n’a été utilisée pour le mapping ; aucune copie locale de l’article n’a été conservée.

### Conclusion sur le mapping

Les deux sources primaires autorisées (DOCX UCI et article original) ne résolvent pas le mapping cible. L’utilisateur confirme ne disposer d’aucun document exact l’établissant (SRC-106). Le statut reste **inconnu** ; préserver les codes bruts `-1` et `1`, sans inférence d’une source secondaire. R6 documentaire peut se poursuivre sans résoudre ce point ; R5 reste incomplète pour l’évaluation sémantique.

## 6. Limites et portes restantes après le run

- **Mapping sémantique :** le DOCX officiel UCI et l’article original (SRC-104–105) ne définissent pas le mapping de `result`; l’utilisateur ne dispose pas d’un document exact (SRC-106). Le run autorisé reste strictement `RAW_CODE_ONLY` sur `-1`/`1`; mapping `UNKNOWN`, aucune évaluation sémantique ni claim phishing/légitime.
- **Split R5-C :** groupement exact confirmé; previews assistant-side et PC rapporté seed12000 concordent; l’utilisateur a accepté le split (SRC-115/DEC-039), puis celui-ci a été validé par le script pendant le run (SRC-117).
- **R5-D : `SUCCEEDED` assistant-side.** Après GO DEC-040, le script v0.1.1 a entraîné la régression logistique L2 et calculé la baseline majoritaire; convergence en 9 itérations. Rapport : `13_DATASETS_ET_RESULTATS/R5_RESULTATS_RUN_ASSISTANT_20261028T001740Z.json`; paramètres JSON voisins. Aucun paquet installé ni accès distant au PC.
- **R5-E : métriques calculées et acceptées pour documentation `RAW_CODE_ONLY` seulement (SRC-129/DEC-044).** Les chiffres portent seulement sur les codes opaques, ne signifient pas une détection phishing et ne démontrent aucune performance réelle/production. Ne pas retuner sur le test set.
- Le PC/NumPy de l’utilisateur restent non vérifiés indépendamment; aucun run modèle n’a été effectué par l’assistant sur son PC. Pas de Colab, cloud, transfert ou publication.

## 7. Étapes suivantes

1. Revoir le rapport assistant-side et ses limites raw-code-only; conserver les métriques étiquetées `-1`/`1`, jamais phishing/légitime.
2. Ne pas retuner ni sélectionner le modèle sur le test; aucun seuil métier ou de production n’est défini.
3. Le guide local est conservé pour l’utilisateur. Toute exécution sur son PC reste sous son contrôle; l’assistant n’y accède pas et aucune sortie PC n’a été transférée.
4. Les droits amont, le mapping `result`, l’adéquation métier et la revue des résultats restent ouverts; R7 possède des spécifications sous SRC-130/DEC-045 et une recherche publique comparative conditionnelle sous SRC-131/DEC-046. La première shortlist publique est produite et attend validation; aucun composant n’est sélectionné, aucun prototype/test/déploiement R7 exécuté.

**Conclusion R5-B :** l’audit structurel du CSV demeure conforme aux empreintes et constats consignés. Le split groupé seed12000 accepté a été utilisé dans un run assistant-side autorisé (DEC-040/SRC-117); les résultats raw-code-only sont réels et traçables, mais attendent revue. Le mapping sémantique demeure inconnu; aucun claim phishing/légitime, transfert, publication ou déploiement n’a eu lieu.
