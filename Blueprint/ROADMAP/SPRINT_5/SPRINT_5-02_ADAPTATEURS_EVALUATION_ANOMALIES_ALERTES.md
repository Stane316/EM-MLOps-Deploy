# Sprint 5-02 — Adaptateurs et évaluation des anomalies/alertes

**Statut documentaire :** `VALIDATED_BY_USER` — validation reçue le 3 novembre 2026.  
**État produit :** P6 `BLOCKED_BY_P5_NOT_ATTESTED`; aucune extension ou évaluation exécutée.  
**Portée :** contrats, décisions de labels/découpage et preuves à définir pour les deux familles officielles P6.  
**Résultats :** aucun dataset, modèle, code, adaptateur, split, score ou rapport produit utilisé/créé.  
**Référence normative :** PDF v3.0, Tableau 9 p. 14, Tableau 6 et méthode p. 10, Tableau 10 p. 16.

## 1. But et statut

Le Tableau 9 prévoit en P6 des adaptateurs pour les anomalies réseau RT-IoT2022 et les alertes AIT-ADS. Le Tableau 10, p. 16, fixe une cible prévisionnelle d’au moins une évaluation documentée par famille, avec l’unité du label. Cette fiche traduit ces éléments en questions et preuves futures; elle ne prescrit ni une API, ni un algorithme, ni un résultat.

L’exécution est bloquée par l’absence de preuve P5 produit. La validation documentaire du dossier Sprint 4 n’est pas un rapport P5, un modèle versionné ou une preuve d’exécution. Même après la levée de cette dépendance, les accès, transformations, code et tests exigeraient un mandat produit distinct.

## 2. Contrat documentaire futur d’un adaptateur

La forme exacte des interfaces n’est pas fixée par le PDF. Avant toute réalisation autorisée, il faudra établir par tâche un contrat suffisamment précis pour relier entrée, label, version, exécution et rapport.

| Domaine du contrat | Décision/proof future à spécifier | État actuel |
|---|---|---|
| Source/version | Identifiant de la source, copie/version, provenance, licence applicable et autorisation. | RT-IoT2022 et AIT-ADS sont seulement cités dans le PDF; aucun fichier n’a été vérifié. |
| Unité d’observation | Ligne/flux pour l’anomalie; alerte, incident, file ou autre unité justifiée pour les alertes. | Inconnue pour les artefacts; ne pas l’inférer du nom de la source. |
| Schéma | Champs attendus, types, valeurs admissibles, champ label, champs d’identification et règles d’absence. | Aucun schéma réel consulté; format d’entrée non décidé. |
| Labels | Définition, mapping versionné, classe positive et traitement des valeurs inconnues, pour la tâche précise. | Sens des labels non validé sur les données; labels AIT-ADS décrits comme phases d’attaque par le PDF. |
| Entités et regroupements | Relations à garder ensemble lors du découpage; identifiants minimisés dans les rapports. | À déterminer après audit; aucune règle de groupement finale. |
| Transformations | Étapes déterministes, fit sur entraînement uniquement, ordre et version. | Aucun pipeline ou prétraitement créé. |
| Sorties/erreurs | Statut, métriques, supports, limites et raison des cas non évaluables. | Aucun format d’API, schéma JSON ou message d’erreur produit fixé. |
| Traçabilité | Lien versionné entre dataset, mapping, split, configuration, modèle, run et rapport. | Aucun run P6 ni artefact; mécanisme concret non choisi. |

Cette table est une recommandation de préparation, pas un contrat produit approuvé. Un adaptateur ne doit pas masquer les variations de labels, supprimer silencieusement les lignes non interprétables ni transformer une absence de mesure en zéro.

## 3. Fiche de méthode — anomalies réseau

### Questions qui précèdent tout choix de modèle

Le PDF (méthode p. 10) demande que la définition du « normal », des fenêtres et des labels précède le choix du modèle. Pour RT-IoT2022, un audit autorisé devra donc établir :

- l’unité de chaque observation et la définition opérationnelle d’une anomalie;
- les labels réellement présents et leur sens documenté;
- si les données sont temporelles, quelles fenêtres/entités doivent être regroupées;
- la cohérence des comptages par classe, explicitement signalée au Tableau 6;
- les doublons, chevauchements, champs dérivés et risques de fuite;
- les transformations et règles d’ajustement sur le seul ensemble d’entraînement;
- le split, les exclusions, le support de chaque résultat et les cas impossibles à évaluer.

Les métriques adaptées à la tâche seront choisies après ces décisions et inscrites dans un protocole versionné. Le PDF ne fixe pas de seuil chiffré d’acceptation pour RT-IoT2022 en P6. L’accuracy seule est insuffisante selon la méthode officielle.

## 4. Fiche de méthode — alertes

Le PDF indique que les labels AIT-ADS sont par phase d’attaque et recommande de commencer par un scénario borné (Tableau 6, p. 10). Il précise également que les entités liées doivent rester ensemble dans le découpage et que l’évaluation doit se faire à l’unité du label — par exemple incident, file ou alerte (méthode, p. 10).

Avant toute évaluation, il faudra décider et justifier :

