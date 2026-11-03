# Plan d’entraînement et d’évaluation — EM MLOps Deploy

**Phase :** R5 — Données, modèle, entraînement et évaluation  
**Rédigé :** 26 octobre 2026 ; **mis à jour :** 27 octobre 2026  
**Statut (actualisé 28-10-2026) :** protocole R5-C confirmé; split seed12000 accepté (SRC-115/DEC-039); mapping sémantique inconnu. Après GO DEC-040, le run assistant-side R5-D/E a réussi (SRC-117); l’utilisateur accepte ses chiffres uniquement pour documentation `RAW_CODE_ONLY` (SRC-129/DEC-044); le PC de l’utilisateur n’a pas été utilisé. La tentative PC antérieure a été bloquée car `12000` avait été fourni comme chemin JSON. R6-A–F documentaire; R7 spécifications sous DEC-045, puis recherche publique read-only/shortlist conditionnelle sous DEC-046; R5 reste ouverte pour les autres gates.  
**Données :** C1/UCI Phishing Websites `id=327`; l’audit R5-B est sous `AUDIT_FICHIER_UCI_API_DATA_CSV.md`. C0 reste le repli documentaire non généré.  
**Référence R3 :** `../02-recherche-metier/OBJECTIFS_ET_KPI.md` et `CHOIX_CAS_USAGE_DEMO.md`.

## 1. Objectif, tâche et limites du claim

**Objectif de démonstration (R3 O-01–O-04) :** montrer qu’un run de classification autorisé peut être relié à une source/version de données, une configuration, un environnement, une évaluation, un artefact et une revue humaine. Ce n’est pas une validation d’un détecteur de phishing en service.

| Élément | Définition candidate | État |
|---|---|---|
| Tâche | Classification binaire des codes opaques `-1` et `1` de `result`, sans attribution métier. | L’utilisateur autorise explicitement la voie `RAW_CODE_ONLY` (SRC-112, DEC-036). Le script ne nomme aucune classe phishing/légitime. |
| Classe positive | Aucune classe sémantique positive définie ; rapports par code brut `-1` et `1`. | Mapping métier `UNKNOWN`. Aucune métrique sémantique, claim phishing/légitime ou source de mapping externe au fichier n’est permis. |
| Population de test | Les observations du jeu choisi, pas les sites Web du monde réel ni les clients/alertes EM. | Limitation indispensable à chaque compte rendu. |
| Usage | Comparer et documenter des références pédagogiques sur un dataset public ancien, sans action automatique. | Aucun seuil d’acceptation métier ou de promotion n’est défini. |

## 2. Conditions préalables à tout run

Le téléchargement et l’audit structurel du fichier exact sont autorisés/réalisés. L’utilisateur a autorisé le mode `RAW_CODE_ONLY` et l’exécution PC par lui-même, puis demandé des contrôles assistant-side pour comparaison (SRC-112/113, DEC-036/037). Un preview agrégé assistant-side a été produit ; la voie sémantique demeure `BLOCKED`.

1. **Mapping du target :** le DOCX UCI et l’article original ne donnent pas le sens des codes `result=-1` et `result=1` pour le CSV actuel ; l’utilisateur ne dispose pas d’un document exact (SRC-106). Cela interdit tout claim/métrique sémantique, mais ne bloque plus les métriques exclusivement sur les codes bruts. N’inférer aucun mapping de source secondaire.
2. **Revue provenance/confidentialité :** les sources de collecte déclarées (PhishTank, MillerSmiles, opérateurs Google), l’absence d’identifiant/source par ligne, les droits amont et la confidentialité doivent rester décrits comme limites. La licence et l’autorisation utilisateur n’établissent pas à elles seules tous les droits amont.
3. **Split sans fuite :** grouper selon le vecteur exact de 30 features et ne jamais distribuer un même vecteur entre splits. Aucune résolution/suppression des 64 groupes conflictuels. Le script a produit une prévisualisation agrégée, ensuite revue et acceptée par l’utilisateur avant la commande explicite d’entraînement (SRC-114/115, DEC-039/040).
4. **Environnement/exécution :** l’utilisateur contrôle son PC; l’assistant n’y accède pas. Après GO DEC-040, le run autorisé a été exécuté dans l’environnement assistant-side; NumPy PC reste déclaratif/non vérifié. Aucune installation, Colab, cloud ou transfert.
5. **Protocole validé :** l’utilisateur confirme group-split, maintien des conflits et arrêt si la partition est indéfendable (DEC-031). Le preview assistant-side seed12000 est accepté (SRC-115/DEC-039); le run assistant-side l’a validé et utilisé (SRC-117). Rapport et métriques `RAW_CODE_ONLY` sous `13_DATASETS_ET_RESULTATS/`; l’utilisateur accepte les chiffres pour documentation seulement (SRC-129/DEC-044). Aucune promotion, interprétation sémantique ou action cyber ne suit d’un score.

