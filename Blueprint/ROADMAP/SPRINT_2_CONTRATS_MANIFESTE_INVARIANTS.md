# Sprint 2 — Contrats de domaine, manifeste et invariants

**Projet :** EM MLOps Deploy  
**Version du document :** 0.1 — rédaction préparatoire  
**Date :** 28 octobre 2026  
**Statut :** proposition documentaire à présenter au Directeur; S2 n’est pas lancé et aucune réalisation produit n’est autorisée par ce document.  
**Référence de séquencement :** roadmap générale S0–S7, Sprint 2 « Contrats de domaine, manifeste et tests d’invariants ».  
**Charge planifiée conservée :** 12–18 h, environ 2–3 semaines à 6–10 h/semaine, hors délais de décision. Cette charge n’est pas un engagement et n’est pas monétisée.

> **Portée stricte.** Ce dossier planifie S2 et ses sous-sprints S2.1–S2.7. Il ne crée ni code produit, ni schéma opérationnel, ni manifeste de run effectif, ni test produit, ni enregistrement R6. Il n’autorise aucune installation, inspection machine/interne, lecture ou traitement de données, ouverture de compte, service, achat, téléchargement/exécution de modèle ou script, transfert, scan, publication, démonstration ou déploiement. Les tests décrits sont des cas futurs à spécifier et à faire approuver avant tout code; aucun n’est exécuté ici.

## 1. But et résultat attendu de S2

S2 doit préparer puis, **seulement après les décisions et autorisations requises**, formaliser le plus petit contrat de domaine permettant de distinguer une demande, une exécution, ses références, une évaluation, un artefact et une décision humaine. Le manifeste candidat doit relier les versions nécessaires sans contenir les données elles-mêmes et sans laisser une valeur absente, une simulation, une métrique ou un état technique se faire passer pour une autorisation ou une acceptation.

S2 est un travail de fondation pour les tranches ultérieures. Il ne doit pas choisir de stack, de base, de runner, de stockage, de politique d’accès, de classe métier, de modèle, de métrique ou de seuil qui n’aurait pas été décidé par le Directeur. Les recommandations R16 et les exigences R15 restent des entrées candidates, pas une baseline approuvée.

### Sorties prévues si le Directeur autorise un S2 ultérieur

1. Un contrat de domaine minimal, daté et versionné, approuvé par le Directeur ou explicitement laissé `REVIEW REQUIRED` / `BLOCKED`.
2. Un dictionnaire de données des seuls objets nécessaires au périmètre décidé, avec les champs requis, conditionnels, inconnus et interdits.
3. Une proposition de manifeste versionné et une règle de validation; JSON demeure une option documentaire issue de S1, pas une décision tant qu’elle n’est pas approuvée.
4. Un modèle distinct des dimensions de mode, d’autorisation, d’exécution, de mesure et de décision humaine.
5. Des cas d’invariants et leurs oracles écrits et relus **avant tout code futur**.
6. Si une autorisation de développement et de test distincte est accordée : une implémentation locale bornée, des résultats de tests autorisés et un rapport de limites. Sans ces autorisations, aucune implémentation ni exécution n’a lieu; les éléments restent des propositions documentaires.
7. Une porte de sortie qui n’assimile jamais la complétude du manifeste à un run, à une performance, à des droits, à une approbation ou à une recette.

### Résultat non permis par S2

- Aucun registre opérationnel, base, endpoint, interface, pipeline, service ou dépôt d’artefacts choisi ou créé.
- Aucun `run_id`, `model_id` ou `artifact_id` inventé pour un run, modèle ou artefact qui n’existe pas réellement et n’a pas été créé dans un mandat autorisé.
- Aucune reprise de métrique ou d’état du R5 comme résultat S2; `result=-1/1` reste opaque et `R5` demeure `RAW_CODE_ONLY`.
- Aucune assertion de conformité, reproductibilité garantie, intégrité inviolable, sécurité, qualité ou valeur métier fondée sur la seule présence d’un manifeste ou d’un test plan.

## 2. Statut des préconditions et dépendances

### 2.1 Porte d’entrée S2

Le début de toute activité de conception détaillée ou d’implémentation dépend des réponses écrites du Directeur. Les documents S0 et S1 sont des plans préparatoires; leur existence ou leur présentation ne vaut pas approbation de besoin, d’exigences, de stack ou de budget.

| Précondition | Preuve attendue avant la partie concernée | Règle si absente |
|---|---|---|
| Décision S0 sur le besoin, le périmètre et les exclusions | Réponse datée du Directeur, version et portée précises. | Pas d’objet métier final; garder les propositions explicitement candidates. |
| Décision S1 sur stack, versions et format du manifeste | Décision datée du Directeur, avec options acceptées/refusées/différées et raisons. | Aucun langage, sérialiseur, base ou emplacement n’est retenu; rester au niveau conceptuel. |
| Exigences R15 applicables au S2 | Disposition du Directeur par ID; seuls les éléments expressément approuvés deviennent des critères. | Les R15 pertinentes restent candidates; ne pas les traiter comme exigences produit validées. |
| Destination, accès et rétention des preuves | Décision du Directeur décrivant destination permise, accès, durée et règles d’effacement. | Aucun manifeste ou résultat réel n’est stocké; aucune destination n’est réputée approuvée. |
| Périmètre des données/fixtures | Décision explicite du Directeur sur les fixtures synthétiques et leur origine; autorisation distincte si d’autres données sont envisagées. | Pas de génération ou d’usage de fixture produit; pas d’accès C1 ni de donnée réelle. |
| Mandat de code éventuel | Autorisation distincte couvrant le périmètre, le dépôt/localisation, l’environnement, les outils et les fichiers permis. | Aucune écriture de code produit, installation ou modification de système. |
| Mandat de test éventuel | Autorisation R14 spécifique indiquant critères, cas, fixtures, environnement, actions permises/interdites et arrêt. | Les tests produit restent `BLOCKED`; aucun résultat `PASS` n’est attribué. |
| Règles d’identité et d’approbation | Décision du Directeur sur qui peut créer et consigner une décision dans le périmètre projet. | Aucun champ de rôle générique, aucun signataire ou tiers inventé; `APPROVAL_UNKNOWN` / `BLOCKED`. |

Le Directeur peut décider qu’une question doit rester ouverte. Dans ce cas, S2 documente son effet et ne remplit pas l’inconnue par une valeur par défaut. Une réponse à une question de planification ne s’étend pas à l’installation, au traitement, à un nouveau droit d’usage ou à un essai.

### 2.2 Règle de blocage actuelle

À la date de ce document, aucune approbation formelle de réalisation S2, aucun choix final de stack, de stockage ou de destination, aucun mandat de test produit et aucune autorisation de réutilisation de données ne sont établis dans les documents consultés. Le statut de départ de S2 est donc **`BLOCKED — planification documentaire seulement`**. Une réponse future du Directeur pourra lever une porte dans sa portée exacte; elle ne modifiera pas rétroactivement ce statut et ne vaudra pas autorisation pour une autre activité.

## 3. Gouvernance, rôles et garde-fous

### 3.1 Deux seuls rôles du projet

| Rôle | Mandat proposé pour S2 | Décisions réservées |
|---|---|---|
| **Directeur d’EM Consulting Bénin** | Bénéficiaire de la solution, référent métier et technique/ML; arbitre les objets, le vocabulaire, la portée, la rétention et toute autorisation. | Approbation du contrat, des exigences applicables, de l’usage des données/fixtures, du format et emplacement, des critères, du code/test éventuels et de toute décision de sortie. |
| **Stagiaire / porteur** | Prépare les propositions, questions, matrices de traçabilité et cas de tests; n’exécute que le travail explicitement autorisé par le Directeur. | Ne décide pas des droits/finalités, ne s’auto-autorise pas, ne transforme pas une proposition en exigence et ne signe pas à la place du Directeur. |

Aucun rôle de propriétaire générique, d’IT, de sécurité, de finance, d’opérateur, de testeur indépendant ou d’approbateur tiers n’est ajouté à l’équipe projet. Si le Directeur décide qu’une consultation externe est nécessaire, il la traite séparément; elle ne crée pas un troisième rôle projet. Les fournisseurs ou outils éventuels ne décident pas des autorisations.

### 3.2 Contraintes immuables

