# Sprint 5-01 — Prérequis P5 et audit documentaire des sources P6

**Statut documentaire :** `VALIDATED_BY_USER` — validation reçue le 3 novembre 2026.  
**État produit :** P5 `BLOCKED_BY_P4_NOT_ATTESTED`; P6 `BLOCKED_BY_P5_NOT_ATTESTED`.  
**Résultats :** aucune source/donnée P6 ouverte; aucun audit, entraînement, adaptateur ou test effectué.  
**Portée :** conditions d’entrée à P6 et plan d’audit documentaire des sources citées par le PDF seulement.  
**Décision utilisateur :** documentation Sprint 5 validée; documentation Sprint 6 complémentaire autorisée seulement. Aucun mandat P5/P6/S6 produit n’est accordé.

## 1. Objet et repères officiels

Cette fiche documente les prérequis de **P6 — Extensions et finalisation**, sans déclarer P6 commencée. Le Tableau 9 du cahier des charges v3.0 (p. 14) fixe la dépendance P6→P5 et les activités principales : adaptateurs d’anomalies RT-IoT2022 et d’alertes AIT-ADS, préparation CI/CD et monitoring, documentation, démonstration. Durée indicative : quatre semaines. Le livrable est « Extensions, pipeline CI-ready, documentation, démonstration ».

Le même tableau fixe P5 — Évaluation et entraînement à quatre semaines indicatives, avec dépendance P4. La documentation Sprint 4 est maintenant validée par l’utilisateur comme documentation; cette validation ne prouve aucune activité P4 ou P5 produit et ne satisfait pas la porte P5→P6.

| Phase officielle | Dépendance | État attesté dans les preuves documentaires courantes |
|---|---|---|
| P4 — Inférence de référence | P3 | P4 produit non attestée; le dossier Sprint 3 est documentaire seulement. |
| P5 — Évaluation et entraînement | P4 | P5 produit non attestée; le dossier Sprint 4 validé est documentaire seulement. |
| P6 — Extensions et finalisation | P5 | P6 produit non commencé/attesté; bloqué jusqu’à preuve P5 et autorisation produit distincte. |

## 2. Porte P5→P6 : preuves à exiger plus tard

Avant toute réalisation P6 produit, un cycle autorisé devra vérifier que P5 a réellement livré et tracé ses résultats. La documentation préparatoire n’est pas une preuve.

| Condition | Éléments qui permettraient une revue ultérieure | Si absent ou inconnu |
|---|---|---|
| P4 terminée et référence réellement disponible | Inférence de référence hors ligne tracée; identité/version du modèle réellement livré; schéma et prétraitements connus. | P5 non autorisée/évaluable; aucun modèle à consulter dans ce travail. |
| Audit P5 achevé | Version/source PhiUSIIL, provenance et droits examinés sous mandat; doublons/fuites/domaines et limites documentés. | Ne pas supposer une base ou un audit réussi. |
| Protocole P5 fixé et exécuté | Split, transformations, baselines et comparaison à la référence reliés à un run et rapport réels. | Aucune métrique ou décision de réutilisation n’est déduite. |
| Livrables P5 présents | Rapports d’évaluation et modèles entraînés versionnés, avec dossier de provenance tel que précisé par le PDF p. 15. | P5 reste non attestée; porte P6 fermée. |
| Mandat P6 distinct | Périmètre exact des sources, opérations, code/environnement/tests, démonstration, preuves et conditions d’arrêt. | Aucune donnée ou opération P6 n’est autorisée par cette documentation. |

La fiche ne définit pas de nouveau statut de phase et ne modifie pas les dépendances officielles. Les fichiers ou informations requis devront être nommés et autorisés au moment d’un mandat futur.

## 3. Sources P6 telles que rapportées par le PDF

Les détails ci-dessous sont transcrits du Tableau 6, p. 10. Aucun dataset n’a été cherché ou consulté pour les vérifier. Les noms, tailles, nombres de caractéristiques et licences sont des métadonnées déclarées par le cahier des charges, pas une preuve de l’identité d’une copie.

| Famille P6 | Source officielle citée | Informations du PDF | Point d’audit futur — seulement si autorisé |
|---|---|---|---|
| Anomalies réseau | UCI RT-IoT2022, ID 942 | 123 117 lignes; 83 caractéristiques; CC BY 4.0 indiquée; données du domaine IoT. | Identifier version/fichier/date; vérifier provenance et conditions applicables; schéma, unité d’observation, labels et définition du normal; distributions/comptages par classe; entités liées, doublons et risques de fuite. |
| Alertes | AIT Alert Data Set (Zenodo), abrégé AIT-ADS au Tableau 9 | 2 655 821 alertes synthétiques issues de Suricata, Wazuh et AMiner; CC BY 4.0 indiquée; labels par phase d’attaque. | Identifier version/fichier/date et conditions; schéma; unité réelle du label (alerte, incident, file ou autre); mapping des phases; relations entre alertes/entités; scénario borné de départ; distribution et risques de fuite. |

