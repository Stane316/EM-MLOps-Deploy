# Dossier de phase — P1 Cadrage et conception

**Projet :** EM MLOps Deploy  
**Identifiant officiel :** P1 — Cadrage et conception  
**Durée officielle indicative :** 2 semaines  
**Date de démarrage :** non fixée  
**État de ce dossier :** brouillon de phase antérieur, conservé comme trace de travail; le format de remise actif est désormais [`SPRINT_0/`](SPRINT_0/README.md), préparé pour revue selon la correction de l’utilisateur. L’exécution de P1 n’a pas commencé.  
**Référence prioritaire :** [cahier des charges officiel v3.0](../Documentation/CAHIER_DES_CHARGES_OFFICIEL_EM_MLOPS_DEPLOY.pdf), déclaré approuvé par le Directeur selon l’utilisateur.

> **Note de statut.** Le présent fichier n’est plus le dossier actif à approuver et ne doit pas être utilisé comme porte courante de passage à la suite. Son contenu a été réorganisé et adapté dans `SPRINT_0/` avec trois fiches autonomes; le PDF garde ses phases et identifiants officiels. Aucune approbation ni exécution P1 n’est présumée. Ce brouillon ne constitue pas la spécification technique, les maquettes ni le backlog officiels à produire pendant l’exécution future de P1; il n’autorise ni développement, installation, test produit, téléchargement ou déploiement.

## 1. Source, méthode et statut des informations

Le PDF v3.0 est la source de vérité; les pages citées ci-dessous sont celles du fichier PDF. Les synthèses de la PARTIE I et la recherche technique antérieure sont des aides dérivées et ne peuvent ni modifier ni compléter silencieusement le cahier. Les fiches S0–S7 préexistantes sont historiques et ne sont pas converties en P1–P6.

Les étiquettes suivantes sont utilisées dans ce dossier :

- **OFFICIEL** — exigence ou décision explicitement attribuable au PDF v3.0.
- **FAIT RAPPORTÉ** — information provenant du rapport système remis par l’utilisateur; non vérifiée indépendamment sur son PC.
- **RECOMMANDATION** — méthode de travail proposée pour rendre P1 vérifiable; à revoir avec l’utilisateur.
- **À DÉCIDER / INCONNU** — information absente, ambiguë ou non confirmée. Elle doit rester visible; ne pas la transformer en décision.

Aucun nouvel ID n’est ajouté aux registres centraux de décisions, questions ou risques. Les codes `P1-WP01` à `P1-WP08` ci-dessous sont des repères locaux de lots de travail, pas des sprints, des sous-phases officielles ni des engagements de durée.

## 2. Place de P1 dans la roadmap officielle

| Phase officielle | Intitulé | Durée indicative | Dépendance officielle | Rôle dans ce dossier |
|---|---|---:|---|---|
| P1 | Cadrage et conception | 2 semaines | Aucune | Seule phase détaillée dans ce cycle. |
| P2 | Socle applicatif | 4 semaines | P1 | Non détaillée; attente d’approbation explicite de ce dossier. |
| P3 | Simulation et workflows | 3 semaines | P2 | Non détaillée. |
| P4 | Inférence de référence | 2 semaines | P3 | Non détaillée. |
| P5 | Évaluation et entraînement | 4 semaines | P4 | Non détaillée. |
| P6 | Extensions et finalisation | 4 semaines | P5 | Non détaillée. |

**Total officiel indicatif : 19 semaines; aucun calendrier de démarrage n’est fixé.** Les lots de travail P1-WP01–WP08 organisent le travail à l’intérieur de P1 sans créer de sous-sprints, sans déplacer une tâche vers une phase ultérieure et sans changer la durée officielle de deux semaines.

### Mandat P1 tiré du PDF

**OFFICIEL — PDF, p. 14 :** spécifier les domaines, écrans, CLI, états et manifestes; établir le plan de tests; préparer l’environnement local.  
**OFFICIEL — PDF, p. 14 :** livrables de phase annoncés : spécification technique, maquettes et backlog.

Les critères d’acceptation ultérieurs du PDF, notamment pp. 15–16, servent ici à concevoir le plan de validation. Ils ne sont pas exécutés dans cette mission documentaire.

## 3. Objectif, limites et contexte fonctionnel

### Objectif de P1

