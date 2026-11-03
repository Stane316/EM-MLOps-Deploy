# Sprint 4-03 — Entraînement, comparaison et versionnement

**Statut :** `VALIDATED_BY_USER` — documentation et traçabilité futures validées; aucune exécution produit.  
**Résultats :** entraînement, inférence, comparaison et rapports de métriques `NOT RUN`.  
**Porte :** P4 n’est pas attestée; P5 reste bloquée jusqu’à satisfaction du prérequis et autorisation produit distincte.

## 1. Livrables officiels et règle d’interprétation

Le Tableau 9 du cahier des charges officiel v3.0 (p. 14) nomme pour P5 les livrables **rapports d’évaluation** et **modèles entraînés versionnés**. Il prévoit l’audit PhiUSIIL, le découpage, les baselines, l’entraînement et la comparaison avec le modèle de référence. Le livrable général no 4 (p. 15) précise le format Markdown et JSON des rapports d’évaluation; le livrable général no 5 précise des modèles de baseline entraînés et versionnés, accompagnés de leur dossier de provenance. Ce document définit les preuves nécessaires pour évaluer ces livrables, mais n’en produit aucun.

Le Tableau 10 (pp. 15–16) fixe une cible prévisionnelle de Macro-F1 ≥ 0,90, ajustable après audit, avec une comparaison complète à la référence sur le même découpage et les mêmes métriques. Cette cible n’est ni un seuil actuellement validé ni un score observé.

## 2. Conditions d’entrée à l’entraînement

Aucune baseline ne devrait être entraînée avant que les points suivants aient été résolus, documentés et autorisés dans un cycle produit distinct :

1. **P4 attestée** et référence effectivement livrée identifiée par une version/source précise; schéma d’entrée et transformations connus.
2. **Données autorisées** et copie/version PhiUSIIL identifiées; origine, licence applicable et labels vérifiés sur le jeu réel.
3. **Audit terminé** : variables, doublons, domaines et risques de fuite examinés; limites et exclusions rapportées.
4. **Protocole fixé** : séparation par domaine, éventuel holdout temporel justifié par des dates fiables, et prétraitements adaptés sur l’entraînement seulement.
5. **Critères d’évaluation fixés** : métriques et conventions définies; comparaison de chaque baseline et de la référence sur les mêmes observations et les mêmes mesures.
6. **Exécution reproductible préparée** : versions d’outils, configuration, paramètres et méthodes de traçabilité décidés et autorisés.

La liste ci-dessus ne change pas les dépendances officielles et ne prétend pas qu’une preuve P4 existe. À ce jour, aucune condition n’a été contrôlée sur un artefact produit.

## 3. Baselines, entraînement et comparaison au modèle de référence

Le cahier officiel prévoit les baselines et l’entraînement, mais ne verrouille pas dans le présent dossier l’algorithme, les hyperparamètres, les variantes, le seuil de décision, les graines ou la méthode de sélection. Ces décisions doivent être motivées après audit; aucun algorithme précis n’est prescrit ici.

La comparaison future doit :

- utiliser le même split figé pour les baselines et le modèle de référence;
- appliquer et documenter les métriques avec les mêmes définitions, supports et labels;
- expliquer tout écart entre le schéma d’entrée du jeu PhiUSIIL rapporté à 54 caractéristiques et celui de la référence rapportée à 87 caractéristiques;
- différencier clairement modèle réentraîné, référence P4 telle que réellement livrée et toute transformation d’entrée;
- présenter les limites, les cas non évaluables et les écarts de protocole sans les masquer par une moyenne.

Le PDF cite scikit-learn pour baselines/métriques et pandas/NumPy pour chargement, audit et transformations (Tableau 8, pp. 12–13). Il s’agit de références d’outils, pas d’une décision d’installation ou de versions. Aucun paquet, environnement, pipeline ou modèle n’a été créé dans ce cycle.

## 4. Rapport d’évaluation — contenu de preuve futur

Un rapport futur devra identifier la source/version du jeu, la définition des labels, la règle de split et le contrôle du groupement par domaine, la politique temporelle éventuelle, les transformations, les baselines, la référence comparée, la méthode de calcul et les limites. Il présentera au minimum Macro-F1, précision et rappel par classe avec supports, PR-AUC (classe positive et convention indiquées), matrice de confusion, ainsi que les résultats de comparaison sur le même découpage. L’accuracy seule est insuffisante.

