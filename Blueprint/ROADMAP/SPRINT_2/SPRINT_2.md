# Sprint 2 — Simulation et workflows : préparation documentaire du périmètre P3

**Projet :** EM MLOps Deploy  
**Format :** dossier documentaire organisé en trois sous-sprints autonomes  
**Statut :** `VALIDATED_BY_USER` — dossier documentaire validé par l’utilisateur le 3 novembre 2026; aucun travail produit P2/P3 n’est attesté comme exécuté.  
**État documentaire courant :** Sprint 0–6 sont `VALIDATED_BY_USER` comme documentation; l’utilisateur a autorisé Sprint 7 documentaire seulement, prêt pour revue (`READY_FOR_USER_REVIEW`) et hors P1–P6; cela ne crée pas P7. P1–P6 produit ne sont pas attestées, P5 reste bloquée par P4 et P6 par P5. Aucune validation documentaire n’autorise une action produit. Après revue de Sprint 7, attendre les corrections ou instructions avant tout autre sprint documentaire.
**Correspondance officielle tracée :** Sprint 2 prépare documentairement **P3 — Simulation et workflows** (PDF v3.0, Tableau 9, p. 14); il ne renomme pas P3 et ne l’exécute pas.  
**Durée et dépendance officielles :** P3 — 3 semaines indicatives; dépend de P2. P2 demeure non attestée comme réalisée.

> **Limite essentielle.** La validation de Sprint 1 a validé un dossier de planification documentaire préparant P2; elle n’a pas réalisé le « Socle Web + CLI avec catalogue et rapports ». La validation de ce dossier Sprint 2 porte elle aussi uniquement sur la documentation; elle n’a pas réalisé le livrable P3 « Simulation de bout en bout, tests de scénarios ». Le PDF exige que P3 dépende de P2. La documentation Sprint 3, depuis validée par l’utilisateur, n’a pas réalisé P4 produit. Le dossier Sprint 4 prépare documentairement P5 mais ne l’ouvre pas : P4 n’est pas attestée comme réalisée et P5 reste bloquée.

## 1. Objet et résultats documentaires

Préparer, au regard du cahier officiel, les contrats et critères qui permettraient de concevoir ultérieurement une simulation de bout en bout sur fixtures synthétiques, avec runner, scénarios d’erreur/de blocage et intégration à MLflow. Chaque élément est relié au livrable P2 requis et à une preuve future. Les termes « simulation », « runner » ou « intégration MLflow » décrivent ici le périmètre documentaire de P3; aucun code, service, configuration ni résultat de P3 n’existe du fait de ce dossier.

### Résultats visés

- matrice de traçabilité **livrable P2 requis → activité P3 du PDF → sous-sprint → critère/preuve future**;
- registre de disponibilité des entrées P2, avec provenance, état observé dans le dossier et effets si absentes;
- description documentaire du périmètre des fixtures synthétiques et du runner, sans génération de données ou écriture de code;
- scénarios d’erreur et de blocage, notamment préconditions absentes, entrée synthétique invalide, runner en échec et problème de traçabilité vers MLflow;
- frontière conceptuelle P2/MLflow et P3/P4/P5/P6, sans sélectionner de version, base, emplacement ou service nouveau;
- plan futur de tests de scénarios, tous `NOT RUN`, avec les cibles prévisionnelles du PDF clairement séparées des résultats;
- questions, risques, critères d’acceptation documentaire et porte d’arrêt avant Sprint 5, après revue de Sprint 4.

## 2. Sources, hiérarchie et étiquettes

### Sources actives

1. [PDF officiel v3.0](../../Documentation/CAHIER_DES_CHARGES_OFFICIEL_EM_MLOPS_DEPLOY.pdf) — Tableau 9 p. 14 pour les activités, livrable et dépendance P3; Tableaux 7–8 pp. 11–13 pour les composants/outils; Tableau 10 pp. 15–16 pour les critères prévisionnels.
2. Notice officielle de référence, qui protège la priorité et l’intégrité du PDF.
3. Dossier Sprint 1 `VALIDATED_BY_USER` — préparation documentaire de P2 seulement; ne prouve pas que P2 a été exécutée.
4. Registre officiel P1–P6 — durées, ordre et dépendances inchangés.
5. Mémo technique et rapport PC existants — contexte préparatoire, versions candidates et faits machine rapportés; aucune vérification dynamique nouvelle.
6. Anciennes fiches Sprint 2 et Sprint 3 — matière historique à réconcilier; non supérieures au PDF.