Produire une base de conception exploitable par P2 et vérifiable par le commanditaire : contrats du domaine et des manifestes, états et modes, six écrans Web, six commandes CLI officielles, maquettes, backlog ordonné par dépendances et stratégie de tests. Consigner les décisions prises, les propositions et les inconnues dans des catégories distinctes.

### Périmètre produit borné

Le périmètre initial décrit par le PDF est une application locale de MLOps centrée d’abord sur le phishing par URL. Web et CLI doivent partager la même logique métier. P1 prépare les contrats de conception; il ne construit pas l’application et n’élargit pas le cas d’usage.

**Hors périmètre de P1 et non ajoutés au backlog sans fondement officiel :** API publique, crawling ou résolution DNS des URL analysées, requêtes HTTP vers ces URL pour l’inférence, données clients/internes, promotion ou déploiement automatiques, remédiation, infrastructure lourde, MCP, automatisation de navigateur, 3D/motion ou système de connaissances. Aucune fonctionnalité issue du prompt générique n’est importée dans le produit sans exigence du PDF.

### Livrables officiels à produire pendant l’exécution future de P1

1. **Spécification technique** : exigences traçables vers le PDF, domaine, contrats, écrans, CLI, états, manifestes, contraintes locales et décisions ouvertes.
2. **Maquettes** : représentation des six écrans et des états essentiels; elles n’impliquent pas un framework, un outil de design ou une UI codée.
3. **Backlog** : items de travail découpés, dépendances, critères d’acceptation et liens vers les exigences/tests; pas d’estimation horaire ou de durée par sous-sprint ajoutée sans décision.

Ces trois livrables ne sont pas produits par le présent dossier de roadmap. Les anciens livrables R12–R14/R13 peuvent être consultés comme matière historique, mais chaque élément réutilisé devra être rapproché du PDF; rien n’est approuvé par simple antériorité.

## 4. Lots de travail P1

Les lots ci-dessous sont une décomposition interne recommandée. L’agent peut préparer les documents et matrices dans les limites autorisées; les choix qui relèvent du Directeur/commanditaire restent soumis à sa validation. La séquence ne fixe pas de calendrier au-delà des deux semaines officielles.

### P1-WP01 — Baseline et traçabilité des exigences

- **But :** établir une liste exhaustive des exigences P1 et des critères du PDF qui affectent la conception.
- **Travail de l’agent :** relire les pages concernées du PDF; construire une matrice exigence → page/section → conception concernée → livrable → preuve future; examiner les synthèses et livrables historiques pertinents (notamment R12–R14) en signalant les écarts et leur provenance.
- **Travail de l’utilisateur/commanditaire :** confirmer les ambiguïtés fonctionnelles qui ne peuvent pas être tranchées par le PDF; approuver les décisions proposées.
- **Résultat attendu :** matrice de traçabilité sans exigence ajoutée par analogie et registre visible des inconnues.
- **Critère vérifiable :** chaque élément de conception de P1 renvoie au PDF ou porte explicitement le statut « recommandation » / « à décider »; aucun document ancien ne supplante le PDF.
- **Prérequis / limites :** PDF officiel v3.0; aucune lecture d’artefact R5 non-Markdown.

### P1-WP02 — Domaines et contrats de données

- **But :** définir les concepts et frontières nécessaires aux parcours du PDF sans transformer les noms de concept en schéma physique prématuré.
- **Travail de l’agent :** décrire les concepts candidats suggérés par les écrans/commandes officiels (catalogue, dataset, modèle, scénario, exécution/run, évaluation, revue, rapport); expliciter identifiants, versionnement, références, champs obligatoires/facultatifs, invariants, erreurs et provenance uniquement lorsqu’ils sont fondés sur le PDF. Séparer modèle de domaine logique et choix de base de données.
- **Travail de l’utilisateur/commanditaire :** arbitrer les champs ou règles métier que le PDF ne précise pas; confirmer le vocabulaire destiné aux utilisateurs.
- **Résultat attendu :** glossaire et contrats logiques traçables, avec liste des questions ouvertes; aucune table SQL ou classe applicative créée.
- **Critère vérifiable :** aucune propriété métier non justifiée n’est présentée comme officielle; toute proposition est étiquetée et révisable.

### P1-WP03 — Modes, états, transitions et manifestes

