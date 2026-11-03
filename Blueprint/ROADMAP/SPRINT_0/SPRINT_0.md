# Sprint 0 — Cadrage, conception et porte de sortie

**Projet :** EM MLOps Deploy  
**Numérotation demandée :** Sprint 0, décomposé en Sprint 0-01 à Sprint 0-03  
**Correspondance officielle :** dossier de travail couvrant le périmètre de **P1 — Cadrage et conception**  
**Durée officielle à préserver :** P1 = **2 semaines indicatives**, sans date de départ fixée  
**Statut :** `VALIDATED_BY_USER` le 3 novembre 2026; validation documentaire seulement; exécution de P1 non commencée  
**Source prioritaire :** PDF officiel v3.0, notamment pp. 8–9, 14–16.

> **Correction de structure.** Le travail attendu est une documentation organisée par sprints et sous-sprints, non un seul dossier de phase P1. À la demande de l’utilisateur, ce paquet Sprint 0 regroupe la documentation de cadrage correspondant au contenu officiel P1. Cette organisation ne renomme pas les phases du PDF, ne transforme pas les anciennes fiches S0–S7 en source officielle et ne modifie aucune durée. Les anciennes fiches et le précédent dossier P1 restent conservés comme traces.

## 1. Objet du Sprint 0

Définir précisément comment mener le cadrage et la conception de P1 afin de produire ses livrables officiels : **spécification technique, maquettes et backlog**. La documentation du Sprint 0 décrit le travail à accomplir, ses preuves et ses portes; elle ne signifie pas que ces trois livrables futurs sont déjà réalisés.

Selon le PDF, P1 doit :

- spécifier les domaines, écrans, commandes CLI, états et manifestes;
- établir le plan de tests;
- préparer l’environnement local.

Le résultat doit être suffisamment clair pour servir de base au socle applicatif futur, sans commencer le développement ni choisir silencieusement des détails absents du PDF.

## 2. Hiérarchie des sources et règles de lecture

### 2.1 Ordre de priorité

1. **PDF officiel v3.0** — source de vérité active, déclaré approuvé par le Directeur selon l’utilisateur; ne pas le modifier.
2. **Instructions de l’utilisateur** — déterminent l’organisation documentaire : Sprint 0 avec les trois sous-sprints 0-01/0-02/0-03. L’utilisateur a validé Sprint 0, Sprint 1 et Sprint 2 comme documentation, puis autorisé la documentation Sprint 3 seulement le 3 novembre 2026; aucun de ces feux verts ne vaut autorisation de réalisation produit.
3. **Synthèses dérivées PARTIE I et recherche technique préparatoire** — aides, toujours subordonnées au PDF.
4. **Fiche historique `ROADMAP/SPRINT_0_CADRAGE_ET_DECISIONS.md`, roadmap S0–S7, documents R15/R16 et ancien dossier P1** — sources de matière à comparer; ne prévalent pas sur le PDF et ne deviennent pas automatiquement des décisions actives.

Dans les livrables, étiqueter : `OFFICIEL PDF`, `FAIT RAPPORTÉ`, `RECOMMANDATION`, `DÉCISION À PRENDRE`, `INCONNU` ou `HISTORIQUE`. Toute proposition sans trace dans le PDF reste une proposition.

### 2.2 Correspondance avec la roadmap officielle

| Élément officiel | Ce que le PDF prescrit | Traduction dans le dossier Sprint 0 |
|---|---|---|
| P1 — Cadrage et conception | Durée indicative 2 semaines; spécification des domaines, écrans, CLI, états, manifestes; plan de tests; préparation locale. | Réparti en trois sous-sprints documentaires 0-01/0-02/0-03. Le regroupement n’est pas une modification du calendrier officiel. |
| Livrables P1 | Spécification technique, maquettes, backlog. | À produire pendant l’exécution future du Sprint 0/P1; pas encore créés comme livrables métier/produit dans ce cycle de planification. |
| P2 — Socle applicatif | Phase suivante, 4 semaines, dépend de P1. | Le dossier [Sprint 1](../SPRINT_1/README.md) prépare documentairement P2 selon le Tableau 9, p. 14 et a été validé par l’utilisateur. Cela ne démarre pas P2, ne réalise pas P1 et ne modifie ni le calendrier ni les prérequis officiels. |
| P3 — Simulation et workflows | Phase suivante, 3 semaines, dépend de P2. | Le dossier [Sprint 2](../SPRINT_2/README.md) prépare documentairement P3 selon le Tableau 9, p. 14; il ne démarre pas P3 et ne lève pas la dépendance à P2. |

### 2.3 Éléments historiques à préserver sans les importer comme exigences

