# Cahier des charges — EM MLOps Deploy

**EM CONSULTING BÉNIN**  
**Proposition de cadrage des besoins et critères de réussite**

| Repère documentaire | Valeur |
|---|---|
| Version | 0.1 — proposition reconstruite |
| Date | 1er novembre 2026 |
| Statut | **À arbitrer par le Directeur — non approuvé** |
| Rédaction | ANIAMBOSSOU Stane — stagiaire/porteur, selon le cahier transmis |
| Destinataire | Direction d’EM Consulting Bénin; M. EDOH Agnitè Maxim W. S., selon le document transmis |
| Portée | Proposition autonome pour décider du besoin, de la première tranche et des critères d’acceptation |

> **Important.** Cette proposition ne remplace ni ne modifie les cahiers des charges ou documents R15/R16 existants. Elle ne vaut ni contrat, ni achat, ni autorisation de données ou transfert, ni GO de développement, test, démonstration, service ou déploiement. Les exigences identifiées dans ce document sont des **candidates à valider**.

<!-- PAGEBREAK -->

## Sommaire

<!-- TOC -->

- [1. Objet, portée et statut du document](#1-objet-portée-et-statut-du-document)
- [2. Contexte, besoin et problème à confirmer](#2-contexte-besoin-et-problème-à-confirmer)
- [3. Objectifs candidats et critères de réussite](#3-objectifs-candidats-et-critères-de-réussite)
- [4. Acteurs et contexte d’usage](#4-acteurs-et-contexte-dusage)
- [5. Périmètre proposé pour une première tranche](#5-périmètre-proposé-pour-une-première-tranche)
- [6. Exigences fonctionnelles candidates](#6-exigences-fonctionnelles-candidates)
- [7. Contraintes de qualité et exigences transversales](#7-contraintes-de-qualité-et-exigences-transversales)
- [8. Données, modèles et conditions d’usage](#8-données-modèles-et-conditions-dusage)
- [9. Modes, vérification et acceptation](#9-modes-vérification-et-acceptation)
- [10. Décisions restant à prendre](#10-décisions-restant-à-prendre)
- [11. Glossaire](#11-glossaire)
- [12. Références de cadrage](#12-références-de-cadrage)
- [13. Fiche de décision](#13-fiche-de-décision)

<!-- PAGEBREAK -->

## 1. Objet, portée et statut du document

### 1.1 Objet

Ce cahier présente de manière autonome une proposition de besoin, de périmètre, d’exigences candidates et de critères de vérification pour EM MLOps Deploy. Il est destiné à préparer une décision du Directeur. Il ne décrit pas un produit déjà réalisé et ne constitue pas une spécification technique d’implémentation.

### 1.2 Règles de lecture

| Marqueur | Sens dans ce cahier |
|---|---|
| **Information de cadrage** | Élément rapporté dans les documents du projet; il n’établit que ce que ces documents indiquent. |
| **Proposition** | Option de première tranche ou règle suggérée; elle n’est pas adoptée sans décision du Directeur. |
| **Candidat** | Objectif, exigence ou critère à examiner, modifier, accepter, différer ou rejeter. |
| **Inconnu / à confirmer** | Preuve ou décision manquante; l’absence d’information ne vaut ni zéro, ni refus, ni autorisation. |

Les identifiants `CDC-F-01` à `CDC-F-10` servent uniquement à retrouver les exigences de cette proposition. Ils ne remplacent pas les 25 IDs R15 et n’en changent pas le statut, qui demeure candidat.

### 1.3 Ce que ce cahier décide — et ne décide pas

Il propose le besoin et une première tranche possible à arbitrer. Il ne sélectionne aucune bibliothèque, version logicielle, base, interface, fournisseur, région, cible, budget, calendrier ou modèle. Les décisions de stack, de coût et d’exploitation ne seront prises qu’après confirmation du besoin et des contraintes pertinentes.

## 2. Contexte, besoin et problème à confirmer

### 2.1 Informations de cadrage disponibles

Les documents de projet décrivent EM MLOps Deploy comme une initiative de stage visant à étudier l’industrialisation du cycle de vie de modèles d’apprentissage automatique appliqués à la cybersécurité. Le cadrage mentionne la traçabilité, l’évaluation, la gouvernance, l’étude de l’entraînement, une démonstration simulée et l’examen d’un déploiement réel contrôlé.

Ces éléments expriment une intention de projet. Ils ne prouvent pas qu’un processus interne est défaillant, qu’un utilisateur externe existe, qu’une plateforme dédiée est requise, ni qu’une machine, un modèle, une donnée, un service ou un budget sont disponibles.

### 2.2 Besoin de travail — hypothèse à confirmer

> **Hypothèse de travail.** Si le Directeur confirme qu’un workflow MLOps dédié est nécessaire, la première tranche pourrait permettre de relier les références d’une version de modèle à sa préparation, son exécution, son évaluation et sa revue, tout en indiquant clairement ce qui a été documenté, simulé, réellement exécuté ou laissé inconnu.

Cette formulation n’affirme ni l’existence d’une lacune interne de traçabilité, ni la valeur commerciale d’une plateforme. Le Directeur doit confirmer le bénéficiaire, la tâche prioritaire, le processus actuel et le résultat attendu.

### 2.3 Problème métier non encore établi

Avant de figer une baseline, il reste à préciser :

- le processus actuel auquel le projet se compare, s’il en existe un;
- la difficulté observée et la preuve qui l’établit;
- la personne ou fonction qui utilisera le résultat;
- l’impact attendu et, si cela est mesurable, la situation de référence;
- la distinction attendue entre étude, démonstrateur, workflow interne et produit durable.

Aucune difficulté, économie, réduction de délai, clientèle ou fréquence d’usage n’est présumée dans la présente proposition.

## 3. Objectifs candidats et critères de réussite

Les objectifs ci-dessous reprennent les intentions de cadrage disponibles. Ils restent candidats; aucune cible de performance métier, de disponibilité, de délai ou de coût n’est fixée ici.

| ID | Objectif candidat | Indicateur ou preuve à définir | État |
|---|---|---|---|
| O-01 | Relier les références utiles d’une version : données, code, configuration, environnement, exécution, évaluation, artefact et décision. | Complétude du dossier de preuve selon le périmètre et les champs que le Directeur approuvera. | Candidat; méthode et seuil à arbitrer. |
| O-02 | Rendre une exécution autorisée explicable et comparable à une autre version ou répétition autorisée. | Références exactes, paramètres, méthode et tolérance de comparaison; aucun rerun implicite. | Candidat; reproductibilité et tolérance à définir. |
| O-03 | Présenter les résultats d’évaluation avec leur méthode, support, source et limites. | Protocole, dénominateur, unités, métriques et mapping autorisés. | Candidat; mapping de `result=-1/1` non établi. |
| O-04 | Séparer résultat technique et décision humaine d’usage ou de promotion. | Revue et décision liées à la version et à l’usage exacts; aucune transition automatique. | Candidat; autorité et critères à confirmer. |
| O-05 | Mesurer une éventuelle valeur temporelle ou opérationnelle. | Comparaison à une baseline définie, sur des événements et une période approuvés. | Candidat; baseline et méthode inconnues. |

**Règle de mesure.** Chaque indicateur retenu devra préciser sa source, son unité, son support, sa fenêtre, son calcul, sa cible et son autorité de décision. En l’absence d’un de ces éléments, l’indicateur reste à définir; aucune valeur n’est inventée. `UNKNOWN` n’est jamais remplacé par zéro.

## 4. Acteurs et contexte d’usage

| Rôle établi dans le cadrage | Contribution connue ou proposée | Limite à respecter |
|---|---|---|
| **Directeur** | Autorité de décision du projet; examine le besoin, le périmètre, les exigences candidates et toute autorisation de suite. | La portée d’une autorisation doit être écrite et spécifique. La rédaction n’invente pas de délégation spécialisée ou de propriétaire métier/données distinct. |
| **Stagiaire / porteur** | Prépare les analyses et documents; ne réalise que les tâches que le Directeur a expressément autorisées. | Ne s’auto-autorise pas, ne déduit pas les droits d’usage et ne transforme pas une proposition en décision. |

Aucun utilisateur client, équipe élargie, opérateur distinct, responsable IT, propriétaire des données, approbateur de sécurité ou réviseur indépendant n’est confirmé comme rôle de projet. Si une décision nécessite une compétence ou une autorité non établie, le Directeur devra la désigner avant l’étape concernée; ce cahier ne crée pas ce rôle.

## 5. Périmètre proposé pour une première tranche

### 5.1 Proposition à arbitrer

La recommandation documentaire R16 propose un parcours vertical, local-first, limité à un scope, une tâche et un candidat modèle. La modalité envisagée est un traitement batch local, CPU, isolé et non-production, accompagné d’un rapport lisible et d’une revue humaine. Cette proposition n’est pas adoptée; disponibilité de la machine, capacité, données, autorisations et opérateur restent à confirmer.

Un manifeste ou registre de références et une interface CLI/rapport sont des options de réalisation possibles, non des exigences d’architecture approuvées. Le besoin peut être satisfait autrement si le Directeur décide une autre portée.

### 5.2 Inclus dans la proposition — sous réserve d’approbation

- décrire une demande et son scope, son mode et ses références exactes;
- vérifier les préconditions avant tout traitement ou exécution;
- distinguer demande, exécution réelle, simulation, résultat, revue et décision;
- relier les références de données, code, configuration, environnement, méthode, résultat et artefact lorsque cela est permis;
- présenter les résultats et les limites sans interpréter des codes dont le sens n’est pas établi;
- préparer une revue humaine et, si elle est autorisée, une démonstration non-production précisément délimitée.

### 5.3 Hors périmètre par défaut de la première tranche

Les éléments suivants ne sont pas inclus par défaut; leur mention ne vaut pas rejet définitif pour une version future :

- service public, service en continu, exposition client, multi-tenant ou offre SaaS;
- environnement de production, endpoint public ou trafic de client;
- collecte d’URL en direct, crawling, données internes ou données client;
- entraînement ou réentraînement automatique, promotion automatique ou action cyber automatique;
- GPU, cloud, base distante, fournisseur, compte ou achat;
- interface Web, API de service ou intégration avec une plateforme d’entreprise;
- SLA, astreinte, disponibilité 24/7, objectif de performance ou coût global approuvé.

### 5.4 Frontière de l’entraînement et du déploiement

Le cadrage disponible mentionne l’étude de l’entraînement et une démonstration réelle contrôlée. La recommandation R16 de batch local ne tranche pas à elle seule ces besoins. Le Directeur doit donc décider si la première tranche couvre l’entraînement, l’évaluation d’un modèle déjà existant, l’inférence batch, un service d’inférence ou une autre modalité.

Un batch local peut démontrer une exécution finie et contrôlée. Il ne démontre pas, à lui seul, un service en ligne, une capacité de serving, une exploitation continue ou une aptitude à la production.

## 6. Exigences fonctionnelles candidates

Toutes les lignes ci-dessous sont **proposées et à arbitrer**. Elles forment un premier ensemble de travail, pas une reprise exhaustive de R15. Aucune correspondance formelle entre les identifiants `CDC-F-*` et les IDs R15 n’est établie dans cette v0.1; avant une baseline, le Directeur devra arbitrer la liste et faire valider une table de traçabilité. Leur acceptation ne déclenche aucune réalisation ou exécution; chaque exigence doit être approuvée par la bonne version et assortie, si nécessaire, d’une autorisation distincte.

| ID | Exigence proposée et critère d’acceptation observable | État / dépendance |
|---|---|---|
| **CDC-F-01 — Décrire le scope** | La solution candidate permet d’identifier une demande par un scope, une tâche, un objectif, un mode et une version. **Critère :** le lecteur peut retrouver ces éléments dans le dossier de la demande; tout champ requis mais absent est explicitement `INCONNU` ou `BLOQUÉ`, sans valeur implicite. | Candidate; le scope et les champs requis sont à approuver. |
| **CDC-F-02 — Contrôler les préconditions** | Avant tout traitement, la solution candidate vérifie les autorisations et références applicables à la donnée exacte, à l’usage, à la destination, à l’environnement, à l’opérateur et à la fenêtre. **Critère :** si une porte requise manque, aucun traitement ni runner n’est lancé; la raison du blocage est visible et aucune métrique ou ID de run fictif n’est créé. | Candidate; autorisation et mode d’exécution à définir. |
| **CDC-F-03 — Préserver la provenance et le sens des données** | La solution candidate consigne la source/version, la provenance disponible, la finalité et l’état du mapping. **Critère :** tant qu’une source primaire autorisée ne confirme pas le sens de `result=-1/1`, le rapport conserve les codes bruts et ne les nomme pas « phishing » ou « légitime ». | Candidate; droits, fichier exact, finalité et mapping restent à confirmer. |
| **CDC-F-04 — Relier les versions examinées** | Le dossier candidate relie les références exactes de données, code, configuration non secrète, environnement, méthode, exécution et artefact. **Critère :** la revue permet d’identifier les références exactes examinées; un changement pertinent crée une nouvelle version/référence. Une empreinte, si autorisée, identifie des octets mais ne prouve ni droits, ni provenance, ni innocuité, ni approbation. | Candidate; format, emplacement, accès et conservation à décider. |
| **CDC-F-05 — Distinguer demande et exécution** | La solution candidate distingue une demande, une tâche non commencée, une simulation et une exécution réelle. **Critère :** seules les exécutions réellement observées reçoivent un identifiant de run, des dates et un code de sortie observés; une demande non lancée ne contient ni résultat ni métrique de run. | Candidate; les modes sont à approuver; aucun test R14 n’est exécuté. |
| **CDC-F-06 — Présenter une évaluation interprétable** | La solution candidate présente les résultats avec méthode, support, unités et limites, uniquement selon un protocole approuvé. **Critère :** si mapping, protocole ou support sont inconnus, aucun score métier ou seuil de performance n’est revendiqué; la lacune est affichée. | Candidate; métriques, mapping et critères restent à arbitrer. |
| **CDC-F-07 — Produire un dossier de preuve lisible** | La solution candidate produit un dossier compréhensible contenant l’identifiant/version, le mode, le scope, les références, la méthode, le résultat réellement observé ou son absence, les erreurs sûres, les limites et la décision éventuelle. **Critère :** un lecteur peut distinguer `NON EXÉCUTÉ`, `SIMULÉ`, `INCONNU`, échec technique et résultat mesuré; aucun secret ni ligne brute inutile n’est exposé. | Candidate; contenu minimal et format à décider. |
| **CDC-F-08 — Séparer la revue de l’évaluation** | La solution candidate permet de consigner une décision humaine pour une version et un usage déterminés. **Critère :** la décision contient sa portée, sa date, son motif et ses restrictions; aucun score, hash, tag ou test technique ne la déclenche automatiquement. | Candidate; le Directeur est l’autorité de décision indiquée dans le cadrage; modalités à confirmer. |
| **CDC-F-09 — Distinguer intention et action réelle** | La solution candidate distingue la préparation d’une intention de démonstration de l’action qui exécuterait la démonstration. **Critère :** une intention ne contacte pas une cible et ne change pas le réseau; une exécution réelle non-production n’est possible qu’après autorisation écrite, spécifique et vérifiable. | Candidate; cible, fenêtre, opérateur et preuve restent à définir. |
| **CDC-F-10 — Consigner arrêt et conservation** | La solution candidate permet de documenter l’arrêt et la décision de conservation d’une preuve ou d’un artefact. **Critère :** le dossier distingue arrêt demandé, arrêt observé et suppression effectivement prouvée; aucune suppression ou durée de rétention n’est déclarée sans décision et preuve. | Candidate; politique de rétention, stockage et opérateur inconnus. |

## 7. Contraintes de qualité et exigences transversales

Les exigences transversales ci-dessous sont des candidats de conception et d’acceptation; elles ne déclarent aucun contrôle déjà implémenté.

| Domaine | Attente candidate | Ce qui reste à décider ou à vérifier |
|---|---|---|
| Traçabilité | Relier chaque preuve à une version, un mode, une source et une décision. | Format, emplacement, contrôle d’accès, conservation et méthode d’approbation. |
| Confidentialité | Minimiser les données; préférer les références aux payloads; exclure secrets et données brutes inutiles des rapports et erreurs. | Classification, finalité, destination, durée, accès et règles de suppression. |
| Sécurité | Refus par défaut lorsqu’une permission nécessaire ou une référence est manquante; exécution limitée seulement si elle est autorisée. | Menace, isolation, réseau, identités, privilèges, cible et vérifications autorisées. |
| État et observabilité | Distinguer zéro observé, absence de donnée, inconnu, erreur, donnée périmée, simulation et non-exécution. | Sources, unités, fenêtres, seuils, fréquence et opérateur. |
| Performance et disponibilité | Mesurer seulement sur une cible, une charge et un environnement nommés. | Aucune valeur de latence, débit, capacité, SLO, RTO/RPO ou disponibilité n’est fournie. |
| Interface et accessibilité | Si une interface est décidée, établir les tâches, la langue, la plateforme et les critères d’accessibilité avant recette. | Aucun utilisateur UI confirmé; WCAG 2.2 est au plus une référence candidate, pas un engagement ni une déclaration de conformité. |
| Coût et exploitation | Évaluer coûts directs et travail d’exploitation avant un engagement. | Budget, machine, énergie, stockage, support, backups, fournisseur, taxes et devise inconnus. |

Aucun fournisseur, framework, runtime, version, base, stockage, méthode d’identité ou architecture physique n’est sélectionné par ce cahier.

## 8. Données, modèles et conditions d’usage

### 8.1 C1, C0 et permissions

- **C1 — jeu public UCI « Phishing Websites » :** candidat de démonstration mentionné dans les documents de projet. Toute nouvelle utilisation nécessite la vérification du fichier exact, de la provenance, des droits, de la finalité, du mapping et une autorisation appropriée. Une autorisation antérieure limitée à R5 ne s’étend pas à cette proposition.
- **C0 — fixtures synthétiques :** repli possible uniquement après autorisation applicable. Des données synthétiques peuvent aider à vérifier des états et un workflow; elles ne prouvent ni une performance ML, ni la validité d’un modèle réel.
- **Données internes, client ou URLs en direct :** aucune source, permission, finalité, destination ou nécessité n’est établie; elles sont hors périmètre par défaut et restent bloquées sans décision séparée.

### 8.2 Garde-fous R5

R5 reste strictement `RAW_CODE_ONLY`. `result=-1/1` demeure un code opaque. Aucun label métier, aucune métrique par classe et aucune affirmation de détection ne sont autorisés par cette proposition sans source primaire, validation de sens et permission appropriée. Les artefacts R5 non-Markdown ne doivent pas être ouverts, lus, hachés ou parsés.

Aucun traitement de données, entraînement, évaluation, téléchargement, transfert ou génération de fixture n’a été exécuté pour rédiger ce cahier. Une empreinte de fichier ne prouve ni droit d’usage, ni provenance juridique, ni sécurité, ni qualité de modèle.

## 9. Modes, vérification et acceptation

### 9.1 Modes de preuve à conserver distincts

| Mode | Ce qu’il peut démontrer | Ce qu’il ne démontre pas |
|---|---|---|
| **Documentaire** | Compréhension des besoins, règles et décisions proposées. | Aucun comportement, résultat produit ou test. |
| **Simulation synthétique** | Présentation d’un workflow, d’états et de messages avec des fixtures autorisées. | Entraînement représentatif, qualité de modèle, détection réelle, cible ou service réel. |
| **Réel non-production** | Exécution effective d’une tâche exacte sur une entrée, une version et un environnement autorisés, avec preuve observée. | Production, trafic client, service en ligne, SLA ou approbation métier automatique. |
| **Production** | Hors de la présente proposition; exige une décision et une préparation séparées. | Aucune aptitude à la production n’est présumée. |

### 9.2 Méthode de vérification proposée

Pour chaque exigence retenue, le plan de vérification futur devra préciser l’identifiant, la méthode (inspection, analyse, démonstration ou test), l’environnement, la précondition, l’oracle, la preuve et le statut. Aucun test ne sera considéré comme exécuté parce qu’il figure dans ce cahier ou dans une roadmap.

### 9.3 Conditions de recette à décider

La recette future ne pourra commencer qu’après :

1. décision du Directeur sur la portée et la disposition de chaque exigence retenue;
2. définition des critères d’acceptation, des seuils nécessaires et des limites explicitement acceptées;
3. décision propre aux données, au mapping, à la cible, à l’environnement et à l’opérateur;
4. autorisation spécifique pour tout test ou démonstration qui traite des données ou touche une cible;
5. preuve datée attachée à la version exacte et au mode exécuté.

Un statut `BLOCKED`, `NOT RUN`, `REVIEW REQUIRED`, `SIMULATED` ou sans preuve n’est pas un succès produit. Les tests R14 restent planifiés/non exécutés dans le dossier projet; ce cahier ne change aucun statut.

## 10. Décisions restant à prendre

| ID | Décision | Question à trancher | État si non décidée |
|---|---|---|---|
| **D-01** | Besoin et valeur | Quel problème observé, pour quel bénéficiaire et par rapport à quel processus actuel? | Hypothèse de travail seulement; aucune nécessité métier démontrée. |
| **D-02** | Nature du livrable | Plateforme, workflow interne, démonstrateur ou étude documentaire? | Aucune baseline produit. |
| **D-03** | Entraînement | L’entraînement fait-il partie de la première tranche ou est-il reporté? | Ne pas le présenter comme inclus ou réalisé. |
| **D-04** | Déploiement réel contrôlé | Batch local, service d’inférence privé, autre cible ou autre preuve? | Un batch local ne vaut pas service en ligne; aucune démonstration réelle n’est autorisée. |
| **D-05** | Données et labels | C0 ou C1; quel fichier, quelle finalité, quels droits et quelle preuve du mapping? | C1 reste conditionnel; `result=-1/1` opaque; données internes bloquées. |
| **D-06** | Critères de réussite | Quelles mesures, méthodes, seuils, supports et baselines sont nécessaires? | Aucun seuil métier ou technique chiffré n’est établi. |
| **D-07** | Interface | CLI/rapport, UI locale, Web/API ou autre parcours? | Aucune UI/API requise par défaut; tâches et utilisateurs non confirmés. |
| **D-08** | Ressources et environnement | Quelle machine/cible, quelle capacité, quel opérateur, quelles limites et autorisations? | Aucune ressource disponible ou affectée n’est présumée. |
| **D-09** | Exploitation et conservation | Quelles règles d’arrêt, de rétention, de sauvegarde, de support et de coût? | Aucun SLA, backup, owner ou budget n’est déclaré. |
| **D-10** | Approbation de la baseline | Quelle version est approuvée, sous quelles réserves et quelle suite est autorisée? | Toutes les exigences de ce cahier restent candidates; aucune phase suivante n’est autorisée par le présent document. |

## 11. Glossaire

| Terme | Définition dans ce cahier |
|---|---|
| **Apprentissage automatique (ML)** | Méthodes permettant à un modèle d’apprendre des relations à partir de données; la présence d’un modèle ne prouve pas qu’il répond à un besoin métier. |
| **MLOps** | Pratiques de préparation, d’exécution, d’évaluation, de traçabilité, de livraison et d’exploitation de modèles. |
| **Scope** | Périmètre précis d’une demande ou d’une décision : tâche, versions, mode et usage visé. |
| **Run / exécution** | Tentative de traitement réellement lancée et observée; une demande ou un plan n’est pas un run. |
| **Batch / traitement par lot** | Exécution finie sur un ensemble d’entrées; distincte d’un service d’inférence en continu. |
| **Serving / service d’inférence** | Mise à disposition d’un modèle pour répondre à des demandes d’un consommateur; ce n’est pas établi comme besoin de la première tranche. |
| **Artefact** | Fichier ou objet produit ou utilisé, tel qu’un modèle, un rapport ou une configuration. |
| **Manifeste** | Enregistrement structuré de références, versions, résultats, limites et décisions; son format n’est pas choisi. |
| **C1 / C0** | Repères documentaires du projet pour le jeu UCI candidat / les fixtures synthétiques candidates. Ils ne confèrent aucun droit d’usage. |
| **`RAW_CODE_ONLY`** | Restriction documentaire applicable à R5; les codes sont conservés sans interprétation métier. |
| **`-1/1` opaque** | Les valeurs codées `-1` et `1` du champ cible ne sont pas associées à des classes métier par ce cahier. |
| **Simulation** | Scénario synthétique explicitement identifié; il ne prouve pas une exécution ou une performance réelle. |
| **Réel non-production** | Exécution réelle dans un environnement non-production et sous autorisation spécifique; elle ne vaut pas mise en service. |

## 12. Références de cadrage

Ce cahier peut être compris sans consulter les fichiers ci-dessous. Ils sont indiqués pour retracer l’origine de la proposition; leur mention n’étend pas leur portée ni leur statut.

- [R1 — État des lieux métier et besoins](../../01_CONTEXTE_PROJET/R1_ETAT_DES_LIEUX_BESOINS.md) — intention de projet et inconnues métier.
- [R2 — Matrice conditionnelle des flux et autorisations](../../03_EXIGENCES_ET_DECISIONS/R2_MATRICE_FLUX_DONNEES_AUTORISATIONS.md) — données/flux à confirmer, aucun flux réel autorisé par cette référence.
- [R15 — Exigences consolidées](../../10_SYNTHESE_ET_TRACABILITE/R15_EXIGENCES_CONSOLIDEES.md) — 25 exigences candidates, non approuvées.
- [R16 — Cahier des charges conceptuel](../../11_CAHIER_DES_CHARGES/R16_CAHIER_DES_CHARGES_EM_MLOPS_DEPLOY.md) et [R16 — Décisions et portes](../../11_CAHIER_DES_CHARGES/R16_DECISIONS_ET_PORTES.md) — recommandation et options, non décisions.
- [R13 — Spécification UX préliminaire](../../09_UX_TESTS_ET_QUALITE/R13_SPECIFICATION_UX_PRELIMINAIRE.md) — parcours et accessibilité candidats, non testés.
- [R14 — Stratégie de tests et recette](../../09_UX_TESTS_ET_QUALITE/R14_STRATEGIE_TESTS_ET_RECETTE.md) — plan de vérification; aucun test produit déclaré exécuté.

## 13. Fiche de décision

**Version examinée :** 0.1 · **Date :** 1er novembre 2026  
**Décision du Directeur :**

- [ ] Approuvé comme baseline, sous réserve des décisions explicitement consignées ci-dessous.
- [ ] Approuvé sous réserves — exigences et réserves précisées ci-dessous.
- [ ] Corrections requises avant décision.
- [ ] Refusé / à requalifier.

**Exigences candidates acceptées, modifiées, différées ou rejetées :**

...............................................................................................................................................

...............................................................................................................................................

**Réserves, critères, portée ou hypothèses à corriger :**

...............................................................................................................................................

...............................................................................................................................................

**La décision ci-dessus autorise-t-elle une phase opérationnelle distincte?** Oui / Non — si oui, joindre un mandat séparé précisant les actions, données, versions, environnement, opérateur, limites, preuve et arrêt.

**Nom / fonction :** ............................................................  **Date :** ............................

**Signature / référence de décision :** ......................................................................................

> La signature de ce cahier, si elle intervient, ne vaut pas à elle seule autorisation de traitement de données, test, achat, transfert, installation, service, publication ou déploiement. Chaque action exige l’autorisation distincte applicable.

**Fin du cahier des charges — version 0.1, proposition non approuvée.**