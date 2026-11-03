# Sprint 3 — Inférence de référence : préparation documentaire du périmètre P4

**Projet :** EM MLOps Deploy  
**Format :** dossier documentaire organisé en trois sous-sprints autonomes  
**Statut :** `VALIDATED_BY_USER` — documentation Sprint 3 validée; aucun travail produit P4 n’est déclaré exécuté.  
**Décision utilisateur actuelle :** Sprint 0–6 sont `VALIDATED_BY_USER` comme documentation; l’utilisateur a autorisé Sprint 7 documentaire seulement, prêt pour revue (`READY_FOR_USER_REVIEW`) et hors P1–P6; cela ne crée pas P7. P1–P6 produit ne sont pas attestées, P5 reste bloquée par P4 et P6 par P5. Aucune validation documentaire n’autorise une action produit. Après revue de Sprint 7, attendre les corrections ou instructions avant tout autre sprint documentaire.
**Correspondance officielle tracée :** Sprint 3 prépare documentairement **P4 — Inférence de référence** (PDF v3.0, Tableau 9, p. 14); il ne renomme pas P4 et ne l’exécute pas.  
**Durée et dépendance officielles :** P4 — 2 semaines indicatives; dépend de P3. P3 n’est pas attestée comme exécutée et dépend officiellement de P2, également non attestée comme réalisée.

> **Limite essentielle.** La validation de Sprint 2 a validé son dossier documentaire, pas le livrable produit P3 (« Simulation de bout en bout, tests de scénarios »). Le présent paquet prépare les documents de P4 seulement. Il ne satisfait pas P3, n’ouvre pas P4 produit et ne vaut ni approbation du Directeur ni autorisation d’implémenter ou de tester.

## 1. Objet et résultats documentaires

Préparer, au regard du cahier officiel, la vérification d’un modèle de référence ONNX, un adaptateur d’inférence et des tests hors ligne, avec une trace future entre la sortie et la version exacte du modèle. Le dossier distingue les prérequis de P3, les activités/livrables officiels P4, les cibles de réussite prévisionnelles et les preuves à recueillir sous mandat futur.

### Résultats visés

- matrice **livrable produit P3 requis → activité P4 du PDF → sous-sprint → critère/preuve future**;
- registre de disponibilité documentaire de P2/P3, modèles/versions, entrées et autorisations requises;
- contrat conceptuel de l’adaptateur ONNX, sans API, classe, module, schéma ou version inventés;
- description documentaire de l’inférence locale/hors ligne sur CPU, sans ouverture ou chargement d’un modèle;
- matrice de tests hors ligne reliant la coupure réseau, le traitement des entrées et la sortie à la version du modèle;
- séparation P4/P5 : inférence de référence en P4, audit/évaluation/entraînement et comparaison en P5;
- crosswalk des fiches historiques S3/S4/S5 sans les écraser ni les convertir en exigences actives;
- questions, risques, critères d’acceptation documentaire et porte d’arrêt avant Sprint 5, après revue de Sprint 4.

## 2. Sources, hiérarchie et étiquettes

### Sources actives

1. [PDF officiel v3.0](../../Documentation/CAHIER_DES_CHARGES_OFFICIEL_EM_MLOPS_DEPLOY.pdf) — Tableau 9 p. 14 pour les activités, le livrable, la durée et la dépendance P4; Tableaux 7–8 pp. 11–13 pour l’architecture et ONNX Runtime (CPU); Tableau 10 pp. 15–16 pour les cibles d’inférence hors ligne.
2. Notice officielle de référence — priorité et intégrité du PDF.
3. Sprint 2 validé par l’utilisateur comme dossier documentaire — ne démontre pas que la simulation P3 a été réalisée.
4. Registre P1–P6 — durées, ordre et dépendances inchangés.
5. Mémo technique et rapport PC — contexte préparatoire, candidats et faits rapportés seulement; aucune compatibilité nouvelle n’est vérifiée ici.
6. Fiches racine S0–S7 — matière historique à comparer, jamais supérieure au PDF.

