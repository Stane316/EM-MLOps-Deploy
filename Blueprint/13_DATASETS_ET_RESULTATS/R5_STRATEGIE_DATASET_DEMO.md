# Stratégie dataset et modèle de démonstration — EM MLOps Deploy

**Phase :** R5 — Données, modèle, entraînement et évaluation  
**Mis à jour :** 28 octobre 2026  
**Statut :** R5-A documentaire partielle ; R5-B audit achevé ; protocole R5-C confirmé et split seed12000 accepté (SRC-115/DEC-039). `RAW_CODE_ONLY` demeure la seule portée. Après GO explicite DEC-040, le run v0.1.1 a réussi côté assistant (SRC-117); l’utilisateur accepte les chiffres pour documentation raw-code-only uniquement (SRC-129/DEC-044). L’essai PC antérieur a été bloqué par `--preview-report=12000`; aucun run modèle sur le PC. Le mapping sémantique et les droits/provenance amont restent inconnus. R5 demeure ouverte; R6-A–F documentaire. R7 possède des spécifications sous DEC-045 et une recherche publique comparative/read-only sous DEC-046; shortlist à valider, aucun composant ni test EM MLOps exécuté.  
**Autorisation :** le run assistant-side porte uniquement sur le CSV UCI API exact, le preview seed12000 et les codes bruts; pas d’autre donnée, mapping sémantique, installation, accès PC, cloud, transfert, publication ou déploiement. Le guide PC est fourni; l’assistant n’y accède pas.  
**Rapport et paramètres :** `13_DATASETS_ET_RESULTATS/`; résumé test raw-code logistic accuracy 0,945652 / balanced accuracy 0,943892 / log-loss 0,145559; aucun claim phishing/légitime.

## 1. Décision de travail et périmètre

- C1 est UCI Machine Learning Repository, *Phishing Websites*, dataset `id=327`, DOI `10.24432/C51W2X` (SRC-096).
- **Artefact exact sélectionné :** export `data.csv` du `data_url` UCI API, `https://archive.ics.uci.edu/static/public/327/data.csv`. D’abord autorisé pour audit R5-B, puis pour une évaluation locale par l’utilisateur en mode raw-code-only (DEC-029, DEC-036). Copie auditée : [`13_DATASETS_ET_RESULTATS/R5_DATASET_UCI_327_API.csv`](R5_DATASET_UCI_327_API.csv) ; taille 800 200 octets ; SHA-256 `35dd9aa6870643c292d68343d926869095292a7406d198305cae7435069b59c2` (SRC-102). Le script PC revérifie l’empreinte et n’utilise pas la copie du workspace. Provenance/licence déclarée : [`R5_PROVENANCE_DONNEES.md`](R5_PROVENANCE_DONNEES.md).
- L’audit s’est déroulé dans l’espace de travail isolé de l’agent, avec Python 3.13.16 et la bibliothèque standard `csv` ; **pas sur le PC de l’utilisateur**, pas de paquet installé et pas de Colab. Résultats complets et limites : [R5_AUDIT_CSV_UCI_327.md](R5_AUDIT_CSV_UCI_327.md).
- La permission donnée au CSV ne s’étendait pas aux autres fichiers. L’utilisateur a ensuite autorisé spécifiquement le DOCX officiel `Phishing Websites Features.docx` pour lecture (copie sous `02_RECHERCHE_ET_SOURCES/R5_SOURCE_DESCRIPTION_FONCTIONNALITES_UCI_327.docx`, SRC-104), puis l’article original des auteurs uniquement pour le mapping de `result` (version acceptée consultée en ligne sur le dépôt officiel University of Huddersfield, SRC-105 ; aucune copie locale conservée). Les ARFF, ZIP et fichiers Huddersfield qui sont des artefacts de données restent non autorisés/non comparés. Ne pas présumer leur équivalence.
- C0 reste un repli documentaire non généré. Aucune donnée synthétique, donnée EM, URL live, alerte ou donnée client n’est incluse.
- R5-A demeure partielle : CC BY 4.0 et l’accord utilisateur pour un audit ne suffisent pas à établir les droits sur toutes les sources amont ou les autorisations internes pour d’autres usages.

## 2. Source, provenance et licence — état documentaire