### Étiquettes à conserver

- `OFFICIEL PDF` : activité, dépendance, livrable ou cible explicitement écrit dans le PDF;
- `VALIDÉ PAR L’UTILISATEUR` : les dossiers documentaires Sprint 0–6 sont validés par l’utilisateur; Sprint 7 complémentaire est `READY_FOR_USER_REVIEW`. Cette validation ne remplace ni une approbation du Directeur ni une phase produit;
- `FAIT RAPPORTÉ` : valeur issue du rapport PC transmis, non vérifiée indépendamment;
- `PROPOSITION` : contrat, fixture ou scénario candidat à examiner;
- `UNKNOWN / BLOCKED` : dépendance ou décision absente/non attestée;
- `NOT RUN` : aucun test ou workflow produit exécuté.

Toute version MLflow, politique de stockage ou règle non spécifiée par le PDF demeure une proposition ou une inconnue. Les affirmations d’une ancienne fiche ne deviennent pas des faits parce qu’elles sont répétées ici.

## 3. Correspondance avec la roadmap officielle

La correspondance repose sur les activités et le livrable du Tableau 9, p. 14; elle n’est pas déduite de la numérotation historique des fiches S0–S7.

| Élément | Exigence officielle | Couverture documentaire Sprint 2 | État/limite |
|---|---|---|---|
| Phase officielle | **P3 — Simulation et workflows**, 3 semaines indicatives; dépendance P2. | Sprint 2 prépare documentairement les décisions, contrats, tests et preuves futures de P3. | P3 n’est ni renommée ni commencée; durée indicative inchangée. |
| Fixtures synthétiques | Activité P3 du Tableau 9. | Sprint 2-02 documente leur rôle, frontières, traçabilité et conditions d’usage. | Aucune fixture n’est générée, copiée ou exécutée ici. |
| Runner | Activité P3 du Tableau 9; architecture du runner local/batch aux pp. 11–12. | Sprint 2-02 décrit l’enchaînement, les entrées/sorties et les limites documentaires. | Aucun runner, script, environnement ou job n’est créé. |
| Scénarios d’erreur et de blocage | Activité P3 du Tableau 9; flux de préconditions p. 11. | Sprint 2-03 documente les cas, états et oracles futurs. | Aucun cas produit n’est exécuté; détails dépendants du socle P2 restent bloqués. |
| Intégration MLflow | Activité P3 du Tableau 9; tracking et base distincte de l’application, pp. 11–13. | Sprint 2-03 prévoit la traçabilité documentaire entre simulation et tracking, sous réserve des sorties P2. | Pas de MLflow installé, configuré, lancé ou connecté; versions non verrouillées. |
| Livrable P3 | « Simulation de bout en bout, tests de scénarios ». | Le dossier planifie la spécification du parcours et de ses preuves. | Ce dossier n’est ni une simulation ni un résultat de tests. |
| Critères prévisionnels associés | Scénarios locaux, rapports valides et blocages signalés; reproductibilité d’une simulation déterministe (Tableau 10, pp. 15–16). | Sprint 2-03 relie ces cibles à des tests futurs et à leurs préconditions. | Les pourcentages et répétitions sont des cibles du PDF, jamais des résultats présents. |
| Frontière avec phases suivantes | P4 : inférence ONNX; P5 : audit, entraînement et comparaison; P6 : extensions, CI/CD, monitoring et démonstration. | Ces activités restent hors du périmètre actif de Sprint 2/P3. | Aucune inférence, donnée réelle, entraînement, extension ou CI n’est anticipé. |

**Conclusion du mapping :** il est défendable d’écrire `Sprint 2 ↔ préparation documentaire de P3`, car le contenu actif ci-dessous prépare les tâches et le livrable du Tableau 9. Cela ne signifie ni `Sprint 2 = phase officielle P3`, ni `P3 commencée`, ni `P2 réalisée`.

## 4. État des dépendances et prérequis

