# Sprint 5 — Provenance d’artefact et revue humaine

**Projet :** EM MLOps Deploy  
**Version du document :** 0.1 — rédaction préparatoire  
**Date :** 28 octobre 2026  
**Statut :** proposition documentaire à présenter au Directeur; S5 n’est pas lancé et aucune réalisation produit n’est autorisée par ce document.  
**Référence de séquencement :** roadmap générale S0–S7, Sprint 5 « Provenance d’artefact et revue humaine ».  
**Charge planifiée conservée :** 16–24 h, environ 2–4 semaines à 6–10 h/semaine, hors décisions et délais d’attente. Cette enveloppe n’est ni un engagement ni un coût monétaire.

> **Portée stricte.** Ce dossier planifie S5 et ses sous-sprints S5.1–S5.8. Il ne crée ni registre, dépôt de preuves, interface, code, rapport de run, hash, signature, test produit ou décision d’approbation. Il n’autorise aucune installation, inspection de système interne ou machine, lecture/traitement de données, ouverture de compte, service, achat, transfert, scan, téléchargement/exécution de modèle ou script, publication ou déploiement. Les cas de tests décrits sont futurs, à écrire avant tout code et à exécuter seulement sous mandat distinct; aucun n’est exécuté ici.

## 1. But et résultat attendu de S5

S5 doit préparer une chaîne de provenance qui, **si des runs et artefacts autorisés existent ultérieurement**, relie sans ambiguïté les références d’entrée, le code, la configuration, l’environnement, le run, l’évaluation, les artefacts et la décision du Directeur. La chaîne est destinée à rendre visible ce qui a été réellement utilisé, ce qui manque, ce qui est proposé, ce qui attend une décision et ce qui a été explicitement décidé pour un scope précis.

Le principe de gouvernance est simple : le stagiaire/porteur prépare le dossier et les preuves autorisées; **le Directeur examine et décide**. Aucun tiers ni rôle générique d’approbateur n’est ajouté au projet. Une décision du Directeur reste bornée à la version, au mode, au fichier, à la finalité et au périmètre qu’elle nomme. La revue d’un artefact ou d’un résultat n’autorise pas sa diffusion, son transfert, sa promotion, son utilisation en production ou un nouvel usage de données.

### Résultats visés si une réalisation S5 ultérieure est autorisée

1. Un modèle de dossier de provenance et un rapport de revue versionné, fondés sur les décisions S2 et les références effectivement disponibles.
2. Une chaîne explicite `source/entrée → code → configuration → environnement → run → évaluation → artefact → décision`, où chaque lien peut être présent, manquant, inconnu ou non applicable avec motif.
3. Une procédure de revue humaine qui distingue `PROPOSED`, `REVIEW REQUIRED`, décision du Directeur `APPROVED` dans un scope nommé, `REJECTED`, `DEFERRED` et `BLOCKED`.
4. Un historique documentaire des décisions et des versions, sans prétendre à une immutabilité technique tant qu’un mécanisme approuvé et vérifié n’existe pas.
5. Des règles de minimisation, d’accès, de destination et de rétention des preuves décidées avant toute persistance.
6. Des cas de tests et oracles écrits **avant le code** : dossier incomplet, référence modifiée, approbation liée à une version, rôle stagiaire non habilité à approuver, et impossibilité de déduire une permission depuis un hash, score ou test.
7. Si mandat de réalisation et autorisations de données/test existent séparément : un mécanisme local de consultation ou un rapport de preuve; sinon, S5 reste documentaire et aucune preuve produit n’est créée.
8. Une justification documentée de la séparation des tâches disponible dans le projet : le stagiaire prépare; le Directeur décide. Aucun autre rôle n’est inventé. Si cette division n’est pas suffisante pour l’usage envisagé, la fonction concernée reste bloquée ou hors périmètre.

### Ce qui n’est pas un résultat de S5

- L’existence d’un manifeste ou d’une chaîne complète n’établit pas les droits, la légalité, la qualité, la sécurité, la validité métier ou l’approbation.
- Un hash ou une signature ne prouve que des propriétés limitées de l’objet effectivement traité; aucun hash de fichier R5 non-Markdown n’est calculé ou autorisé.
- Un run R5 historique n’est pas un enregistrement S5 et ne doit pas être réimporté, interprété ou re-hashé.
- `result=-1/1` demeure opaque; aucune classe, métrique métier ou sémantique n’en est déduite.
- Une approbation de démonstration ne vaut pas approbation de production, de transfert ou d’usage différent.
- Aucune ligne R15 candidate ne devient une exigence approuvée du fait de sa présence dans le dossier.

## 2. Dépendances, préconditions et état actuel

### 2.1 Entrées requises

| Entrée / décision | Preuve attendue du Directeur | Règle si absente |
|---|---|---|
| Besoin et périmètre S0 | Décision datée, version et portée exacte. | Pas de workflow de revue définitif; garder les options candidates. |
| Décisions S1 sur stack, format et stockage potentiel | Décision datée sur versions, format, destination éventuelle et exclusions. | Aucun outil, dépôt, format ou emplacement n’est retenu. |
| Contrat et états S2 | Vocabulaire approuvé pour références, run, évaluation, artefact, décision et statuts. | Pas de données de registre ni d’interface construite sur un schéma non décidé. |
| Sortie et mode S3/S4 | Modes et références réellement présents, si une preuve existe. | Ne pas inventer de run, de rapport ou de sortie; C0/C1 restent distincts. |
| Scope exact de revue | Objet, version, usage, mode, critères et décision demandée. | `REVIEW REQUIRED` ou `BLOCKED`; aucune approbation implicite. |
| Destination et politique de preuve | Emplacement, accès, classification/minimisation, conservation et suppression approuvés. | Aucune persistance de donnée ou preuve produit; pas d’archive créée. |
| Règles d’identité et de décision | Le Directeur confirme que seul le Directeur décide; le stagiaire prépare sous sa direction. | Aucun champ d’approbateur générique ni signature présumée. |
| Autorisation de code | Mandat distinct couvrant composants, fichiers, outils et environnement. | Pas de code, installation ou création de dépôt. |
| Autorisation de test R14 | Cas, cible/environnement, données, méthodes, actions, arrêt et preuves permis. | Aucun test produit; statut `BLOCKED`/`NOT RUN` selon le cas. |
| Autorisation liée aux données/artefacts | Permission couvrant l’objet précis et les opérations demandées. | Pas de copie, lecture, transfert, stockage ou calcul d’empreinte. |

### 2.2 État actuel

Les plans S0–S4 disponibles ne constituent pas des approbations de réalisation ou des preuves de runs. Aucun dossier de provenance opérationnel, destination de preuve, format signé, politique de rétention ou mandat S5 n’est établi par cette rédaction. Aucune autorisation de nouvelle manipulation de données ou d’artefacts n’est enregistrée ici. S5 commence donc au statut **`BLOCKED — planification documentaire seulement`**. Une décision future du Directeur n’a d’effet que dans sa portée exacte et ne lève pas les autres portes.

### 2.3 Dépendance aux sprints antérieurs

- **S2** est la source de conception candidate des objets, champs, références et états; son document n’est pas une baseline approuvée.
- **S3** peut fournir des rapports de workflow simulé seulement si les fixtures et l’exécution C0 ont été expressément autorisées; une simulation ne devient pas une provenance de run réel.
- **S4** peut produire un dossier de run futur uniquement sous autorisations distinctes. Aucun résultat S4 n’est supposé exister ou être admissible.
- Les références R6 existantes sont des documents conceptuels; elles ne créent pas un registre actif, un run, un modèle ou une politique de décision.