### Étiquettes à conserver

- `OFFICIEL PDF` : activité, dépendance, livrable ou cible explicitement écrit dans le PDF;
- `VALIDÉ PAR L’UTILISATEUR` : Sprint 0–6 sont validés comme documentation; Sprint 7 complémentaire est prêt pour revue. Cette validation ne vaut pas approbation du Directeur ni phase produit;
- `FAIT RAPPORTÉ` : déclaration issue du rapport PC, non vérifiée indépendamment;
- `PROPOSITION` : contrat, scénario ou preuve future à examiner;
- `UNKNOWN / BLOCKED` : artefact, décision, autorisation ou phase préalable absente/non attestée;
- `NOT RUN` : aucune inférence, aucun test et aucun workflow produit exécutés.

Les versions de ONNX Runtime, Python, pytest et des outils restent à revalider/choisir uniquement avant une réalisation distinctement autorisée. Aucun modèle, dataset, backend ou emplacement de stockage n’est sélectionné ici.

## 3. Correspondance avec la roadmap officielle

Le mapping repose sur le Tableau 9 et le Tableau 10 du PDF, et non sur la numérotation des anciennes fiches S0–S7.

| Élément | Exigence officielle | Couverture documentaire Sprint 3 | État/limite |
|---|---|---|---|
| Plan global | P1 = 2 semaines (aucune dépendance); P2 = 4 semaines (P1); P3 = 3 semaines (P2); P4 = 2 semaines (P3); P5 = 4 semaines (P4); P6 = 4 semaines (P5). | Ces phases, durées et dépendances sont rappelées sans les replanifier ni les renommer. | Durées indicatives du PDF; aucun calendrier de départ ni durée distincte de Sprint 3 ajoutés. |
| Phase officielle | **P4 — Inférence de référence**, 2 semaines indicatives; dépend de P3. | Sprint 3 organise le cadrage documentaire des tâches et des preuves P4. | P4 n’est pas commencée; dépendance P3 non satisfaite dans les preuves courantes. |
| Vérification du modèle ONNX | Activité P4 du Tableau 9, p. 14. | Sprint 3-02 décrit les informations et validations à demander avant tout usage futur. | Aucun fichier modèle n’est ouvert, lu, chargé, copié, hashé, téléchargé ou exécuté. |
| Adaptateur d’inférence | Activité P4 du Tableau 9. | Sprint 3-02 décrit les contrats d’entrée/sortie et la frontière avec le runner/services, sous réserve de P2/P3. | Aucun adaptateur, code, API, commande ou schéma n’est créé. |
| Tests hors ligne | Activité P4 du Tableau 9. | Sprint 3-03 prépare les tests candidats et leurs oracles, tous `NOT RUN`. | Aucun test produit, environnement ou isolation réseau n’est exécuté. |
| Outil d’inférence | ONNX Runtime (CPU), retenu dans le Tableau 8, p. 12 pour une exécution portable et locale; sans désérialisation exécutable. | Mentionné comme outil officiel de référence uniquement; les versions exactes restent à revalider. | Aucun package installé, aucune version verrouillée ou compatibilité testée. |
| Livrable P4 | « Inférence phishing hors ligne tracée ». | Sprint 3 décrit la trace attendue entre le résultat et la version du modèle, puis la preuve offline future. | Aucun résultat d’inférence ou dossier de preuve produit par cette documentation. |
| Cible prévisionnelle P4 | Tableau 10, p. 16 : entrées traitées sans requête réseau, sortie liée à la version du modèle; méthode avec sortie réseau désactivée; cible 100 % des entrées, 0 requête DNS/HTTP. | Sprint 3-03 transforme ces attentes en tests futurs et identifie le dénominateur/les entrées approuvés comme prérequis. | Ce sont des objectifs, non des résultats; aucun test DNS/HTTP n’a eu lieu. |
| Frontière avec phases voisines | P3 : simulation/workflows; P5 : audit PhiUSIIL, découpage, baselines, entraînement et comparaison au modèle de référence; P6 : extensions, CI/CD, monitoring et démonstration. | Seuls les artefacts P3 effectivement livrés seraient des entrées; métriques et comparaison appartiennent à P5. | Aucun travail P3/P5/P6 n’est anticipé ou revendiqué. |