| Élément | Faits déclarés / documentés | Limites |
|---|---|---|
| Référentiel | UCI dataset 327, *Phishing Websites*, DOI `10.24432/C51W2X`. UCI annonce 11 055 instances, 30 caractéristiques entières, target `result`, aucune valeur manquante ; dataset créé en 2012, donné au dépôt en 2015 et mise à jour indiquée en 2024 (SRC-096). | La métadonnée du catalogue ne donne pas une chaîne de provenance vérifiable observation par observation. |
| Créateurs/citation | La fiche UCI liste Rami Mohammad et Lee McCluskey ; le papier introductif cite également F. Thabtah. Huddersfield cite Rami Mohammad, Fadi Thabtah et T.L. McCluskey (SRC-096–097). | Pour l’attribution, conserver les notices de l’artefact exact. |
| Collecte | UCI indique une collecte principalement à partir des archives PhishTank et MillerSmiles et d’opérateurs de recherche Google. Huddersfield décrit l’utilisation d’un outil des auteurs et des règles d’extraction référencées (SRC-096–097). | Fenêtre exacte, conditions des sources, droits amont, consentements et version des archives non établis par les métadonnées consultées. |
| Licence | UCI affiche CC BY 4.0 ; attribution, conservation des notices et mention des modifications à respecter lors d’un partage/adaptation (SRC-096, SRC-098). | La licence n’accorde que les droits du concédant et n’accorde pas en soi droits privacy/personnalité, brevet ou marque. Elle ne constitue pas une approbation interne ni une preuve que les droits amont sont résolus. |
| Privacy notice UCI | UCI décrit les pratiques du site (SRC-099). | Ne décrit pas les observations ni les données amont du CSV ; ne prouve pas l’absence de risque de confidentialité. |

## 3. Audit R5-B et limites d’interprétation

Le rapport de référence est [R5_AUDIT_CSV_UCI_327.md](R5_AUDIT_CSV_UCI_327.md). Les constats du fichier exact sont :

- 11 055 lignes × 31 colonnes : 30 caractéristiques et `result`. Toutes les lignes ont la largeur attendue ; aucune cellule vide ou valeur non entière.
- Valeurs observées dans `result` : `-1` = 4 898 (44,31 %) ; `1` = 6 157 (55,69 %). **Aucun sens métier n’est attribué à ces codes.** Le DOCX UCI et l’article original ne les mappent pas pour le CSV actuel ; l’utilisateur ne dispose d’aucun document exact (SRC-106). Il autorise maintenant des métriques strictement sur `-1`/`1` (SRC-112/DEC-036), sans inférer de source secondaire et sans aucun claim sémantique.
- 5 849 lignes complètes distinctes ; 2 637 groupes de lignes entièrement identiques et 5 206 répétitions excédentaires. Il existe 5 785 vecteurs de caractéristiques ; 2 614 groupes répétés couvrent 7 884 lignes. 64 vecteurs identiques sont associés aux deux codes de cible (357 lignes).
- Aucun champ URL brut, domaine ou identifiant d’observation n’a été trouvé ; le CSV contient des valeurs numériques. Cela ne prouve ni la licéité de la collecte ni l’absence de risque privacy dans la provenance amont.
- Le preview groupé assistant-side seed12000 a été produit avant le run. Après acceptation du split et GO explicite DEC-040, l’assistant a exécuté un run R5 raw-code-only (SRC-117); l’audit du CSV ne constitue toujours pas une analyse juridique complète, une preuve de représentativité ou une vérification des autres formats.

### Ecart historique de version

La fiche UCI courante annonce 11 055 instances. Un aperçu indexé de l’ancienne route UCI indiquait 2 456 instances et 30 attributs ; la route redirige maintenant vers la fiche courante. Le rapport de cet ancien décompte avec `.old.arff` n’est pas établi (SRC-100). Aucun ARFF/ZIP n’a été téléchargé. Le DOCX officiel des caractéristiques (SRC-104) et l’article original des auteurs (SRC-105) ont été consultés sous permissions distinctes ; le papier décrit une collecte de 2 500 URL dans son contexte, mais aucun des deux ne précise le mapping de `result` dans le CSV actuel.

## 4. Modèle et protocole — run assistant-side autorisé et exécuté

L’utilisateur indique que le protocole R5-C a été validé par le responsable métier/technique et confirme la règle de split groupé après l’audit (DEC-031). Le plan est consigné dans [R5_PLAN_EVALUATION_CODE_BRUT.md](../05_ML_TRACKING_ET_ARTEFACTS/R5_PLAN_EVALUATION_CODE_BRUT.md) :

