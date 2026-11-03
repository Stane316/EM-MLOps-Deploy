# Sprint 4-02 — Découpage, baselines et évaluation

**Statut :** `VALIDATED_BY_USER` — documentation validée seulement; protocole produit non exécuté.  
**Exécution :** aucun split, baseline, entraînement ou calcul de métrique; tous les contrôles futurs sont `NOT RUN`.  
**Porte :** P4 n’est pas attestée comme réalisée; P5 produit reste bloquée.

## 1. Règles non négociables reprises du cahier officiel

Le PDF officiel v3.0 fixe les exigences suivantes pour rendre l’évaluation interprétable :

- auditer doublons, domaines, caractéristiques dérivées et risques de fuite avant de figer le découpage (méthode p. 10);
- garder les lignes d’un même domaine ensemble dans un découpage URL (p. 10 et Tableau 10, pp. 15–16);
- envisager un holdout temporel seulement si les dates sont fiables (p. 10);
- ajuster les transformations sur l’entraînement uniquement (p. 10);
- inclure des métriques par classe, leurs supports, une matrice de confusion, le protocole et ses limites (p. 10);
- ne jamais s’appuyer sur l’accuracy seule (p. 10);
- comparer la baseline entraînée et le modèle de référence sur le même découpage et avec les mêmes métriques (Tableau 10, pp. 15–16).

Ces critères sont des exigences de protocole futur. Ils ne certifient pas qu’un audit ou une expérience a eu lieu.

## 2. Jeu de données et séparation — protocole à figer après audit

Le PDF cite le jeu UCI PhiUSIIL (ID 967), 235 795 exemples et 54 caractéristiques, avec classe 1 = légitime et classe 0 = phishing (Tableau 6, p. 10). Ces propriétés n’ont pas été vérifiées sur un artefact. La copie effective, les domaines, doublons, dates, variables et distributions sont inconnus.

### Règles documentaires

1. **Ne pas choisir la séparation avant l’audit.** Vérifier l’unité d’échantillonnage, les domaines récurrents, les doublons et le risque de fuite.
2. **Séparation groupée.** Regrouper toutes les lignes d’un même domaine dans une seule partition; documenter la méthode d’affectation et démontrer l’absence de chevauchement de domaines entre partitions.
3. **Temps, si justifié.** Si des dates fiables existent et représentent le moment pertinent, décider et justifier un holdout temporel. Sinon, ne pas prétendre à une évaluation temporelle.
4. **Prétraitement sans fuite.** Toute transformation apprise (imputation, encodage, normalisation, sélection, etc.) est ajustée seulement sur l’entraînement et appliquée ensuite aux partitions tenues à l’écart. Les transformations concrètes restent inconnues jusqu’à l’audit.
5. **Protocole reproductible.** Avant le calcul de métriques, enregistrer la source/version des données, la règle de séparation, les groupes, les exclusions, les paramètres et limites nécessaires à la reproduction. Ne pas fabriquer aujourd’hui de ratio, graine, date de coupure ou nombre de répétitions.

Le résultat de l’audit peut imposer un ajustement de protocole ou révéler qu’une comparaison valide est impossible. Dans ce cas, documenter le blocage plutôt que contourner les règles.

## 3. Baselines et comparaison

Le planning officiel P5 prévoit des baselines, l’entraînement et la comparaison au modèle de référence (Tableau 9, p. 14). Le PDF cite scikit-learn pour les baselines et les métriques normalisées, et pandas/NumPy pour le chargement, l’audit et les transformations (Tableau 8, pp. 12–13). Les versions, algorithmes et hyperparamètres ne sont pas fixés par ce dossier; aucun outil n’a été installé.

Avant toute expérience ultérieure, consigner et faire approuver le protocole de référence, au minimum :

- identité/version réelle du jeu et définition des labels;
- groupes/découpage fixés, avec justification et contrôle du chevauchement de domaines;
- baselines et règles de sélection, hyperparamètres, graines et prétraitements;
- définition précise de chaque métrique et classe positive pour la PR-AUC;
- modèle de référence P4 exact, transformation d’entrée et éventuels écarts de schéma;
- traitement des échecs, valeurs manquantes et exclusions;
- versions des outils, environnement et trace permettant de refaire les résultats.