- **But :** rendre explicites les modes d’exécution, les états et les conditions de validité des références.
- **Travail de l’agent :** établir les définitions, transitions permises/interdites, événements déclencheurs, conditions de blocage, combinaison mode/état et distinction entre statut technique d’un run et état d’une mesure. Spécifier la structure logique des manifestes, les champs, versions de schéma, règles de validation et messages d’erreur en les reliant aux besoins du PDF.
- **Travail de l’utilisateur/commanditaire :** confirmer les sémantiques manquantes; accepter les décisions de vocabulaire ou de transition qui ne sont pas explicitement prescrites.
- **Résultat attendu :** tableaux d’états et contrats de manifestes documentaires, non des fichiers de manifeste exécutables.
- **Critère vérifiable :** `ZÉRO OBSERVÉ` reste distinct d’absence de mesure; un run complet ne peut pas être présenté comme tel sans références obligatoires; toute transition non définie est marquée « à décider ».

**Éléments officiels à préserver :**

- Modes : `SIMULATION`, `INFÉRENCE DE RÉFÉRENCE`, `ÉVALUATION`, `RÉEL NON-PRODUCTION`, `PRODUCTION`.
- États d’exécution : `NON EXÉCUTÉ`, `BLOQUÉ`, `SIMULÉ`, `EN COURS`, `RÉUSSI TECHNIQUEMENT`, `ÉCHEC TECHNIQUE`, `À REVOIR`.
- États de mesure : `AUCUNE DONNÉE`, `INCONNU`, `PÉRIMÉ`, `ERREUR DE MESURE`, `ZÉRO OBSERVÉ`.

P1 doit documenter le sens de chaque état dans le contexte du PDF; ces états ne doivent pas être fusionnés en une seule énumération ni interprétés comme preuve d’une performance de modèle.

### P1-WP04 — Écrans Web et maquettes

- **But :** préparer les maquettes des écrans explicitement listés par le PDF.
- **Écrans officiels à couvrir, sans en ajouter :** vue d’ensemble; catalogue; runs/exécutions; évaluation; revue; rapports.
- **Travail de l’agent :** pour chaque écran, indiquer utilisateur/cas, données nécessaires, état vide, chargement/erreur/blocage/réussite pertinents, action possible et renvoi aux règles partagées avec la CLI. Produire des maquettes basse fidélité (ex. schémas Markdown/SVG locaux) en distinguant les états, sans créer d’UI réelle ni dépendre d’un service externe.
- **Travail de l’utilisateur/commanditaire :** revoir la terminologie, l’ordre de l’information et les maquettes; fournir les retours ou valider les limites de périmètre.
- **Résultat attendu :** maquettes des six écrans et matrice écran → action → état → donnée → exigence.
- **Critère vérifiable :** six écrans, tous reliés à un besoin officiel; aucune action de promotion/déploiement automatique; erreurs et états ne reposent pas uniquement sur la couleur.

Les détails de navigation, rôles, composants visuels et règles d’accessibilité qui ne sont pas explicitement prescrits seront marqués comme recommandations à confirmer, pas comme décisions officielles.

### P1-WP05 — Contrat CLI et parité métier

- **But :** spécifier les commandes officielles et leurs contrats d’entrée/sortie, en maintenant la même logique métier que le Web.
- **Commandes exactes à couvrir :**

```text
emmlops catalog list
emmlops dataset validate <manifest>
emmlops simulation run --scenario <scenario-id>
emmlops run show <run-id>
emmlops report export <run-id> --format md|json
emmlops model inspect <model-version>
```

- **Travail de l’agent :** décrire pour chaque commande l’intention, paramètres déjà présents dans le PDF, préconditions, résultat métier, erreurs/blocages et format de sortie attendu. Documenter la parité avec l’action Web correspondante. Les codes de sortie, options ou sous-commandes supplémentaires restent des décisions de conception; ne pas en inventer.
- **Travail de l’utilisateur/commanditaire :** revoir les conventions de sortie et arbitrer les détails non spécifiés qui affectent l’usage.
- **Résultat attendu :** contrat CLI lisible et matrice de parité Web/CLI; aucune CLI écrite ou lancée.
- **Critère vérifiable :** les six commandes sont présentes sans changement silencieux de nom/syntaxe; aucune commande supplémentaire ne devient officielle sans approbation.

### P1-WP06 — Stratégie et plan de tests