Le rapport consignera la cible Macro-F1 ≥ 0,90 comme **prévisionnelle** jusqu’à la revue après audit; tout changement de cible devra être motivé et traçable. Les résultats et tableaux sont actuellement `NOT AVAILABLE` parce qu’aucune mesure n’a été calculée.

Pour les rapports, le format général officiel indiqué p. 15 est Markdown et JSON; un schéma de données particulier et un outil de suivi ne sont pas spécifiés ici et restent à décider. La nécessité de relier/versionner les rapports avec les modèles et les exécutions est une recommandation de traçabilité; le PDF prescrit explicitement le versionnement des modèles, mais pas un mécanisme de versionnement des rapports.

## 5. Modèles versionnés et traçabilité

Chaque modèle entraîné livré dans un futur cycle autorisé devra être identifiable et relié au rapport et à l’exécution qui le justifient. Le format/versionnement concret n’est pas déterminé dans ce paquet. Le registre d’une exécution pourrait documenter, sans préjuger des outils :

| Élément de traçabilité à décider/consigner plus tard | Pourquoi c’est nécessaire | Situation actuelle |
|---|---|---|
| Identifiant de l’exécution et date | Relier les journaux, rapport et modèle produits par une exécution donnée | Aucun run P5. |
| Source/version du jeu et convention de labels | Rendre l’évaluation identifiable et interprétable | Aucun jeu consulté; version inconnue. |
| Définition du split et groupes/dates | Démontrer l’absence de chevauchement et préserver le protocole | Aucun split. |
| Prétraitements et paramètres ajustés | Refaire la transformation sans fuite | Aucun pipeline. |
| Algorithme, hyperparamètres, graine, versions logicielles | Reproduire entraînement et évaluation | Non définis; aucun logiciel installé. |
| Identité/version de chaque baseline et référence P4 | Distinguer les modèles réellement comparés | Référence P4 non attestée; aucun modèle consulté. |
| Métriques et résultats, par classe et globales | Relier l’assertion de performance aux observations | Aucune métrique calculée. |
| Identifiant/version du modèle livré et rapport associé | Vérifier que le livrable versionné correspond au résultat rapporté | Aucun modèle P5. |
| Limites, exclusions et déviations du protocole | Éviter une interprétation plus forte que les preuves | Aucune exécution à rapporter. |

Ce tableau est une proposition de champs de preuve, pas un schéma imposé ni une exécution. Pour les artefacts ultérieurement autorisés hors périmètre R5, une méthode d’identification immuable pourra être choisie. **Aucun artefact R5 non-Markdown ne doit jamais être ouvert, lu, hashé ou parsé**; aucune empreinte de ce type n’est produite ou proposée.

## 6. Critères de sortie futurs de P5 — non atteints

- P4 et le modèle de référence effectif sont attestés, identifiés et utilisables dans le périmètre autorisé.
- Le jeu, ses labels et ses risques sont audités; le protocole de split est fixé et traçable.
- Les métriques requises sont calculées et accompagnées de supports, matrice, protocole et limites.
- Baselines et référence sont comparées sur les mêmes partitions et mesures; tout écart de schéma est explicite.
- Les rapports d’évaluation et les modèles entraînés versionnés sont reliés à des exécutions reproductibles.
- La cible prévisionnelle est discutée après l’audit; aucun succès n’est déduit du seul fait qu’une cible existe.

**État courant de chacun de ces critères : non satisfait ou non évalué.** Cette liste ne donne pas l’autorisation de les exécuter.

## 7. Restriction de périmètre et références

Aucun code produit, modèle, fichier de jeu, fixture, version de dépendance, service, compte, test, rapport de résultats, entraînement ou prédiction n’a été créé ou exécuté. Les artefacts R5 restent soumis à `RAW_CODE_ONLY`; seuls des documents Markdown ont été rédigés ou consultés dans ce travail.

Voir le [document maître Sprint 4](SPRINT_4.md), [prérequis P4 et audit documentaire](SPRINT_4-01_PREREQUIS_P4_AUDIT_PHIUSIIL.md), et [découpage/baselines/évaluation](SPRINT_4-02_DECOUPAGE_BASELINES_EVALUATION.md).

## Références

- `../../Documentation/CAHIER_DES_CHARGES_OFFICIEL_EM_MLOPS_DEPLOY.pdf` — Tableaux 6 (p. 10), 8 (pp. 12–13), 9 (p. 14), 10 (pp. 15–16); méthode d’évaluation p. 10.
- [README Sprint 4](README.md) — mandat documentaire, mapping et exclusions.