| Prérequis | Preuve attendue avant la réalisation concernée | État documentaire courant | Si la preuve manque |
|---|---|---|---|
| P1 | Spécification, maquettes et backlog requis par P1, avec statut et autorité documentés. | La validation de Sprint 0 est documentaire; l’exécution de P1 n’est pas attestée. | Garder les éléments P2 dépendants bloqués; ne pas prétendre satisfaire la dépendance P3 via un plan. |
| P2 | Livrable officiel « Socle Web + CLI avec catalogue et rapports »; services, états, références et rapports réellement disponibles et acceptés selon les décisions requises. | Sprint 1 a seulement préparé P2 sur le plan documentaire. Aucun livrable produit P2 n’est attesté dans le dossier courant. | Statut `BLOCKED_FOR_P3_EXECUTION`; ne pas bâtir un runner ou brancher MLflow sur des contrats supposés. |
| Environnement/version | Environnement et versions effectivement choisis, revalidés et autorisés au moment du travail futur. | Le rapport PC est une déclaration limitée; le mémo ne contient que des candidats. | Aucune compatibilité/installation déclarée; ne pas exécuter de commande. |
| Contrat des fixtures | Source synthétique, structure, usage, restrictions et règles de rétention approuvés avant génération/exécution future. | Aucun protocole de fixture P3 n’a été approuvé. | Aucune fixture n’est créée; conserver un exemple conceptuel seulement. |
| Autorisation et test | Mandat borné de réalisation, plus mandat de test séparé qui précise critères, fixtures, environnement, actions et preuves. | Autorisations absentes pour le code et les tests produit. | Les tests restent `NOT RUN/BLOCKED`; pas de service ou de run réel. |
| MLflow | Version, mode/backend, emplacement, séparation d’avec SQLite app et règles de données/preuves décidés selon le PDF et les mandats futurs. | Outil prescrit en principe; détails opérationnels et version ne sont pas verrouillés. | Aucun serveur, backend, base, fichier d’artefact ou compte créé. |

Le statut « non attesté dans le dossier » borne ce qui a été vérifié ici; il ne prouve pas qu’un artefact ne pourrait exister ailleurs. Si l’utilisateur fournit plus tard une preuve P2 exacte, en enregistrer la source, version, date et statut sans l’altérer ni l’interpréter au-delà de son périmètre.

## 5. Périmètre, exclusions et frontières

### Inclus dans la documentation Sprint 2

- lire les prescriptions P3 et ses dépendances dans le PDF;
- vérifier la disponibilité documentaire des éléments P2 nécessaires;
- décrire une simulation fondée sur des fixtures synthétiques, non une évaluation ML;
- décrire le runner P3 au niveau des préconditions, étapes, états, références et sorties attendues;
- préparer des cas de blocage/erreur, des tests de scénarios et des preuves futures;
- établir le rôle conceptuel de MLflow en P3 et sa séparation de la base applicative SQLite;
- réconcilier les contenus pertinents des anciennes fiches sans reconduire leurs estimations ou choix comme faits;
- maintenir les inconnues et les validations/permissions requises.

### Exclusions

- exécuter P2 ou P3, écrire du code, générer/créer/charger/exécuter des fixtures ou démarrer un runner;
- installer/configurer MLflow, lancer un serveur/backend, créer une base, écrire un artefact ou tester une intégration;
- introduire une CLI, un endpoint, un service réseau, un workflow externe, un nouveau schéma ou un dépôt;
- utiliser données réelles, jeu PhiUSIIL, CSV UCI, données clients/internes ou résultats R5; respecter `RAW_CODE_ONLY` et ne pas toucher aux artefacts R5 non-Markdown;
- inférence du modèle ONNX (P4), audit de données/évaluation/entraînement (P5), extensions/CI/CD/monitoring/démonstration (P6);
- achat, transfert, compte, service cloud, accès PC/système, scan, publication, déploiement ou action Git;
- adopter l’étiquette historique `C0`, une commande CLI, une estimation horaire, un fournisseur, un format de sortie ou une version sans preuve officielle/décision.

## 6. Réconciliation des fiches historiques

La nouvelle série active utilise `SPRINT_2/` et son mapping documentaire à P3. Les fichiers historiques à la racine restent intacts et ne changent ni d’identité ni de contenu actif.