La fiche historique Sprint 0 contient une démarche de cadrage, des questions au Directeur, une disposition de 25 exigences R15, des portes C1/C0, des références Q-072–Q-075 et une estimation de 8–12 h. Cette matière est utile pour éviter d’oublier les décisions et les risques, mais :

- R15 et R16 sont antérieurs au PDF approuvé; leurs IDs, scores et recommandations ne deviennent pas le backlog actif de P1.
- Les décisions historiques sur C1/C0, données, modèles, fournisseurs, budget ou transfert ne sont pas réutilisées comme décisions actuelles.
- L’estimation de 8–12 h/1–2 semaines du document historique reste une estimation ancienne. Elle ne remplace pas les **2 semaines indicatives officielles** de P1 et n’est pas réadoptée dans ce dossier.
- La liste d’anciennes questions sert seulement à détecter des inconnues encore pertinentes. Toute question déjà répondue dans le PDF ou les documents actifs ne doit pas être reposée inutilement.
- Le rapport PC remis le 3 novembre 2026 est une nouvelle information rapportée; il remplace les anciennes mentions « rapport attendu », mais ne valide pas indépendamment le PC ni le script.

### Correspondance indicative avec l’ancien découpage S0.1–S0.5

Cette table décrit le traitement documentaire du contenu ancien; elle ne conserve pas ses décisions ni ses durées comme exigences actives.

| Ancien volet | Traitement dans le nouveau Sprint 0 |
|---|---|
| S0.1 — Besoin / bénéficiaire / valeur | Reprendre uniquement le cadrage traçable au PDF dans Sprint 0-01; les hypothèses de bénéficiaire non confirmées restent ouvertes. |
| S0.2 — Périmètre et exclusions | Réconcilier dans Sprint 0-01 avec le périmètre officiel P1–P6 et les exclusions indiquées par le PDF. |
| S0.3 — Exigences et disposition R15 | Repartir des attentes officielles et pages PDF dans Sprint 0-01; garder les 25 exigences R15 et leurs IDs comme source historique seulement. |
| S0.4 — Options C1/C0, données/modèles, accès/risques | Ne pas reprendre les décisions C1/C0 comme autorisations. Sprint 0-02 documente uniquement les contrats requis; Sprint 0-03 planifie tests/environnement. Toute décision d’accès, de téléchargement ou d’usage reste hors de ce mandat. |
| S0.5 — Décisions, critères GO et passage à S1 | Reporter les questions encore pertinentes dans Sprint 0-01/03. L’utilisateur a validé Sprint 0/1/2 comme documentation puis autorisé uniquement la documentation Sprint 3; ces validations ne permettent aucune implémentation. |

## 3. Périmètre et exclusions

### Inclus dans la conception P1

- terminologie, concepts et frontières du domaine nécessaires aux parcours officiels;
- définition fonctionnelle des six écrans Web et des six commandes CLI prescrites;
- modes, états d’exécution, états de mesure et règles de distinction;
- structure logique des manifestes, champs obligatoires et validations à spécifier à partir du PDF;
- maquettes basses fidélités des six écrans, avec états vides et de blocage pertinents;
- plan de tests et critères de preuve issus du PDF;
- recommandation documentée de l’environnement local, avec les limites du rapport PC;
- backlog P1 traçable, prêt à être revu avant le socle applicatif.

### Hors périmètre de Sprint 0

- toute implémentation applicative ou modification de code;
- installation de Python, dépendances, framework, base ou outil; création d’environnement virtuel;
- lancement de tests produit, entraînement, inférence, benchmark ou service;
- téléchargement/inspection de modèles ou de jeux de données;
- accès au poste utilisateur, aux comptes, à l’infrastructure ou aux systèmes internes;
- compte, fournisseur, API externe, domaine, DNS, cloud, achat ou CI/CD configuré;
- crawling, résolution DNS ou requête HTTP vers les URL analysées;
- endpoint public, promotion/déploiement automatique, remédiation ou infrastructure lourde;
- fonctionnalités MCP, automation navigateur, 3D/motion ou système de connaissances sans exigence du PDF;
- lecture, hash ou parsing d’artefacts R5 non-Markdown.

## 4. Découpage du Sprint 0

| Sous-sprint | Intitulé | Finalité | Dépendance | Sortie documentaire prévue |
|---|---|---|---|---|
| **Sprint 0-01** | Cadrage, besoin, périmètre et traçabilité | Relier le besoin et le périmètre aux exigences du PDF; réconcilier l’historique sans le confondre avec la baseline active. | PDF officiel et documents actifs PARTIE I. | Base de spécification P1, matrice de traçabilité, limites et questions ouvertes. |
| **Sprint 0-02** | Domaines, états, manifestes, écrans et CLI | Concevoir les concepts, contrats, modes/états, interfaces et maquettes nécessaires à P1. | Sprint 0-01; termes et périmètre P1 établis. | Spécification fonctionnelle/technique candidate et maquettes des six écrans. |
| **Sprint 0-03** | Tests, environnement local, backlog et clôture | Définir les tests futurs, documenter l’environnement, organiser le backlog et vérifier la porte de sortie. | Sprint 0-01 et 0-02. | Plan de tests, fiche d’environnement, backlog P1 et dossier de revue. |