## 3. Split et prévention de fuite — proposition conditionnelle

### Méthode mise à jour après l’audit R5-B

L’audit révèle 5 206 répétitions complètes excédentaires, 2 614 groupes de vecteurs répétés et 64 vecteurs identiques associés aux deux codes de cible (357 lignes). **Un split aléatoire par lignes est exclu** : il risque de placer le même vecteur X dans train et test.

- Construire un groupe à partir de la signature exacte des 30 caractéristiques et maintenir toutes les lignes de ce groupe dans une seule partition, y compris les codes contradictoires des 64 groupes conflictuels.
- Viser **70/15/15 au niveau des groupes** après arrondi entier ; afficher également les proportions et supports en lignes. Le script trie les signatures, les mélange avec une graine requise par argument, puis répartit les groupes sans stratification. Pour le preview de comparaison déjà produit, la graine `12000` est celle rapportée par l’utilisateur ; toute autre exécution doit avoir une graine choisie/consignée avant consultation des métriques.
- Première commande : prévisualisation agrégée seulement, aucun modèle. L’utilisateur vérifie tailles/supports/conflits ; s’il juge le split non défendable ou trop éloigné des proportions attendues, il arrête et demande une décision, sans lancer l’entraînement.
- Après revue seulement : commande explicite d’entraînement, qui exige le JSON du preview et vérifie la même empreinte CSV, graine, partitions, comptes d’audit et SHA-256 du script. Le modèle est fixe et n’est pas retuné ; le test reste descriptif et ne sert pas à choisir modèle, prétraitement, seuil ou graine.
- Ne pas supprimer/dédupliquer de lignes ou arbitrer les labels conflictuels ; conserver tous les groupes conflictuels dans une seule partition.
- Aucune partition temporelle n’est possible avec ce CSV sans timestamp ou identifiant source par ligne.

**Statut :** group-split seed12000 accepté (SRC-115/DEC-039); mapping sémantique inconnu mais raw-code-only autorisé. Preview assistant-side et preview PC rapporté concordent; après GO DEC-040, le run assistant-side a réussi (SRC-117). Rapport/paramètres sous `13_DATASETS_ET_RESULTATS/`; l’utilisateur accepte les chiffres uniquement pour documentation raw-code-only (SRC-129/DEC-044). L’essai PC antérieur a été bloqué par un chemin JSON invalide; aucun accès distant ni run sur le PC par l’assistant.

### Prétraitement

- Le script encode chaque valeur entière observée comme catégorie avec one-hot, sans imposer d’ordre numérique ni de signification sémantique aux caractéristiques.
- Les catégories sont apprises sur train uniquement ; une valeur inconnue en validation/test est rapportée agrégée et représentée par zéro pour les catégories de la caractéristique.
- Aucune valeur manquante n’a été observée dans le CSV autorisé ; le script refuse des cellules vides ou non entières et revérifie taille/SHA-256 et les comptes audités.
- Aucun oversampling/SMOTE, sélection de variables, ingénierie de features ou réglage d’hyperparamètres. La validation n’est pas utilisée pour tuner dans ce premier script ; le test n’est jamais une base de réglage.
- Implémentation légère NumPy, sans scikit-learn/SciPy ; pas d’installation de dépendance.

## 4. Baselines du script (run autorisé et exécuté côté assistant)

| Référence | Rôle | Configuration | Statut |
|---|---|---|---|
| **Majoritaire raw-code-only** | Référence constante, sélectionnée selon les supports du train uniquement. | En cas d’égalité, tie-break déterministe vers le code `-1` ; aucune interprétation sémantique. | Exécutée; sur test, prédit constamment le code `1`, accuracy 0,583333, balanced accuracy 0,5. |
| **Régression logistique L2** | Référence apprise linéaire sur les variables one-hot. | NumPy Newton/IRLS, `C=1.0` fixe, pas de recherche d’hyperparamètres ; entraînée sur train ; même encodage appris sur train appliqué ensuite. | Exécutée côté assistant sous DEC-040; convergence en 9 itérations; test raw-code accuracy 0,945652, balanced accuracy 0,943892, log-loss 0,145559. |