**Conclusion du mapping :** il est justifié d’écrire `Sprint 3 ↔ préparation documentaire de P4`. Cela ne signifie ni `Sprint 3 = phase officielle P4`, ni `P4 commencée`, ni `P3 réalisée`.

## 4. État des dépendances et prérequis

| Prérequis | Preuve attendue avant toute réalisation concernée | État documentaire courant | Si la preuve manque |
|---|---|---|---|
| P2 | Livrable produit officiel « Socle Web + CLI avec catalogue et rapports », livré et accepté selon les décisions applicables. | Aucune réalisation P2 attestée dans le dossier courant; la validation de Sprint 1 était documentaire. | Garder P3/P4 produit bloquées; ne pas inventer les contrats applicatifs. |
| P3 | Livrable « Simulation de bout en bout, tests de scénarios » et sorties/références réellement disponibles. | Sprint 2 est validé comme documentation seulement; aucun livrable produit P3 n’est attesté. | Statut `BLOCKED_FOR_P4_EXECUTION`; ne pas bâtir P4 sur des runs, références ou sorties supposés. |
| Modèle ONNX | Source, nom/version immuable, droits/provenance, format attendu et autorisation d’accès/usage documentés. | Aucun modèle ou artefact n’est fourni/sélectionné dans cette mission documentaire. | Ne pas choisir, rechercher, télécharger, ouvrir, hash, charger ou inspecter un modèle. |
| Entrées admissibles | Contrat d’entrée P2/P3, finalité, contenu, origine, version et autorisation décidés. | Jeu/fixture et dénominateur de la cible « 100 % des entrées » inconnus. | Aucun fichier de données/fixture n’est utilisé; laisser la cible future sans résultat. |
| Adaptateur | Contrats des services/runner P2/P3 et signature du modèle effectivement attestés. | Champs, formes, types, encodage et erreurs non précisés par cette documentation. | Ne pas inventer d’API ou de schéma; marquer `UNKNOWN/BLOCKED`. |
| Environnement/versions | Plateforme, versions exactes, CPU et outil de test revalidés et autorisés. | Rapport PC est rapporté seulement; aucune compatibilité dynamique n’est vérifiée. | Aucune commande, installation ou test sur le PC ou dans un environnement produit. |
| Mandat de réalisation/test | Autorisations distinctes définissant code, artefacts, environnement, tests, limites et preuves. | Aucune autorisation d’implémentation ou de test produit n’est donnée par le feu vert documentaire Sprint 3. | Tous les cas restent `NOT RUN/BLOCKED`; aucune action produit. |

Le statut « non attesté dans le dossier » décrit uniquement les preuves examinées pour cette documentation; il ne prouve pas qu’un artefact n’existe nulle part ailleurs. Toute preuve fournie ultérieurement devra être enregistrée avec sa provenance, version et statut, sans étendre son autorité.

## 5. Périmètre, exclusions et frontières

### Inclus dans la documentation Sprint 3

- lire le Tableau 9 pour la portée P4 et les Tableaux 7–8 et 10 pour l’outil et les critères;
- documenter les gates P2→P3→P4 et les preuves de réalisation réellement attendues;
- décrire au niveau conceptuel la vérification future d’un modèle ONNX et l’adaptateur d’inférence;
- préparer un plan de tests hors ligne, notamment sur les entrées, l’absence de requêtes DNS/HTTP et le lien sortie/version;
- signaler les décisions d’entrée, de version, de provenance et d’autorisation non disponibles;
- réconcilier S3/S4/S5 historiques sans en importer les commandes, C0/C1, estimations ou détails opérationnels;
- conserver `NOT RUN` pour tous les tests et séparer QA documentaire, résultat technique et évaluation ML.