## 3. Gouvernance et garde-fous

### 3.1 Les deux seuls rôles du projet

| Rôle | Mandat proposé pour S5 | Décisions réservées |
|---|---|---|
| **Directeur d’EM Consulting Bénin** | Bénéficiaire de la solution, référent métier et technique/ML; examine le dossier et décide de la portée, de la revue, de l’approbation, des accès et des preuves. | Accepter/refuser/modifier les critères, décider des données, autoriser les opérations, approuver ou rejeter un artefact/run dans un scope exact, décider du partage et de la suite. |
| **Stagiaire / porteur** | Prépare sous direction le dossier, les références et les rapports documentaires; réalise seulement les tâches explicitement autorisées par le Directeur. | Ne s’auto-autorise pas, ne décide pas des droits/finalités, n’approuve pas un résultat à la place du Directeur et ne signe pas une recette à sa place. |

Aucun rôle de data owner, d’owner/approbateur générique, de reviewer externe, d’IT, de sécurité, d’opérateur tiers ou de testeur indépendant n’est ajouté à l’équipe. Le Directeur est l’autorité de décision du projet; le stagiaire prépare. Si une séparation additionnelle est requise par une règle externe, le Directeur en décide séparément; elle ne crée pas un troisième rôle projet dans cette roadmap.

### 3.2 Règles immuables

- `R5` reste strictement `RAW_CODE_ONLY`; `result=-1/1` reste opaque. Ne pas ouvrir, lire, hasher ou parser les artefacts R5 non-Markdown.
- Aucun nouvel usage du dataset C1 n’est autorisé par une permission R5 antérieure; aucune donnée n’est réutilisée dans ce dossier.
- Aucun test produit R14 n’est documenté comme exécuté; les tests S5 sont des cas futurs à définir avant le code, pas des résultats.
- R15 demeure candidate; R16 demeure une série de recommandations/scores, sans décision approuvée déduite.
- Une décision de revue doit viser la version exacte et l’usage exact; elle ne donne pas une permission générale ou permanente.
- Une référence de source, une licence affichée, un hash, une signature, un score, un tag de système ou un `PASS` technique ne vaut pas une décision humaine du Directeur.
- Aucune donnée brute, ligne d’exemple, secret, token, URL signée, chemin personnel ou identifiant de machine n’est incorporé au rapport par défaut.
- Une preuve ne sera ni enregistrée ni transmise sans destination, accès, conservation et permissions décidés.
- Aucun mécanisme d’immutabilité, d’audit inviolable, de signature électronique ou de séparation technique n’est revendiqué sans conception, permission et preuve propres.
- Aucun rôle ou approbateur n’est inféré depuis une convention d’outil ou une recommandation d’architecture.

## 4. Périmètre de la chaîne de provenance candidate

### 4.1 Éléments à relier si et seulement s’ils existent et sont autorisés

| Élément | Référence candidate | Questions de provenance | Règle de preuve |
|---|---|---|---|
| Source/entrée | Source, version, référence logique et permission | Qui/quelle décision autorise cet usage; finalité et transformations? | Une citation documentaire ne prouve pas les droits. Pas d’accès à un objet non autorisé. |
| Code | Référence de dépôt/export/version, commit si disponible | Quel code a réellement servi au run, et qui a autorisé son usage? | Un code planifié ou un script existant non exécuté n’est pas une preuve de run. |
| Configuration | Référence et version de la configuration réellement appliquée | Quels paramètres ont été retenus et quelle décision permet leur usage? | Ne pas inclure secrets ou paramètres non autorisés; valeurs inconnues restent explicites. |
| Environnement | Runtime, dépendances, OS/classe de ressource si mesurés | Où l’action a-t-elle été faite, avec quelles versions et limites? | Aucune machine ou installation n’est supposée; pas d’identifiant personnel par défaut. |
| Run | Identifiant seulement si une exécution a réellement eu lieu; mode et état | Était-ce une simulation ou un run réel? Quelle permission couvre cette exécution? | Aucun run_id créé pour une intention, un plan ou un test `NOT RUN`. |
| Évaluation | Protocole/version, supports et mesures réelles si autorisés | Quelle méthode, quelles entrées et quel oracle ont été décidés? | Pas de métrique si aucune exécution autorisée ou si mapping/oracle est inconnu. |
| Artefact | Référence logique et version d’une sortie réellement créée | Quelle entrée/run a produit cette sortie; qui autorise sa conservation? | Référencer seulement; pas de payload dans le manifeste; aucun objet fictif. |
| Décision | Décision datée du Directeur et scope | Quelle version, finalité, mode et durée sont couverts? | L’approbation est locale au scope; pas de promotion ou d’usage dérivé automatique. |

### 4.2 Graphe candidat

```text
Source / entrée (référence exacte + permission d’usage)
                 │
                 ├── Code et configuration réellement utilisés
                 ├── Environnement réellement observé
                 │
                 └── Run autorisé (mode + état + date observée)
                             │
                             ├── Évaluation (protocole + mesures réellement obtenues)
                             └── Artefact(s) réellement produit(s), référencés
                                          │
                                          └── Décision du Directeur sur la version et le scope exacts
```

Le graphe reste incomplet si une référence est manquante ou inconnue. Ne pas combler une relation par l’ordre chronologique, le nom d’un fichier ou un score. Un manifeste ou un diagramme de provenance décrit ce qui est déclaré et prouvé dans sa limite; il ne prouve pas à lui seul que la source est correcte, autorisée, complète ou de qualité.

### 4.3 Contrôle de complétude sans faux succès

Le futur dossier peut lister des contrôles — source référencée, code exact, configuration, environnement, run, évaluation, sortie, décision — mais il doit distinguer :

- `PRESENT_AND_REFERENCED` (si la définition est approuvée et qu’une preuve existe);
- `MISSING` (une pièce attendue n’est pas présente);
- `UNKNOWN` (l’état ne peut être établi);
- `NOT_APPLICABLE` (avec une justification décidée);
- `NOT_RUN` / `BLOCKED` pour l’activité correspondante.

Ce vocabulaire est candidat et dépend du contrat S2. La complétude du dossier n’est jamais un `APPROVED`, un `PASS` de produit ou une validation de droits. Un run incomplet ne peut pas être accepté ou présenté comme reproductible.

## 5. Références, versions et intégrité des artefacts

### 5.1 Référence logique et version exacte

Une référence future doit désigner une source ou version déterminée sans révéler un chemin privé. Les champs candidats à faire décider incluent : type d’objet, identifiant logique, version exacte, source de référence, relation parent/enfant, date réellement observée et état d’autorisation. Le format d’identifiant, la stratégie de versionnement, le dépôt et le mécanisme de résolution ne sont pas choisis ici.

Une modification de l’entrée, du code, de la configuration, de l’environnement, du protocole, de l’évaluation ou de l’artefact crée une nouvelle version logique ou un nouveau dossier lié, selon une politique que le Directeur doit décider. La revue précédente ne s’applique pas automatiquement à une nouvelle version ou finalité.

### 5.2 Hash / signature : utilité et limites

Le hash cryptographique ou la signature sont des **options conceptuelles** à discuter; aucune n’est retenue, calculée ou testée dans cette rédaction. Si le Directeur souhaite une empreinte sur un objet ultérieur, le scope devra nommer l’objet exact, la permission, l’algorithme/version, le moment de calcul, le lieu de conservation, l’accès et la finalité.