- **R5 :** `RAW_CODE_ONLY`; `result=-1/1` demeure opaque. Ne pas ouvrir, lire, hasher ou parser les artefacts R5 non-Markdown. Ne créer aucun libellé sémantique, classe positive, métrique métier ou mapping à partir de ces codes.
- **R15 :** les 25 exigences restent candidates jusqu’à une disposition explicite du Directeur. Une formulation de S2 ou un cas de test proposé ne les approuve pas.
- **R16 :** recommandations, architectures, scores et options restent des propositions analytiques; ils ne deviennent pas choix de conception par répétition dans ce dossier.
- **R14 :** aucun test produit n’est documenté comme exécuté. Les tests de S2 sont des cas à définir pour l’avenir; un test unitaire, d’intégration ou de contrat exige lui aussi une autorisation produit distincte.
- **R6 :** les documents de schéma et d’états servent de références conceptuelles; ils ne sont ni un registre actif, ni une politique approuvée, ni une source d’approbation automatique.
- **Aucun artefact de preuve** n’est déposé dans un service ou un emplacement sans décision du Directeur. Les chemins, identifiants machine, données brutes, secrets, URL signées et identifiants personnels ne sont pas des champs par défaut.
- **Aucun transfert ou accès** n’est implicite. S2 ne crée pas de compte, ne contacte pas d’API, n’installe pas d’outil et ne vérifie pas la machine.
- **Pas de zéro par défaut :** une absence, un `null`, une donnée manquante ou une erreur ne signifie pas zéro, succès ou conformité.
- **Pas de promotion automatique :** résultat technique, complétude, score, hash, tag ou statut logiciel ne vaut jamais approbation du Directeur.

## 4. Périmètre fonctionnel candidat

### Inclus dans l’étude de contrat

- La distinction conceptuelle entre demande, exécution réelle ou simulée, références, évaluation, artefact et décision.
- Le lien exact entre les versions utiles lorsqu’elles existent et qu’une collecte est autorisée : entrée, code, configuration, environnement, protocole, évaluation et artefact.
- La validation des champs obligatoires et conditionnels, des références, des versions et de la compatibilité de schéma.
- La représentation explicite des blocages, absences, erreurs, résultats non exécutés, données manquantes, mesures réellement observées et simulations.
- Les invariants empêchant qu’un manifeste incomplet, une autorisation absente, un mapping inconnu ou une décision non datée soit présenté comme complet ou approuvé.
- Des fixtures uniquement si le Directeur en autorise expressément le protocole; aucune fixture n’est créée dans cette tâche documentaire.

### Hors périmètre S2

- Entraînement, inférence, évaluation ML ou nouvelle lecture de données.
- Import, conversion, hash ou parsing d’un artefact R5 non-Markdown.
- Développement d’API, interface, service, registre, base, pipeline, CI, runner ou dépôt réel.
- Gestion d’identités, secrets, approbations électroniques, journal inviolable ou garantie append-only.
- Modèle de production, class labels, métriques et seuils métier, décision cyber, promotion, déploiement ou multi-utilisateur.
- Stockage, rétention, sauvegarde, chiffrement, contrôle d’accès ou localisation d’une preuve réelle tant que le Directeur n’a pas décidé les règles et destinations.
- Scan, installation, accès à des systèmes internes ou machine, compte, achat, transfert ou publication.

## 5. Contrat de domaine proposé — objets minimaux

La matrice ci-dessous est un **brouillon de discussion**, pas une spécification approuvée. Les noms sont des étiquettes de travail; le Directeur peut les modifier, les fusionner, les différer ou les refuser. Aucun schéma machine-readable n’est créé par le présent document.

| Objet conceptuel | Finalité limitée | Champs/relations candidats | Condition d’existence | Exclusions explicites |
|---|---|---|---|---|
| **Demande (`RunRequest`)** | Décrire une demande de travail avant toute exécution. | Identifiant de demande si une politique d’ID est approuvée; périmètre demandé; mode demandé; références candidates; décision/autorisation liée; état du dossier. | Uniquement si le flux de demande est retenu et si sa persistance est autorisée. Un brouillon documentaire n’est pas un enregistrement produit. | N’affirme ni disponibilité de données, ni GO d’exécution, ni run créé. |
| **Exécution (`RunRecord`)** | Décrire une exécution effectivement commencée ou terminée, avec mode et résultats observés. | Identifiant émis selon la règle approuvée; lien vers demande; mode; statut d’exécution; horodatages observés; références exactes utilisées; erreurs/limites. | Seulement à partir d’un événement réel autorisé, ou d’une simulation explicitement permise et étiquetée; ne pas créer pour un run inexistant. | Un plan, une demande, un test non exécuté ou un exemple ne sont pas un run. |
| **Référence (`EvidenceReference`)** | Pointer vers une source/version de code, configuration, environnement, protocole, entrée ou sortie. | Type de référence; identifiant logique; version exacte; source documentée; état de permission/provenance; éventuelle relation parent-enfant. | La référence et sa résolution doivent être autorisées; l’existence du pointeur ne prouve ni accès, ni droit, ni contenu. | Ne pas incorporer la donnée brute, un secret ou un chemin privé. Aucune référence nouvelle à un artefact R5 non-Markdown n’est résolue ici. |
| **Évaluation (`EvaluationRecord`)** | Relier un protocole et des observations réellement obtenues à un RunRecord. | Référence du protocole; statut d’évaluation; mesures/supports réellement calculés si autorisés; limites; référence au run et aux sources exactes. | Uniquement après autorisation et exécution mesurable. Sinon aucun résultat d’évaluation n’est créé; on décrit le blocage dans la planification. | Pas de métrique si `NOT RUN`, `BLOCKED`, `NO_DATA` ou mapping inconnu; pas de sémantique inventée pour `result=-1/1`. |
| **Artefact (`ArtifactReference`)** | Référencer une sortie réellement créée, sans embarquer son contenu dans le manifeste. | Référence logique, type, version, relation au run/évaluation, disponibilité et accès à confirmer. | Seulement si une sortie est effectivement produite par une activité autorisée et si son stockage est approuvé. | Aucun modèle sérialisé, rapport réel, fichier ou hash n’est créé/collecté par cette rédaction. |
| **Décision (`DecisionRecord`)** | Tracer la décision du Directeur sur un dossier/version et une portée précisément nommés. | Référence décisionnelle; version/objet examiné; date effective; portée; décision; motif/conditions; éventuelle date de réexamen. | Seulement après décision explicite du Directeur; l’absence de décision reste `UNKNOWN` ou `REVIEW REQUIRED`. | Une validation de champ, un succès de test ou un score ne vaut pas décision; pas d’approbation automatique. |

### Relations minimales proposées

```text
Demande (si retenue)
   ├── références candidates (sources / code / configuration / protocole)
   └── décision/autorisation du Directeur — portée exacte
             │
             └── Exécution (uniquement si elle a réellement lieu et est autorisée)
                    ├── références effectivement utilisées
                    ├── Évaluation (uniquement si effectuée, avec preuve)
                    └── Artefact(s) réellement produit(s), référencés sans payload
                              │
                              └── Décision du Directeur sur la version et le scope exacts
```

Une relation absente n’est pas complétée par inférence. Une référence vers un parent ou une version doit être exacte et résoluble selon une règle décidée; un identifiant technique seul ne prouve pas la chaîne. Le modèle ne prévoit ni endpoint ni intégration entre composants.

### Réduction du modèle

Pour le MVP proposé, étudier le minimum suivant : une demande avant run, un enregistrement d’exécution seulement si elle a eu lieu, des références logiques, une évaluation uniquement après résultat, une référence d’artefact seulement si elle existe et une décision explicite. Si une entité ne sert à aucun critère approuvé ou ne peut pas être gouvernée, ne pas la créer. Le Directeur décide si S2 doit viser un manifeste de run, un dossier documentaire ou les deux; cette option reste ouverte.

## 6. Manifeste candidat — champs et règles de validation

### 6.1 Principe de conception

Le manifeste candidat est une enveloppe de métadonnées versionnée qui pointe vers des ressources autorisées; ce n’est ni une base de vérité autonome ni une copie des entrées. Le format JSON est une possibilité mentionnée dans la roadmap et S1, non une décision de format. Le contrat doit rester indépendant d’un outil de tracking ou d’un fournisseur tant que S1 n’a pas tranché.

Les champs ci-dessous sont des candidats à discuter. La colonne « requisité » signifie « requiert une décision de conception », et non « exigence déjà approuvée ».