Le PDF mentionne aussi d’autres sources d’alertes au Tableau 6; le Tableau 9 nomme AIT-ADS pour P6. Cette fiche n’ajoute pas de dataset de remplacement. Le choix d’une autre source nécessiterait une décision de portée et de provenance distincte.

## 4. Contrôles de provenance et d’autorisation à prévoir

L’audit futur doit, pour chaque ressource et copie réellement utilisée :

1. consigner l’identifiant/source, la version ou révision exacte, la date réelle de récupération et l’origine;
2. examiner la licence et les obligations applicables à la version utilisée, sans déduire les droits du seul texte du PDF;
3. inventorier le schéma réel, l’unité de chaque ligne, les labels disponibles et leur sens à partir de la documentation autorisée;
4. décider l’unité de prédiction et versionner le mapping des labels avant le découpage et le choix des mesures;
5. mesurer/contrôler doublons, classes, valeurs manquantes, entités liées et fuite seulement avec l’accès autorisé;
6. justifier le périmètre de conservation, la minimisation et l’absence de données internes/client si cela est une condition d’usage;
7. relier la version du jeu, le protocole, le run, le modèle/adapter et le rapport final si une exécution est ultérieurement autorisée.

Ce sont des exigences de preuve futures tirées des règles de provenance et de méthode du PDF (pp. 9–10), organisées ici pour la préparation. Elles ne constituent pas une inspection ou une validation déjà faite. Aucune empreinte n’est calculée dans cette fiche.

## 5. Principes de méthode à préserver

- Distinguer flux réseau, alerte, incident, file de traitement et décision d’analyste; faire correspondre le label à l’unité réellement prédite.
- Pour les anomalies, définir « normal », fenêtres et labels avant de choisir un modèle.
- Pour les alertes, conserver ensemble les entités liées dans le split et évaluer à l’unité du label retenue.
- Vérifier doublons/fuites avant de figer le découpage; ajuster les transformations sur l’entraînement seulement.
- Ne pas utiliser l’accuracy seule et ne pas copier les résultats publiés d’un tiers comme résultats du projet.
- Ne pas présumer que les baselines phishing P5 sont compatibles avec les tâches anomalies/alertes P6.
- Garder les critères du Tableau 10 prospectifs : au moins une évaluation documentée par famille, pas un résultat acquis.

Le PDF ne fixe pas dans la phase P6 une métrique unique, un seuil de performance, le schéma d’API, une version de dataset, un algorithme d’anomalie, la granularité des alertes ou le protocole de split final. Ces décisions restent inconnues jusqu’à l’audit autorisé et à la définition de tâche.

## 6. Questions ouvertes avant toute exécution future

| Décision/entrée | État actuel | Porte si la réponse manque |
|---|---|---|
| P4 produit et modèle de référence exact | Non attestés. | P5 reste bloquée; ne pas examiner de modèle. |
| Rapports et modèles P5 versionnés | Aucun livrable produit attesté. | P6 reste bloquée. |
| Fichiers/version des deux sources P6 | Non établis dans les documents consultés; aucune recherche de fichiers effectuée; cela ne prouve pas leur absence ailleurs. | Pas d’ouverture/téléchargement/dataset avant mandat. |
| Droits, usage, finalité et conditions | Les licences sont seulement celles rapportées par le PDF; pas de revue des copies. | Pas de copie, lecture, transformation ou transfert. |
| Unité label, mapping et scénario | À établir sur la documentation réelle autorisée. | Pas de sélection de métrique ou de baseline. |
| Découpage, groupes liés, fuite, fenêtre temporelle | Non décidé; dépend de l’audit. | Aucun score ne peut être revendiqué. |
| Environnement, repository, runner et CI provider | Pas établis par le présent dossier; le PDF laisse le fournisseur CI à identifier. | Pas de setup, accès, installation ou exécution. |
| Mandat d’exécution et preuves autorisées | Absent pour P5/P6 produit. | Toutes les tâches produit restent bloquées/non exécutées. |

## 7. Restriction et statut des résultats

**Aucun audit de RT-IoT2022/AIT-ADS, aucune validation de licence, aucun schéma inspecté, aucun split, aucune métrique et aucun résultat P6 n’existent à rapporter.** Les métadonnées ci-dessus proviennent uniquement du PDF officiel local.

Aucun artefact R5 non-Markdown, dataset ou modèle n’a été ouvert, lu, hashé ou parsé; aucun téléchargement, code produit, installation, transformation, entraînement, test, service, transfert, démonstration ou déploiement n’a eu lieu. `RAW_CODE_ONLY` reste obligatoire.

## Références

- [Cahier des charges officiel v3.0](../../Documentation/CAHIER_DES_CHARGES_OFFICIEL_EM_MLOPS_DEPLOY.pdf) — Tableau 6 et règles de traitement/méthode, p. 10; Tableau 9, p. 14; Tableau 10, p. 16.
- [Document maître Sprint 5](SPRINT_5.md) — mapping, portes, livrables et limites.
- [Dossier Sprint 4](../SPRINT_4/README.md) — statut documentaire accepté, sans preuve P4/P5 produit.