- **But :** définir comment les critères du PDF seront vérifiés ultérieurement et quelles preuves permettront de conclure.
- **Travail de l’agent :** produire une matrice critère → cas → niveau de test → fixture → résultat attendu → preuve; distinguer tests documentaires, unitaires, contrat/parité, intégration, scénarios d’acceptation et contrôles hors-ligne; prévoir des fixtures synthétiques pour le chemin de simulation et ne pas utiliser de données internes.
- **Travail de l’utilisateur/commanditaire :** confirmer les critères de réception, l’environnement cible, le signataire et les restrictions de données lorsque requis.
- **Résultat attendu :** plan de tests reproductible sur le papier, avec critères non exécutés explicitement marqués `NOT RUN`.
- **Critère vérifiable :** tous les scénarios d’acceptation officiels cités ci-dessous sont couverts par un cas et une preuve définis; aucune sortie n’est inventée comme résultat de test.

**Scénarios à planifier depuis le PDF, notamment pp. 15–16 :** état vide; simulation réussie; référence obligatoire absente; données non conformes; cohérence/parité Web–CLI; revue humaine sans auto-promotion; fonctionnement local/hors-ligne. Définir aussi la validation de JSON, le blocage d’un run complet incomplet et la répétabilité déterministe de la simulation.

**Cibles ultérieures du PDF à refléter dans la matrice, et non des résultats obtenus :** zéro divergence de rapport; 100 % des références obligatoires présentes; simulation déterministe identique sur 10/10 répétitions; JSON valide; aucun run complet sans références; aucune requête DNS/HTTP pour l’inférence hors ligne. La preuve exacte, les tolérances et le niveau de test doivent être établis dans le plan avant l’implémentation.

### P1-WP07 — Préparation documentaire de l’environnement local

- **But :** recommander une configuration locale reproductible et adaptée au poste réellement rapporté, sans l’installer dans ce cycle.
- **Travail de l’agent :** synthétiser le rapport Windows reçu; distinguer le PC utilisateur du Linux de l’agent; mettre en regard Python détecté et versions candidates des dépendances; proposer une version/runtime cible et un plan d’environnement isolé, d’espace disque et de validation; lister exactement les confirmations nécessaires.
- **Travail de l’utilisateur/commanditaire :** confirmer la disponibilité du PC, la politique d’installation et l’éventuel espace/disque externe; exécuter seulement une commande de diagnostic exacte fournie après validation, si une décision l’exige.
- **Résultat attendu :** fiche de préparation locale et recommandation de compatibilité, avec actions d’installation explicitement différées jusqu’à une autorisation distincte.
- **Critère vérifiable :** la proposition prend en compte les données rapportées ci-dessous et ne prétend pas à une résolution réelle des dépendances; les versions alternatives Python 3.11/3.14 et leurs conséquences sont explicitées.

### P1-WP08 — Backlog, revue et porte de sortie P1

- **But :** réunir les travaux de conception dans un backlog consommable par P2, sans détailler P2 dans ce cycle.
- **Travail de l’agent :** créer des items reliés à la matrice du PDF, ordonnés par dépendances, avec description, critères d’acceptation, cas de test associé, statut et responsable (ou « à désigner »); faire une QA documentaire des trois livrables P1.
- **Travail de l’utilisateur/commanditaire :** relire et approuver ou corriger spécification, maquettes et backlog; confirmer explicitement la clôture documentaire de P1 avant qu’un dossier P2 soit préparé.
- **Résultat attendu :** dossier de revue P1 et liste claire des points bloquants/non bloquants.
- **Critère vérifiable :** chaque livrable officiel P1 est présent dans l’exécution future; les inconnues critiques sont résolues ou leur effet sur P2 est déclaré; approbation consignée par l’utilisateur.

## 5. Couverture minimale exigée dans les livrables futurs P1

### 5.1 Domaine et manifestes

La spécification devra permettre à un lecteur de répondre, pour chaque concept issu du PDF : quelle donnée représente-t-il, quelle version est référencée, quel champ est requis, quelle validation s’applique, quel état résulte d’une absence/incohérence, quel écran/commande le lit ou l’écrit, et quel test futur le vérifie. Les structures physiques et les noms de colonnes n’ont pas à être choisis avant que les exigences et les contraintes soient claires.

Pour chaque type de manifeste confirmé par le PDF, documenter au minimum : objectif, type/version de schéma, champs, présence obligatoire, format/type, règles de chemin local, références croisées, validation, messages d’erreur et stratégie de compatibilité. Si le PDF ne détermine pas le ou les types de manifestes, consigner l’ambiguïté au lieu de supposer un type additionnel.

### 5.2 Parcours Web/CLI