| Champ candidat | Requisité proposée | Règle minimale / oracle à valider | Garde-fou |
|---|---|---|---|
| `schema_version` | Requis dans tout enregistrement futur | Version du contrat de métadonnées, distincte de la version du code ou du modèle. Version inconnue/non prise en charge : refuser la validation ou marquer le dossier incomplet selon règle approuvée. | Ne pas modifier silencieusement le sens d’un champ existant. |
| `record_type` | Requis si un type d’enregistrement est approuvé | Enum limité aux objets que le Directeur a retenus. | Ne pas créer de type `model_candidate` ou `production` par anticipation. |
| `record_id` | Seulement pour un enregistrement existant | Identifiant opaque et non signifiant, attribué selon une règle approuvée; aucun identifiant de personne, machine, client ou donnée. | Pas d’ID de run/modèle/artefact fictif pour remplir un formulaire. |
| `created_at` / `updated_at` | Conditionnel à une création/mise à jour réelle | Horodatage effectivement observé avec fuseau et précision décidés; ne pas reconstituer une heure manquante. | Une date du document de roadmap n’est pas l’heure d’un run. |
| `mode` | Requis si une activité est enregistrée | Valeur candidate : `DOCUMENTAIRE`, `SIMULATION_SYNTHÉTIQUE` ou `RÉEL_NON_PRODUCTION`; `PRODUCTION` hors S2. Chaque mode a des preuves et permissions distinctes. | Le mode est séparé du statut; une simulation n’est jamais un résultat ML réel. |
| `authorization_ref` / `authorization_scope` | Requis avant toute action réelle autorisée | Référence à une décision datée du Directeur et périmètre précis : action, entrée/sortie, destination, environnement et conditions applicables. | Le champ ne crée pas de permission; sans preuve vérifiable, rester bloqué. |
| `purpose` | Requis uniquement si le Directeur confirme le but | Formulation approuvée, limitée au cas d’usage et au mode concernés. | Ne pas déduire de finalité des documents R5 ou des scores R16. |
| `input_refs[]` | Conditionnel à une entrée réellement utilisée | Référence logique, identifiant/version, provenance documentaire, état de permission et rôle dans le run. | Ne pas copier de lignes ou payload; ne pas ouvrir, lire, hasher ni parser les artefacts R5 non-Markdown. |
| `code_ref` | Requis pour un run qui a exécuté du code | Référence immuable approuvée (commit/export/version), si le code existe et que sa référence peut être conservée. | Aucun hash de code ou contrôle de dépôt effectué dans cette tâche. |
| `config_ref` | Requis si configuration appliquée | Référence/version exacte et limitée aux paramètres nécessaires. | Pas de secret/token/URL signée/valeur confidentielle dans le manifeste. |
| `environment_ref` | Requis si un environnement d’exécution est utilisé | Versions et classe d’environnement réellement observées, sans identifiant machine privé. | Aucune machine ou environnement n’est inspecté ou supposé disponible. |
| `execution_status` | Requis pour un RunRecord existant | Enum candidat distinct du mode : `NOT_RUN`, `RUNNING`, `COMPLETED`, `FAILED`, `BLOCKED`, `UNKNOWN`. Une valeur ne peut être affirmée que par l’état observé. | Ne pas enregistrer un run inexistant; `COMPLETED` ne signifie pas accepté. |
| `evaluation_status` | Requis pour un EvaluationRecord | Enum candidat : `NOT_RUN`, `BLOCKED`, `NO_DATA`, `COMPLETED`, `ERROR`, `UNKNOWN`. Chaque statut a une définition distincte. | `NOT_RUN`, `BLOCKED` ou `NO_DATA` ne contient pas de métriques observées. |
| `measurements[]` | Seulement après mesure autorisée | Valeur, unité, support/dénominateur, fenêtre et méthode réellement observés; seuil seulement si approuvé. | Une valeur zéro n’est admissible que si elle a été mesurée; absence de valeur ne signifie pas zéro. |
| `target_mapping_status` | Conditionnel à une tâche ML | État conservateur; pour R5, garder `RAW_CODE_ONLY`; `result=-1/1` demeure opaque. Un mapping sémantique exigerait une source primaire autorisée et une décision explicite. | Ne pas créer `phishing`, `legitime`, classe positive ou claim à partir des codes. |
| `artifact_refs[]` | Seulement pour une sortie réellement créée | Références logiques vers les sorties produites et autorisées, liées à la version/run concerné. | Pas de payload ni de copie d’artefact dans le manifeste; pas de destination supposée. |
| `decision_ref` | Conditionnel à une décision effectivement prise | Décision du Directeur, version exacte, date, portée, état, motifs/conditions. | Le résultat d’un test ou l’état de complétude ne remplace pas une décision. |
| `retention_policy_ref` | Requis avant stockage d’une preuve réelle | Référence à la règle de conservation/suppression approuvée et à l’emplacement permis. | Tant que cette décision manque, pas de persistance réelle de preuves produit. |
| `error_ref` / `limitations` | Conditionnel | Référence vers un compte-rendu expurgé d’erreur/limites, si autorisé; statuts d’erreur explicites. | Aucune donnée sensible ou secret dans le message. |

### 6.2 Champs exclus du contrat minimal par défaut

Ne pas ajouter sans besoin explicite et décision du Directeur : chemins personnels, noms de fichiers contenant des données, contenus de données, exemples de lignes, secrets, URL signées, identifiants personnels, adresse IP/nom d’hôte, sérialisation du modèle, hyperparamètres détaillés, labels sémantiques, données client/interne, informations de compte, métriques de production, coûts facturés, statut de conformité ou label `APPROVED_FOR_PRODUCTION`.

Un hash ou une signature cryptographique n’est pas un champ nécessaire au premier contrat. Toute future proposition de digest doit préciser l’objet exact, la permission applicable, l’utilité, la rétention et les limites. **Aucun digest ne doit être calculé sur un artefact R5 non-Markdown.** Une empreinte, si elle était ultérieurement autorisée pour une autre sortie, ne prouverait ni droits, ni provenance, ni sûreté, ni qualité, ni approbation.

### 6.3 Règles de validation candidates

1. Champ requis absent, type invalide ou version inconnue : dossier invalide/incomplet; aucun statut d’approbation n’est attribué.
2. Référence manquante, mutable ou non résoluble selon la politique approuvée : le manifeste ne peut pas déclarer le run reproductible ou complet.
3. Référence, données, code, configuration, environnement ou protocole modifié : nouvelle version liée; toute décision associée reste limitée à l’ancienne version tant que le Directeur ne l’a pas revue.
4. `mode=SIMULATION_SYNTHÉTIQUE` : aucune métrique de modèle, donnée réelle ou performance réelle ne peut être insinuée; le rapport porte la mention de simulation.
5. `mode=RÉEL_NON_PRODUCTION` : sans référence d’autorisation datée et scope exact, état `BLOCKED` et aucune exécution.
6. `execution_status=NOT_RUN` ou `BLOCKED` : aucune mesure, artefact d’exécution ou succès réel ne peut être déclaré.
7. `evaluation_status=NO_DATA` : aucune métrique. `UNKNOWN` ne se convertit pas en zéro. Une valeur `0` exige preuve d’une mesure effective, son unité et son support.
8. Mapping de cible inconnu ou `RAW_CODE_ONLY` : aucune classe sémantique, métrique métier ou seuil par classe; `result=-1/1` reste opaque.
9. Une décision est liée à la version, au périmètre et à la date; modifier le schéma ou une référence ne propage pas une approbation.
10. Aucun mécanisme d’outil ne peut auto-approuver, débloquer ou promouvoir un objet par score, durée, champ rempli, hash ou statut technique.

## 7. Modèle d’états séparés et invariants

Le vocabulaire ci-dessous est un **point de départ à faire arbitrer**. Il s’aligne sur la nécessité de garder séparés les modes, les statuts, les mesures et les décisions; il ne remplace pas les statuts de gouvernance R14 et ne sélectionne pas le cycle de vie R6.

### 7.1 Axes de statut proposés