Les identifiants sont ceux demandés par l’utilisateur; ce ne sont pas des sprints ajoutés au calendrier du PDF. Aucune durée individuelle n’est définie ici. Les trois sous-sprints restent à l’intérieur de la durée P1 officielle de deux semaines.

## 5. Responsabilités et mode de travail

| Rôle | Responsabilités autorisées dans Sprint 0 | Limites |
|---|---|---|
| **Agent documentaire** | Lire le PDF et les documents pertinents; extraire les exigences; produire les matrices, contrats, maquettes documentaires, plan de tests et backlog; effectuer une QA des fichiers. | Ne décide pas à la place du Directeur; n’invente pas d’approbation, de résultat de test, de commande ou de capacité technique. |
| **Utilisateur / porteur** | Fournir les directives de documentation, relire les livrables et approuver ou demander des corrections avant Sprint 1. | L’approbation de la documentation n’autorise pas le code, les installations ou les tests produit. |
| **Directeur / commanditaire** | Confirmer les décisions métier et valider les livrables P1 qui lui reviennent; désigner un responsable si nécessaire. | Aucun nom, rôle interne additionnel, compte ou accès n’est supposé. |

**Boucle pour chaque sous-sprint :** relire la fiche → exécuter uniquement le travail documentaire décrit → tenir à jour les sources et inconnues → contrôler la traçabilité → présenter le résultat de ce sous-sprint. Cette boucle a produit le paquet Sprint 0, validé par l’utilisateur le 3 novembre 2026; le feu vert suivant couvre uniquement la documentation Sprint 1.

## 6. Environnement, rapport PC et accès externes

Le rapport Windows transmis par l’utilisateur est résumé dans `Documentation/04-ETAT-INITIAL-ENVIRONNEMENT.md` et le mémo technique. Il rapporte notamment Windows 11 Pro/26H2/build 26300, HP ProBook 450 G5, Intel i5-8250U (4 cœurs/8 processeurs logiques), 23,86 GiB de RAM (3,11 GiB disponibles au moment du relevé), 17,5 GiB libres sur C: et des entrées Python 3.11/3.11.15. Les sondes Python sont incomplètes; l’encodage est dégradé; ces éléments ne constituent pas une vérification indépendante.

La préparation P1 doit comparer l’option Python 3.14 candidate à la situation rapportée Python 3.11 et indiquer les conséquences sur les versions de dépendances. Aucun runtime ni paquet n’est choisi ou installé dans Sprint 0. Ne pas relancer l’ancienne version du script Windows.

**Configuration externe : aucune pour la documentation du Sprint 0.** Pas de compte, secret, API, service distant, DNS, GitHub, dépôt, CI ou outil tiers requis. Le rapport PC mentionne Git et VS Code sur le poste utilisateur; cela ne prouve pas qu’un dépôt existe. Aucun dépôt Git n’a été détecté dans le workspace agent. Toute nouvelle collecte ou commande utilisateur devra être exacte, non destructive et accompagnée de son emplacement et de sa portée.

## 7. Critères globaux d’acceptation du Sprint 0

Les critères cochés portent sur le paquet documentaire validé par l’utilisateur le 3 novembre 2026; ils ne signifient pas que les livrables métier P1 sont exécutés ou approuvés.

Critères documentaires satisfaits :

- [x] les trois sous-sprints sont reliés au mandat P1 officiel et aux pages du PDF;
- [x] le périmètre et les écarts par rapport à l’ancien Sprint 0 sont explicités;
- [x] domaines, modes, états, manifestes, six écrans et six commandes sont couverts sans fonctionnalités ajoutées;
- [x] les livrables attendus restent clairement à produire durant P1, sans prétendre qu’ils sont déjà achevés;
- [x] le plan de tests inclut les scénarios officiels et les cibles de preuve, toutes marquées non exécutées;
- [x] l’environnement local est traité comme recommandation à décider, tenant compte du rapport PC et de ses limites;
- [x] le backlog P1 est défini comme futur livrable et rattaché aux exigences/critères;
- [x] les dépendances, questions ouvertes, risques et rôles non confirmés sont visibles;
- [x] aucun code, installation, test produit, téléchargement, accès externe ou déploiement n’a été effectué;
- [x] Sprint 0–6 sont `VALIDATED_BY_USER` comme documentation; l’utilisateur a autorisé Sprint 7 documentaire seulement, prêt pour revue (`READY_FOR_USER_REVIEW`) et hors P1–P6; cela ne crée pas P7. P1–P6 produit ne sont pas attestées, P5 reste bloquée par P4 et P6 par P5. Aucune validation documentaire n’autorise une action produit. Après revue de Sprint 7, attendre les corrections ou instructions avant tout autre sprint documentaire.