Les maquettes et contrats doivent montrer comment les six écrans et six commandes représentent les mêmes entités, préconditions et états. Le plan de parité précisera ce qui doit être identique (résultat métier, référence de run, mesures, contenu exporté) et ce qui peut différer (présentation, interaction), sous réserve des critères exacts du PDF. Aucun contrôle qui lancerait une promotion, un déploiement ou une remédiation ne sera ajouté.

### 5.3 Références, mesures et rapports

Le rapport devra distinguer faits, mesures, références manquantes, erreurs et valeurs réellement observées; une donnée manquante ne devient jamais zéro. Définir le contrat JSON à valider, la cohérence Markdown/JSON, l’identification des versions et les conditions de complétude d’un run. Les règles précises encore absentes du PDF sont à confirmer et ne peuvent être présentées comme décidées.

## 6. État initial et préparation de l’environnement

### 6.1 Faits rapportés du PC utilisateur

Le rapport `EM_MLOPS_DIAGNOSTIC_20261103_111832.json` a été remis par l’utilisateur le 3 novembre 2026. Il n’est pas copié dans le projet. Les éléments ci-dessous sont un résumé, pas un audit indépendant du poste.

| Élément | Valeur rapportée | Confiance/limite |
|---|---|---|
| Système | Windows 11 Professionnel, affichage 26H2, version/build `10.0.26300` / `26300`, 64 bits | Déclaré par le rapport; canal exact (Retail/Insider/Release Preview) non établi. |
| Matériel | HP ProBook 450 G5; Intel Core i5-8250U, 4 cœurs / 8 processeurs logiques; Intel UHD Graphics 620 | Déclaré par la collecte Windows, non mesuré indépendamment. |
| Mémoire | 23,86 GiB total; 3,11 GiB disponibles au moment de la collecte | La disponibilité est instantanée et ne représente pas une mesure au repos. |
| Volume signalé | `C:` NTFS fixe/local, 237,62 GiB au total, 17,5 GiB libres | Aucun volume externe n’apparaît dans le rapport; aucune capacité externe ne peut être supposée. |
| Python | `py` disponible; l’inventaire liste un Python 3.11 et un CPython 3.11.15 fourni par uv | Les sondes standard des interpréteurs sont déclarées indisponibles; versions/architectures ne sont donc pas entièrement vérifiées. Aucun paquet n’a été inventorié. |
| Outils locaux | PowerShell 5.1 64 bits; Git for Windows 2.53.0; VS Code 1.143.1 x64 | Présence rapportée seulement; cela ne prouve ni dépôt, ni configuration, ni autorisations. |
| Vie privée / portée | Nom de machine, compte utilisateur, numéro de série, secrets, inventaire de paquets, dépôt/config Git non collectés | Déclaré dans le rapport. Le JSON brut reste hors du dossier Blueprint. |

Le rapport contient du texte français présentant des caractères mal encodés; ses sondes Python signalent des limitations. La validité de certaines valeurs localisées et la cause technique de ces limites n’ont pas été établies. Ne pas relancer l’ancienne version du script Windows; toute nouvelle procédure devra être revue, strictement en lecture seule, et être remise avec commande exacte, emplacement d’exécution et portée.

### 6.2 Conséquence pour le choix Python

La recherche technique antérieure proposait CPython 3.14.10 pour la pile candidate, mais le rapport de la machine liste Python 3.11/3.11.15 et ne confirme pas que 3.14 est installé. Ce choix reste **à décider**, pas adopté.

- **Option à comparer A :** CPython 3.14 x64; correspond aux versions candidates de NumPy 2.5.4 et SciPy 1.18.1 étudiées dans le mémo technique. Elle nécessiterait une installation si absente — interdite sans autorisation distincte.
- **Option à comparer B :** conserver un Python 3.11 compatible et retenir des versions de paquets prenant effectivement en charge 3.11 (la recherche antérieure a relevé NumPy 2.4.6 et SciPy 1.17.0 pour ce scénario). La compatibilité de l’ensemble complet n’a pas été résolue ni testée.
- Dans les deux cas : ne pas remplacer le Python global, ne pas installer de paquet, ne pas créer de `.venv` et ne pas télécharger de dépendance pendant cette remise documentaire. La décision de version, l’isolation et le chemin des données doivent être consignés avant tout travail produit autorisé.

