# Sprint 4 — Évaluation et entraînement
## Préparation documentaire de P5, sans exécution produit

**État documentaire :** `VALIDATED_BY_USER` — validation du 3 novembre 2026.  
**État produit :** P5 `BLOCKED_BY_P4_NOT_ATTESTED`; aucune activité P5 n’est attestée comme réalisée.  
**Décision utilisateur actuelle :** Sprint 5 est validé comme documentation; la documentation Sprint 6 complémentaire est autorisée seulement. Aucune exécution produit n’est autorisée.  
**Source de vérité :** Cahier des charges officiel MLOps v3.0, déclaré approuvé par le Directeur par l’utilisateur. Ce PDF est conservé inchangé.  
**Date de préparation :** 3 novembre 2026.

> **Lecture obligatoire des statuts.** Les sprints désignent ici des lots documentaires et ne renomment pas les phases officielles P1–P6. Sprint 4–6 sont `VALIDATED_BY_USER` comme documentation; Sprint 7 complémentaire est autorisé en documentation seulement et `READY_FOR_USER_REVIEW`, sans P7. P1–P6 produit ne sont pas attestées; P5/P6 restent bloquées par P4/P5. Aucune validation documentaire n’autorise une action produit; après revue de Sprint 7, attendre corrections ou instructions.

## 1. Décision de périmètre

Ce paquet réalise **Sprint 4 documentaire → préparation de P5 — Évaluation et entraînement**. Il formalise les prérequis, les contrôles de données, les décisions de protocole à prendre, les mesures, les preuves et les livrables qui seront requis si P5 est ultérieurement autorisée et si son prérequis est satisfait. Il ne réalise aucune activité produit.

| Élément | Statut documentaire | Statut produit / décision |
|---|---|---|
| Dossier Sprint 4 | `VALIDATED_BY_USER` comme documentation le 3 novembre 2026 | Quatre documents plus ce README; validation documentaire seulement, sans approbation des résultats ou choix produit. |
| P4, phase officielle antérieure | Le paquet Sprint 3 a été accepté comme **documentation** | P4 produit n’est pas attestée; son livrable effectif, son modèle et sa traçabilité n’ont pas été vérifiés. |
| P5, phase officielle | Préparée dans ce dossier | Bloquée jusqu’à preuve du prérequis P4 et autorisation distincte d’exécution. Aucun audit de données, découpage, entraînement, comparaison ou rapport de résultats n’a été réalisé. |
| Sprint 5–6 documentaires | `VALIDATED_BY_USER` par l’utilisateur | Sprint 5 prépare P6; Sprint 6 est complémentaire hors P1–P6. Sprint 7 documentaire est autorisé et en revue. Aucune réalisation ni activité produit ne découle de ces statuts. |

## 2. Source officielle et mapping

Le mapping retenu est un repère de planification, pas un changement de nomenclature : **Sprint 4 documentaire → P5**. La durée officielle est une estimation de quatre semaines et P5 dépend de P4. Le dossier ne reprend pas les estimations des anciennes fiches comme des durées actuelles.

| Phase officielle | Intitulé du PDF | Durée et dépendance du PDF | Activités/livrables officiels pertinents | État attesté ici |
|---|---|---|---|---|
| P4 | Inférence de référence | 2 semaines indicatives; dépend de P3 (Tableau 9, p. 14) | Vérification du modèle ONNX, adaptateur d’inférence, tests hors ligne; livrable : inférence phishing hors ligne tracée | Non attestée comme réalisée; la validation documentaire Sprint 3 ne suffit pas. |
| P5 | Évaluation et entraînement | 4 semaines indicatives; dépend de P4 (Tableau 9, p. 14) | Audit du jeu PhiUSIIL, découpage, baselines, entraînement, comparaison au modèle de référence; rapports d’évaluation et modèles entraînés versionnés | Pas commencée/attestée comme produit; seulement préparée documentairement. |
| P6 | Phase ultérieure, selon le cahier des charges | Suit P5 conformément au planning | Démonstration, observabilité/sécurité ou extensions décrites dans le PDF | Hors périmètre de ce paquet. |

Le Tableau 9, p. 14, est la référence pour le nom, la durée indicative, les dépendances, activités et livrables de P5. Les Tables 6 et 10 et les sections de méthode/outils précisent respectivement les données et le modèle de référence, le protocole, les mesures et les cibles.

## 3. Métadonnées rapportées par le PDF — non vérifiées sur les artefacts

Les nombres et descriptions de cette section sont transcrits du PDF officiel v3.0; ils ne signifient pas que les données ou le modèle ont été consultés. Les identifiants, versions immuables, empreintes, dates de téléchargement, schémas réels et compatibilités restent inconnus.

