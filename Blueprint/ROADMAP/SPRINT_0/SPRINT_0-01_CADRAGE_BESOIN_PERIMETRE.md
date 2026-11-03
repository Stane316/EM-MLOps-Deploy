# Sprint 0-01 — Cadrage, besoin, périmètre et traçabilité

**Place :** Sprint 0 → premier sous-sprint documentaire  
**Rattachement officiel :** P1 — Cadrage et conception (PDF v3.0, p. 14)  
**État :** fiche validée par l’utilisateur le 3 novembre 2026; exécution de P1 et production des livrables métier non commencées.  
**Dépend de :** PDF officiel v3.0 et présence des documents actifs de cadrage.  
**Bloque ensuite :** Sprint 0-02 si le périmètre ou la terminologie de base restent contradictoires.

## 1. But et résultat

Établir une baseline de cadrage courte, traçable et subordonnée au PDF avant de détailler les domaines, interfaces, états, manifestes et maquettes. Ce sous-sprint regroupe de façon explicite les éléments compatibles des anciens S0.1 (besoin/valeur), S0.2 (périmètre) et S0.3 (disposition des exigences), mais les recale sur le PDF officiel v3.0. Il ne reconduit pas les anciennes décisions et n’importe pas la matrice R15 comme baseline.

### Résultat documentaire attendu lors de l’exécution

- une fiche `P1 — objectif, portée, contraintes, exclusions et inconnues`;
- une matrice `exigence du PDF → page/table → sous-sprint → livrable futur → critère/preuve`;
- un relevé des différences entre le PDF v3.0 et les documents historiques utilisés comme contexte;
- une liste de décisions ou questions réellement nécessaires à P1, chacune avec source et effet;
- une décision de passage documentaire vers Sprint 0-02, ou un statut `BLOCKED/REWORK` motivé.

Ce sont des sorties à produire pendant le sous-sprint; la présente fiche décrit leur méthode et leurs critères, elle ne tient pas lieu de validation métier.

## 2. Sources à lire et hiérarchie

### Sources actives indispensables

1. `Documentation/CAHIER_DES_CHARGES_OFFICIEL_EM_MLOPS_DEPLOY.pdf` — notamment pp. 8–9, 14–16.
2. `Documentation/00-REFERENCE-OFFICIELLE-CAHIER-DES-CHARGES.md` — priorité et règles de conservation.
3. `Documentation/01-REFERENTIEL-GLOBAL-EM-MLOPS-DEPLOY.md` et `02-INVENTAIRE-PHASES-ET-SOURCES.md` — synthèses utiles, jamais substitutives au PDF.
4. `Documentation/03-DECISIONS-QUESTIONS-RISQUES.md`, `04-ETAT-INITIAL-ENVIRONNEMENT.md` et le mémo technique préparatoire — points de contexte, risques et rapport PC avec leurs limites.

### Sources historiques à comparer, sans les promouvoir

- `ROADMAP/SPRINT_0_CADRAGE_ET_DECISIONS.md`;
- `ROADMAPS_ET_AUDIT/ROADMAP_EM_MLOPS_DEPLOY.md`;
- livrables historiques R12–R16, dont UX, tests, exigences candidates et décisionnel;
- `ROADMAP/PHASE_P1_CADRAGE_ET_CONCEPTION.md`, brouillon de cadrage de phase remplacé comme entrée active par le dossier Sprint 0 courant.

### Règle de disposition

Pour chaque idée conservée d’une source historique, écrire : source d’origine, concordance exacte avec le PDF ou caractère de recommandation, statut `CONSERVER / ADAPTER / DIFFÉRER / ÉCARTER / À DÉCIDER`, et motif. Ne pas copier un score, une exigence R15, une durée, un choix C1/C0 ou une recommandation d’architecture dans le backlog actif comme s’il s’agissait d’une décision du Directeur.

## 3. Travail détaillé de l’agent

### Tâche 01 — Fixer la baseline et les termes

- Relever la version et les pages du PDF consultées.
- Confirmer les termes du projet, le rôle de P1 et la durée officielle de deux semaines.
- Noter que « Sprint 0 » est la structure documentaire demandée; le PDF continue d’appeler la phase officielle `P1 — Cadrage et conception`.
- Séparer le besoin fonctionnel, les livrables officiels et les activités qui relèvent de P2–P6.
- Ne pas fabriquer une date de début, une validation du Directeur ou une nouvelle durée.