Les 17,5 GiB libres et les 3,11 GiB de RAM disponibles à l’instant du relevé justifient de vérifier l’espace et la mémoire avant toute installation/expérience future; ils ne constituent ni un refus de faisabilité ni une garantie de performance. Le chemin d’inférence officiel est CPU; aucun GPU n’est requis par le plan de référence. Le Linux x86_64/Python 3.13.16 de l’agent est un environnement distinct et ne valide pas le poste Windows.

### 6.3 Préparation prévue et actions interdites dans ce cycle

La fiche de préparation P1 devra spécifier l’interpréteur cible et son architecture, l’environnement isolé, les versions candidates avec compatibilité, les répertoires locaux, l’espace requis connu/inconnu, les étapes de validation et les options de retour arrière. Les commandes d’installation ne seront remises ou exécutées qu’après validation des versions et autorisation explicite. À ce stade, aucune installation, création d’environnement, résolution de dépendances, commande Windows ou vérification de compatibilité n’est lancée.

## 7. Responsabilités, prérequis et décisions à obtenir

### Agent — autorisé par le présent travail documentaire

- Préparer le présent dossier P1, des matrices de traçabilité et des schémas de maquettes documentaires après approbation du plan.
- Consulter les documents du projet pertinents, avec priorité au PDF officiel; conserver l’historique et ne pas modifier le PDF.
- Effectuer uniquement une QA des documents eux-mêmes (liens locaux, structure des tableaux, empreintes des documents suivis), sans test produit.
- Présenter les inconnues avec leur provenance et proposer des options sans les convertir en décisions.

### Agent — non autorisé dans cette mission

- Écrire ou modifier du code applicatif, installer une stack, exécuter des tests produit, lancer un service ou télécharger des données/modèles.
- Exécuter une commande sur le PC de l’utilisateur, relancer l’ancien script, créer un dépôt Git, modifier une configuration, créer un compte/service, déployer, publier ou transmettre des fichiers.
- Créer une pull request, pousser vers une branche principale, fusionner, rebaser ou écraser des changements. Aucun dépôt Git n’a été détecté dans le workspace audité; branche et remote ne sont pas établis.
- Ouvrir, lire, hasher ou parser les artefacts R5 non-Markdown. Cette restriction ne s’étend pas au PDF officiel ou au rapport de diagnostic Windows déjà fourni, qui sont des périmètres distincts.

### Utilisateur / Directeur / responsables à désigner

- Examiner et approuver ou corriger le dossier P1, puis, au moment de l’exécution future de P1, les livrables de spécification, maquettes et backlog.
- Répondre aux ambiguïtés métier ou autoriser les commandes/installations éventuelles dans un mandat distinct et borné.
- Désigner les responsables internes lorsqu’un rôle est requis; ne pas attribuer de nom, accès ou compétence sans confirmation.

### Configuration externe et accès

P1 ne requiert aucun compte, secret, API externe, domaine, DNS, service cloud, base distante ou endpoint public. Les pages publiques du mémo technique servent uniquement à documenter des compatibilités candidates; elles ne sont pas des intégrations du produit. Aucun dépôt Git local n’a été détecté dans le workspace agent; le Git présent sur le PC est seulement rapporté par l’utilisateur et ne prouve ni dépôt, ni remote, ni droits. Ne créer aucun dépôt, branche, compte, workflow CI ou service dans ce cycle. Le fournisseur CI éventuellement nécessaire plus tard reste à identifier conformément au cahier officiel.

### Prérequis et dépendances

- **Dépendance officielle de P1 :** aucune phase précédente.
- **Entrées indispensables :** PDF officiel v3.0; synthèses dérivées PARTIE I; mémo de recherche technique pour la compatibilité à titre d’information; rapport PC fourni par l’utilisateur avec ses limites.
- **Porte de P2 :** approbation explicite des livrables de P1 et des points bloquants. Le présent plan ne suffit pas à lui seul à clôturer P1.
- **Porte d’implémentation :** autorisation distincte pour toute écriture de code, installation ou test produit. L’approbation du présent dossier ou de la documentation P1 ne vaut pas ce GO.

## 8. Risques et points de vigilance P1