Aucune baseline historique, validation croisée, optimisation automatique ou autre algorithme n’est incluse. Le rapport exact et les paramètres se trouvent sous `13_DATASETS_ET_RESULTATS/`. Les métriques sont exclusivement sur `-1`/`1` et acceptées par l’utilisateur pour documentation seulement (SRC-129/DEC-044), sans sens métier ni revendication de performance phishing.

## 5. Mesures à produire si run autorisé

| Mesure | Présentation attendue | Règle d’interprétation |
|---|---|---|
| Matrice de confusion | Ordre des codes bruts `[-1, 1]` en lignes réelles et colonnes prédites. | Ne pas renommer les cellules en phishing/légitime, TP/FP métier ou incidents réels. |
| Précision, rappel, F1 par code | Table par code brut `-1` et `1`, avec supports, sur train/validation/test. | Aucun code n’est appelé classe positive métier ; ne pas cacher les résultats par code derrière une moyenne. |
| Balanced accuracy | Moyenne des rappels des deux codes bruts. | Mesure descriptive de séparation des codes uniquement. |
| Log-loss | `raw_code_1` vs `raw_code_-1`. | Perte calculée sur l’encodage technique ; aucun sens sémantique. |
| Accuracy | Mesure secondaire. | Ne pas utiliser seule ni comparer aux exigences de production. |
| Seuil | Le script prédit le code `1` si sa probabilité technique est ≥ 0,5. | Convention fixe pour cette référence seulement ; aucun seuil métier ou de déploiement. Le script ne calcule pas de courbe PR/AP. |

Le rapport doit inclure version/empreinte du fichier et du code, environnement, split, graine, paramètres, prétraitement, supports, limites, date et statut. Les métriques ne seront pas fabriquées si le run n’a pas eu lieu.

## 6. Reproductibilité et artefacts requis (si autorisé)

- Identifiant du run, source/DOI, représentation exacte, nom/version de fichier et empreinte cryptographique du fichier autorisé (sans publier le fichier).
- Commit/version du code et configuration, versions Python et dépendances, système/environnement, graine et command line/entrypoint documentés.
- Compte rendu d’audit (schéma, labels, duplicats, valeurs manquantes, exclusions), split IDs enregistrés de façon sécurisée sans révéler des données interdites.
- Métriques par classe, matrice de confusion, courbe PR si applicable, seuil descriptif et référence au modèle/artefact produit.
- Relecture humaine et statut explicite : `PASS`, `FAIL`, `BLOCKED`, `NOT RUN` ou `SIMULÉ`. Aucun alias/score ne vaut approbation.

## 7. Critères de sortie R5-C (protocole proposé)

1. Source/fichier exact, permission et limites clairement documentés.
2. Portée raw-code-only acceptée ; mapping sémantique inconnu et aucune affirmation phishing/légitime.
3. Prévisualisation du split groupé défendable, avec supports/proportions réellement inspectés ; groupes conflictuels préservés.
4. Encodage appris uniquement sur train ; aucun réglage à partir du test.
5. Baselines et paramètres pré-déclarés ; aucun critère métier inventé.
6. Métriques uniquement après un run d’entraînement réellement exécuté et autorisé, par l’utilisateur sur son PC ou côté assistant dans le périmètre R5 convenu, et exclusivement par code brut ; le preview seul n’en produit aucune.
7. Reproductibilité/limites/revue humaine décrites ; aucun claim de production.

**Situation au 28-10-2026 :** group-split seed12000 accepté; mapping sémantique inconnu, `RAW_CODE_ONLY` autorisé. Les previews assistant-side et PC rapporté concordent (SRC-112–115, DEC-036/037/039). Après GO DEC-040, le run assistant-side a réussi (SRC-117); l’utilisateur accepte les chiffres rapportés uniquement pour documentation raw-code-only (SRC-129/DEC-044), aucun run sur le PC de l’utilisateur. R5 reste ouverte sur droits/provenance/mapping; R6-A–F documentaire. R7 a des spécifications et une recherche publique comparative sous DEC-045/046; shortlist à valider, aucun composant sélectionné ni exécution EM MLOps. Sources R5 SRC-074–078 et SRC-096–129; exigences R3 dans `../02-recherche-metier/OBJECTIFS_ET_KPI.md`.