### Exclusions

- exécuter P2, P3 ou P4; créer du code, modèle, adaptateur, fixture, rapport, configuration, dépôt ou environnement;
- télécharger, choisir, ouvrir, lire, hash, charger, désérialiser ou inférer sur un modèle ONNX;
- installer/configurer ONNX Runtime, pytest ou toute autre dépendance; tester le PC, CPU, compatibilité, sécurité ou réseau;
- utiliser des données réelles, PhiUSIIL, CSV UCI, données personnelles, clients/internes ou résultats R5; respecter strictement `RAW_CODE_ONLY` et ne pas toucher aux artefacts R5 non-Markdown;
- produire labels, prédictions, scores, précision, rappel, Macro-F1, PR-AUC ou conclusions de qualité : l’évaluation et l’entraînement appartiennent à P5;
- créer serving/API/endpoint, CLI ou rapport applicatif; P2 fournit le socle et P6 couvre les extensions prévues;
- requête DNS/HTTP, réseau, service, compte, transfert, scan, téléchargement, achat, accès PC, déploiement ou action Git.

## 6. Réconciliation des fiches historiques

La nouvelle série active utilise `SPRINT_3/` et se rattache à P4 par le PDF. Les fiches à la racine restent intactes et historiques; leur numéro identique ou voisin n’est pas un mapping officiel.

| Fiche historique | Traitement pour le Sprint 3 actif | Motif / limite |
|---|---|---|
| [Ancienne fiche Sprint 3 — CLI, rapport lisible et workflow C0](../SPRINT_3_CLI_RAPPORT_WORKFLOW_C0.md) | Conserver comme historique; les éléments de workflow synthétique se rapportent à P3 et la CLI/les rapports au socle P2. Ne pas les convertir en spécification P4. | Le PDF nomme les activités P4 : vérification ONNX, adaptateur, tests hors ligne; il ne fait pas de cette fiche S3/C0 le plan actif de Sprint 3. |
| [Ancienne fiche Sprint 4 — runner local isolé et C1 conditionnel](../SPRINT_4_RUNNER_ISOLE_C1_CONDITIONNEL.md) | Conserver comme historique; le runner est une activité P3. Le traitement C1 conditionnel et les détails d’isolation ne sont pas repris comme exigences P4. | P4 est une inférence de référence hors ligne; aucun accès C1, donnée, runner ou politique d’isolation n’est autorisé ici. |
| [Ancienne fiche Sprint 5 — provenance d’artefact et revue humaine](../SPRINT_5_PROVENANCE_REVUE_HUMAINE.md) | Ne conserver que le besoin de traçabilité qui correspond à la cible officielle « sortie liée à la version du modèle »; ne pas adopter son protocole plus large sans décision/PDF. | Le livrable P4 doit être tracé, mais la forme exacte de ses références n’est pas prescrite dans le Tableau 9. |
| Estimations anciennes S3/S4 et leur calendrier | Laisser uniquement comme estimations historiques de ces fiches; ne pas les utiliser comme faits ou charge actuelle. | P4 conserve sa durée officielle de **deux semaines indicatives**; aucune durée Sprint 3 distincte n’est fixée. |

## 7. Découpage documentaire