Un hash peut aider à vérifier l’identité des octets d’un objet déterminé entre deux vérifications; il ne démontre pas l’origine, les droits, la licence, la sûreté, la qualité, la validité du protocole, le résultat d’un run ou l’approbation du Directeur. Une signature n’est pas automatiquement une signature d’autorité organisationnelle ou une garantie d’immutabilité.

**Interdiction maintenue :** aucun hash, taille calculée ou parsing des artefacts R5 non-Markdown n’est fait, recommandé comme contournement, ou requis par les tests S5. Les références et chiffres déjà documentés dans des fichiers Markdown ne donnent pas le droit de rouvrir ces artefacts.

### 5.3 Provenance documentaire vs preuve opérationnelle

| Type d’élément | Exemple de statut | Ce qu’il permet d’affirmer | Ce qu’il ne permet pas d’affirmer |
|---|---|---|---|
| Référence documentaire | Une page ou un document existe, date/version connue. | Une information a été documentée dans cette source, à une date. | Que la donnée a été utilisée, que le droit existe ou que l’affirmation a été testée. |
| Référence de run | Identifiant et versions d’une exécution réellement autorisée. | Une chaîne d’éléments liés selon les preuves consignées. | Que le résultat est valide, sûr, utile ou généralisable. |
| Empreinte/hash | Empreinte calculée avec autorisation sur un objet défini. | Identité d’octets dans la comparaison et la portée décrites. | Provenance, droits, qualité, absence de risque, approbation ou équivalence sémantique. |
| Décision humaine | Décision datée du Directeur sur version/scope. | La décision qui a été prise dans ce périmètre. | Une approbation de version, finalité, mode ou production non mentionnés. |

## 6. Revue humaine et décision du Directeur

### 6.1 Cycle de revue proposé

1. **Préparation** — le stagiaire assemble les références et le rapport dans les limites autorisées, sans décider de l’acceptation.
2. **Soumission** — le dossier identifie l’objet, les versions, le mode, le scope demandé, les critères, les pièces manquantes et les limites.
3. **Examen** — le Directeur vérifie la traçabilité et décide si les informations sont suffisantes pour son arbitrage; un score ou statut technique ne prend pas sa place.
4. **Décision** — le Directeur accepte, refuse, diffère ou demande une correction, en dattant la décision et en nommant version, usage, conditions et scope.
5. **Conservation** — le dossier et la décision ne sont conservés que dans une destination et selon une durée approuvées.
6. **Changement** — une modification de version ou de finalité exige une revue nouvelle si le Directeur décide qu’elle affecte le scope; l’ancienne décision ne se réécrit pas silencieusement.

Aucune interface de revue n’est nécessaire par défaut. Si le Directeur souhaite une interface locale, le besoin, l’environnement, les accès, le format et les tests doivent être décidés séparément; cela ne crée pas un rôle distinct de reviewer.

### 6.2 Vocabulaire candidat des décisions

| Valeur candidate | Sens limité | Condition de sortie / preuve |
|---|---|---|
| `PROPOSED` | Proposition préparée par le stagiaire pour décision. | Version, scope et questions affichés; aucune approbation. |
| `REVIEW REQUIRED` | Le Directeur n’a pas encore conclu ou une information manque pour examiner. | Motif et prochaine information attendue consignés. |
| `APPROVED` | Décision favorable explicite du Directeur pour la version et le scope nommés. | Décision datée, conditions/limites, version et objet visés; aucun effet hors scope. |
| `REJECTED` | Décision de refus explicite du Directeur pour le scope examiné. | Motif et périmètre; ne pas effacer l’historique. |
| `DEFERRED` | Décision de reporter la revue ou l’usage. | Condition ou événement de réexamen, si le Directeur le précise. |
| `BLOCKED` | Revue ou action interdite tant qu’une permission, preuve ou entrée manque. | Condition de levée explicite; n’est pas un test échoué. |

Les noms et états restent à confirmer au regard de S2/R14. `APPROVED` n’est jamais assigné automatiquement, n’est pas une transition de registre de modèle et ne vaut pas approbation pour déploiement/production. Une décision s’applique au seul scope nommé; si le scope est absent ou ambigu, ne pas conclure `APPROVED`.

### 6.3 Séparation préparation / décision

La séparation disponible dans le modèle de gouvernance est limitée aux deux rôles établis : le stagiaire prépare; le Directeur décide. Elle n’implique pas une indépendance de revue, une séparation technique des comptes, une signature électronique ou un contrôle organisationnel vérifié. Le Directeur doit déterminer si cette organisation convient au risque et à l’usage. Si elle ne suffit pas, la fonction ou l’usage concerné reste bloqué; aucun rôle supplémentaire n’est ajouté par ce document.

## 7. Dossier de preuve et rapport de provenance candidat

### 7.1 Contenu minimal proposé

| Section du dossier | Information souhaitée si disponible et autorisée | Règle d’absence |
|---|---|---|
| En-tête | ID de dossier seulement si objet réel; version du format; date de création réellement observée. | Pas d’ID/run fictif; date inconnue laissée inconnue. |
| Objet et scope | Usage, mode, tâche, version et décision demandée. | Scope non défini → `REVIEW REQUIRED`/`BLOCKED`. |
| État des entrées | Références, versions, source documentaire, autorisations et transformations. | Ne pas copier de contenu; mentionner explicitement `UNKNOWN`/`MISSING`. |
| Code/configuration | Référence exacte du code/config et version, si elles ont réellement servi. | Pas de commit/config inventé; pas de secret ou chemin privé. |
| Environnement | Runtime/version et éléments utiles réellement observés sous autorisation. | Machine non vérifiée → `UNKNOWN`; pas d’identifiant personnel/série. |
| Run | Identifiant seulement si run réellement effectué; date, mode, état, limites et observations. | Plan/run absent → `NOT RUN`; pas de résultat fictif. |
| Évaluation | Protocole et mesures effectivement produites, supports et limites. | Sans run, mapping, oracle ou autorisation → aucune métrique. |
| Artefacts | Références logiques vers les sorties réellement créées et autorisées. | Aucun payload ni artefact inventé; destination non approuvée → pas de persistance. |
| Décision | Décision du Directeur, date, version, scope, conditions et motif. | Absence de réponse → `REVIEW REQUIRED`, pas d’approbation tacite. |
| Modifications/limites | Écarts, versions antérieures, questions et prochains points de décision. | Ne pas masquer les corrections ou supprimer un refus sans trace. |

### 7.2 Format et destination

Le format final (Markdown, JSON, autre), le dépôt, l’interface, les permissions d’accès, la classification, la durée de rétention et la méthode de suppression ne sont pas décidés. Le présent document ne crée pas un dossier de preuve opérationnel et ne propose pas le workspace comme dépôt approuvé pour des données produit. Un exemplaire préparé pour revue documentaire ne doit contenir que des références et informations déjà autorisées à apparaître dans ce dossier.

### 7.3 Journal des changements et « immutabilité »

La roadmap de référence parle de rapport immuable/versionné. S5 ne doit pas promettre techniquement une immutabilité sans mécanisme, contrôle d’accès, politique de modifications, stockage et tests qui l’établissent. À ce stade, la proposition est un historique versionné avec changements visibles et décisions liées à la version correspondante. La correction d’un dossier crée une nouvelle révision; l’ancienne version et les décisions correspondantes ne sont pas effacées silencieusement. Toute suppression réelle dépend d’une politique décidée par le Directeur.

