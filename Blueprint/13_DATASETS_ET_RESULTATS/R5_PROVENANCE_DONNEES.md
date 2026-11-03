# Artefacts bruts et documents UCI — Phishing Websites

## CSV audité pour R5-B

- Fichier : `R5_DATASET_UCI_327_API.csv`
- Source exacte : `https://archive.ics.uci.edu/static/public/327/data.csv`
- Dataset : UCI Machine Learning Repository, ID 327, DOI `10.24432/C51W2X`
- Licence déclarée par UCI : CC BY 4.0 ; conserver l’attribution en cas de partage/adaptation.
- Téléchargement/audit autorisés par l’utilisateur pour R5-B le 27 octobre 2026 ; l’utilisateur autorise ensuite une évaluation/entraînement local `RAW_CODE_ONLY` sur `-1`/`1` uniquement, à exécuter lui-même sur son PC (DEC-036). Aucun mapping sémantique n’est fourni.
- Taille : 800 200 octets.
- SHA-256 : `35dd9aa6870643c292d68343d926869095292a7406d198305cae7435069b59c2`.
- Audit associé : `13_DATASETS_ET_RESULTATS/R5_AUDIT_CSV_UCI_327.md`.

## Document officiel des caractéristiques consulté pour R5

- Fichier : `R5_SOURCE_DESCRIPTION_FONCTIONNALITES_UCI_327.docx` — document de description, **pas un autre fichier de données**.
- Source UCI : `https://archive.ics.uci.edu/ml/machine-learning-databases/00327/Phishing%20Websites%20Features.docx`.
- Accès/téléchargement autorisé distinctement par l’utilisateur le 27 octobre 2026, limité à la lecture des définitions de caractéristiques et du codage de `result`.
- Taille : 38 995 octets ; SHA-256 : `f6f9326f45659a7b5ef947fa744cec2c379dbea17de56d34436312407faca43c`.
- Lecture : extraction du texte OOXML avec la bibliothèque standard Python (`zipfile`, `xml.etree`), sans installer de paquet et sans exécuter de contenu du document.
- Constat utile : le document décrit les caractéristiques et leurs règles/sens qualitatifs, mais **ne définit pas la colonne `result` ni la correspondance des codes `-1` et `1` aux classes métier**. Le mapping reste donc non établi ; aucune information secondaire n’a été utilisée pour le deviner.
- Le document contient des exemples textuels de sites et des coordonnées d’auteurs ; ils ne sont pas recopiés dans les livrables ni utilisés comme données d’entraînement.

## Article original consulté en ligne — non conservé dans ce dossier

- Après autorisation distincte (DEC-032), l’article original des auteurs a été consulté dans sa version acceptée sur le dépôt officiel de l’Université de Huddersfield (SRC-105) afin de vérifier le mapping de `result` seulement.
- Aucune copie locale du PDF n’a été conservée dans le workspace ; il a été lu en ligne depuis le dépôt institutionnel. Il décrit un contexte expérimental de 2 500 URL, mais ne précise pas le mapping `-1`/`1` du CSV UCI actuel ; aucune classe métier n’en a été déduite.

Les copies listées ci-dessus ont été obtenues dans l’espace de travail isolé de la conversation, pas initialement sur le PC utilisateur ni dans Google Colab. L’assistant a ensuite utilisé la copie workspace du seul CSV autorisé en mode `--preview-only` (seed 12000), sans entraînement ni métrique ; le JSON agrégé est `13_DATASETS_ET_RESULTATS/R5_RESULTATS_PREVIEW_SPLIT_ASSISTANT_SEED_12000.json`.

Le 28-10-2026, l’utilisateur rapporte avoir téléchargé manuellement l’URL exacte vers `data.csv` sur son PC et exécuté avec succès le preview v0.1.1 ; les comptes correspondent au preview assistant-side. Le script a d’abord refusé l’exécution quand le CSV était absent, puis l’essai d’entraînement PC a été bloqué parce que `12000` était fourni au lieu du chemin vers `split_preview.json` (SRC-114). Aucun fichier de la machine utilisateur n’a été transféré au workspace. L’utilisateur a ensuite accepté le split seed12000 (SRC-115/DEC-039) et donné un GO distinct pour le run R5 côté assistant (DEC-040). Le run assistant-side a réussi en `RAW_CODE_ONLY`; voir le rapport sous `13_DATASETS_ET_RESULTATS/R5_RESULTATS_RUN_ASSISTANT_20261028T001740Z.json`. Il ne s’agit pas d’un run sur le PC de l’utilisateur ; `result` reste opaque `-1`/`1` et aucun sens phishing/légitime n’est attribué.

Les droits/provenance amont et toute diffusion restent à examiner ; la licence déclarée ne suffit pas à prouver ces éléments.