| Sous-sprint | Intitulé | Tâches principales | Dépendances | Résultat attendu |
|---|---|---|---|---|
| **Sprint 3-01** | Prérequis P3, traçabilité P4 et porte d’entrée | Extraire P4 du PDF; enregistrer les preuves P3 requises; lister les entrées/modèle/versions/permissions inconnus; maintenir P2→P3→P4 bloquée. | PDF; Sprint 2 validé comme documentation; preuves produit P2/P3, sinon `UNKNOWN/BLOCKED`. | Matrice P3→P4 et registre des prérequis. |
| **Sprint 3-02** | Modèle ONNX et adaptateur d’inférence | Décrire vérifications et contrats futurs; préciser limites de la couche ONNX Runtime CPU officielle; aucun fichier, code ou modèle manipulé. | Sprint 3-01; contrats P2/P3 et artefact ONNX autorisé à une étape future. | Spécification conceptuelle du modèle/adaptateur et de ses inconnues. |
| **Sprint 3-03** | Tests hors ligne et traçabilité | Définir cas/oracles, vérifier la relation sortie/version et transcrire les objectifs du Tableau 10 comme cibles. | Sprint 3-01/02; P3 réellement livré et mandat de test distinct. | Matrice des tests `NOT RUN`, critères et traçabilité vers Sprint 4 documentaire; P4 produit reste bloquée. |

Aucune durée de sous-sprint ni estimation horaire n’est ajoutée. Les **deux semaines** restent attachées à P4 dans le PDF, non garanties comme durée de ce dossier documentaire.

## 8. Responsabilités

| Rôle | Responsabilité documentaire | Limite |
|---|---|---|
| Agent documentaire | Tracer le PDF, rédiger les contrats conceptuels et tests futurs, classer les inconnues et effectuer la QA documentaire. | Aucun modèle, code, environnement, installation, inférence, test ou action externe. |
| Utilisateur / porteur | Relire le dossier Sprint 3, demander des corrections ou le valider comme documentation. | La validation documentaire ne satisfait pas P3/P4 et ne vaut pas approbation du Directeur ou autorisation produit. |
| Directeur / commanditaire | Décider les questions produit et les autorisations futures relevant de son rôle si elles sont explicitement soumises. | Aucune décision, choix de modèle ou autorisation ne lui est attribué ici. |

Aucun owner de modèle/données, opérateur, signataire ou approbateur additionnel n’est supposé; les responsabilités non établies restent `À DÉSIGNER`.

## 9. Plan de tests futur — tous `NOT RUN`

Les scénarios suivants sont candidats et devront être reliés aux véritables contrats P2/P3, à un modèle/entrée autorisés et à un mandat spécifique avant toute implémentation ou exécution.

| ID documentaire | Cas candidat | Précondition future | Oracle / preuve à définir | État |
|---|---|---|---|---|
| INF-MODEL | Vérification du modèle ONNX exact | Artefact et provenance explicitement autorisés, version identifiable; sans traitement R5. | Vérification future du format/contrat ONNX approuvé et capture de la version exacte; cette mission documentaire ne touche pas à l’artefact. | `NOT RUN` |
| INF-ADAPTER-OK | Inférence sur une entrée de référence autorisée | P3 livré; contrat d’entrée et modèle/version exacts disponibles. | Sortie structurée selon le contrat futur et reliée à la version exacte du modèle. | `NOT RUN` |
| INF-INPUT-INVALID | Entrée manquante, type/forme invalide ou référence absente | Cas négatif et oracle approuvés, entrée synthétique permise si retenue. | Erreur/blocage visible; aucune sortie de succès ou valeur par défaut inventée. | `NOT RUN` |
| INF-MODEL-MISSING | Modèle manquant, version inconnue ou incompatible | État de précondition approuvé par P2/P3. | Inférence non déclarée réussie; statut réel conservé et cause identifiable. | `NOT RUN` |
| INF-OFFLINE | Traitement d’entrées avec sortie réseau désactivée | Environnement de test défini et autorisé; entrées/version approuvées. | Cible du PDF : 100 % des entrées du dénominateur approuvé traitées; 0 requête DNS/HTTP. | `NOT RUN` |
| INF-TRACE | Lien sortie → version du modèle | Référence de modèle définie par les contrats P2/P3 et version immuable connue. | Sortie rattachée à la version exacte; champs/ID précis à définir, pas de lien supposé. | `NOT RUN` |
| INF-P5-BOUNDARY | Vérifier la séparation de l’inférence et de l’évaluation | Future campagne conforme au périmètre P4/P5. | Aucun claim de performance ou comparaison de modèles en P4; ces mesures relèvent de P5. | `NOT RUN` |