## 8. Cas de tests futurs et oracles avant le code

Les cas ci-dessous sont des intentions à préciser et à approuver; aucun n’est un test exécuté. Chaque test produit dépend de critères S2/S5 approuvés, d’un objet de test autorisé, d’un environnement, d’une méthode, d’un arrêt et d’une preuve. À défaut, le statut reste `BLOCKED` ou `NOT RUN`. La revue documentaire du présent plan n’est pas un test du produit.

| ID candidat S5 | Type futur | Précondition / scénario | Oracle à faire approuver avant code | Statut actuel |
|---|---|---|---|---|
| S5-T01 | Complétude de dossier | Un run enregistré sans référence d’entrée/code/config/environnement requise. | Dossier incomplet; pas de `APPROVED` ou d’acceptation automatique. | `BLOCKED` |
| S5-T02 | Référence manquante | Référence attendue absente ou non résoluble dans une fixture autorisée. | `MISSING`/`UNKNOWN` distinct; motif et pièce attendue visibles. | `BLOCKED` |
| S5-T03 | Version exacte | Référence pointe vers version A; demande porte sur version B ou une version mutable. | Revue A ne s’applique pas à B; dossier B reste à examiner. | `BLOCKED` |
| S5-T04 | Modification après revue | Entrée/code/configuration/environnement/protocole change après décision. | Ancienne décision reste liée à l’ancienne version; nouvelle revue si le Directeur l’exige. | `BLOCKED` |
| S5-T05 | Portée d’approbation | Approbation limitée à un mode, usage ou objet; tentative d’usage différent. | Usage hors scope refusé/bloqué; pas d’extension implicite. | `BLOCKED` |
| S5-T06 | Autorité de décision | Le stagiaire/porteur tente d’attribuer une décision réservée au Directeur. | Refus; l’état reste `PROPOSED`/`REVIEW REQUIRED`; pas d’approbation. | `BLOCKED` |
| S5-T07 | Décision non datée | Enregistrement `APPROVED` sans date, scope ou version exacte. | Dossier ne peut être considéré approuvé; demande de correction/revue. | `BLOCKED` |
| S5-T08 | Décision contradictoire | Deux décisions différentes s’appliquent à une même version/scope. | Conflit visible et remonté au Directeur; aucune résolution automatique. | `BLOCKED` |
| S5-T09 | `NOT RUN` | Dossier préparé sans exécution réelle. | Aucun run_id, mesure, artefact d’exécution ou décision de résultat inventé. | `BLOCKED` |
| S5-T10 | Hash et permission | Empreinte proposée sans permission sur l’objet ou hors scope. | Calcul refusé; aucune empreinte produite. | `BLOCKED` |
| S5-T11 | Limites du hash | Rapport présente un hash sur un objet de test autorisé. | Explication limitée à l’identité des octets; aucune conclusion sur droits/qualité/sûreté. | `BLOCKED` |
| S5-T12 | Protection R5 | Contrôle par sentinelle synthétique que les chemins R5 non-Markdown sont exclus. | Aucun fichier R5 réel n’est ouvert, lu, hashé ou parsé; `result=-1/1` reste opaque. | `BLOCKED` |
| S5-T13 | Mode simulé | Dossier de simulation C0 présenté pour revue. | Mode visible; aucun transfert d’approbation vers un run réel. | `BLOCKED` |
| S5-T14 | Référence vs droits | Source bien référencée mais permission/finalité absente. | La référence ne suffit pas; action reste `BLOCKED`. | `BLOCKED` |
| S5-T15 | Destination non approuvée | Rapport de preuve demandé dans un dépôt/emplacement non décidé. | Aucune écriture; destination et conservation requièrent décision du Directeur. | `BLOCKED` |
| S5-T16 | Minimisation du rapport | Fixture sentinelle synthétique contient chemin/secret fictif, si explicitement autorisée. | Aucun secret/chemin n’apparaît dans le rapport; aucune vraie donnée utilisée. | `BLOCKED` |
| S5-T17 | Statut automatique | Score, résultat ou test `PASS` disponible sans décision humaine. | Aucun passage automatique vers `APPROVED`; la revue du Directeur reste requise. | `BLOCKED` |
| S5-T18 | Refus conservé | Le Directeur rejette un scope/version puis un document est corrigé. | Décision/refus antérieur reste traçable; correction liée sans effacement silencieux. | `BLOCKED` |
| S5-T19 | Reproductibilité | Dossier incomplet ou environnement non confirmé marqué « reproductible ». | Assertion refusée; seules les limites et références réelles sont rapportées. | `BLOCKED` |
| S5-T20 | Rétention | Tentative de conservation d’une preuve sans politique/durée approuvée. | Pas de stockage réel; dossier indique la décision manquante. | `BLOCKED` |
| S5-T21 | Changement de scope | Même artefact demandé pour une autre finalité ou destination. | Décision antérieure ne s’étend pas; nouveau scope à décider. | `BLOCKED` |
| S5-T22 | Compréhension documentaire | Le Directeur examine un gabarit et identifie version, scope, pièces manquantes et portée de décision. | Revue documentaire uniquement; aucun test utilisateur externe ni test produit. | `REVIEW REQUIRED` |

**Statut de ces cas.** S5-T01–T21 sont des tests produit proposés, non autorisés et non exécutés; statut actuel `BLOCKED`. S5-T22 est une revue documentaire proposée, non encore décidée; `REVIEW REQUIRED`. Aucun `PASS` produit n’est attribué par ce plan.

### Ordre de travail obligatoire

1. Décider les exigences, objets et états applicables dans S2/S5.
2. Définir les preuves nécessaires et le format du dossier avant la réalisation.
3. Rédiger les cas et oracles de tests; faire examiner les décisions par le Directeur.
4. Obtenir séparément les mandats de code, de traitement éventuel de données et de test.
5. N’exécuter que les cas explicitement autorisés, sur les seules références/fixtures nommées.
6. Lier chaque résultat à sa version et conserver son statut exact; aucune absence ou simulation ne devient un `PASS`.

## 9. Découpage en sous-sprints

Les huit sous-sprints sont ordonnés pour clarifier la portée, la chaîne de provenance, la revue et les tests avant tout code futur. L’enveloppe de la roadmap générale est conservée : **16–24 h**; l’attente de décision et les activités de diligence non prévues sont exclues.

| Sous-sprint | Sujet | Effort indicatif | Résultat principal |
|---|---|---:|---|
| **S5.1** | Porte d’entrée, scope et état des preuves | 1,5–2,5 h | Périmètre/documentation d’entrée; aucun run ou approbation inféré. |
| **S5.2** | Graphe de provenance et relations de version | 2–3 h | Chaîne source→code→config→environnement→run→évaluation→artefact→décision. |
| **S5.3** | Références, intégrité et limites du hash | 2–3 h | Politique candidate de référence/version; aucun calcul de hash effectué. |
| **S5.4** | Revue humaine, décision et séparation préparation/décision | 2–3 h | Cycle de revue par le Directeur; le stagiaire prépare sans approuver. |
| **S5.5** | Dossier de preuve, accès, destination et rétention | 2–3 h | Gabarit et décisions de conservation à demander; aucune persistance réelle. |
| **S5.6** | Cas de test et oracles pré-code | 2–3 h | Matrice S5-T01–T22 relue avant toute implémentation. |
| **S5.7** | Réalisation future conditionnelle de la chaîne de revue | 2–4 h | Si autorisé : rapport/consultation locale minimale; sinon `BLOCKED`, pas de code. |
| **S5.8** | Contrôle documentaire, décision et porte de sortie | 2–2,5 h | État exact, limites et décision du Directeur; aucune promotion implicite. |
| **Total** |  | **16–24 h** | **2–4 semaines indicatives à 6–10 h/semaine; attente exclue.** |