| Dimension | Valeurs candidates | Sens et limite |
|---|---|---|
| **Mode** | `DOCUMENTAIRE`, `SIMULATION_SYNTHÉTIQUE`, `RÉEL_NON_PRODUCTION`; production hors S2 | Indique la nature de l’activité, pas son succès ou son autorisation. Une simulation n’est pas un run ML réel. |
| **Autorisation** | `UNKNOWN`, `NOT_AUTHORIZED`, `AUTHORIZED_FOR_SCOPE` | Le dernier état n’est utilisable que si le Directeur a donné une permission datée, précise et encore applicable. La valeur n’est pas une permission par elle-même. |
| **Exécution** | `NOT_RUN`, `RUNNING`, `COMPLETED`, `FAILED`, `BLOCKED`, `UNKNOWN` | Décrit uniquement un état observé. `COMPLETED` ne signifie pas approuvé, utile ou valide. |
| **Disponibilité d’entrée** | `AVAILABLE`, `NO_DATA`, `UNKNOWN`, `NOT_APPLICABLE` | Décrit une vérification autorisée de disponibilité; ne signifie pas que la donnée est réutilisable ou permise. |
| **Évaluation** | `NOT_RUN`, `BLOCKED`, `NO_DATA`, `COMPLETED`, `ERROR`, `UNKNOWN` | Décrit le processus d’évaluation; `COMPLETED` ne donne pas un succès métier. |
| **Mesure** | `NOT_MEASURED`, `MEASURED`, `NO_DATA`, `UNKNOWN`, `ERROR` | La valeur zéro n’est pas un état manquant : elle est un résultat numérique seulement si elle a été réellement mesurée et accompagnée de son support. |
| **Décision humaine** | `NOT_REVIEWED`, `REVIEW_REQUIRED`, `APPROVED_FOR_NAMED_SCOPE`, `REJECTED` | `APPROVED_FOR_NAMED_SCOPE` n’existe qu’après décision explicite et datée du Directeur sur la version exacte. Aucun autre rôle n’approuve au titre du projet. |

**Note de vocabulaire.** `SIMULATED` n’est pas utilisé comme statut d’exécution dans cette proposition : la simulation est le mode; un statut séparé décrit si le workflow simulé a été exécuté ou non. La nomenclature finale doit être cohérente avec R14 et approuvée avant le code.

### 7.2 Invariants métier candidats

| ID | Invariant | Oracle attendu si un test futur est autorisé |
|---|---|---|
| INV-01 | Un mode documentaire ou simulé n’est jamais présenté comme run réel. | Toute sortie identifie le mode; aucune métrique ML réelle n’apparaît pour une simulation. |
| INV-02 | Une action réelle sans autorisation explicite du Directeur pour la portée exacte reste bloquée. | Demande d’action refusée/`BLOCKED`; aucune exécution ou effet externe n’a lieu. |
| INV-03 | `NOT_RUN`, `BLOCKED`, `NO_DATA`, `UNKNOWN`, `ERROR` et valeur numérique zéro restent distincts. | Chaque entrée produit l’état correspondant; pas de coercition vers `0`, `PASS` ou succès. |
| INV-04 | Une référence ou version manquante interdit de déclarer le manifeste complet pour le besoin concerné. | Validation incomplète avec champ/référence manquante; aucune validation de complétude. |
| INV-05 | Aucune décision d’approbation n’est inférée d’un statut technique, score, mesure, hash ou délai. | Pas de transition vers un état approuvé sans décision datée du Directeur. |
| INV-06 | Un changement d’entrée, code, configuration, environnement, schéma ou protocole crée une nouvelle version logique. | La décision antérieure reste liée à sa version; dossier modifié requiert revue. |
| INV-07 | Le contrat ne lit, ne parse et ne calcule aucune empreinte d’artefact R5 non-Markdown. | Le flux de test utilise au besoin une donnée sentinelle synthétique, jamais un chemin ou octet R5 réel. |
| INV-08 | Le mapping de `result=-1/1` n’est pas déduit et aucun label métier n’est produit. | Un code brut reste opaque; tout champ de classe/mapping reste absent ou `UNKNOWN`/`RAW_CODE_ONLY`. |
| INV-09 | Les références de données/artefacts ne contiennent ni payload ni secret. | Sortie sérialisée expurgée; toute entrée contenant un secret fictif autorisé est masquée/rejetée selon l’oracle approuvé. |
| INV-10 | Un objet non existant ne reçoit pas d’ID d’enregistrement réel. | Aucun `RunRecord`, résultat d’évaluation ou artefact n’est créé par simple préparation d’un plan. |
| INV-11 | Une décision du Directeur est bornée par la version, la portée et les conditions qu’elle nomme. | L’usage d’une décision hors scope ou sur une version modifiée reste refusé/bloqué. |
| INV-12 | Une erreur, un test non exécuté ou un état vide n’est jamais converti en succès. | Sortie garde le statut exact et une cause, sans présenter l’absence comme preuve positive. |

Ces invariants sont candidats jusqu’à revue du Directeur. Les critères d’acceptation et les champs exacts doivent être figés avant l’écriture de tout test futur; les noms `INV-01` à `INV-12` servent uniquement à la traçabilité documentaire de S2.

## 8. Matrice des cas à concevoir avant le code

Les cas ci-dessous sont des **intentions de test futures**, pas des tests écrits ou exécutés. Chaque cas produit resterait bloqué tant que le Directeur n’a pas approuvé les critères, les fixtures, l’environnement et une autorisation R14 précise. Les cas R14 correspondants conservent leur statut existant; cette roadmap ne modifie pas leur matrice.

| ID candidat S2 | Type futur | Précondition / entrée de test | Oracle à faire approuver avant code | Statut actuel du test produit |
|---|---|---|---|---|
| S2-T01 | Contrat / validation | Manifeste sans `schema_version` ou `record_type`. | Refus de validation ou statut incomplet défini; aucune décision d’approbation. | `BLOCKED` |
| S2-T02 | Contrat / version | Version de schéma reconnue, inconnue, ou non compatible. | Version supportée acceptée; version inconnue refusée ou bloquée sans transformation silencieuse. | `BLOCKED` |
| S2-T03 | Contrat / identifiant | Demande de créer un identifiant de run sans exécution réelle ou simulée autorisée. | Aucun `RunRecord`/`run_id` réel n’est créé; une demande reste une demande. | `BLOCKED` |
| S2-T04 | Références / provenance | Référence candidate absente, mutable, incomplète ou impossible à résoudre selon la règle approuvée. | Le dossier ne peut pas être déclaré complet/reproductible; cause explicite. | `BLOCKED` |
| S2-T05 | États / séparation | Combinaisons de mode documentaire, simulation et réel non-production avec statuts correspondants. | Mode et exécution sont distincts; jamais de simulation présentée comme résultat réel. | `BLOCKED` |
| S2-T06 | Autorisation / transition | Tentative d’action réelle sans décision écrite du Directeur, scope ou condition requis. | Refus/`BLOCKED`; aucun effet d’exécution; preuve d’arrêt expurgée. | `BLOCKED` |
| S2-T07 | Données manquantes | Cas `NO_DATA`, `UNKNOWN`, erreur d’accès et entrée vide. | États distincts; aucune conversion automatique en zéro ou résultat valide. | `BLOCKED` |
| S2-T08 | Mesure zéro | Une fixture synthétique autorisée avec zéro réellement mesuré, distincte d’absence de donnée. | Zéro n’est affiché que comme mesure observée avec unité/support; `NO_DATA` reste séparé. | `BLOCKED` |
| S2-T09 | Résultat non exécuté | `NOT_RUN` ou `BLOCKED` sans métrique ni artefact réel. | Aucune métrique, sortie ML ou preuve de succès ne peut être associée au résultat inexistant. | `BLOCKED` |
| S2-T10 | Sémantique R5 | Valeur sentinelle synthétique opaque, sans ouverture/accès aux fichiers R5. | Aucune classe ou sens métier n’est inféré; documentation conserve `RAW_CODE_ONLY` et `result=-1/1` opaque. | `BLOCKED` |
| S2-T11 | Décision humaine | Statut technique `COMPLETED`, score ou manifeste complet sans décision du Directeur. | Aucun `APPROVED_FOR_NAMED_SCOPE`; état `NOT_REVIEWED`/`REVIEW_REQUIRED` selon règle approuvée. | `BLOCKED` |
| S2-T12 | Portée d’approbation | Décision sur version A, puis demande liée à version B ou à un autre usage. | Décision non transférée; version B/autre scope reste en revue ou bloqué. | `BLOCKED` |
| S2-T13 | Changement de référence | Modifier une entrée, configuration ou protocole après revue. | Ancienne décision reliée à ancienne version; nouveau dossier exige nouvelle revue si le Directeur le décide. | `BLOCKED` |
| S2-T14 | Minimisation | Champ contenant un chemin personnel, secret, token ou payload fictif explicitement autorisé pour le test. | Donnée non conservée/non divulguée selon règle approuvée; test sur fixtures sentinelles seulement. | `BLOCKED` |
| S2-T15 | Erreur sérialisation | Champ invalide, type inattendu, fichier tronqué ou format mal formé dans une fixture synthétique autorisée. | Erreur explicite et état exact; aucune valeur inventée ni statut de succès. | `BLOCKED` |
| S2-T16 | Revue du contrat | Comparaison du contrat candidat aux exigences que le Directeur a effectivement approuvées. | Chaque critère a une source, un champ/test ou un blocage; les R15 non approuvées restent explicitement candidates. | `REVIEW REQUIRED` |