**Contrôle :** aucun document de travail plus ancien n’est présenté comme supérieur au PDF.

### Tâche 02 — Extraire les exigences de conception P1

Créer une liste de travail fondée sur P1 p. 14 :

| Attente officielle | Source PDF | Couverture prévue |
|---|---|---|
| Spécifier les domaines | p. 14; parcours et termes des pp. 8–9 et 5–7 selon l’objet concerné | Sprint 0-02, domaines et contrats logiques. |
| Spécifier les écrans | pp. 8–9, tableau des six écrans | Sprint 0-02, matrice écran/état/donnée et maquettes. |
| Spécifier la CLI | p. 9, liste des six commandes | Sprint 0-02, contrat commande/entrée/prérequis/sortie. |
| Spécifier modes et états | p. 8, section 4.4 | Sprint 0-02, définitions, séparation et transitions à confirmer. |
| Spécifier les manifestes | p. 14; commandes et références des pp. 8–9 et exigences de traçabilité | Sprint 0-02; types et champs seulement s’ils sont tracés au PDF. |
| Établir le plan de tests | pp. 15–16, critères d’acceptation | Sprint 0-03; matrice cas/oracle/preuve, sans exécution. |
| Préparer l’environnement local | pp. 9 et 14; §4.7 | Sprint 0-03; recommandation et prérequis, aucune installation. |
| Livrer spécification, maquettes, backlog | p. 14 | Créés pendant l’exécution future de P1 après approbation du paquet Sprint 0. |

Si la lecture détaillée du PDF révèle une exigence additionnelle, l’ajouter avec sa page et sa justification; ne pas dériver des exigences des seuls noms de fonctionnalités ou de documents historiques.

### Tâche 03 — Décrire le problème et le périmètre fourni par le PDF

- Résumer le produit comme une plateforme locale MLOps destinée aux parcours cadrés par le cahier, sans élargir le cas d’usage.
- Relier les spécifications initiales au parcours de phishing par URL; distinguer les évolutions réseau/alertes et les phases ultérieures.
- Séparer ce que le PDF affirme, ce qui est un détail de conception à proposer et ce qui reste inconnu.
- Éviter de reformuler les anciennes hypothèses de clients/utilisateurs, les scores R16 ou les 25 exigences R15 comme besoins confirmés.
- Si un élément du PDF paraît ambigu, conserver sa formulation et ouvrir une question précise; ne pas le résoudre en ajoutant une fonctionnalité.

### Tâche 04 — Établir les frontières du Sprint 0

**Inclus :** cadrage et conception P1, telle que définie dans le PDF et décomposée dans Sprint 0-02/0-03.  
**Hors Sprint 0 :** code, installation, test de compatibilité sur la machine, téléchargement/modèle/dataset, entraînement, exécution d’inférence, service réseau, compte ou déploiement.

Les questions de droits/données/modèle ne sont traitées que comme contraintes et critères futurs du contrat ou du plan de tests. Une décision de permissions ou une reprise de C1/C0 issue des anciennes fiches n’est pas supposée nécessaire ni accordée par ce sous-sprint.

### Tâche 05 — Comparer les traces historiques et préparer les décisions

Construire une table d’écarts avec au minimum :

| Source historique | Sujet | Traitement dans le nouveau Sprint 0 |
|---|---|---|
| Ancien Sprint 0 | Besoin, bénéficiaire, périmètre, questions et portes | Conserver la méthode de clarification lorsque pertinente; réécrire les sorties selon P1 et le PDF. |
| Ancien Sprint 0 | 25 exigences R15-REQ et questions Q-072–Q-075 | Garder comme historique; ne pas traiter ces IDs comme baseline active ou comme décisions nouvelles. Repartir de la traçabilité au PDF v3.0. |
| Ancienne roadmap S0–S7 | Estimations de charge et séquencement | Historique uniquement; ne pas substituer les estimations aux durées P1–P6 du PDF. |
| Ancien dossier P1 créé dans cette conversation | P1 conçu comme unique phase à détailler | Conserver comme trace de travail; la nouvelle structure Sprint 0 et ses sous-sprints deviennent l’entrée documentaire active après la correction utilisateur. |
| R12–R14 / R15–R16 | Architecture générique, UX, tests ou exigences candidates | Consulter uniquement pour identifier des éléments réutilisables; revalider chaque élément au PDF avant emploi. |