Charge basse : 1,5 + 2 + 2 + 2 + 2 + 2 + 2,5 + 2 = **16 h**. Charge haute : 2,5 + 3 + 3 + 3 + 3 + 3 + 4 + 2,5 = **24 h**. Les heures sont l’enveloppe de planification de la roadmap; aucun taux ou coût monétaire du temps de travail n’est calculé.

## 10. Sous-sprints détaillés

### S5.1 — Porte d’entrée, scope et état des preuves

**But.** Définir ce que S5 a le droit de relier et examiner, et distinguer les documents de planification des preuves de run réellement existantes et autorisées.

**Travail documentaire du stagiaire**
1. Relever les décisions S0–S4 disponibles, leur version et portée, sans les considérer approuvées si aucune décision explicite n’est jointe.
2. Établir un inventaire documentaire des types de preuve potentiels; ne pas ouvrir ou traiter de donnée/artefact non autorisé.
3. Distinguer l’absence de run, une simulation, un résultat rapporté et une preuve d’exécution future; ne pas créer de dossier d’exécution pour une activité non réalisée.
4. Définir le scope de revue : source, version, mode, finalité, artefact et décision demandée.
5. Garder les questions R15 candidates et les recommandations R16 hors des décisions d’approbation.

**Questions adressées au Directeur**
- Quel objet précis doit être tracé ou soumis à décision dans S5?
- Existe-t-il un run/artefact effectivement produit sous autorisation, ou S5 porte-t-il uniquement sur le gabarit de provenance?
- Quelle version et quel mode sont inclus, et quels usages restent exclus?
- Le Directeur veut-il que le stagiaire prépare un dossier de preuve, un rapport de revue, ou seulement le schéma de la chaîne?

**Livrables.** Fiche de scope; état des pièces documentaire (`PRESENT`, `MISSING`, `UNKNOWN`, `NOT APPLICABLE` candidats); liste de décisions ouvertes.

**Critère de sortie.** Chaque élément présenté comme preuve a sa source et sa portée; aucun run ou approbation n’est inventé. Sans scope approuvé, S5 reste `BLOCKED` ou `REVIEW REQUIRED`.

**Dépend de.** Décisions S0–S4; aucun accès ou traitement d’artefacts.

**Effort.** 1,5–2,5 h. **Coût :** aucun service/achat; coût total `UNKNOWN`.

### S5.2 — Graphe de provenance et relations de version

**But.** Définir les liens nécessaires à la traçabilité sans surestimer ce qu’une référence démontre.

**Travail documentaire du stagiaire**
1. Décrire chaque lien source→entrée, entrée→run, code/config→run, environnement→run, run→évaluation, évaluation→artefact et dossier→décision.
2. Pour chaque relation, définir les éléments qui prouvent le lien, qui décide de sa validité (le Directeur) et ce qui demeure inconnu si le lien manque.
3. Séparer identifiant d’objet, version, référence logique, emplacement physique et permission d’accès.
4. Définir une règle de versionnement pour changements d’entrée, code, configuration, environnement, protocole, résultat et décision; conserver un historique sans effacement silencieux.
5. Distinguer un run planifié, un run non lancé, un run simulé et un run réel; ne créer un identifiant d’exécution que si un run a réellement existé sous autorisation.
6. Reprendre les concepts R6 comme options de conception seulement, sans créer d’enregistrement de modèle, alias, statut ou outil de registry.

**Questions adressées au Directeur**
- Quels liens sont indispensables pour son besoin, et quels éléments peuvent rester hors de la première tranche?
- Quelle référence logique peut être utilisée pour chaque version sans chemin personnel ou secret?
- Quand une modification doit-elle déclencher une nouvelle revue ou une nouvelle version?
- Un dossier documentaire suffit-il ou faut-il une chaîne d’événements de run future?

**Livrables.** Graphe de provenance candidat; dictionnaire des relations; règles de lien/version; cas de relation manquante.

**Critère de sortie.** Aucune relation n’est déduite d’un nom, d’une date ou d’un score; une référence manquante empêche la complétude correspondante.

**Dépend de.** S5.1 et décisions S2 sur objets/champs; aucun registre actif.

**Effort.** 2–3 h. **Coût :** aucun outil de tracking choisi; hébergement/destination `UNKNOWN`.

### S5.3 — Références, intégrité et limites du hash

**But.** Définir ce qu’une référence/version peut prouver, et empêcher un hash ou une signature d’être pris pour une preuve de droit ou de qualité.

**Travail documentaire du stagiaire**
1. Comparer les options conceptuelles : identifiant logique/version, référence documentaire, commit/version d’export, digest facultatif sur un objet explicitement permis.
2. Décrire le moment, l’objet, la méthode, les contrôles d’accès, la conservation et les limites qui devraient être décidés avant un calcul d’empreinte futur.
3. Distinguer intégrité d’octets et provenance/permission/validité; donner des formulations exactes à utiliser dans le rapport.
4. Documenter la règle de changement : une référence différente ou modifiée crée une version/entrée nouvelle et n’hérite pas d’une approbation de façon automatique.
5. Inscrire explicitement que les artefacts R5 non-Markdown sont exclus de tout hash, lecture, parsing ou comparaison dans le présent travail et les tests S5.
6. Ne choisir aucun format de signature, coffre, registre ou mécanisme d’immutabilité.

**Questions adressées au Directeur**
- Une empreinte de sortie est-elle nécessaire, et pour quelle décision précise?
- Quel objet exact pourrait éventuellement être soumis à un digest et sous quelle permission?
- Quelle formulation explique que le hash ne prouve ni droits, ni source, ni qualité, ni sécurité?
- Les artefacts R5 non-Markdown restent-ils explicitement exclus de S5? (La règle active est déjà l’exclusion.)

**Livrables.** Matrice `méthode / objet / permission / portée / limite / rétention`; règles de version et de référence; liste des éléments non choisis.

**Critère de sortie.** Aucun hash ou signature n’est calculé; les propositions distinguent clairement identité d’octets et décision/provenance; la prohibition R5 demeure intacte.

**Dépend de.** S5.2 et permissions à décider; aucune opération cryptographique.

**Effort.** 2–3 h. **Coût :** aucune solution payante retenue; frais d’outillage potentiels `UNKNOWN`.

### S5.4 — Revue humaine, décision et séparation préparation/décision

**But.** Définir un cycle où le Directeur prend les décisions réservées et le stagiaire prépare les informations sans s’auto-approuver.