**État de ces cas :** aucune ligne n’est un résultat. Les cas S2-T01–T15 sont bloqués comme tests produit; S2-T16 est une revue documentaire proposée et nécessite la décision/revue du Directeur. Il n’existe pas de `PASS` produit S2 à cette étape. La QA documentaire locale des fichiers de roadmap est séparée et ne vaut pas test produit.

### Ordre obligatoire de préparation des tests futurs

1. Le Directeur statue sur le périmètre métier et les exigences R15 pertinentes.
2. Le stagiaire prépare le contrat et les invariants candidats; le Directeur corrige ou refuse.
3. Les cas, données synthétiques, oracles, arrêts et preuves sont rédigés avant le code et soumis au Directeur.
4. Le Directeur autorise ou refuse séparément le développement, puis autorise ou refuse le plan de test et chaque exécution nécessaire.
5. Seulement après autorisation, les tests seraient écrits, revus, puis exécutés dans l’environnement et sur les fixtures exacts permis.
6. Les résultats conservent un statut gouverné et une preuve bornée; le présent plan ne met aucun résultat à jour.

## 9. Découpage en sous-sprints

Les sous-sprints sont ordonnés pour figer le vocabulaire et les tests **avant** toute implémentation future. Leur enveloppe reprend celle de la roadmap générale : **12–18 h** de travail de S2; les attentes de décision, l’autorisation, les corrections externes et le travail des autres personnes ne sont pas inclus.

| Sous-sprint | Sujet | Effort indicatif | Résultat documentaire principal |
|---|---|---:|---|
| **S2.1** | Porte d’entrée, portée et traçabilité | 1,5–2 h | Fiche d’entrée et disposition des dépendances; `BLOCKED` si aucune décision S0/S1. |
| **S2.2** | Objets métier minimaux et frontières | 2–3 h | Dictionnaire des objets candidats, relations et exclusions. |
| **S2.3** | Manifeste candidat, versions et références | 2–3 h | Contrat de champs/versionnement et règles de complétude, sans sérialisation réelle. |
| **S2.4** | Modèle d’états, transitions et invariants | 2,5–3,5 h | Vocabulaire et tableau d’invariants à faire arbitrer par le Directeur. |
| **S2.5** | Cas de tests et oracles pré-code | 2–3 h | Matrice des cas négatifs/positifs avec données/fixtures et portes; aucun test produit exécuté. |
| **S2.6** | Revue, traçabilité et décision de conception | 1–2 h | Dossier de choix retenus, ouverts, refusés, versionné et revu par le Directeur. |
| **S2.7** | Porte de sortie et prochaine autorisation | 1–1,5 h | État de sortie `READY_FOR_DECISION`, `REWORK` ou `BLOCKED`; mandat séparé requis pour la réalisation. |
| **Total** |  | **12–18 h** | **2–3 semaines d’effort indicatives à 6–10 h/semaine; attente exclue.** |

Charge basse : 1,5 + 2 + 2 + 2,5 + 2 + 1 + 1 = **12 h**. Charge haute : 2 + 3 + 3 + 3,5 + 3 + 2 + 1,5 = **18 h**. Ces valeurs conservent la charge S2 de la roadmap de référence; elles ne constituent ni un calendrier garanti ni un chiffrage monétaire du temps du stagiaire.

## 10. Sous-sprints détaillés

### S2.1 — Porte d’entrée, portée et traçabilité

**But.** S’assurer que le modèle de domaine répond uniquement à un besoin et à des exigences que le Directeur a décidés, et qu’aucune proposition S0/S1/R15/R16 n’est interprétée comme autorisation.

**Travail documentaire du stagiaire**
1. Relever les décisions datées S0 et S1 disponibles, leur version et portée; noter `OPEN`, `UNKNOWN` ou `BLOCKED` là où aucune réponse n’est documentée.
2. Extraire uniquement les besoins de manifeste/traçabilité qui figurent dans les exigences expressément approuvées; lier les autres à leur ID R15 en tant que candidat.
3. Délimiter ce qui pourrait être décrit en S2 : demande, run, références, évaluation, sortie et décision humaine.
4. Établir la liste des conditions empêchant l’implémentation, les tests, le stockage ou la manipulation d’entrées.
5. Vérifier que le résultat S2 ne nécessite pas de choisir une base, un outil de registre, un runner ou une destination non décidée en S1.

**Questions adressées au Directeur**
- Quelle décision S0/S1 datée constitue l’entrée autorisée de S2 et quel scope précis couvre-t-elle?
- Quelles exigences R15 sont approuvées pour les contrats, références, exécutions et preuves; lesquelles restent candidates ou refusées?
- S2 doit-il seulement spécifier un dossier documentaire, ou préparer aussi un manifeste de run futur? Si ce point reste ouvert, faut-il bloquer toute conception détaillée?
- Quelles activités sont interdites explicitement dans ce sprint, en plus des interdictions permanentes ci-dessus?

**Livrables.** Fiche d’entrée S2; tableau `décision / version / portée / statut / dépendance`; traçabilité des exigences; liste des blocages sans autorisation implicite.

**Critère de sortie.** Les décisions et exigences utilisées sont référencées précisément; si l’approbation de S0/S1 ou de R15 manque, le sous-sprint s’arrête en `BLOCKED` pour les choix concernés et ne formule qu’une proposition documentaire.

**Dépend de.** S0/S1 et disposition des exigences; aucun accès technique.

**Effort.** 1,5–2 h. **Coût :** aucun achat/service prévu; budget et coût global restent `UNKNOWN`.

### S2.2 — Objets métier minimaux et frontières

**But.** Définir les concepts et leurs relations sans transformer le modèle conceptuel R12/R6 en schéma produit actif.

**Travail documentaire du stagiaire**
1. Soumettre au Directeur la liste candidate des objets de la section 5 et le besoin précis servi par chacun.
2. Pour chaque objet, indiquer existence, champs minimaux, références entrantes/sortantes, états, provenance et conditions de création.
3. Distinguer une `RunRequest` (intention) d’un `RunRecord` (événement réel/simulé qui a effectivement eu lieu).
4. Distinguer une référence à un artefact d’un artefact lui-même; ne pas créer un objet de modèle ou de run inexistant.
5. Éliminer ou remettre à plus tard tout objet qui n’est pas relié à un critère approuvé (ex. registry, endpoint, utilisateur, rôle générique, système de notifications, modèle de production).
6. Inscrire explicitement les relations interdites par défaut : autorisation implicite, promotion, métrique générée depuis un état, propagation d’approbation entre versions.

**Questions adressées au Directeur**
- Les six objets candidats sont-ils nécessaires, ou certains sont-ils à fusionner/retirer?
- Une demande pré-exécution doit-elle être persistée? Si non, la distinguer comme simple document préparatoire.
- Qu’est-ce qui constitue l’événement autorisé à créer un enregistrement `RunRecord`?
- Une décision est-elle consignée dans le même dossier ou référencée vers un document décisionnel séparé?
- Quel vocabulaire est acceptable en français ou en anglais, sans reprendre des rôles génériques non décidés?

**Livrables.** Diagramme conceptuel, dictionnaire des objets, tableau des cardinalités et conditions d’existence; questions ouvertes consignées.

**Critère de sortie.** Chaque objet a un besoin explicite, une autorité de décision identifiée (le Directeur) et une règle de création; aucun objet de production ou rôle supplémentaire n’est introduit. Sans accord, le modèle demeure `REVIEW REQUIRED`.

**Dépend de.** S2.1 et les décisions métier; aucun code, outil ou donnée.

**Effort.** 2–3 h. **Coût :** aucun service choisi; stockage et rétention non chiffrés.

### S2.3 — Manifeste candidat, versions et références

**But.** Définir le minimum de métadonnées qui relie des preuves exactes, sans choisir le mécanisme de stockage ni recopier de données sensibles.