| Contenu historique | Disposition pour le dossier actif | Justification |
|---|---|---|
| Ancien S2.1 — porte et traçabilité | Adapter dans Sprint 2-01 : documenter le gate P2→P3 et l’état des preuves; la validation de Sprint 1 ne vaut pas réalisation P2. | Respect de la dépendance du Tableau 9, p. 14. |
| Ancien S2.2 — objets métier | Ne pas redéfinir en P3 les objets et le socle applicatif de P2; consommer uniquement les contrats P2 qui existeront. | Les services, états et catalogue relèvent de P2; détails indisponibles restent bloqués. |
| Ancien S2.3 — manifeste/versionnement/références | Garder la traçabilité minimale nécessaire aux scénarios P3; ne pas adopter un nouveau manifeste/format opérationnel. | La base de métadonnées, les références et rapports font partie du socle P2; MLflow suit les exécutions produites en P3. |
| Ancien S2.4 — états et invariants | Réutiliser les états P2 approuvés pour les seuls cas P3 de simulation, erreur et blocage; ne pas imposer une taxonomie non décidée. | La présence de noms de statut dans la fiche historique ne constitue pas une décision officielle. |
| Ancien S2.5 — tests/oracles pré-code | Réconcilier dans Sprint 2-03 comme tests de scénarios P3 sur fixtures synthétiques et avec preuves futures. | Le PDF prescrit tests de scénarios; ils ne sont ni écrits en code ni exécutés ici. |
| Ancien S2.6/S2.7 — revue et portes | Adapter aux rôles actuels, à la revue de Sprint 2 et à la porte documentaire suivante avant Sprint 5, après revue de Sprint 4; aucun choix du Directeur n’est imputé. | Évite de transformer l’autorisation documentaire de l’utilisateur en autorisation produit ou décision du Directeur. |
| Ancienne fiche Sprint 3 — CLI/rapport/workflow C0 | Garder seulement les idées de simulation et scénario qui concordent avec P3; reporter commandes, UI, schéma de rapport et tout label C0 non prescrit. | La CLI de base et les rapports relèvent de P2; le PDF nomme P3 « Simulation et workflows » sans reprendre le label C0. |
| Ancienne estimation 12–18 h / 2–3 semaines | Conserver comme estimation historique de cette fiche seulement; ne pas l’utiliser pour cette livraison. | Le PDF fixe P3 à **trois semaines indicatives**; aucune durée Sprint 2 distincte n’est fixée. |

## 7. Découpage documentaire

| Sous-sprint | Intitulé | Tâches principales | Dépendances | Résultat attendu |
|---|---|---|---|---|
| **Sprint 2-01** | Prérequis P2, traçabilité P3 et porte d’entrée | Relever P3 du PDF; inventorier les preuves P2 disponibles; tracer activités, dépendances et blocages; réconcilier les anciens plans pertinents. | PDF; Sprint 1 validé; preuves P2 si disponibles, sinon `UNKNOWN/BLOCKED`. | Matrice P2→P3, registre des entrées et gate d’exécution. |
| **Sprint 2-02** | Fixtures synthétiques et runner de simulation | Documenter protocole candidat de fixtures, flux du runner, contrats d’entrée/sortie et limites; aucun fixture/run réel. | Sprint 2-01; contrats P2 une fois produits; autorisations futures. | Spécification conceptuelle de simulation/runner et critères de déterminisme. |
| **Sprint 2-03** | Erreurs, blocages, MLflow et tests de scénarios | Décrire erreurs/blocages, points de trace MLflow, séquence de test, oracles, preuves, limites et gate final. | Sprint 2-01/02; P2 réellement disponible pour toute réalisation ultérieure. | Matrice des scénarios `NOT RUN`, frontière MLflow, critères et porte avant Sprint 5, après revue Sprint 4. |

Aucune durée de sous-sprint ou estimation en heures n’est ajoutée. Les **trois semaines** demeurent la durée indicative de la phase officielle P3, non la charge garantie de ce dossier documentaire.

## 8. Responsabilités

| Rôle | Responsabilité documentaire | Limite |
|---|---|---|
| Agent documentaire | Extraire le périmètre officiel, rédiger les matrices/cas futurs, classer les inconnues et effectuer la QA documentaire. | Aucun code, test, installation, donnée, fixture, runner, MLflow ou action externe. |
| Utilisateur / porteur | Examiner le paquet Sprint 2, demander des corrections ou valider la documentation. | Sa validation du dossier ne prouve pas P2/P3 exécutées et n’équivaut pas à l’approbation du Directeur sur les décisions produit. |
| Directeur / commanditaire | Décider les questions métier/produit et les autorisations futures relevant de son rôle, si elles sont explicitement soumises. | Aucune décision, approbation ou autorisation n’est inventée dans ce dossier. |

Aucun owner tiers, administrateur, responsable de données, fournisseur ou signataire additionnel n’est supposé. Les inconnues de responsabilité sont notées `À DÉSIGNER`.

## 9. Plan de tests futur — aucun test exécuté

Les tests ci-dessous sont des candidats de conception fondés sur les activités P3 et critères prévisionnels du PDF. Le statut produit de chacun reste `NOT RUN`; un mandat et les entrées P2/P3 doivent exister avant tout test.