**Travail documentaire du stagiaire**
1. Décrire les étapes de préparation, soumission, examen, décision et conservation de la décision.
2. Proposer les états `PROPOSED`, `REVIEW REQUIRED`, `APPROVED`, `REJECTED`, `DEFERRED` et `BLOCKED`, avec leurs conditions, en les subordonnant à l’approbation du Directeur.
3. Définir les champs du record décisionnel : objet/version, scope, mode, date effective, décision, motif/conditions, éventuelle date de revue.
4. Relier le statut à une preuve datée du Directeur; aucun bouton, score, résultat ou identité d’outil ne peut assigner `APPROVED` automatiquement.
5. Décrire la séparation réalisable avec les seuls rôles projet : le stagiaire prépare; le Directeur décide. Ne pas créer un « reviewer » ou « approver » tiers.
6. Signaler les cas où l’autorité ou la séparation est insuffisante; dans ce cas, la transition ou l’usage reste bloqué.

**Questions adressées au Directeur**
- Confirmez-vous que le stagiaire prépare et que vous seul prenez la décision d’approbation dans le projet?
- Quels libellés de décision sont clairs et quels effets exacts doivent leur être associés?
- Une approbation d’un artefact est-elle limitée à la revue documentaire, à une démo, à un usage précis ou à autre chose?
- Que faire si un champ ou une preuve manque : correction, report, refus ou maintien du blocage?
- La séparation des rôles existants suffit-elle pour le scope; si non, faut-il bloquer l’usage plutôt que créer un rôle tiers?

**Livrables.** Workflow de revue; dictionnaire de décision; matrice acteur/action (Directeur, stagiaire/porteur); règles d’approbation/portée et de conflit.

**Critère de sortie.** Toute décision est attribuée au Directeur et limitée au scope nommé; le stagiaire ne peut pas s’auto-approuver; aucune approbation automatique ni rôle supplémentaire n’est introduit.

**Dépend de.** Décisions S0/S2 et S5.1–S5.3; aucune action d’approbation réelle.

**Effort.** 2–3 h. **Coût :** aucun service ou dispositif de signature choisi; coût inconnu.

### S5.5 — Dossier de preuve, accès, destination et rétention

**But.** Définir le minimum du rapport et établir que la destination et la conservation des preuves sont des décisions distinctes de leur création.

**Travail documentaire du stagiaire**
1. Rédiger un gabarit de dossier avec source, versions, run/mode, état de chaque relation, limites et décision demandée.
2. Réduire les données au strict nécessaire; éviter payloads, chemins privés, identifiants, secrets, logs détaillés et contenus non autorisés.
3. Distinguer rapport documentaire, preuve de simulation et preuve de run réel; indiquer que ces preuves ne sont pas interchangeables.
4. Lister les questions de classification, destination, accès, durée, suppression et transmission à soumettre au Directeur.
5. Définir une méthode de correction/versionnement qui conserve la trace des changements, sans prétendre à une immutabilité technique.
6. Ne créer aucun fichier de preuve produit ou dépôt; le gabarit reste une proposition documentaire.

**Questions adressées au Directeur**
- Quelle destination est autorisée pour des preuves réelles, et l’espace local est-il permis?
- Quels éléments sont classés sensibles, à minimiser ou interdits de rapport?
- Qui, parmi les deux rôles du projet, peut consulter les preuves et pour quelle tâche autorisée?
- Combien de temps garder les dossiers, comment supprimer les copies et qui décide de la destruction?
- Le rapport est-il destiné uniquement au Directeur? Un partage/publication demanderait une décision séparée.

**Livrables.** Gabarit de dossier; règles de minimisation; matrice accès/destination/rétention à faire approuver; liste d’inconnues.

**Critère de sortie.** La persistance réelle n’est pas commencée avant décision du Directeur; aucun dossier ne prétend être inviolable ou complet si une pièce manque.

**Dépend de.** S5.1–S5.4 et décision d’emplacement/permission; aucune création de dépôt.

**Effort.** 2–3 h. **Coût :** stockage, rétention, matériel et total de projet `UNKNOWN`.

### S5.6 — Cas de tests et oracles avant le code

**But.** Définir les tests qui empêchent les dossiers incomplets ou les décisions hors portée d’être acceptés avant toute future implémentation.

**Travail documentaire du stagiaire**
1. Transformer S5-T01–T22 en fiches avec préconditions, versions, entrée/fixture autorisée, mode, oracle, statut, preuve et arrêt.
2. Couvrir l’absence de références, une version modifiée, une permission manquante, une décision non datée, une contradiction et un usage hors scope.
3. Prévoir un cas où le stagiaire tente une décision réservée au Directeur; il doit être refusé sans état `APPROVED`.
4. Définir les cas sur hash/signature uniquement avec sentinelles synthétiques autorisées; ne jamais inclure de contenu R5 non-Markdown.
5. Définir les assertions de minimisation et de rétention sur fixtures synthétiques, pas sur des dossiers sensibles.
6. Distinguer test documentaire de cohérence, test unitaire/integration du produit et examen du Directeur.
7. Soumettre les cas et oracles au Directeur; laisser les critères R15 non approuvés à `REVIEW REQUIRED`/`BLOCKED`.

**Questions adressées au Directeur**
- Quels critères nécessitent une vérification réelle, lesquels peuvent rester de la revue documentaire?
- Quel résultat prouve qu’une approbation est liée à la bonne version/scope?
- Quels cas de modification, révocation ou contradiction sont nécessaires?
- Quelles preuves de tests seraient permises et où les conserver?

**Livrables.** Plan de tests versionné et relu; matrice S5-T01–T22; oracles, données sentinelles et critères d’arrêt; aucune exécution produit.

**Critère de sortie.** Les cas sont écrits avant le code et leurs prérequis sont explicites; aucun test produit n’est lancé et aucun statut de réussite n’est attribué sans preuve autorisée.

**Dépend de.** S5.1–S5.5, contrat S2 et autorisation R14 future; aucun framework installé.

**Effort.** 2–3 h. **Coût :** aucune dépense directe autorisée; outillage futur non choisi.

### S5.7 — Réalisation future conditionnelle de la chaîne de revue

**But.** Décrire le plus petit travail d’implémentation éventuel, sans l’exécuter dans ce dossier.

**Travail futur, non effectué ici**
1. Implémenter uniquement le schéma, les liens et le rapport approuvés par le Directeur.
2. Afficher explicitement référence absente, version, mode, état de run, état de décision et limites.
3. Lier une décision humaine au dossier et à la version exacts; refuser toute approbation automatique par score, tag ou test.
4. Enregistrer une nouvelle révision plutôt que modifier silencieusement un dossier déjà revu; ne pas revendiquer l’immutabilité sans preuve.
5. N’écrire dans un emplacement qu’après permission/destination/rétention approuvées.
6. Implémenter l’interface de consultation seulement si le Directeur confirme un besoin; la revue par le Directeur peut rester documentaire.
7. Exécuter seulement les tests R14 autorisés, après écriture et revue de leur plan; ne pas ouvrir/hash/parsing d’artefacts R5 non-Markdown.

**Questions adressées au Directeur**
- Autorisez-vous le code de suivi/rapport, ou le dossier documentaire suffit-il?
- Quel format, destination, accès, conservation et méthode de version sont approuvés?
- Autorisez-vous des tests du mécanisme d’approbation et de version, dans quel environnement et sur quelles fixtures?
- La revue doit-elle rester un document à examiner par vous, sans interface?

**Livrables si autorisé.** Mécanisme minimal de référence et de rapport; workflow de décision lié au scope/version; preuves exactes des tests autorisés ou statut `BLOCKED`/`NOT RUN`.

**Critère de sortie.** Aucun dossier ne peut être approuvé par le stagiaire ou automatiquement; l’historique est borné et ses limites décrites; les autorisations de stockage et de test sont prouvées.