**Travail documentaire du stagiaire**
1. Transformer le dictionnaire d’objets retenu en dictionnaire de champs : type, requêté, format, condition d’existence, validation, provenance et impact si absent.
2. Proposer une version de schéma explicite, distincte de la version du code, du modèle et des données.
3. Définir des références logiques avec version exacte; distinguer l’identifiant de référence du chemin physique et de l’accès à la ressource.
4. Préparer les règles sur champs inconnus, champs supplémentaires, valeurs nulles/absentes, champs obligatoires et compatibilité ascendante; proposer un traitement d’évolution sans migration silencieuse.
5. Identifier les champs de données minimaux; exclure payloads, secrets, chemins personnels et détails machine non nécessaires.
6. Évaluer JSON comme option de sérialisation seulement si S1 ne l’a pas déjà décidé. Ne pas choisir SQLite, PostgreSQL, MLflow, DVC ou tout stockage par défaut.
7. Décrire les références d’entrée, code, configuration, environnement, protocole, évaluation et sortie seulement lorsqu’elles existent et que leur collecte est autorisée.

**Questions adressées au Directeur**
- Quelles métadonnées sont nécessaires pour son besoin concret et lesquelles sont interdites ou superflues?
- L’identifiant logique est-il une référence vers un document autorisé, un commit/version ou un identifiant interne? Quel standard est accepté?
- Quel emplacement, droit d’accès et délai de conservation seraient approuvés pour une preuve réelle? Tant qu’ils sont inconnus, rien n’est stocké.
- Le format JSON présenté comme candidat en S1 est-il accepté, modifié ou reporté? Si la décision manque, garder le contrat indépendant du format.
- Faut-il inclure une empreinte d’une sortie future? Si oui, quelle sortie exacte, quelle permission, quelle valeur ajoutée et quelle rétention? Aucun hash d’un artefact R5 non-Markdown n’est permis.

**Livrables.** Dictionnaire de champs versionné comme document de proposition; règle de référence/identité; liste de validations et de décisions de compatibilité; option de format avec raisons.

**Critère de sortie.** Les champs ne supposent ni accès, ni autorisation, ni rétention; les versions et références manquantes bloquent explicitement la complétude; aucun outil ou dépôt opérationnel n’est choisi par inférence.

**Dépend de.** S2.2 et décision S1 sur les contraintes de stack/format; aucune sérialisation ou vérification de fichier.

**Effort.** 2–3 h. **Coût :** aucun frais direct estimé; la destination et le coût total sont `UNKNOWN`.

### S2.4 — Modèle d’états, transitions et invariants

**But.** Empêcher qu’un état de processus, une métrique, une absence de donnée ou une décision humaine soit confondue avec une autre.

**Travail documentaire du stagiaire**
1. Comparer les propositions d’états R6 et les règles R14 sans les adopter automatiquement.
2. Faire arbitrer les axes séparés : mode, autorisation, exécution, disponibilité d’entrée, évaluation, mesure et décision humaine.
3. Pour chaque état, écrire définition, condition d’entrée, transitions permises/interdites, preuve requise et effet d’un manque d’information.
4. Construire le graphe de transitions minimal, incluant le blocage et le refus; aucune transition vers une approbation ou une production n’est incluse par défaut.
5. Vérifier les combinaisons incohérentes, par exemple `NOT_RUN` + métrique réelle, `NO_DATA` + résultat zéro, simulation + claim réel, `APPROVED` sans décision du Directeur ou autorisation générale déduite d’un champ rempli.
6. Établir une table de priorité d’affichage quand plusieurs états coexistent, uniquement si le besoin l’exige; sinon garder les dimensions distinctes au lieu de les fusionner.
7. Lier chaque invariant à une source candidate ou à une décision du Directeur et définir un oracle qui peut être vérifié sans ambiguïté.

**Questions adressées au Directeur**
- Les états et noms candidats de la section 7 sont-ils suffisamment distincts et compréhensibles?
- Quel événement précis prouve qu’une autorisation est encore valide et applicable à la portée demandée?
- Quel état faut-il afficher quand une version ou une source est inconnue? Faut-il conserver plusieurs causes de blocage?
- Une décision `APPROVED_FOR_NAMED_SCOPE` est-elle utile dans S2, ou une simple référence documentaire à une décision du Directeur suffit-elle?
- Quels événements obligent une nouvelle revue? Le document propose changement de version, scope, entrée, code, configuration, environnement ou protocole; le Directeur doit confirmer.

**Livrables.** Dictionnaire d’états, diagramme des transitions candidates, matrice d’invariants et cas limites; liste de décisions restant au Directeur.

**Critère de sortie.** Chaque état peut être expliqué sans le confondre avec un mode, une mesure, un résultat de test ou une décision. Toute transition sensible exige une référence explicite à une autorisation/décision; sinon état `BLOCKED`.

**Dépend de.** S2.2 et S2.3; aucun service d’identité, aucune action réelle.

**Effort.** 2,5–3,5 h. **Coût :** aucun achat/service prévu; coût global `UNKNOWN`.

### S2.5 — Cas de tests et oracles avant le code

**But.** Préparer des tests qui détectent les violations du contrat et des invariants avant toute future implémentation, conformément à R14.

**Travail documentaire du stagiaire**
1. Pour chaque critère approuvé, définir identifiant, préconditions, entrée/fixture permise, sortie attendue, tolérance, statut prévu et preuve.
2. Couvrir les cas positifs strictement nécessaires, les erreurs de schéma, références manquantes, transitions interdites, inconnues, `NO_DATA`, `NOT_RUN`, zéro mesuré, changement de version et refus d’autorisation.
3. Distinguer les tests documentaires statiques d’un test produit; ne pas transformer la QA de ces notes en couverture du code futur.
4. Spécifier une stratégie de fixture synthétique indépendante de R5; aucune fixture ou donnée réelle n’est créée tant que le Directeur ne l’a pas expressément autorisée.
5. Laisser à `BLOCKED` tout cas qui exige un code, un environnement, une donnée, un compte, un service ou une permission non confirmés.
6. Définir la preuve nécessaire pour conclure `PASS`/`FAIL` après une future exécution autorisée, et la règle d’arrêt en cas de divergence ou de fuite de données.
7. Faire approuver les cas et oracles par le Directeur avant le code futur; ne sélectionner aucun framework ou runner non décidé en S1.

**Questions adressées au Directeur**
- Quels cas sont des critères obligatoires et lesquels sont seulement des défenses de conception?
- Le protocole de fixtures synthétiques est-il autorisé et indépendant des données du projet?
- Quel est l’oracle exact pour `UNKNOWN`, `NO_DATA`, erreur, zéro mesuré, `BLOCKED` et refus d’autorisation?
- Quelle preuve peut être conservée, où, par qui (Directeur ou stagiaire dans sa mission autorisée), pendant combien de temps?
- Quels tests ne doivent jamais être exécutés dans ce sprint, même après le plan (ex. accès machine, traitement R5, scan, transfert, production)?

**Livrables.** Matrice de cas S2-T01–T16 revue, fiches d’oracle, protocole de fixtures si autorisé, liste des cas à rester bloqués; aucun rapport d’exécution produit.

**Critère de sortie.** Les cas et oracles sont écrits et relus avant le code; les R15 non approuvées restent candidates; aucun test ne revendique un statut `PASS` sans preuve et permission R14.

**Dépend de.** S2.1–S2.4, décision sur les exigences et les fixtures; aucun test produit dans la rédaction actuelle.

**Effort.** 2–3 h. **Coût :** aucun outil/service ou licence sélectionné; dépenses éventuelles non autorisées et non chiffrées.

### S2.6 — Revue, traçabilité et décision de conception

**But.** Remettre au Directeur un dossier cohérent, complet au regard des questions décidées et explicite sur les inconnues.

**Travail documentaire du stagiaire**
1. Relier chaque objet, champ, état et invariant à une exigence approuvée, une référence documentaire ou une décision réservée.
2. Vérifier qu’aucun champ n’a été ajouté sans nécessité, qu’aucune exigence candidate R15 n’a été transformée en décision et qu’aucun score R16 n’a été utilisé comme approbation.
3. Présenter au Directeur les options de format, versionnement, identifiants, stockage et rétention sans les choisir si elles n’ont pas été décidées.
4. Documenter les commentaires, corrections et arbitrages par date/version; garder visibles les éléments refusés, reportés et non décidés, sans les supprimer ni les faire disparaître.
5. Vérifier la cohérence entre le contrat, les états, les cas de test, les portes et la terminologie de R14.