| Rôle dans le cahier des charges | Source telle que rapportée dans le PDF | Métadonnées citées par le PDF | Limite de connaissance |
|---|---|---|---|
| Évaluation P5 | UCI PhiUSIIL, ID 967 (Tableau 6, p. 10) | 235 795 exemples; 54 caractéristiques; licence de jeu indiquée CC BY 4.0; classe 1 = légitime et classe 0 = phishing | Aucune version de fichier, date, colonnes réelles, qualité, doublons ou droits d’une copie particulière n’a été vérifié. Les caractéristiques et classes sont des affirmations du document. |
| Référence à comparer | Jeu/modèle de référence phishing indiqué au Tableau 6, p. 10 (références `pirocheto/phishing-url-detection` / `pirocheto/phishing-url` telles qu’elles y figurent) | Modèle LinearSVM exporté ONNX; le PDF décrit 11 430 URLs, 87 caractéristiques, exemple d’inférence CPU et licences MIT pour le modèle et CC BY 4.0 pour le jeu | L’artefact exact, sa version, son schéma, ses prétraitements et sa disponibilité P4 n’ont pas été vérifiés. Une mention dans le PDF ne prouve pas que ce modèle est le livrable P4 déployé. |

Le nombre de caractéristiques annoncé pour la référence (87) diffère de celui de PhiUSIIL (54). La compatibilité des entrées, l’éventuelle adaptation permise et la façon équitable d’évaluer la référence doivent être établies à partir des artefacts autorisés, avant toute comparaison; aucune équivalence n’est supposée ici. Les licences citées ne remplacent pas une vérification juridique et de provenance avant un usage effectif.

## 4. Méthode et critères officiels à respecter plus tard

### 4.1 Audit et découpage des données

Le PDF (méthode d’évaluation, p. 10) appelle à examiner les variables dérivées, doublons, domaines et risque de fuite, signalé par la communauté. Le protocole futur doit :

- contrôler doublons et fuites avant de figer le découpage;
- conserver ensemble les lignes d’un même domaine dans le découpage URL;
- envisager un holdout temporel seulement si les dates sont fiables;
- ajuster les transformations sur les données d’entraînement uniquement;
- enregistrer la méthode, les limites et les règles de séparation;
- ne jamais évaluer la qualité avec l’accuracy seule.

Aucun ratio, graine, liste de caractéristiques, fenêtre temporelle ou stratégie de dédoublonnage détaillée n’est fixé par ce dossier : le PDF ne les établit pas comme décisions prises, et les données n’ont pas été auditées.

### 4.2 Baselines, entraînement et comparaison

Le Tableau 9, p. 14, prévoit des baselines, l’entraînement et une comparaison au modèle de référence. Le PDF recommande scikit-learn pour les baselines et métriques, et pandas/NumPy pour le chargement, l’audit et les transformations (Tableau 8, pp. 12–13). Ce sont des outils cités, pas des versions verrouillées, installées ou autorisées pour ce travail.

Une comparaison recevable doit utiliser le même découpage et les mêmes métriques pour les baselines et la référence, documenter les différences de schéma/prétraitement et respecter les contrôles de fuite. Les algorithmes des baselines, hyperparamètres, seuils, versions de bibliothèques, environnement, paramètres finaux et mode de sélection ne sont pas encore déterminés. Aucun choix ne doit être transformé en résultat.

### 4.3 Mesures et cible prévisionnelle

Les critères indiqués par le Tableau 10, pp. 15–16, incluent Macro-F1 cible **≥ 0,90**, ajustable après l’audit, rappel et précision par classe, PR-AUC, matrice de confusion, découpage groupé par domaine et contrôle des fuites, ainsi qu’une comparaison complète au modèle de référence sur découpage et métriques identiques. Le PDF demande des métriques au-delà de l’accuracy seule (p. 10).

**Interprétation obligatoire :** `≥ 0,90` est une cible officielle prévisionnelle à réexaminer après l’audit. Elle n’a pas été atteinte, validée, recalibrée ou mesurée. Les valeurs de résultat sont `NOT AVAILABLE` / `NOT RUN`.

## 5. Livrables, traçabilité et critères de sortie futurs

### Livrables officiels de P5 et format rapporté par le cahier

1. **Rapports d’évaluation.** Le livrable général no 4 du PDF (p. 15) précise les formats Markdown et JSON pour les rapports d’évaluation.
2. **Modèles entraînés versionnés.** Le livrable général no 5 (p. 15) précise des modèles de baseline entraînés et versionnés, avec leur dossier de provenance.

Le Tableau 9 (p. 14) formule les livrables de P5 comme « Rapports d’évaluation, modèles entraînés versionnés ». Les formats et le dossier de provenance ci-dessus complètent le détail du PDF sans ajouter de résultat : ils restent entièrement futurs et non produits.

### Preuves nécessaires pour qu’une exécution puisse être évaluée

À produire seulement dans un cycle ultérieur autorisé : rapport d’audit du jeu et décisions de découpage; protocole figé; description des baselines et transformations; rapport comparatif complet; métriques par classe et matrice de confusion; référence exacte effectivement évaluée; versionnement des modèles; liens entre chaque rapport, modèle, données, protocole et exécution; limites connues. La version du jeu, code, dépendances, graines, configuration et support de rapport doivent être documentés selon les pratiques de reproductibilité déjà définies par le projet, sans inventer aujourd’hui de valeurs.