L’agent ne modifie pas les sources historiques elles-mêmes dans cette tâche; il produit des notes de traçabilité dans les livrables Sprint 0.

## 4. Actions du porteur et décisions humaines

### Actions du porteur/utilisateur

- Confirmer que le format de remise en trois sous-sprints est celui attendu; cette confirmation est déjà demandée par l’instruction actuelle et n’est pas un prérequis à la présente rédaction.
- Revoir la formulation du périmètre, les ambiguïtés et les propositions qui ne sont pas explicites dans le PDF.
- Indiquer si une question de conception est bloquante; un silence reste `OPEN`, pas un accord.
- À la revue finale, approuver/corriger le paquet Sprint 0 avant que l’agent ne prépare Sprint 1.

### Décisions réservées au Directeur / commanditaire

Les besoins internes, critères métier, responsabilités ou arbitrages absents du PDF ne sont pas inventés. Les questions ouvertes doivent préciser quelle décision est requise et pourquoi; ne demander que ce qui change effectivement la conception P1.

## 5. Livrables et critères de sortie de Sprint 0-01

| Livrable futur | Contenu minimum | Vérification |
|---|---|---|
| Note de cadrage P1 | But, périmètre, inclusions/exclusions, phases ultérieures et inconnues. | Chaque élément est attribué à la source, à une proposition ou à une question. |
| Matrice de traçabilité P1 | Attente, page PDF, sous-sprint, livrable futur, test/critère et statut. | Aucun item officiel de P1 n’est omis ou remplacé par un ID historique. |
| Matrice de réconciliation historique | Sujet repris, écart, décision de conservation/adaptation/report et motif. | Aucune contradiction ancienne n’est effacée ni promue silencieusement. |
| Liste des décisions/questions | Question, source, impact, décisionnaire à confirmer, blocant/non bloquant. | Pas de question déjà résolue dans le PDF; pas d’autorisation implicite. |

### Critères d’acceptation

Les critères cochés sont documentaires; le paquet Sprint 0 a été validé par l’utilisateur le 3 novembre 2026. Ils ne signifient pas que les livrables officiels P1 sont réalisés.

- [x] La durée P1 officielle (2 semaines) et l’absence de date de démarrage sont conservées.
- [x] Les tâches et livrables P1 du PDF sont attribués à Sprint 0-01/02/03.
- [x] Les sous-sprints 0-01 à 0-03 ne sont pas présentés comme des phases officielles additionnelles.
- [x] Les anciennes références R15/R16/S0–S7 sont historiées, non adoptées comme baseline.
- [x] Toute recommandation ou inconnue est étiquetée; toute décision validée cite son autorité et sa date.
- [x] Aucun code, test produit, installation, téléchargement ou accès interne n’est lancé.

## 6. Préconditions, risques et point d’arrêt

**Préconditions documentaires :** PDF v3.0 accessible; les synthèses actives et les fichiers historiques cités demeurent en lecture seule.  
**Aucun prérequis produit :** aucun dépôt, package, dataset, modèle, compte, service, API ou poste accessible n’est nécessaire pour rédiger le cadrage.

| Risque | Conséquence | Mesure |
|---|---|---|
| Confondre le numéro Sprint 0 avec un nouvel identifiant officiel | Conflit avec les phases P1–P6 | Maintenir le rapprochement `Sprint 0 ↔ périmètre de P1` explicitement comme organisation documentaire. |
| Réutiliser les anciennes décisions R15/R16 | Baseline non approuvée | Traçabilité au PDF v3.0 ligne par ligne; le contexte ancien ne vaut pas validation. |
| Mélanger le cadrage et l’exécution | Code ou test démarré sans mandat | Séparer les livrables planifiés et les résultats réels; garder chaque action interdite visible. |
| Ajouter des questions métier sans impact | Charge documentaire et décisions artificielles | Questionner uniquement les ambiguïtés qui changent la conception P1. |

**Porte de sortie :** remettre la note, la matrice, les écarts et les questions. Si un élément bloquant empêche de concevoir les interfaces ou les manifestes, le marquer `BLOCKED` et remonter l’effet; ne pas combler par une supposition. Sprint 0-02 ne produit que la conception documentaire autorisée, pas de code.
