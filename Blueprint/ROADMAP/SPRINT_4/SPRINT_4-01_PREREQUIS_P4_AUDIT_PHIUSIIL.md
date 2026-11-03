# Sprint 4-01 — Prérequis P4 et audit documentaire de PhiUSIIL

**Statut :** `VALIDATED_BY_USER` — validation documentaire du 3 novembre 2026 uniquement.  
**Statut produit :** porte P4 non satisfaite; audit P5 non exécuté (`NOT RUN`).  
**Périmètre :** expliciter les conditions préalables à P5 et préparer la liste de contrôle de l’audit de données. Aucune donnée ou aucun modèle n’est ouvert ou inspecté.

## 1. Pourquoi P4 est une porte bloquante

Le Tableau 9 du cahier des charges officiel v3.0 (p. 14) indique que P5 — Évaluation et entraînement dépend de P4 et dure quatre semaines à titre indicatif. L’acceptation par l’utilisateur du dossier Sprint 3 ne porte que sur sa documentation; elle n’atteste pas l’exécution de P4 produit ni la disponibilité du modèle de référence effectif. En conséquence, P5 reste bloquée.

Le PDF cite un modèle de référence dans le Tableau 6 (p. 10), mais une citation dans le document n’est pas une preuve que cet artefact est le modèle effectivement produit, livré ou utilisé par P4. Avant une comparaison future, il faudra identifier l’artefact P4 réellement autorisé et sa version immuable, son format, son schéma d’entrée, ses prétraitements, sa provenance et ses conditions d’utilisation.

| Porte préalable future | Preuve à obtenir dans un mandat ultérieur | Situation actuelle |
|---|---|---|
| P4 produit achevée | Attestation et livrable P4 vérifiables selon le cahier officiel, produits dans le cadre autorisé | Non attestée; aucune inspection produit n’a été faite. |
| Référence effectivement évaluée | Identité/version immuable de la référence P4, empreinte si autorisée, provenance, licence/conditions, schéma et prétraitement documentés | Inconnus; la référence citée dans le PDF n’a pas été consultée. |
| Accès aux données et modèles | Autorisation explicite distincte couvrant les emplacements, opérations et limites | Absente pour ce cycle documentaire. |
| Protocole d’évaluation | Décisions approuvées sur les labels, domaines, groupes, dates, métriques et critères avant calcul des résultats | Non fixé sur des artefacts; le présent document ne choisit aucun ratio, seuil ou graine. |
| Environnement reproductible | Versions exactes, dépendances et configuration compatibles, validées avant exécution | Non établis; aucun paquet n’a été installé. |

Ces portes ne sont pas des affirmations qu’un livrable P4 manque physiquement : elles signifient uniquement qu’il n’est pas attesté et qu’il n’a pas été consulté dans le périmètre autorisé actuel.

## 2. Ce que le PDF dit du jeu d’évaluation

Le Tableau 6, p. 10, du PDF v3.0 cite **UCI PhiUSIIL, ID 967** et indique : 235 795 exemples, 54 caractéristiques, licence du jeu CC BY 4.0, avec la convention classe 1 = URL légitime et classe 0 = phishing. Ces métadonnées sont rapportées par le cahier des charges. Elles ne sont pas indépendamment vérifiées ici.

Restent inconnus : copie et version exactes, date de récupération, empreinte, colonnes et types réels, valeurs manquantes, doublons, distribution des classes, présence et fiabilité de dates, nombre de domaines uniques, correspondance entre domaine et ligne, construction des caractéristiques, provenance de chacune, transformations amont, contenu sous licence d’une copie donnée et compatibilité avec la référence P4. Le présent document n’infère aucune de ces propriétés à partir du seul PDF.

## 3. Risques officiels et objectif de l’audit futur

La méthode d’évaluation du PDF (p. 10) souligne la nécessité d’auditer les variables dérivées, doublons et domaines, et mentionne un risque de fuite signalé par la communauté. Cela constitue un avertissement à traiter dans le protocole — pas une constatation issue d’une inspection de PhiUSIIL. L’objectif sera d’établir si une séparation valide et reproductible peut être construite avant de commencer les baselines.

### Liste de contrôle proposée pour une exécution ultérieure autorisée