Les cibles `100 %` et `0 DNS/HTTP` sont reprises du Tableau 10, p. 16. Le PDF ne fixe pas, dans ces critères, la liste/le volume exacts d’entrées ou le format des références; ces éléments restent à spécifier avant une exécution. Aucun test produit n’est déclaré PASS.

## 10. Questions ouvertes, risques et garde-fous

### Questions ouvertes

1. Le livrable produit P3 a-t-il été livré et accepté? Quelles références et versions P3 fournit-il réellement à P4? `UNKNOWN` ici.
2. Quel modèle ONNX exact, quelle source, quelle version, quels droits/provenance et quelle autorisation d’usage seront fournis? Aucun modèle n’est sélectionné dans ce dossier.
3. Quelle structure d’entrée attendue par le modèle est prescrite par les livrables P2/P3? Aucun nom de champ, type ou format n’est inventé.
4. Comment rendre chaque sortie vérifiable contre une version de modèle immuable sans inventer un nouveau registre ou fusionner SQLite app et MLflow?
5. Quelles entrées approuvées forment le dénominateur de la cible « 100 % des entrées »? Aucune fixture ou donnée n’est définie ici.
6. Quel protocole futur prouvera « 0 requête DNS/HTTP » sans accès réseau? L’environnement, la méthode et les preuves restent à décider et à autoriser.
7. Quelle version d’ONNX Runtime/pytest et quelle machine seront retenues? Les versions candidates du mémo ne sont pas verrouillées et ne sont pas testées.
8. Qui autorisera séparément le code, l’accès au modèle/aux données et les tests? La validation documentaire de l’utilisateur ne remplace aucune décision produit réservée.

### Risques

| Risque | Effet | Garde-fou |
|---|---|---|
| Confondre documentation Sprint 2 validée et P3 produit | P4 conçu sur une simulation ou des références inexistantes | P3 `NOT ATTESTED/BLOCKED`; exiger ses livrables produits réels. |
| Utiliser un modèle arbitraire ou télécharger le modèle pendant la planification | Autorisation, provenance, version et accès non établis | Aucun modèle choisi/téléchargé/ouvert; demander l’artefact exact sous mandat futur. |
| Confondre inférence P4 et évaluation P5 | Métriques/claims de modèle prématurés | Garder seuils, Macro-F1, PR-AUC, baselines et entraînement en P5. |
| Importer la CLI C0 historique comme P4 | Doublon P2/P3 et scope non officiel | Crosswalk; seuls ONNX, adaptateur et tests hors ligne sont dans le Tableau 9 P4. |
| Considérer les cibles comme résultats | Fausse conformité | Cibles explicitement prévisionnelles; cas `NOT RUN`. |
| Confondre MLflow et référence du modèle | Traçabilité/approbation ambiguë | Réutiliser seulement les sorties P3 réelles; conserver SQLite app et MLflow distincts. |
| Interpréter « 100 % » sans dénominateur | Résultat invérifiable | Définir la population d’entrées dans le mandat futur avant toute exécution. |
| Toucher aux artefacts R5 | Violation de `RAW_CODE_ONLY` | Aucun artefact R5 non-Markdown ouvert, lu, hashé ou parsé; données R5 exclues. |

## 11. Critères d’acceptation documentaire Sprint 3