**Dépend de.** S5.1–S5.6, mandat de code, choix S1/S2, destination et autorisation R14 distincte.

**Effort.** 2–4 h dans l’enveloppe planifiée si tous les choix sont décidés; tout effort additionnel doit être soumis au Directeur.

### S5.8 — Contrôle documentaire, décision et porte de sortie

**But.** Confirmer que le dossier décrit la provenance et la décision sans excéder les preuves et permissions disponibles.

**Travail documentaire du stagiaire**
1. Relier les champs, liens, états et tests à une décision approuvée, une source ou une question ouverte.
2. Vérifier que les rapports distinguent document, simulation et run réel; que les références manquantes restent visibles.
3. Relire les décisions pour vérifier scope, version, date, conditions et auteur (Directeur) sans ajouter de rôle tiers.
4. Signaler les incohérences, omissions, risques, limites et objets qui ne peuvent être conservés selon une politique connue.
5. Préparer la décision de sortie : revue prête, rework, report, no-go ou blocage; aucune suite automatique.
6. S’il existe une demande de développement/diffusion après S5, préparer une demande séparée au Directeur sans l’exécuter.

**Questions adressées au Directeur**
- Le dossier de provenance est-il suffisant pour la revue documentaire dans le scope visé?
- Quelles pièces manquantes bloquent une éventuelle approbation?
- La méthode de conservation et la séparation stagiaire/Directeur conviennent-elles à l’usage envisagé?
- La suite doit-elle être acceptée pour étude, retravaillée, différée ou refusée?

**Livrables.** Liste de contrôle de sortie; compte rendu de décision; registre des limites et questions ouvertes; état S5.

**Critère de sortie.** Aucun `APPROVED` sans décision datée du Directeur sur version/scope; aucune preuve n’est persistée ou partagée sans permission; un dossier incomplet reste explicitement incomplet.

**Dépend de.** S5.1–S5.7 et décision du Directeur; aucune action produit.

**Effort.** 2–2,5 h. **Coût :** aucun service/achat; coût total inconnu.

## 11. Questions de décision à adresser au Directeur

| ID documentaire | Question | Défaut prudent si aucune réponse |
|---|---|---|
| S5-Q01 | S5 doit-il produire un gabarit documentaire seulement, ou une chaîne de revue locale future? | Pas de code ou registre. |
| S5-Q02 | Quelles références et versions sont obligatoires pour un dossier de provenance? | Les références manquantes restent visibles; pas de complétude déclarée. |
| S5-Q03 | Quel objet constitue la version exacte soumise à revue (run, rapport, artefact, dossier)? | Aucune décision d’approbation. |
| S5-Q04 | Le Directeur confirme-t-il le principe : stagiaire prépare, Directeur décide? | Aucun autre rôle n’est ajouté; décision en attente. |
| S5-Q05 | Quels termes de décision sont acceptés et quelles conditions définissent `APPROVED`? | `APPROVED` reste une valeur candidate, non attribuée. |
| S5-Q06 | Quel scope précis une décision peut-elle couvrir? | Aucun transfert à une autre version, usage ou mode. |
| S5-Q07 | Faut-il un hash pour un artefact futur, et pour quel besoin? | Aucun hash calculé; artefacts R5 non-Markdown toujours exclus. |
| S5-Q08 | Quel format, destination, accès, classification et durée de conservation sont permis? | Aucune persistance ou diffusion de preuve réelle. |
| S5-Q09 | Quelle procédure de modification, correction et suppression doit être suivie? | Pas de modification/suppression de preuve produit. |
| S5-Q10 | Une interface de revue est-elle utile ou un rapport documentaire suffit-il? | Aucun UI, compte ou outil de revue. |
| S5-Q11 | Quels cas de tests et oracles sont nécessaires avant le code? | Les tests restent `BLOCKED`; aucun statut R14 n’est modifié. |
| S5-Q12 | Existe-t-il une preuve/résultat réellement autorisé à examiner dans S5? | Aucun run ou artefact n’est supposé; pas d’ID fictif. |
| S5-Q13 | Une demande de partage ou d’usage ultérieur est-elle envisagée? | Pas de publication, transfert, promotion ou production. |
| S5-Q14 | Le dossier S5 est-il prêt à revue, à corriger, différer ou à refuser? | `REVIEW REQUIRED`/`BLOCKED` maintenu. |

Ces identifiants sont locaux au plan S5; ils ne modifient pas les registres de questions ou de décisions. Toute réponse doit être datée et limitée au scope concerné.

## 12. Risques et mesures de maîtrise

| Risque | Conséquence possible | Mesure/documentation proposée |
|---|---|---|
| Référence prise pour une autorisation | Usage de donnée ou artefact non permis. | Références et permissions séparées; aucune action sans décision explicite. |
| Chaîne incomplète présentée comme complète | Reproductibilité ou preuve faussement revendiquée. | Contrôle des liens requis; pièces absentes restent `MISSING`/`UNKNOWN`. |
| Hash pris pour preuve de droits ou qualité | Approbation ou réutilisation injustifiée. | Expliquer portée limitée; aucune inférence depuis l’empreinte. |
| Hash de R5 non-Markdown | Violation de `RAW_CODE_ONLY` et des restrictions d’accès. | Interdiction explicite dans les champs, cas de tests et procédures. |
| Stagiaire s’auto-approuve | Conflit avec la décision réservée au Directeur. | Séparation explicite préparation/décision; refus technique futur à tester seulement si autorisé. |
| Approbation transférée à une autre version | Usage hors scope, autre finalité ou mode. | Décision liée à une version et un scope exacts; nouvelle revue requise selon décision. |
| Rapport « immuable » sans mécanisme | Fausse garantie d’intégrité ou d’auditabilité. | Employer « versionné avec historique »; ne pas revendiquer l’immutabilité sans preuve. |
| Destination ou rétention implicite | Accès/durée/suppression non maîtrisés. | Pas de persistance réelle avant décision de destination, accès et conservation. |
| Une simulation devient une preuve réelle | Faux signal d’acceptation ou de performance. | Mode visible et tests futurs; ne pas mélanger les chaînes C0/C1. |
| Statut R14 modifié par planification | Test non exécuté présenté comme `PASS`. | Statuts individuels de R14 inchangés; cases S5 restent `BLOCKED`/`REVIEW REQUIRED`. |

## 13. Effort, calendrier et coûts

- **Enveloppe S5 de référence :** 16–24 h, identique à la roadmap générale; détail des sous-sprints totalisé en section 9.
- **Durée indicative :** 2–4 semaines à 6–10 h/semaine, hors attente et arbitrages du Directeur.
- **Travail additionnel non estimé :** audit de droits, due diligence, correction de provenance, recherche d’une source primaire, validation externe ou délai d’obtention des décisions; aucune heure supplémentaire n’est ajoutée silencieusement.
- **Dépenses directes :** aucun compte, service, outil payant, dépôt ou dispositif de signature n’est retenu ou autorisé dans ce dossier.
- **Coût total :** `UNKNOWN`; stockage, accès, rétention, support, énergie et travail ne sont pas monétisés ou inférés.
- L’enveloppe horaire reprend la planification de référence; aucun taux ou coût monétaire du temps de travail n’est calculé.

## 14. Portes d’entrée, critères de sortie et statuts

### Porte d’entrée avant une réalisation éventuelle

Le Directeur doit décider explicitement :