1. si la tâche prédit une classe au niveau d’une alerte, d’un incident, d’une file ou d’une autre unité;
2. comment les phases d’attaque rapportées par le jeu s’alignent avec cette unité et les classes attendues;
3. comment les alertes corrélées, incidents ou groupes associés seront séparés sans fuite entre entraînement et évaluation;
4. quel scénario borné sera évalué et quels labels y sont réellement observables;
5. quelles métriques, supports et erreurs sont interprétables pour cette tâche;
6. comment l’évaluation distingue le contenu synthétique d’un signal opérationnel réel.

Aucune sémantique métier, notion de sévérité, action de triage ou efficacité analyste n’est déduite du nom du jeu. Les valeurs/provenances de labels devront être vérifiées sur une version précise et autorisée.

## 5. Découpage et intégrité de la comparaison

Les règles officielles générales de méthode (p. 10) sont applicables à la conception de chaque extension :

- identifier les entités liées et éviter leur dispersion entre partitions;
- contrôler doublons et fuite avant de figer le split;
- ajuster les transformations seulement sur l’entraînement;
- évaluer à l’unité de label réellement définie;
- préserver les supports par classe et documenter les exclusions;
- ne pas comparer des résultats issus de protocoles différents comme s’ils étaient directement équivalents.

La politique de split, les proportions, les graines, les fenêtres temporelles, les métriques et les seuils ne sont pas imposés par cette fiche. Ils restent à décider après audit; aucun score n’est disponible. Une comparaison avec une baseline P5 phishing ne sera pas faite automatiquement : compatibilité de tâche, entrée, labels et modèle doit d’abord être démontrée.

## 6. Mesures et livrables de rapport futurs

| Élément de rapport | Attendu futur | Statut maintenant |
|---|---|---|
| Identification | Source/version, tâche, unité, mapping des labels et protocole de split. | Non renseignés pour une exécution; seules les mentions du PDF sont connues. |
| Qualité des données | Audit des classes, doublons/fuites, groupes et limites. | Aucun audit. |
| Métriques | Mesures adaptées à la tâche, supports et convention de calcul, selon protocole décidé. | Mesures et seuils non définis; aucun score. |
| Analyse | Erreurs/cas non évaluables, réserves et écarts au protocole. | Aucune exécution ni analyse. |
| Traçabilité | Run, configuration, environnement et version de modèle/adapter si réellement présents. | Aucun run P6 ni modèle P6. |
| Formats | Rapport Markdown et JSON conformément au livrable général no 4 du PDF, p. 15. | Aucun rapport de résultat produit; schéma JSON exact inconnu. |

### Critère de réussite prospectif

Le Tableau 10, p. 16, vise **au moins une évaluation documentée pour chaque famille** : RT-IoT2022 pour les anomalies et AIT-ADS pour les alertes. Cette cible n’est pas atteinte ou mesurée. Elle ne précise pas à elle seule une métrique, un seuil, un nombre de modèles ou une approbation métier; ces éléments restent à décider après audit.

## 7. Risques de faux résultat à éviter

- Présenter des métadonnées de Table 6 comme si elles validaient un fichier effectivement utilisé.
- Utiliser une métrique sans définir la classe/unité positive ou le support correspondant.
- Diviser des entités liées entre partitions ou ajuster le prétraitement hors entraînement.
- Considérer une absence de labels, une erreur d’adaptateur ou une classe manquante comme un zéro de performance.
- Réutiliser les métriques de P5 phishing pour les tâches réseau/alertes, ou comparer avec un split différent sans le signaler.
- Déduire une qualité opérationnelle de données synthétiques ou une utilité métier d’un score seul.
- Proclamer un succès à partir de la cible « une évaluation par famille » sans produire les preuves et les limites.

## 8. Conditions de sortie documentaire future

Avant un mandat produit, la documentation et la revue devraient permettre de répondre « oui, preuves identifiées » aux points suivants :

- P5 est réellement terminée; ses rapports et modèles versionnés existent et sont admissibles pour la suite.
- La source et version de chaque famille P6, ses conditions d’usage, sa provenance et son schéma ont été examinés sous autorisation.
- L’unité de prédiction, les labels et leurs mappings sont explicites; les décisions de split et de fuite sont traçables.
- Les critères et formats de rapports sont définis sans inventer une cible absente du PDF.
- Les mesures incluent les supports et les limites; elles sont liées aux versions et au protocole utilisés.
- Un mandat distinct autorise les sources, les traitements, le code, l’environnement et les tests pertinents.

Ces critères ne sont pas satisfaits par ce document et n’autorisent pas leur exécution.

## 9. Non-réalisations et références

Aucun jeu de données, modèle ou artefact R5 non-Markdown n’a été ouvert, lu, hashé ou parsé. Aucun code, adaptateur, split, rapport, métrique, entraînement, test, transformation ou démonstration n’a été effectué. `RAW_CODE_ONLY` demeure strict.

- [Cahier officiel v3.0](../../Documentation/CAHIER_DES_CHARGES_OFFICIEL_EM_MLOPS_DEPLOY.pdf) — Tableau 6 et méthode, p. 10; Tableau 9, p. 14; Tableau 10, p. 16; livrable de rapport, p. 15.
- [Document maître Sprint 5](SPRINT_5.md).
- [Fiche Sprint 5-01 — prérequis et sources](SPRINT_5-01_PREQUIS_P5_AUDIT_SOURCES.md).
- [Fiche Sprint 5-03 — CI/CD, monitoring et démonstration](SPRINT_5-03_CICD_MONITORING_DOCUMENTATION_DEMO.md).