**QA documentaire de ce cycle** porte uniquement sur les liens, tableaux, cohérence, statuts et empreintes des documents suivis. Elle ne valide ni l’application, ni la compatibilité des dépendances, ni le PC.

## 8. Validation de Sprint 0 et portes documentaires courantes

**Décisions utilisateur cumulatives :** l’instruction initiale du 3 novembre 2026 — « tu as mon feu vert et ma validation, passons à la documentation du sprint 1 » — a ouvert Sprint 1 documentaire. L’utilisateur a ensuite validé Sprint 1–5 comme documentation et autorisé Sprint 6 documentaire. Dans sa décision la plus récente, il a validé Sprint 6 comme documentation et autorisé Sprint 7 documentaire seulement. État courant : Sprint 0–6 `VALIDATED_BY_USER`; Sprint 7 complémentaire `READY_FOR_USER_REVIEW`, hors P1–P6 et sans P7. P1–P6 produit ne sont pas attestées; aucune validation documentaire n’autorise une action produit.

Sprint 1 prépare documentairement P2; Sprint 2 prépare documentairement P3; Sprint 3 prépare documentairement P4; Sprint 4 prépare documentairement P5; Sprint 5 prépare documentairement P6, selon le PDF v3.0. Les dossiers ne renomment pas les phases, ne modifient pas leurs durées et ne lèvent pas les dépendances P2→P1, P3→P2, P4→P3, P5→P4 ou P6→P5. P2/P3/P4/P5 produit ne sont pas attestées comme réalisées; P5 reste bloquée par P4 et P6 par P5.

**Suite documentaire :** l’utilisateur a validé Sprint 6 documentaire et autorisé Sprint 7 documentaire seulement. Après présentation du paquet Sprint 7, attendre corrections ou instructions avant tout sprint documentaire ultérieur. **Portes produit toujours fermées :** réalisation des livrables P1–P6, code, installation, test produit, téléchargement, accès aux données/modèles, service, compte, dépense, transfert, pipeline, monitoring, démonstration ou déploiement — chacun exige une autorisation distincte.

## 9. Prompt de lancement documentaire du Sprint 0 (trace du cycle précédent)

> **Statut :** le prompt ci-dessous décrit l’instruction initiale du cycle Sprint 0; sa porte d’arrêt est depuis satisfaite par les validations documentaires Sprint 0–6. L’utilisateur a validé Sprint 6 documentaire et autorisé Sprint 7 documentaire seulement; le paquet Sprint 7 est prêt pour revue. Les phases officielles et toutes les interdictions produit restent inchangées.
>
> Tu travailles uniquement sur la documentation du Sprint 0 pour EM MLOps Deploy. Consulte d’abord le PDF officiel v3.0 dans `Documentation/CAHIER_DES_CHARGES_OFFICIEL_EM_MLOPS_DEPLOY.pdf`; il prévaut. Pour la numérotation documentaire demandée par l’utilisateur, Sprint 0 couvre le cadrage/conception de P1 et se décompose en Sprint 0-01, Sprint 0-02 et Sprint 0-03. Le PDF conserve l’identifiant officiel P1 et sa durée indicative de deux semaines; ne les modifie pas.
>
> Prépare les livrables prévus par les trois fiches Sprint 0 sans prétendre qu’ils ont déjà été approuvés. Réutilise l’ancien `ROADMAP/SPRINT_0_CADRAGE_ET_DECISIONS.md` uniquement comme source historique; trace tout élément retenu au PDF. Ne traite pas R15/R16, les décisions Q-072–Q-075 ou les estimations historiques comme la baseline active. Préserve le garde-fou `RAW_CODE_ONLY` et n’ouvre/lis/hash/parse aucun artefact R5 non-Markdown.
>
> Ne modifie pas le PDF et n’écris aucun code applicatif. N’installe rien, ne lance aucun test produit, ne télécharge aucun modèle/dataset, ne crée aucun compte/service/dépôt, ne déploie rien. Les tests du PDF sont à planifier, pas à exécuter. Ne relance pas l’ancien script PowerShell. Ne crée aucune pull request, ne pousse ni ne fusionne de changements.
>
> À la fin, présente le dossier maître et les trois sous-sprints, les inconnues, les critères remplis/non remplis et la QA documentaire réellement exécutée. Arrête-toi et attends le feu vert explicite de l’utilisateur avant de produire Sprint 1. L’approbation ne vaut pas autorisation d’implémentation.