### Porte de sortie documentaire de Sprint 4

- Les sources officielles, champs inconnus, critères prospectifs et restrictions sont explicités.
- Les quatre documents (README, maître, trois fiches) sont cohérents et les liens locaux ont été vérifiés dans la QA finale.
- Les registres/navigation ont été synchronisés après cette QA.
- Aucune activité P5 produit n’est annoncée comme accomplie.
- Porte documentaire satisfaite dans sa portée limitée : l’utilisateur a validé la documentation Sprint 6 et autorisé Sprint 7 documentaire seulement. Cela ne démarre pas P5/P6/S6/S7 produit.

### Porte préalable à toute P5 produit ultérieure

P4 doit être réellement terminée et son livrable de référence, ses versions, schémas, prétraitements et preuves de traçabilité rendus disponibles et attestés. Il faut aussi un mandat distinct couvrant l’accès aux données/modèles et les actions produit. Tant que ces conditions ne sont pas satisfaites, aucun artefact ne doit être consulté et aucune activité P5 lancée.

## 6. Crosswalk des anciennes fiches de sprint — historique, pas exigences P5

Les anciennes fiches S0–S7 restent en place, inchangées et non promues en exigences actives. En particulier, l’ancien nom de Sprint 4 « runner isolé/C1 conditionnel » demeure une fiche historique : il ne remplace pas P5, ne prouve pas P4 et n’ajoute pas de livrable de runner à cette phase. L’ancienne fiche Sprint 3 « CLI rapport/workflow C0 » reste elle aussi historique.

| Fiche historique conservée | Relation à ce dossier | Décision |
|---|---|---|
| Sprint 3 — CLI rapport/workflow C0 | Correspond à des travaux/choix historiques documentés autour du flux produit antérieur; ce n’est pas une preuve de P4 livrée. | Préserver; ne pas réinterpréter comme réalisation P4. |
| Sprint 4 — runner isolé/C1 conditionnel | Ancienne proposition de périmètre runner, distincte du mapping actuel Sprint 4 documentaire → P5. | Préserver; ne pas la convertir en exigence ou action P5. |
| Ancienne Sprint 5 — provenance/revue humaine | Proposition historique distincte du nouveau dossier documentaire Sprint 5 → P6. | Préserver sans promotion en exigence P5/P6; le dossier actif est séparé sous `SPRINT_5/`. |
| Ancienne fiche Sprint 6 — démo batch/observabilité/sécurité | Proposition historique, distincte du nouveau paquet actif `SPRINT_6/` et hors phase P1–P6 officielle. | Préserver sans promotion; le nouveau dossier S6 est une préparation complémentaire, sans P7 ni autorisation produit. |
| Sprint 7 — recette/rétrospective/clôture | Fiche historique de clôture, non applicable au dossier courant. | Préserver. |

## 7. Non-réalisations et restrictions

Aucune donnée, aucun modèle, code produit, fixture, source distante, artefact R5 non-Markdown, installation, environnement, compte, service, achat, transfert, déploiement ou test produit n’a été consulté, créé ou exécuté. Aucun score, entraînement ou comparaison n’existe à déclarer. Le PDF officiel n’est pas modifié; les artefacts R5 restent soumis strictement à `RAW_CODE_ONLY` (aucune ouverture, lecture, empreinte ou analyse).

## 8. QA et prochaine action

La QA documentaire finale sera réalisée après écriture de toutes les pièces et avant mise à jour finale du registre, des statuts, de la navigation et du manifeste. Elle est non destructive; elle exclut strictement toute inspection d’artefacts R5 non-Markdown et toute vérification d’existence de ces artefacts. Les ancres/fragments de liens ne seront pas revendiqués comme testés si l’outil de contrôle ne les vérifie pas.

**Prochaine action :** présenter le paquet documentaire Sprint 7 (`READY_FOR_USER_REVIEW`). Après sa revue, attendre les corrections ou instructions avant tout autre sprint documentaire. P1–P6 produit ne sont pas attestées; P5/P6 restent bloquées par P4/P5; aucune validation documentaire n’autorise une action produit.

## Références

- `../../Documentation/CAHIER_DES_CHARGES_OFFICIEL_EM_MLOPS_DEPLOY.pdf` — v3.0; Tableaux 6 (p. 10), 8 (pp. 12–13), 9 (p. 14), 10 (pp. 15–16), méthode p. 10.
- `../../Documentation/00-REFERENCE-OFFICIELLE-CAHIER-DES-CHARGES.md` — notice de référence immuable.
- `../REGISTRE_AVANCEMENT_P1-P6.md` — registre à synchroniser en gouvernance finale.
- `../SPRINT_3/README.md` — état et portée de la validation documentaire antérieure.