La comparaison n’est recevable que si baselines et référence sont évaluées sur **le même découpage** et avec **les mêmes mesures**, avec les différences de prétraitement explicitement décrites. La différence annoncée par le PDF entre les 54 caractéristiques PhiUSIIL et les 87 caractéristiques de la référence est non résolue; ne pas supposer que les entrées sont directement compatibles.

## 4. Métriques officielles et cible prospective

Le Tableau 10 (pp. 15–16) prévoit notamment une cible de Macro-F1 **≥ 0,90**, ajustable après l’audit, et une évaluation complète comparée au modèle de référence. Le Tableau 10 et la méthode p. 10 demandent des métriques détaillées; la méthode cite supports, matrice de confusion, protocole et limites. La sélection et présentation futures doivent comprendre au minimum :

| Mesure/preuve | Présentation future attendue | Précaution |
|---|---|---|
| Macro-F1 | Valeur globale et définition de la moyenne par classes | Cible officielle ≥ 0,90 uniquement prévisionnelle; décision de l’ajuster après audit à documenter. |
| Précision et rappel par classe | Résultats distincts pour phishing (0) et légitime (1), avec support de chaque classe | Ne pas laisser une moyenne masquer les performances sur une classe rare. |
| PR-AUC | Valeur, classe positive, convention d’encodage et méthode de calcul clairement identifiées | Ne pas choisir ici la classe positive ni calculer une valeur. |
| Matrice de confusion | Comptages avec ordre de labels explicitement noté | Rapporter les supports et expliquer toute exclusion. |
| Protocole et limites | Jeu/split, groupement, contrôle de fuite, prétraitements, limites et conditions de validité | Décrire ce qui a été vérifié et ce qui reste incertain. |
| Comparaison à la référence | Toutes les mesures pertinentes sur le même split, même définition et mêmes observations évaluables | Toute différence de schéma/entrée rendue explicite; aucune équivalence supposée. |

L’accuracy peut être présentée à titre complémentaire si elle est utile, mais ne peut jamais être la seule mesure. Aucun résultat, classe gagnante, atteinte de cible ou décision de modèle n’est disponible à ce stade.

## 5. Contrôles futurs et statut

| Identifiant documentaire | Contrôle à effectuer après autorisation | Résultat courant |
|---|---|---|
| `P5-DATA-AUDIT` | Vérifier schéma, labels, variables, doublons, domaines, dates et provenance de la copie autorisée | `NOT RUN` — aucune donnée lue. |
| `P5-SPLIT-GROUP` | Vérifier absence de chevauchement de domaines entre partitions et consigner la règle | `NOT RUN` — aucun split créé. |
| `P5-SPLIT-TIME` | Vérifier fiabilité des dates et ne définir un holdout temporel que si justifié | `NOT RUN` — dates inconnues. |
| `P5-TRANSFORM` | Confirmer que chaque transformation ajustée utilise seulement l’entraînement | `NOT RUN` — aucun pipeline créé. |
| `P5-METRICS` | Fournir Macro-F1, précision/rappel par classe, supports, PR-AUC documentée et matrice de confusion | `NOT RUN` — aucun calcul de métrique. |
| `P5-TARGET` | Revoir après audit la cible Macro-F1 ≥ 0,90 et consigner toute révision approuvée | `NOT REVIEWED` — cible prospective. |
| `P5-COMPARE` | Comparer baseline(s) et référence P4 sur le même split et avec les mêmes mesures | `NOT RUN` — P4 non attestée; modèles non consultés. |

## 6. Non-réalisations et liens

Aucun dataset ou modèle n’a été téléchargé, ouvert, lu, hashé ou parsé. Aucun code ou modèle n’a été entraîné, aucune prédiction produite, aucun test produit lancé et aucun score calculé. Cette fiche définit uniquement des attentes documentaires.

Voir le [document maître Sprint 4](SPRINT_4.md), les [prérequis P4 et l’audit PhiUSIIL](SPRINT_4-01_PREREQUIS_P4_AUDIT_PHIUSIIL.md), ainsi que [l’entraînement et le versionnement](SPRINT_4-03_ENTRAINEMENT_COMPARAISON_VERSIONNEMENT.md).

## Références

- `../../Documentation/CAHIER_DES_CHARGES_OFFICIEL_EM_MLOPS_DEPLOY.pdf` — méthode d’évaluation p. 10; Tableaux 8 (pp. 12–13), 9 (p. 14), 10 (pp. 15–16).
- [README Sprint 4](README.md) — mandat, portée et exclusions.