- [x] La correspondance Sprint 3/P4 est justifiée par le Tableau 9, p. 14, sans renommer P4.
- [x] Les six phases P1–P6, leurs durées indicatives et dépendances officielles restent inchangées.
- [x] La dépendance P4→P3 et la dépendance P3→P2 sont visibles; la validation documentaire Sprint 2 n’est pas traitée comme P3 exécutée.
- [x] Les activités P4 — vérification ONNX, adaptateur d’inférence et tests hors ligne — sont couvertes par les trois sous-sprints.
- [x] Le livrable « Inférence phishing hors ligne tracée » et les cibles p. 16 sont traités comme résultats/objectifs futurs, non comme accomplis.
- [x] La relation sortie/version est couverte sans inventer de schéma, d’ID ou de registre.
- [x] Les frontières P3/P4/P5/P6 et les fiches historiques S3/S4/S5 sont explicites; C0/C1 et estimations historiques ne sont pas réactivés.
- [x] Tous les tests produit restent `NOT RUN`; les versions, modèle, entrées, permissions et responsabilités inconnus sont visibles.
- [x] Aucun code, modèle, donnée, fixture, environnement, installation, inférence, test, service, transfert ou déploiement n’a été effectué.
- [x] Le dossier inclut un README, un document maître et trois fiches autonomes; Sprint 0–6 sont validés comme documentation et Sprint 7 documentaire complémentaire est autorisé/prêt pour revue; aucune action produit n’en découle.

## 12. QA documentaire réalisée

QA documentaire non destructive du paquet Sprint 3 au 3 novembre 2026, snapshot antérieur à la création de Sprint 4 : 24 fichiers Markdown du périmètre de modifications contrôlés; 338 liens locaux vérifiés au niveau de la cible de fichier (130 cibles distinctes), 0 manquante; ancres/fragments non vérifiés. Cinq références R5 non-Markdown exclues sans contrôle d’existence ni ouverture/lecture/hash/parsing; aucune URL externe dans ce périmètre et aucune requête réseau. Cinquante tableaux Markdown et 421 lignes contrôlés hors tableau-registre du manifeste, 0 incohérence de largeur. Le manifeste comptait alors 164 IDs BPL continus et uniques; tailles/SHA-256 des 24 ressources Markdown nouvelles ou modifiées concordaient, manifeste auto-exclu. QA documentaire seulement : aucun code, modèle, donnée, test produit, réseau, version de dépendance ou phase P2/P3/P4 n’a été vérifié/exécuté. Voir le README Sprint 7 pour la QA locale du dernier paquet; la QA consolidée finale S0–S7 est rapportée dans `CHANGELOG.md`.

## 13. Validation cumulative et porte documentaire Sprint 7

Sprint 0–6 sont `VALIDATED_BY_USER` comme documentation; l’utilisateur a autorisé Sprint 7 documentaire seulement, prêt pour revue (`READY_FOR_USER_REVIEW`) et hors P1–P6; cela ne crée pas P7. P1–P6 produit ne sont pas attestées, P5 reste bloquée par P4 et P6 par P5. Aucune validation documentaire n’autorise une action produit. Après revue de Sprint 7, attendre les corrections ou instructions avant tout autre sprint documentaire.

Après remise du dossier Sprint 7 :
1. présenter les cinq documents et les résultats de QA documentaire;
2. attendre les corrections ou instructions de l’utilisateur avant tout autre sprint documentaire;
3. ne pas assimiler la validation documentaire Sprint 6 ou l’autorisation documentaire Sprint 7 à une autorisation produit;
4. ne pas traiter une validation comme réalisation P3/P4/P5/P6, approbation du Directeur ou autorisation de code/tests;
5. conserver toute implémentation, accès aux données/modèles et action externe sous autorisation distincte.

**État courant :** Sprint 0–6 sont `VALIDATED_BY_USER` comme documentation; l’utilisateur a autorisé Sprint 7 documentaire seulement, prêt pour revue (`READY_FOR_USER_REVIEW`) et hors P1–P6; cela ne crée pas P7. P1–P6 produit ne sont pas attestées, P5 reste bloquée par P4 et P6 par P5. Aucune validation documentaire n’autorise une action produit. Après revue de Sprint 7, attendre les corrections ou instructions avant tout autre sprint documentaire.