| Risque / inconnue | Effet possible | Réponse prévue dans P1 | Statut |
|---|---|---|---|
| Ambiguïté sur champs, références ou types de manifestes | Contrats incomplets ou hypothèses présentées comme exigences | Tracer au PDF; faire confirmer les champs non prescrits; bloquer toute hypothèse cachée. | Ouvert jusqu’à revue. |
| Sémantique des états et des mesures confondue | Un blocage, une erreur ou une mesure absente serait mal rapporté | Table d’états/transitions et cas d’acceptation dédiés; préserver `AUCUNE DONNÉE` vs `ZÉRO OBSERVÉ`. | Règle de conception obligatoire. |
| Divergence logique entre Web et CLI | Résultats ou rapports contradictoires | Contrat métier partagé et tests de parité prévus avant code. | Cible du PDF, non testée. |
| Mémoire disponible faible au moment du rapport; espace disque limité | Installation/validation locale interrompue ou manque d’espace | Confirmer l’état courant et établir le budget d’espace avant une installation future; ne pas supposer un disque externe. | Fait rapporté, à revalider si nécessaire. |
| Python 3.11 rapporté vs pile candidate Python 3.14 | Résolution de versions incompatible ou réinstallation non prévue | Comparaison sourcée des options et décision explicite avant l’implémentation. | Ouvert; aucun runtime choisi. |
| Rapport Windows partiellement limité et caractères mal encodés | Version exacte du Python, canal Windows ou diagnostics incomplets | Conserver les limites; demander une nouvelle collecte seulement si une décision en dépend, avec procédure revue et exacte. | Analyse indépendante non faite. |
| Réutilisation d’anciens S0–S7 ou documents R12–R14 comme baseline | Dérive de périmètre et conflit avec le PDF | Marquer leur statut historique; réutiliser seulement après traçabilité au PDF. | Garde-fou actif. |
| Validation/installation implicite par approbation du plan | Modification du PC ou code sans mandat | Séparer les portes : approbation du dossier, approbation des livrables P1 et autorisation d’implémentation sont distinctes. | Garde-fou actif. |

## 9. Critères de sortie de P1 (à vérifier lors de son exécution future)

P1 pourra être proposé à la clôture documentaire seulement si les éléments suivants sont disponibles et revus :

- [ ] Spécification technique reliée au PDF officiel; écarts et inconnues explicitement catégorisés.
- [ ] Contrats de domaine et de manifestes établis ou points non tranchés bloquant clairement consignés.
- [ ] Modes, états et transitions décrits sans confondre l’état d’exécution et celui d’une mesure.
- [ ] Maquettes des six écrans officiels, avec au minimum les scénarios vide, blocage/erreur et revue applicables.
- [ ] Contrats des six commandes CLI exactes; aucune extension non approuvée; parité Web/CLI définie.
- [ ] Plan de tests couvrant les critères d’acceptation du PDF, les données synthétiques et les preuves attendues; tous les tests produit restent `NOT RUN` tant qu’une autorisation distincte ne les permet pas.
- [ ] Fiche de préparation locale prenant en compte le rapport PC, les versions Python possibles, la mémoire et le stockage; choix et actions non décidés clairement signalés.
- [ ] Backlog découpé en items dépendants, chacun relié à une exigence et à un critère vérifiable; aucun sous-sprint officiel ou changement de la durée P1 créé.
- [ ] Revue/approbation explicite du commanditaire consignée; les sujets bloquants pour P2 sont nommés.
- [ ] Aucune implémentation, installation, exécution de test, collecte supplémentaire, téléchargement, publication ou déploiement n’a été présenté comme réalisé.

**Clôture = revue des livrables P1, pas mise en production ni approbation automatique d’une solution technique.** Une approbation de ce présent dossier autorise seulement l’étape documentaire qui sera explicitement décidée ensuite; elle ne vaut pas acceptation des livrables futurs, et encore moins autorisation de coder.

## 10. Prompt autonome de lancement de P1