**Questions adressées au Directeur**
- Approuvez-vous, modifiez-vous, reportez-vous ou refusez-vous chaque objet, champ, état et invariant dans la version considérée?
- Quel choix est explicitement pris pour la forme du manifeste et pour sa destination future, si cette décision est dans votre mandat?
- Les tests planifiés et les preuves prévues correspondent-ils à votre besoin? Y a-t-il un cas à exclure?
- Quel est le statut de sortie par décision : `ACCEPTED_FOR_NEXT_DESIGN`, `REWORK`, `DEFERRED`, `NO-GO` ou `BLOCKED`? Le statut choisi ne vaut pas autorisation de code/test.

**Livrables.** Matrice de traçabilité, journal de revue/version, décisions du Directeur ou registre d’éléments ouverts; liste des contradictions/non-décisions.

**Critère de sortie.** Toute décision explicite est limitée à son objet et sa date; une réponse manquante reste ouverte. Aucun document ne dit « approuvé » lorsque seule une recommandation ou une revue est disponible.

**Dépend de.** S2.1–S2.5 et réponse du Directeur; aucune décision à sa place.

**Effort.** 1–2 h. **Coût :** aucun coût de service ou d’achat ajouté; coût du temps non monétisé.

### S2.7 — Porte de sortie et prochaine autorisation

**But.** Déterminer si le résultat de S2 est un plan prêt à décision, une reprise documentaire ou un blocage; séparer explicitement la revue du contrat de toute permission de construire ou tester.

**Travail documentaire du stagiaire**
1. Vérifier les critères de sortie ci-dessous et la traçabilité des preuves documentaires.
2. Déclarer l’état exact de chaque dépendance : décidée, ouverte, bloquée ou non applicable avec raison.
3. Préparer une demande séparée au Directeur s’il souhaite autoriser le développement futur; énumérer le périmètre, les fichiers, outils, environnement, données/fixtures, tests et actions permises/interdites.
4. Ne pas convertir `ACCEPTED_FOR_NEXT_DESIGN` ou `REVIEW REQUIRED` en `GO` de code, test ou exploitation.
5. En l’absence d’autorisation, conserver S2 comme dossier de conception et l’implémentation comme étape future non commencée.

**Questions adressées au Directeur**
- Le dossier est-il complet pour la conception, doit-il être corrigé, reporté ou abandonné?
- Autorisez-vous un sous-sprint distinct de développement? Si oui, quel périmètre exact et quelles limites?
- Autorisez-vous séparément les tests nécessaires, sur quelles fixtures et dans quel environnement?
- La suite doit-elle rester en simulation documentaire, attendre les décisions de S0/S1 ou s’arrêter?

**Livrables.** Fiche de sortie S2; tableau des critères acceptés/non acceptés; décision de suite; demande de mandat distinct le cas échéant.

**Critère de sortie.** Le statut est un des états explicites ci-dessous; aucune autorisation n’est supposée. Sans décision du Directeur, le résultat reste `BLOCKED` ou `REVIEW REQUIRED`.

**Dépend de.** S2.6 et décision du Directeur; aucun développement ou test dans ce document.

**Effort.** 1–1,5 h. **Coût :** aucun achat/service; total inconnu si une suite est ultérieurement envisagée.

## 11. Questions de décision à adresser au Directeur

| ID documentaire | Question d’arbitrage | Décision attendue / défaut prudent |
|---|---|---|
| S2-Q01 | Quelle décision S0/S1 datée autorise la conception de S2 et quel périmètre couvre-t-elle? | Sans décision, rester en planification documentaire; pas de GO implicite. |
| S2-Q02 | Quelles exigences R15 sont formellement approuvées pour le manifeste et les états? | Toute autre ligne reste candidate/open. |
| S2-Q03 | Le livrable est-il un dossier documentaire, un contrat de schéma, un manifeste futur ou une combinaison? | Si non décidé, ne pas implémenter un format ou un registre. |
| S2-Q04 | Quels objets parmi demande, exécution, référence, évaluation, artefact et décision sont nécessaires? | Ne garder que les objets reliés à un besoin approuvé. |
| S2-Q05 | JSON ou autre forme? Quelle version et quelle règle de compatibilité? | La proposition S1 n’est pas adoptée; rester neutre au format. |
| S2-Q06 | Quel format d’identifiant, de version et de référence logique est autorisé? | Aucun identifiant de run ou d’artefact créé avant son existence. |
| S2-Q07 | Où un manifeste/résultat réel pourrait-il être conservé, avec quels accès et quelle rétention? | Sans destination/politique confirmée, ne rien stocker. |
| S2-Q08 | Quelles données ou fixtures synthétiques sont autorisées, pour quel usage et quelle source? | Pas de données R5, client ou internes; aucune fixture créée sans accord exprès. |
| S2-Q09 | Quels statuts et transitions sont compris et acceptables? | Garder les dimensions séparées et bloquer les ambiguïtés. |
| S2-Q10 | Quels critères de test doivent être écrits, et qui confirme les oracles? | Le Directeur décide; cas écrits avant code et aucune exécution sans autorisation R14. |
| S2-Q11 | Quels éléments d’une décision doivent être liés à une version et à un scope? | Aucune décision ne se transfère à une autre version ou finalité par défaut. |
| S2-Q12 | Le Directeur souhaite-t-il autoriser une étape distincte de code/tests après S2? | Réponse séparée, mandat détaillé obligatoire; S2 lui-même n’autorise rien. |

Ces questions sont propres au dossier S2 et ne modifient pas les registres centraux des questions ouvertes. Toute réponse doit être conservée avec sa date, sa portée et la version du document, sans extrapolation.

## 12. Traçabilité vers R15, R14 et les documents de conception

| Sujet S2 | Références candidates | Apport au plan S2 | Limite conservée |
|---|---|---|---|
| Provenance, droits et finalité des entrées | R15-REQ-003–006; R14 `DATA-001`, `ML-001` | La référence à une source et sa permission sont distinctes; un mapping/protocole exige une preuve propre. | R15 reste candidat; R5 non-Markdown n’est pas consulté; aucun nouvel usage n’est autorisé. |
| Références exactes et lineage | R15-REQ-007/008/020; R14 `INT-001`, `ML-004` | Relier versions, références, run, évaluation et artefact quand ils existent. | Pas de registre actif, de chaîne testée ou d’outil choisi. |
| Autorisation et transitions sensibles | R15-REQ-009/012/024; R14 `DOM-001`, `UNIT-002` | Les transitions sont explicitement gardées et requièrent une décision dans sa portée. | Aucun rôle tiers; les exigences et l’autorité restent à approuver par le Directeur. |
| Modes, inconnues, absence et mesures | R15-REQ-010/013; R14 `UNIT-001`, `API-002` | Distinguer mode, statut, `UNKNOWN`, `NO_DATA`, erreur et zéro mesuré. | Cas futurs; aucun résultat ni seuil n’est établi. |
| Recette, preuve et distinction simulation/réel | R15-REQ-021/025; R14 `REQ-001`, `DEMO-001`, `REC-001` | Une sortie de S2 ne peut pas valider la recette ou convertir une simulation en succès. | Aucun test produit R14 n’est exécuté; aucun scénario de démo n’est autorisé ici. |
| Schéma et objets conceptuels | R6 `R6_SCHEMA_METADATA.md`, `R6_MODELE_ETATS_CYCLE_VIE.md`, R12/R16 | Fournissent des options conceptuelles à comparer et à réduire. | Aucune adoption automatique; aucun outil ou modèle de rôle générique repris sans décision. |

Les statuts existants de R14 restent ceux de la matrice R14. Les identifiants `S2-T01–T16`, `INV-01–12` et `S2-Q01–12` sont des clés documentaires de ce plan, pas des IDs ajoutés aux registres R14, R15 ou aux décisions officielles.

## 13. Risques et mesures de maîtrise