Les étapes ci-dessous sont une préparation documentaire au protocole; leur exécution est `NOT RUN`.

1. **Provenance et conditions** — identifier la source exacte et sa version, conserver les avis de licence applicables, noter les conditions de traitement et enregistrer les métadonnées permettant de reproduire le jeu.
2. **Structure et labels** — inventorier colonnes/types et valeurs manquantes; confirmer dans les données réelles la colonne cible et sa correspondance avec classe 1 légitime / classe 0 phishing rapportée par le PDF.
3. **Variables et fuites** — documenter comment chaque caractéristique est construite et vérifier qu’aucune variable n’encode la cible, ne révèle l’identité du domaine ou ne dépend d’informations indisponibles au moment de la prédiction; traiter séparément toute incertitude de provenance.
4. **Doublons et domaines** — quantifier les duplications pertinentes, définir les unités de regroupement et vérifier qu’un même domaine ne traverse pas entraînement et évaluation dans le découpage URL.
5. **Dates** — évaluer si les dates existent, sont fiables et ont un sens temporel; ne retenir un holdout temporel que si ces conditions sont vérifiées et documentées.
6. **Transformations** — apprendre imputation, sélection, encodage, normalisation ou autres transformations sur l’entraînement seulement, puis réutiliser les transformations figées sur les autres partitions. La liste concrète dépendra de l’audit; elle n’est pas déterminée ici.
7. **Rapport d’audit** — conserver les méthodes, volumes, décisions, limites, contrôles de fuite et résultats descriptifs nécessaires pour justifier le protocole avant toute métrique comparative.

## 4. Décisions laissées ouvertes

Le dossier n’invente pas de ratio de partition, graine aléatoire, fenêtre ou date de coupure, nombre de folds, règle de traitement des domaines manquants, seuil d’inclusion, baseline particulière, seuil de décision, ni stratégie de rééquilibrage. Ces décisions dépendent de l’audit effectif et devront être motivées, approuvées et consignées avant l’évaluation. Les critères officiels de découpage par domaine et d’absence de fuite ne doivent pas être assouplis pour atteindre la cible.

Le Tableau 6 cite 54 caractéristiques PhiUSIIL et 87 pour la référence associée à un modèle LinearSVM/ONNX. Cette différence est un point à résoudre à partir d’artefacts autorisés : il faut établir si la référence attend les caractéristiques brutes, un schéma dérivé ou un prétraitement propre. Aucune projection entre ces espaces, conversion de modèle ou compatibilité n’est supposée.

## 5. Statut et critères de sortie de cette fiche

| Vérification | Statut | Justification |
|---|---|---|
| Prérequis P4 produit démontré | `NOT ATTESTED` | Validation documentaire Sprint 3 seulement; aucun livrable P4 consulté. |
| Artefact PhiUSIIL récupéré ou ouvert | `NOT DONE` | Aucun téléchargement, ouverture, lecture, hash ou parsing de données. |
| Audit de variables, doublons, domaines ou fuites | `NOT RUN` | La fiche n’est qu’un protocole futur. |
| Contrôle des licences sur un artefact | `NOT RUN` | Seule l’affirmation du PDF est consignée; pas d’artefact inspecté. |
| P5 produit | `BLOCKED` | Dépendance P4 non attestée et autorisation limitée à la documentation. |

Cette fiche est prête à revue uniquement comme documentation. Elle ne valide ni l’éligibilité scientifique du jeu, ni l’atteinte d’une cible, ni la conformité d’un modèle. Voir le [document maître Sprint 4](SPRINT_4.md), [fiche découpage et métriques](SPRINT_4-02_DECOUPAGE_BASELINES_EVALUATION.md) et [fiche entraînement/versionnement](SPRINT_4-03_ENTRAINEMENT_COMPARAISON_VERSIONNEMENT.md).

## Références

- `../../Documentation/CAHIER_DES_CHARGES_OFFICIEL_EM_MLOPS_DEPLOY.pdf` — Tableau 6 p. 10, Tableau 9 p. 14, méthode d’évaluation p. 10.
- `../SPRINT_3/README.md` — portée de la validation documentaire antérieure.
- [README Sprint 4](README.md) — périmètre du paquet et restrictions.