1. l’objet et le scope de revue;
2. les champs, références et états S2 applicables;
3. le sens des statuts de décision et leur preuve datée;
4. la version, le mode et l’usage couvert;
5. les règles de destination, accès, minimisation, conservation et suppression;
6. si une empreinte est nécessaire, sur quel objet exact et avec quelle autorisation;
7. les tests/oracles écrits avant le code;
8. le mandat de code et le mandat R14 de test, séparément;
9. qui prépare et qui décide au sein des seuls rôles autorisés — stagiaire/porteur et Directeur.

Une réponse partielle n’autorise que l’élément qu’elle nomme. Le silence ne vaut pas approbation. L’absence de preuve maintient `BLOCKED` ou `REVIEW REQUIRED` selon la nature de la décision.

### Critères de sortie documentaire

Le dossier peut être remis pour revue lorsque :

- la chaîne de provenance et ses limites sont explicites;
- les états `PROPOSED`, `REVIEW REQUIRED`, `APPROVED`, `REJECTED`, `DEFERRED` et `BLOCKED` ont des sens candidats distincts;
- le rôle du Directeur dans les décisions et celui du stagiaire dans la préparation sont clairs;
- les limites d’un hash, d’une référence et d’une signature sont exposées;
- les règles d’accès, de stockage et de rétention restent ouvertes tant que le Directeur ne les a pas décidées;
- les tests futurs sont reliés aux critères mais ne sont pas présentés comme exécutés;
- aucun artefact R5 non-Markdown n’est ouvert, lu, hashé ou parsé.

Cette sortie documentaire ne vaut pas approbation du schéma, du stockage, des droits, d’un artefact, d’un run ou d’une mise en œuvre.

### Critères d’une réalisation future éventuelle

Une réalisation future ne peut être revue comme complète que si les références exigées existent pour la portée approuvée, les éléments manquants sont explicitement résolus ou acceptés par le Directeur, la décision est liée à la version exacte, l’accès et la rétention sont décidés, et les tests autorisés ont des preuves. Aucune décision de S5 ne permet automatiquement une démonstration, une promotion, un transfert ou la production.

### États de sortie documentaire proposés

| État | Sens dans ce plan | Ce que l’état n’autorise pas |
|---|---|---|
| `READY_FOR_DIRECTOR_REVIEW` | Dossier cohérent à soumettre; aucune option n’est adoptée automatiquement. | Stockage/partage ou approbation produit. |
| `REVIEW REQUIRED` | Décision humaine du Directeur encore nécessaire. | Accord tacite. |
| `REWORK` | Corrections documentaires demandées. | Code ou test pendant correction. |
| `DEFERRED` | Dossier reporté par décision explicite. | Action pendant le report. |
| `NO-GO` | Scope refusé explicitement. | Poursuite sous une autre étiquette. |
| `BLOCKED` | Une preuve, permission, décision ou destination manque. | Transition automatique ou `PASS`. |

**État actuel :** `BLOCKED — planification documentaire seulement`.

## 15. Traçabilité vers R15, R14 et les phases précédentes

| Sujet S5 | Références candidates | Apport au plan | Limite conservée |
|---|---|---|---|
| Provenance, droits, finalité et protocole | R15-REQ-003–006; R14 `DATA-001`, `ML-001`, `ML-002` | Séparer citation, permission, mapping et protocole. | R15 reste candidate; aucune nouvelle donnée ou autorisation. |
| Versions exactes et lineage | R15-REQ-007/008/020; R14 `INT-001`, `ML-004` | Relier les versions réellement utilisées si elles existent. | Aucun registre ou lineage end-to-end opérationnel n’est établi. |
| Revue et transitions sensibles | R15-REQ-009/012/024; R14 `DOM-001`, `UNIT-002` | Borner les décisions à l’autorité, la version et au scope. | Le Directeur reste seul décisionnaire du projet; aucun test produit. |
| Simulation/absence/mesure et preuve | R15-REQ-010/013; R14 `UNIT-001`, `REQ-001` | Ne pas confondre mode, état, valeur et décision. | Aucune mesure ou revue n’est produite par cette rédaction. |
| Recette et acceptation humaine | R15-REQ-021/025; R14 `REC-001` | Conserver la décision datée et les limites de la preuve. | Aucun signataire tiers; aucune recette ou acceptation produit n’a eu lieu. |
| Schéma conceptuel et tracking | S2, R6 et R12 | Références de conception à réduire et faire approuver. | Aucun outil, registre, hash, stockage ou état R6 n’est adopté. |

Les IDs `S5-T01–T22` et `S5-Q01–Q14` sont propres à ce dossier; ils ne créent pas de nouveaux cas R14/R15 ni ne changent leurs statuts.

## 16. Références internes

- [Roadmap générale S0–S7](../ROADMAPS_ET_AUDIT/ROADMAP_EM_MLOPS_DEPLOY.md) — séquence et enveloppe S5 de 16–24 h.
- [Sprint 0 — Cadrage, besoin et portes de décision](SPRINT_0_CADRAGE_ET_DECISIONS.md) — décision de besoin et gouvernance.
- [Sprint 1 — Stack, versions, machine et coûts](SPRINT_1_STACK_VERSIONS_MACHINE_COUTS.md) — options non retenues de persistance et de format.
- [Sprint 2 — Contrats de domaine, manifeste et invariants](SPRINT_2_CONTRATS_MANIFESTE_INVARIANTS.md) — contrats/références/états candidats.
- [Sprint 3 — CLI, rapport lisible et workflow synthétique C0](SPRINT_3_CLI_RAPPORT_WORKFLOW_C0.md) et [Sprint 4 — Runner local isolé et traitement C1 conditionnel](SPRINT_4_RUNNER_ISOLE_C1_CONDITIONNEL.md) — modes et preuves éventuels, non autorisés par leur seule documentation.
- [R15 — Exigences consolidées](../10_SYNTHESE_ET_TRACABILITE/R15_EXIGENCES_CONSOLIDEES.md) et [matrice R15](../10_SYNTHESE_ET_TRACABILITE/R15_MATRICE_TRACABILITE.md) — exigences candidates.
- [R14 — Stratégie de tests et recette](../09_UX_TESTS_ET_QUALITE/R14_STRATEGIE_TESTS_ET_RECETTE.md) et [matrice R14](../09_UX_TESTS_ET_QUALITE/R14_MATRICE_PREUVES_DEMO.md) — tests produit non autorisés/non exécutés; statuts conservés.
- [R6 — Schéma de métadonnées](../05_ML_TRACKING_ET_ARTEFACTS/R6_SCHEMA_METADATA.md) et [cycle d’états proposé](../05_ML_TRACKING_ET_ARTEFACTS/R6_MODELE_ETATS_CYCLE_VIE.md) — références conceptuelles non adoptées.

Les sources sont des documents Markdown de référence. Elles ne modifient pas le scope de S5, n’établissent aucun droit et n’autorisent pas l’accès aux artefacts R5 non-Markdown.

## 17. Limites de la présente rédaction

S5 est planifié comme un travail documentaire et une future proposition conditionnelle. Aucun artefact, run, hash, approbation, destination, rétention, budget ou droit n’est présumé. Les statuts, champs, formats et relations restent à arbitrer par le Directeur. Aucun code/test produit n’a été écrit ou exécuté; aucun rôle tiers n’est ajouté; les exigences R15 restent candidates, les recommandations R16 non décisionnelles, et les contraintes R5 `RAW_CODE_ONLY` demeurent intégralement applicables.