| Cas candidat | Entrée/prérequis futur | Oracle à préciser avec P2/P3 | État |
|---|---|---|---|
| Parcours synthétique nominal | Fixture synthétique autorisée et contrat P2 disponible. | Une simulation traverse les étapes attendues; mode clairement identifié; références et états complets. | `NOT RUN` |
| Précondition/référence absente | Fixture de test synthétique avec champ/référence manquant. | Exécution bloquée; cause visible; aucune métrique/run complet inventé. | `NOT RUN` |
| Fixture mal formée/non conforme | Entrée synthétique volontairement invalide. | Erreur contrôlée et cause précise; aucun état de succès. | `NOT RUN` |
| Échec du runner | Échec synthétique contrôlé selon mandat futur. | Statut d’échec conservé; rapport ne présente pas la simulation comme complète. | `NOT RUN` |
| Problème de tracking MLflow | Cas futur où l’intégration ou la référence de tracking échoue, avec environnement autorisé. | Échec/block visible; aucun run/artefact MLflow supposé ou perdu silencieusement; SQLite applicative distincte. | `NOT RUN` |
| Répétabilité déterministe | Même scénario et même version/fixture, répétés selon le protocole approuvé. | Cible prévisionnelle du PDF : 10 exécutions successives, états/structure identiques 10/10; aucune mesure ici. | `NOT RUN` |
| Rapport et état bloqué | Sortie synthétique, plus cas de précondition manquante. | JSON versionné valide si P2 le fournit; 100 % des scénarios cibles réussis selon la cible PDF; zéro run complet sans références. | `NOT RUN` |

Les nombres/targets du Tableau 10, p. 16, sont des objectifs prévisionnels, pas des résultats de Sprint 2. Les cas doivent être reliés aux contrats P2, à des fixtures autorisées et à un oracle avant tout code. Aucun test R14 n’est marqué PASS par le présent dossier.

## 10. Questions ouvertes, risques et garde-fous

### Questions

1. Le livrable produit P2 a-t-il été effectivement livré et accepté, et quelles versions précises de services/états/rapports doit consommer P3? `UNKNOWN` ici.
2. Quels champs et références P2 doivent entrer dans la simulation? Ne pas les inventer avant preuve P2.
3. Quelle forme de fixture synthétique est permise, comment la créer/isoler et quels champs ne doivent pas apparaître? Aucun fichier n’est créé maintenant.
4. Quelle version MLflow et quel backend/artifact store seront autorisés? Le PDF retient MLflow OSS; le mémo de versions est candidat seulement.
5. Comment les IDs/statuts P2 se relient-ils aux runs MLflow sans fusionner la base applicative et le tracking? À préciser à partir de la réalisation P2 et des décisions requises.
6. Quelle est la règle attendue si l’enregistrement MLflow échoue après simulation, ou si la sortie du runner existe sans trace complète? Aucun comportement produit n’est établi ici.
7. Qui accepte le résultat documentaire et qui autorisera séparément le code et les tests P3? Les autorités ne sont pas substituées l’une à l’autre.

### Risques

| Risque | Effet | Contrôle documentaire |
|---|---|---|
| Confondre Sprint 1 validé avec P2 exécutée | P3 implémentée sans dépendance officielle | État P2 `NOT ATTESTED/BLOCKED`; exiger la preuve du livrable P2. |
| Transformer la simulation en preuve de qualité du modèle | Résultat ML/métier trompeur | Fixtures synthétiques uniquement; mention simulation; aucune métrique de modèle ou claim de performance. |
| Mélanger SQLite applicative et MLflow | Traçabilité/approbations incohérentes | Deux responsabilités distinctes selon le PDF; détails d’intégration restent à spécifier. |
| Reprendre C0 ou commandes des anciennes fiches comme décisions | Scope non officiel ou doublon P2 | Crosswalk historique; ne garder que les tâches confirmées du Tableau 9. |
| Utiliser un modèle ou une donnée réelle avant P4/P5 | Phase anticipée, droit/provenance non établi | Aucun modèle/dataset; garder P4/P5 hors périmètre. |
| Déclarer les tests cibles atteints avant exécution | Fausse preuve de conformité | `NOT RUN`; séparer QA documentaire et tests produit. |
| Verrouiller une version MLflow sur une note datée | Incompatibilité ou choix non autorisé | Version candidate uniquement; revalidation à l’étape d’implémentation autorisée. |

## 11. Critères d’acceptation documentaire Sprint 2