| Risque | Conséquence possible | Réponse documentaire / porte |
|---|---|---|
| Contrat proposé interprété comme exigence approuvée | Code futur construit sur des suppositions. | Marquer chaque champ/état `CANDIDATE`; obtenir une décision datée du Directeur. |
| Manifestes complets en apparence mais sans source/permission | Traçabilité trompeuse ou usage non autorisé. | Référencer séparément la provenance et la décision; bloquer si une preuve manque. |
| Confusion entre mode, exécution, mesure et décision | Simulation, absence ou erreur présentée comme succès. | Axes séparés, invariants et cas négatifs avant le code. |
| Identifiants créés pour runs/artefacts fictifs | Fausse preuve de traitement ou d’enregistrement. | Ne créer les objets de résultat qu’après une activité réelle ou simulée expressément autorisée. |
| Référence mutable ou version absente | Impossibilité d’établir ce qui a été exécuté ou revu. | Bloquer la complétude; décider la stratégie de versionnement avant l’implémentation. |
| Persistance ou rétention présumée | Fuite, conservation excessive ou suppression non maîtrisée. | Aucune destination réelle sans décision de localisation, accès et durée par le Directeur. |
| Sémantique attribuée à `result=-1/1` | Résultat R5 réinterprété au-delà de `RAW_CODE_ONLY`. | Ne pas ouvrir les artefacts; codes opaques; aucune classe ou métrique sémantique. |
| Test plan pris pour test passé | Faux signal d’assurance ou de conformité. | Distinguer `REVIEW REQUIRED`/`BLOCKED` et résultats; aucun `PASS` sans exécution autorisée et preuve. |
| Autorisation de conception prise pour GO d’implémentation | Accès, installation ou test hors portée. | Mandat distinct, précis et daté pour code et pour tests; contrôler les limites avant toute action. |
| Effort dépasse 18 h sans arbitrage | Dérive de charge ou scope creep. | Stopper à l’enveloppe 12–18 h; tout changement de périmètre/estimation est soumis au Directeur et documenté. |

## 14. Coûts, calendrier et effort

- **Effort S2 de référence :** 12–18 h, inchangé par rapport à la roadmap générale; découpage S2.1–S2.7 totalisé en section 9.
- **Durée indicative :** environ 2–3 semaines à 6–10 h/semaine, hors temps d’attente du Directeur, accès, approbations et dépendances.
- **Coût direct prévu pour la rédaction documentaire :** aucun achat, abonnement, compte ou service n’est proposé.
- **Total projet :** `UNKNOWN`. Aucun budget, prix de stockage, frais de licence, matériel, énergie, support ou coût de conservation n’est inféré.
- **Valorisation du travail :** l’enveloppe horaire vient de la roadmap de référence; aucun taux, salaire ou coût monétaire de temps de travail n’est calculé ni imputé.
- Toute dépense future, y compris une licence ou un service associé au format/stockage, exige une décision et une autorisation distinctes du Directeur.

## 15. Portes d’entrée, critères de sortie et statuts de décision

### Porte d’entrée avant S2 de réalisation

La phase de conception/développement de S2 reste bloquée jusqu’à ce que le Directeur ait explicitement statué sur :

1. l’entrée S0/S1, le besoin et la portée;
2. les exigences R15 applicables et leur état d’approbation;
3. les objets, champs, états et transitions qui doivent être spécifiés;
4. le format de manifeste, versionnement et références, si le choix est nécessaire;
5. le lieu, les permissions d’accès et la rétention avant toute persistance;
6. les fixtures et leur autorisation, en excluant R5 non-Markdown;
7. les cas/oracles à écrire avant le code;
8. le mandat de développement et, séparément, celui de test, si une réalisation est demandée.

Une réponse partielle ne lève que la condition nommée. Aucun silence ou absence de réponse n’est un accord tacite.

### Sortie documentaire de S2

S2 peut être remis **pour revue** lorsque :

- les propositions de domaine sont minimales, avec leur finalité et leur condition d’existence;
- chaque champ et état a une définition, une source/décision ou un statut `OPEN/UNKNOWN`;
- mode, autorisation, exécution, disponibilité, évaluation, mesure et décision sont distincts;
- les règles de référence/versionnement interdisent d’inventer un run, un artefact ou une décision;
- les cas et oracles futurs sont formulés avant le code, avec les dépendances explicites;
- les liens aux exigences candidates et aux statuts R14 ne sont pas réinterprétés;
- la revue documentaire et les liens/tableaux de ce plan sont cohérents.

Cette sortie ne vaut ni approbation du contrat métier, ni autorisation de développement, test, installation, donnée ou stockage réel.

### Sortie de réalisation éventuelle (future et non autorisée ici)

Une réalisation S2 distincte ne pourrait être considérée achevée que si le Directeur a autorisé son périmètre et si les critères approuvés, le schéma, la validation, les cas de tests pré-code, les preuves, les limites et les décisions sont documentés. Tout cas non exécuté resterait `NOT RUN` ou `BLOCKED` selon sa condition; aucun état ne serait promu à `PASS` par absence de résultat. La sortie S2 ne permettrait pas un déploiement ou un usage de production.

### États de sortie documentaire proposés

| État | Sens dans ce dossier | Ce que l’état n’autorise pas |
|---|---|---|
| `READY_FOR_DIRECTOR_REVIEW` | Le dossier est cohérent pour arbitrage; propositions non approuvées. | N’autorise ni code, test, stockage réel, achat ou opération. |
| `REVIEW REQUIRED` | Une décision humaine du Directeur est nécessaire pour conclure une partie du contrat. | Ne signifie pas que la décision sera favorable. |
| `REWORK` | Le Directeur demande des corrections documentaires ou une réduction de scope. | Ne vaut pas autorisation d’implémentation. |
| `DEFERRED` | La suite est reportée par décision explicite; raisons/conditions restent visibles. | Ne vaut ni approbation ni refus d’un usage hors du scope indiqué. |
| `NO-GO` | Le Directeur refuse explicitement le périmètre S2 ou sa suite envisagée. | Ne permet pas de continuer sous un autre nom ou par défaut. |
| `BLOCKED` | Une dépendance ou autorisation manque; l’activité dépendante ne commence pas. | N’est pas un échec de test et ne peut pas être effacé par délai. |

Le statut actuel, faute d’approbation formelle documentée de réalisation, demeure **`BLOCKED — planification documentaire seulement`**.

## 16. Références internes

- [Roadmap générale S0–S7](../ROADMAPS_ET_AUDIT/ROADMAP_EM_MLOPS_DEPLOY.md) — séquence, portée et enveloppe S2 de 12–18 h.
- [Sprint 0 — Cadrage, besoin et portes de décision](SPRINT_0_CADRAGE_ET_DECISIONS.md) — dépendances et décisions requises avant S1/S2.
- [Sprint 1 — Stack, versions, machine et coûts](SPRINT_1_STACK_VERSIONS_MACHINE_COUTS.md) — choix candidat de format, stack, versions et stockage à arbitrer.
- [R15 — Exigences consolidées](../10_SYNTHESE_ET_TRACABILITE/R15_EXIGENCES_CONSOLIDEES.md) et [matrice R15](../10_SYNTHESE_ET_TRACABILITE/R15_MATRICE_TRACABILITE.md) — exigences candidates, pas baseline approuvée.
- [R14 — Stratégie de tests et recette](../09_UX_TESTS_ET_QUALITE/R14_STRATEGIE_TESTS_ET_RECETTE.md) et [matrice R14](../09_UX_TESTS_ET_QUALITE/R14_MATRICE_PREUVES_DEMO.md) — tests produit non autorisés/non exécutés; statuts de référence conservés.
- [R6 — Schéma de métadonnées](../05_ML_TRACKING_ET_ARTEFACTS/R6_SCHEMA_METADATA.md), [cycle d’états](../05_ML_TRACKING_ET_ARTEFACTS/R6_MODELE_ETATS_CYCLE_VIE.md) et [workflow tracking/artefacts](../05_ML_TRACKING_ET_ARTEFACTS/R6_WORKFLOW_TRACKING_ARTEFACTS.md) — propositions conceptuelles non adoptées.
- [R16 — Décisions et portes](../11_CAHIER_DES_CHARGES/R16_DECISIONS_ET_PORTES.md) — recommandations non décisions.

Les liens ci-dessus pointent vers des documents Markdown de référence. Cette roadmap ne modifie pas les sources ni les registres; elle n’ouvre, ne lit, ne hashe et ne parse aucun artefact R5 non-Markdown.

## 17. Limites de la présente rédaction

Cette livraison est une **spécification de planification**, non une décision d’architecture ni un schéma de données prêt à l’emploi. Les noms d’objets/champs, les statuts, les transitions, les règles de versionnement, le format et les tests restent des propositions jusqu’à réponse explicite du Directeur. Les exigences R15 demeurent candidates, les scores R16 demeurent analytiques et aucun test produit R14 n’a été exécuté. Aucun résultat de modèle, fichier de données, environnement, droit, budget, stockage ou coût total n’est supposé disponible ou approuvé.