> **Contexte et source prioritaire**  
> Tu travailles sur EM MLOps Deploy. Avant toute analyse, consulte le PDF officiel v3.0 dans `Documentation/CAHIER_DES_CHARGES_OFFICIEL_EM_MLOPS_DEPLOY.pdf`; il prévaut sur tous les documents dérivés et historiques. P1 — Cadrage et conception est la première phase de la roadmap officielle, d’une durée indicative de deux semaines, sans date de départ fixée. P2–P6 gardent leurs durées officielles. Les fiches S0–S7 sont historiques et ne sont pas des sous-sprints P1–P6.
>
> **Mandat**  
> Produire, dans le périmètre P1 et uniquement après autorisation de démarrage, la spécification technique, les maquettes des six écrans Web officiels, le contrat des six commandes CLI officielles, les définitions des domaines/états/manifestes, le plan de tests et le backlog P1. Traiter les lots de travail P1-WP01–WP08 comme une organisation interne seulement; ne pas modifier le nom, la durée ou l’ordre des phases officielles. N’ajouter aucune fonctionnalité sans fondement dans le PDF. Chaque proposition, fait, décision et inconnue doit être étiqueté et traçable.
>
> **Sécurité et limites**  
> Ne modifie jamais le PDF officiel. Ne commence pas de développement applicatif, n’installe aucune dépendance, ne crée pas de service ou de compte, ne lance pas de test produit, ne télécharge aucune donnée ou modèle et ne déploie rien sans une instruction distincte et explicite. Les tests et critères ultérieurs doivent être décrits, non présentés comme exécutés. Aucune automatisation de navigateur/MCP, API publique, crawling, DNS/HTTP sur URL analysée, promotion/remédiation automatiques ou infrastructure lourde. Respecte le garde-fou R5 `RAW_CODE_ONLY` : ne lis, n’ouvres, ne hashes et ne parses aucun artefact R5 non-Markdown. Aucune PR, aucun push vers une branche principale, merge, rebase ou écrasement; ne présume pas de dépôt ou de remote.
>
> **Environnement**  
> Utilise le rapport PC utilisateur uniquement comme information rapportée et avec ses limites; ne copie pas le JSON brut dans les documents. Le rapport indique Windows 11 26H2/build 26300, HP ProBook 450 G5, Intel i5-8250U (4 cœurs/8 threads), 23,86 GiB RAM dont 3,11 GiB disponibles au relevé, 17,5 GiB libres sur C:, et Python 3.11/3.11.15 listé avec des sondes incomplètes. Le canal Windows et la compatibilité complète ne sont pas vérifiés. Compare les options Python 3.11 et 3.14 avec le mémo technique, ne choisis pas ni n’installes sans décision/autorisations appropriées. L’agent Linux et le PC Windows ne sont pas le même environnement.
>
> **Tests, preuves et revue**  
> Prépare une matrice exigence → cas → résultat attendu → preuve. Couvre l’état vide, la simulation, l’absence de référence, les données non conformes, la parité Web/CLI, la revue sans auto-promotion et la localité/hors-ligne, ainsi que JSON valide, références obligatoires et déterminisme 10/10 comme cibles du PDF. Aucun résultat de test ne doit être inventé. À la fin, présente les trois livrables P1, les inconnues et les risques, puis arrête-toi pour approbation explicite avant tout dossier P2. L’approbation documentaire n’autorise pas l’implémentation.
>
> **Commandes et procédures**  
> Ne fournis une commande à exécuter par l’utilisateur que si elle est exacte, nécessaire, non destructive, accompagnée de son emplacement d’exécution et de sa portée; n’utilise pas l’ancienne version du script PowerShell. Si une nouvelle procédure est nécessaire, la faire revoir avant transmission.

## 11. Références du projet

- PDF officiel v3.0, notamment pp. 8–9 (écrans, CLI et états), p. 14 (phases, durée et livrables P1), pp. 15–16 (critères d’acceptation) : [copie active](../Documentation/CAHIER_DES_CHARGES_OFFICIEL_EM_MLOPS_DEPLOY.pdf).
- [Référentiel global PARTIE I](../Documentation/01-REFERENTIEL-GLOBAL-EM-MLOPS-DEPLOY.md) — synthèse dérivée, subordonnée au PDF.
- [Inventaire phases et sources](../Documentation/02-INVENTAIRE-PHASES-ET-SOURCES.md) — historique R0–R16 et distinction des phases actives P1–P6.
- [Questions, décisions et risques de cadrage](../Documentation/03-DECISIONS-QUESTIONS-RISQUES.md) — points à réconcilier, non substitutifs aux registres.
- [État initial et complément environnement](../Documentation/04-ETAT-INITIAL-ENVIRONNEMENT.md) — workspace agent et rapport PC reçu, portées distinguées.
- [Recherche technique et recommandations](../Documentation/05-RECHERCHE-TECHNIQUE-ET-RECOMMANDATIONS.md) — sources de compatibilité; recommandations non adoptées et non installées.
- [Registre d’avancement P1–P6](REGISTRE_AVANCEMENT_P1-P6.md) — porte documentaire et état séparé de l’implémentation.

---

**Point d’arrêt de ce cycle :** dossier P1 remis pour revue. Attendre la décision explicite de l’utilisateur; ne pas rédiger P2 et ne pas commencer l’implémentation.