Les critères ci-dessous portent uniquement sur le contenu documentaire de Sprint 2; ils ne signifient pas que P2/P3, du code ou des tests produit ont été réalisés.

- [x] La correspondance Sprint 2/P3 est établie par le Tableau 9, p. 14 du PDF, sans renommer P3.
- [x] Les trois semaines indicatives et la dépendance P3 à P2 sont conservées.
- [x] La validation de Sprint 1 est distincte de l’exécution du livrable P2.
- [x] Les quatre activités officielles P3 — fixtures synthétiques, runner, erreurs/blocages, intégration MLflow — sont tracées aux sous-sprints.
- [x] Le livrable P3 « Simulation de bout en bout, tests de scénarios » est couvert comme résultat futur, non comme accompli.
- [x] Le mapping vers les fiches S2/S3 historiques est explicite; estimations, C0, objets et options non prescrits ne sont pas réactivés comme décisions.
- [x] P4 (inférence), P5 (données/évaluation/entraînement) et P6 (extensions/CI/CD/monitoring) restent hors Sprint 2.
- [x] Les critères des pp. 15–16 sont étiquetés comme cibles prévisionnelles; tous les tests restent `NOT RUN`.
- [x] Les inconnues P2, MLflow, fixtures, références, preuves et responsabilités sont visibles.
- [x] Aucun code, fixture, test produit, runner, installation, MLflow, téléchargement, compte, service, achat, accès PC, transfert ou déploiement n’a été effectué.
- [x] Sprint 0–6 sont `VALIDATED_BY_USER` comme documentation; l’utilisateur a autorisé Sprint 7 documentaire seulement, prêt pour revue (`READY_FOR_USER_REVIEW`) et hors P1–P6; cela ne crée pas P7. P1–P6 produit ne sont pas attestées, P5 reste bloquée par P4 et P6 par P5. Aucune validation documentaire n’autorise une action produit. Après revue de Sprint 7, attendre les corrections ou instructions avant tout autre sprint documentaire.

## 12. QA documentaire réalisée

QA locale non destructive du snapshot consolidé après Sprint 2/Sprint 3 et avant la création du paquet Sprint 4 : 24 fichiers Markdown du périmètre de modifications contrôlés; 338 liens locaux vérifiés au niveau de la cible de fichier (130 cibles distinctes), 0 cible manquante; ancres/fragments non vérifiés. Cinq références R5 non-Markdown exclues sans contrôle d’existence ni ouverture/lecture/hash/parsing; aucune URL externe dans ce périmètre, aucune requête réseau. Cinquante tableaux Markdown et 421 lignes contrôlés hors tableau-registre du manifeste, 0 incohérence de largeur. Le manifeste compte 164 IDs BPL continus et uniques; tailles/SHA-256 des 24 ressources Markdown nouvelles ou modifiées concordantes, manifeste auto-exclu. QA documentaire seulement; aucun code, test produit, version dynamique, service ou phase P2/P3/P4 n’a été vérifié/exécuté.

## 13. Validation cumulative et porte documentaire Sprint 6

Sprint 0–6 sont `VALIDATED_BY_USER` comme documentation; l’utilisateur a autorisé Sprint 7 documentaire seulement, prêt pour revue (`READY_FOR_USER_REVIEW`) et hors P1–P6; cela ne crée pas P7. P1–P6 produit ne sont pas attestées, P5 reste bloquée par P4 et P6 par P5. Aucune validation documentaire n’autorise une action produit. Après revue de Sprint 7, attendre les corrections ou instructions avant tout autre sprint documentaire.

1. présenter le paquet Sprint 6 et les résultats réels de QA documentaire;
2. attendre les corrections ou instructions de l’utilisateur;
3. ne pas assimiler validation documentaire ou feu vert de documentation à une exécution produit;
4. ne pas interpréter une validation comme approbation du Directeur ou autorisation de code/tests;
5. garder toute implémentation, accès aux données/modèles et action externe sous autorisation distincte.

**État courant :** Sprint 0–6 sont `VALIDATED_BY_USER` comme documentation; l’utilisateur a autorisé Sprint 7 documentaire seulement, prêt pour revue (`READY_FOR_USER_REVIEW`) et hors P1–P6; cela ne crée pas P7. P1–P6 produit ne sont pas attestées, P5 reste bloquée par P4 et P6 par P5. Aucune validation documentaire n’autorise une action produit. Après revue de Sprint 7, attendre les corrections ou instructions avant tout autre sprint documentaire.