1. **Pas de split aléatoire par ligne.** Le script regroupe selon le vecteur exact des 30 caractéristiques ; chaque groupe, y compris les 64 groupes conflictuels, reste dans une seule partition. Aucune déduplication ou réconciliation silencieuse.
2. Viser 70/15/15 en nombre de groupes, arrondi entier, afficher aussi parts de lignes/supports ; la graine est obligatoire. Pour ce preview comparatif, l’utilisateur a rapporté `12000`, consignée dans le rapport. L’algorithme est déterministe, sans stratification.
3. Première commande = preview agrégé seulement. L’utilisateur examine tailles, supports bruts, proportions et conflits ; si la partition est impossible à justifier, il arrête et demande une décision avant de lancer le modèle.
4. Baselines préparées dans le script : classe majoritaire raw-code-only et régression logistique L2 NumPy, C=1.0 fixe, encodage one-hot appris sur train, pas de tuning. Aucune sémantique n’est attribuée à `result`.
5. Mesures prévues si le run aboutit : matrice de confusion ordonnée par codes bruts, précision/rappel/F1 par code, accuracy, balanced accuracy et log-loss. Aucun claim sémantique ; le script ne calcule pas de PR/AP et ne définit pas de seuil métier.

**Statut :** le preview seed12000 v0.1.1 a réussi côté assistant et, selon SRC-114, sur le PC avec les mêmes comptes; l’utilisateur a accepté le split (SRC-115/DEC-039). Après GO distinct DEC-040, le run assistant-side a réussi (SRC-117) avec validation du preview PASS, régression logistique L2 et baseline majoritaire raw-code-only. Rapport/paramètres : `13_DATASETS_ET_RESULTATS/`. L’essai PC antérieur a été bloqué par un chemin JSON invalide. NumPy PC reste non vérifié; aucune installation ni exécution sur son PC par l’assistant.

## 5. Ressources machine rapportées

L’utilisateur a communiqué des sorties d’inventaire PowerShell, enregistrées sous SRC-103. Elles sont déclaratives et n’ont pas été vérifiées sur le PC : HP ProBook 450 G5 ; Windows 11 Pro x64 ; Intel i5-8250U, 4 cœurs / 8 threads ; RAM 23,86 Go ; Intel UHD 620 ; 25,5 Go libres sur C: ; Python 3.11.9 par `py` et CPython 3.11.15 via uv ; NumPy 2.2.1, pandas 2.2.3 et Jupyter 1.1.1 présents ; `scikit-learn` et SciPy absents dans l’environnement interrogé ; Git 2.53.0.

La taille du fichier et les modèles simples sont adaptés à un run CPU observé dans l’environnement assistant-side; ce n’est pas un benchmark du PC. Le GO DEC-040 est assistant-side uniquement. Toute exécution locale reste à la main de l’utilisateur; NumPy PC est déclaré mais non vérifié indépendamment. Aucun paquet n’a été installé.

## 6. Prochaines décisions/gates

1. Le mapping sémantique de `result` reste inconnu ; l’utilisateur autorise uniquement les codes bruts `-1`/`1`, sans classe phishing/légitime. Toute évaluation sémantique exige une nouvelle source/autorisation.
2. Le guide reste destiné au PC de l’utilisateur ; l’assistant n’y accède pas. DEC-040 autorise un run assistant-side, déjà exécuté; NumPy PC reste déclaré/non vérifié, aucune installation. Si NumPy manque sur le PC, le script s’arrête.
3. Le preview assistant-side et le preview PC rapporté concordent ; l’utilisateur a accepté le split seed12000 (SRC-115/DEC-039). Ce split a servi au run assistant-side autorisé; les groupes, supports et proportions restent consignés. Ne pas retuner sur le test set; aucune autre graine ou partition n’est autorisée par ce run.
4. Aucun transfert Colab/cloud, service externe, partage/publication ou usage de données EM; DEC-040 ne permet aucune diffusion ni déploiement.
5. R5-E a des métriques raw-code-only calculées (SRC-117), acceptées pour documentation seulement (SRC-129/DEC-044); elles ne valent pas validation métier/production. R6-A–F est documentaire (DEC-034); R7 dispose de spécifications documentaires initiales (SRC-130/DEC-045), sans travail technique.

**Sources principales :** SRC-096–112 ; décisions/questions dans les registres. Faits UCI, autorisation raw-code-only et inconnues internes restent distingués. Aucun résultat de modèle ou claim de production n’est revendiqué.
