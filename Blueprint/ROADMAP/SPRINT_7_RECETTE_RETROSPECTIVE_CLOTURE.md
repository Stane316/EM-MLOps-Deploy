# Sprint 7 — Recette, rétrospective et décision d’évolution

**Projet :** EM MLOps Deploy  
**Version du document :** 0.1 — rédaction préparatoire  
**Date :** 28 octobre 2026  
**Statut :** proposition documentaire à présenter au Directeur; S7 n’est pas lancé et aucune recette produit n’est autorisée par ce document.  
**Référence de séquencement :** roadmap générale S0–S7, Sprint 7 « Recette signée, rétrospective et décision d’évolution ».  
**Charge planifiée conservée :** 10–16 h, environ 1–3 semaines à 6–10 h/semaine, hors délais de décision. Cette enveloppe n’est ni un engagement ni un coût monétaire.

> **Portée stricte.** Ce dossier planifie S7 et ses sous-sprints S7.1–S7.7. Il ne réalise aucune recette, test produit, correction de code, rétrospective opérationnelle, acceptation de risque, publication, transfert ou déploiement. Il n’autorise aucune installation, inspection machine/interne, lecture/traitement de données, scan, pentest, accès à un compte/service, achat, téléchargement/exécution de modèle ou script, backup/restore, transfert ou action sur une cible. Les cas de tests et de régression décrits sont des plans futurs; aucun n’est exécuté ici.

## 1. But et résultat attendu de S7

S7 clôture la tranche **uniquement par une décision explicite du Directeur**. Il compare les critères qui auront été formellement approuvés aux preuves réellement disponibles, documente les limites, incidents, écarts et coûts dont les pièces sont autorisées, puis propose une décision : clôturer dans le scope, corriger, différer, arrêter/no-go ou ouvrir une demande de V2.

S7 distingue au minimum :

- la recette métier et l’adéquation au besoin;
- la validité des données, droits et provenance;
- l’évaluation ML, uniquement si les données, le mapping, le protocole et les critères ont été autorisés;
- les critères techniques et de traçabilité;
- la sécurité, l’exploitation, l’observabilité et le retour de version;
- l’accessibilité, uniquement si une interface et un critère applicable ont été décidés;
- la documentation, la preuve, les écarts et la décision finale.

Ces catégories sont des **axes de revue**, pas des rôles distincts. Le Directeur est le seul décideur de l’acceptation dans le projet; le stagiaire/porteur prépare la matrice, les références et les options sous sa direction. Aucun reviewer, signataire, owner ou approbateur tiers n’est ajouté.

### Résultats visés si une phase de recette S7 est autorisée

1. Une matrice de recette datée qui relie chaque exigence approuvée à un critère, à un cas, à une preuve, à un statut exact et à une décision du Directeur.
2. Une disposition claire pour chaque exigence candidate non approuvée : `OPEN`, `REVIEW REQUIRED`, `BLOCKED`, reportée ou refusée, sans la convertir en critère accepté.
3. Un dossier de preuve limité à l’emplacement, aux accès et à la rétention approuvés; s’il n’existe pas de destination autorisée, aucune preuve produit n’est stockée.
4. Un registre des anomalies, écarts, incidents, limites et risques résiduels; les termes de gravité et d’acceptation restent à décider par le Directeur.
5. Un plan de tests de régression et d’acceptation écrit avant toute correction de code; toute exécution exige un mandat R14 séparé.
6. Une synthèse des coûts uniquement à partir d’éléments réels, vérifiables et autorisés; les montants non documentés restent `UNKNOWN`, pas zéro.
7. Une décision du Directeur de clôture, de correction, de report, de no-go ou de préparation d’une V2, bornée au produit, à la version et au scope concernés.
8. Une décision sur la suite de maintenance au sein des rôles projet existants; si aucune responsabilité continue n’est décidée, aucun produit n’est remis à une exploitation ou une production supposée.

### Ce que S7 ne doit pas conclure

- Une simulation, un test non exécuté, un cas `BLOCKED`, une absence de données, un résultat `UNKNOWN` ou un rapport complet ne valent pas `PASS`.
- Un `PASS` est limité au test, critère, version, mode et environnement effectivement vérifiés; il ne prouve pas la conformité ou la performance générale.
- Une recommandation ou un score R16 n’est pas une décision d’acceptation, un budget, un choix d’architecture ou une approbation de risque.
- Les 25 exigences R15 restent candidates tant que le Directeur n’a pas approuvé explicitement celles qui deviennent les critères de recette.
- Un run, chiffre ou artefact antérieur R5 n’est pas réinterprété ou réutilisé; `R5` reste `RAW_CODE_ONLY` et `result=-1/1` reste opaque.
- La clôture S7 ne vaut pas approbation de production, autorisation de transfert, décision d’achat ou publication.

## 2. Dépendances, préconditions et état actuel

### 2.1 Entrées nécessaires avant la recette

| Entrée / décision | Preuve attendue du Directeur | Règle si absente |
|---|---|---|
| Besoin et périmètre S0 | Décision datée sur le problème, les exclusions, la valeur recherchée et le scope. | Aucune recette métier finale; le besoin reste ouvert. |
| Disposition des exigences R15 | Décision par ID : approuvée, modifiée, reportée, refusée ou toujours candidate. | Une exigence candidate n’est pas un oracle de recette obligatoire. |
| Décisions d’architecture S1–S2 | Décisions datées sur stack, contrats, états, versions, format et destination applicables. | Ne pas juger le produit contre une proposition non adoptée. |
| État de réalisation S3–S6 | Versions, modes et preuves effectivement produits sous mandat. | Ne pas supposer qu’un CLI, run, rapport, environnement ou test existe. |
| Critères et seuils | Critère observable, seuil approuvé si nécessaire, scope, unité/support/fenêtre et méthode. | Statut `REVIEW REQUIRED` ou `BLOCKED`; pas de valeur inventée. |
| Autorité de recette | Décision du Directeur confirmant les critères et le scope qu’il accepte. | Pas d’approbation attribuée à un tiers ou au stagiaire. |
| Résultats R14 | Matrice R14 et preuves correspondant exactement aux cas réalisés. | Conserver le statut de chaque cas; planification ne crée aucun `PASS`. |
| Preuves et destination | Format, localisation, accès et rétention approuvés pour les pièces concernées. | Pas de collecte, stockage ou partage de preuves produit. |
| Coûts réels | Facture, devis, mesure ou autre source datée dont la consultation est autorisée. | Coûts non établis restent `UNKNOWN`; ne pas inférer `0`. |
| Suite/maintenance | Décision du Directeur sur correction, conservation, arrêt, support et responsabilités au sein du projet. | Pas de transfert ou de disponibilité de maintenance supposée. |

### 2.2 État actuel

Les documents S0–S6 sont des plans préparatoires; leur existence ne confirme ni approbation, ni livraison, ni test produit, ni disponibilité de preuve opérationnelle. Aucun signataire ou critère de recette formellement approuvé n’est établi par ce dossier. Les tests produit R14 ne sont pas documentés comme exécutés. S7 débute donc au statut **`BLOCKED — planification documentaire seulement`**. Le Directeur peut décider une revue documentaire de ce plan; cela ne constitue pas la recette du produit.

### 2.3 Conditions de préparation à ne pas confondre

- Un `PASS` documentaire sur un lien, une table ou un document ne donne pas un `PASS` produit.
- Un statut `APPROVED` d’un artefact/run, s’il existait, ne vaut pas automatiquement recette métier de toute l’application.
- Un test techniquement réussi ne démontre pas les droits, la qualité de données, la sécurité globale ou la valeur métier.
- L’absence de preuve ne signifie ni présence, ni conformité, ni résultat nul.
- Une décision de clôture ne donne pas automatiquement un mandat de maintenance, de publication ou de déploiement.

## 3. Gouvernance et limites de décision

### 3.1 Les deux seuls rôles du projet

| Rôle | Contribution proposée à S7 | Décisions réservées |
|---|---|---|
| **Directeur d’EM Consulting Bénin** | Bénéficiaire, référent métier et technique/ML; examine les critères, les preuves, les écarts et les options de clôture. | Approuve ou refuse les critères, la recette, l’acceptation d’écarts/risques, la clôture, le report, le no-go et une éventuelle V2. |
| **Stagiaire / porteur** | Rassemble et relie les éléments documentaires autorisés, prépare la matrice, les constats et les plans de correction/tests. | Ne s’auto-évalue pas au nom du Directeur, ne signe pas l’acceptation, n’accepte pas un risque et ne décide pas d’une V2. |

Aucun autre rôle de signataire, owner/propriétaire, reviewer, auditeur, testeur indépendant, exploitation, sécurité ou maintenance n’est créé. Si le Directeur demande une intervention externe, il la décide séparément; elle ne devient pas un troisième rôle projet dans cette roadmap.

### 3.2 Règles de décision

- Toute acceptation est une décision du Directeur, écrite/datée et liée à la version, au scope et aux conditions; la méthode de signature n’est pas présumée.
- Le stagiaire peut préparer une recommandation de disposition, jamais la présenter comme décision prise.
- Le Directeur peut accepter, refuser, corriger, différer ou déclarer un critère `NOT APPLICABLE` avec un motif. Le silence ne vaut pas accord.
- Les écarts et risques résiduels ne sont acceptés que par le Directeur, dans le scope exact; une absence de réponse les laisse ouverts/bloqués.
- Un résultat de test, un score, un statut d’outil, une signature technique ou un label ne crée pas une approbation organisationnelle.
- Un refus, un incident ou une dérogation n’est pas effacé lors d’une correction; toute révision doit garder le lien historique et la décision qui s’appliquait.

### 3.3 Règles héritées

- `R5` demeure `RAW_CODE_ONLY`; `result=-1/1` demeure opaque. Ne pas ouvrir, lire, hasher ou parser les artefacts R5 non-Markdown.
- R15 reste une synthèse d’exigences candidates. Seules les lignes explicitement approuvées par le Directeur peuvent servir de critères d’acceptation produit.
- R16 est une recommandation/analyse; scores et rangs ne remplacent ni les critères ni la décision de recette.
- Aucun test produit R14 n’est documenté comme exécuté. Les tests à prévoir dans S7 sont futurs et nécessitent une autorisation appropriée.
- Une simulation C0 ne prouve ni performance ML ni comportement d’un run réel. Le réel non-production n’est pas la production.
- Coûts, ressources, disponibilité, droits et maintenance ne sont jamais supposés à partir d’une estimation ou d’un prix public.

## 4. Périmètre de la recette et catégories séparées

S7 examine uniquement les critères que le Directeur a approuvés pour la version et le scope visés. Les catégories ci-dessous sont tenues séparées afin qu’un succès dans l’une ne masque pas un blocage dans l’autre.

| Catégorie de revue | Ce qui pourrait être examiné | Conditions et limites |
|---|---|---|
| Besoin et métier | Le résultat répond-il au besoin et aux critères explicitement approuvés? | Si besoin, valeur, baseline ou seuil manquent, l’acceptation métier reste ouverte. |
| Exigences et traçabilité | Chaque exigence approuvée pointe-t-elle vers un critère, un cas, une preuve et une disposition? | R15 non approuvée reste candidate; couverture documentaire ne prouve pas un comportement produit. |
| Données, droits et provenance | La source exacte, le droit d’usage, la finalité et les références sont-ils établis pour la portée? | Aucune donnée nouvelle n’est consultée; R5 non-Markdown reste inaccessible. |
| ML | Protocole, mapping, split, mesures, supports, limites et seuils, si autorisés, sont-ils conformes au besoin approuvé? | Aucun mapping de `result=-1/1`; sans autorisation et source primaire, pas de claim ML. |
| Technique/contrat | Les versions, états, erreurs, manifestes et rapports suivent-ils les décisions S1–S5 approuvées? | Un schéma candidat ou une version jamais exécutée n’est pas une preuve. |
| Sécurité | Les contrôles autorisés ont-ils une preuve bornée au système/version/méthode? | Aucun scan, pentest, test de charge ou déclaration de sécurité globale par défaut. |
| Exploitation/observabilité | Les signaux, arrêts, retours et limites sont-ils mesurés selon des critères décidés? | Pas de backup/restore/rollback réel sans mandat et oracle séparés; `NO_DATA`/`STALE`/erreur/zéro restent distincts. |
| UX/accessibilité | Un critère d’accessibilité applicable a-t-il été explicitement choisi et évalué sur une interface existante? | Si aucune UI ou cible n’est approuvée, ne pas revendiquer une conformité; `NOT APPLICABLE` seulement avec motif et décision. |
| Documentation et limites | Le dossier indique-t-il les versions, modes, preuves, limites, questions et décisions? | Un document complet ne remplace pas un test produit ou une recette métier. |
| Coûts/ressources | Les dépenses ou mesures réellement observées sont-elles datées et reliées à une source autorisée? | Devis, prix, coûts horaires ou TCO ne sont pas inventés; sans pièces, `UNKNOWN`. |

Le Directeur décide si une catégorie est applicable au produit et au scope. L’absence de preuve ne peut pas être utilisée pour marquer une catégorie `PASS` ou `NOT APPLICABLE`.

## 5. Matrice de recette et dossier de preuves

### 5.1 Champs candidats de la matrice finale

| Champ proposé | Contenu attendu si disponible | Règle si absent |
|---|---|---|
| ID d’exigence/critère | ID stable et état d’approbation de R15 ou critère validé par décision. | Si l’exigence reste candidate, l’indiquer; ne pas la traiter comme baseline. |
| Version et scope | Version du document/produit, mode, cible et usage couverts. | Scope/version inconnus empêchent une conclusion d’acceptation. |
| Critère observable | Résultat attendu, oracle, seuil/unité/support/fenêtre décidés. | Critère non vérifiable → `REVIEW REQUIRED` ou `BLOCKED`. |
| Cas de test | ID du cas R14 correspondant et statut exact de la matrice R14. | Ne pas créer un test après coup pour justifier un résultat déjà observé. |
| Preuve | Référence autorisée, date/mode, environnement, version et observations utiles. | Aucune preuve → `NOT RUN`, `BLOCKED` ou revue ouverte selon le cas. |
| Limites/écarts | Échantillons, préconditions, erreurs, données absentes, restrictions ou dérogations. | Les limites ne sont pas masquées par un résumé positif. |
| Disposition du Directeur | Accepté/refusé/reporté/corrigé ou non décidé, avec date et portée. | Aucune approbation tacite; décision absente reste `REVIEW REQUIRED`. |
| Prochaine action | Correction, nouvelle preuve, blocage, décision de sortie ou V2 à discuter. | Ne pas assigner de tâche opérationnelle hors mandat. |

### 5.2 Statuts de test R14 à conserver

Pour chaque test R14, reprendre **un seul statut exact** du registre existant, sans le modifier par interprétation :

| Statut gouverné | Sens à conserver dans la matrice |
|---|---|
| `NOT STARTED` | Aucun travail substantiel n’a commencé sur l’objet indiqué. |
| `IN PROGRESS` | Le travail autorisé a commencé mais n’est pas achevé. |
| `PASS` | Critère vérifié dans le périmètre nommé seulement, avec preuve. |
| `FAIL` | Critère réellement testé et non satisfait, avec observation et contexte. |
| `BLOCKED` | Une permission, entrée, décision, cible ou condition indispensable manque. |
| `NOT RUN` | Aucune exécution n’a eu lieu; préconditions et blocages restent distincts. |
| `NOT APPLICABLE` | Hors périmètre avec justification; ne signifie pas vérifié. |
| `REVIEW REQUIRED` | Un document ou une proposition existe mais attend une décision humaine. |

Le mode (`DOCUMENTAIRE`, `SIMULATION SYNTHÉTIQUE`, `RÉEL NON-PRODUCTION`, `PRODUCTION`) est un champ séparé, jamais un statut de test. Les cas `BLOCKED`, `NOT RUN`, `REVIEW REQUIRED`, `NOT APPLICABLE` ou une simulation ne deviennent pas `PASS` par clôture administrative.

### 5.3 Preuve et statut d’acceptation

Une matrice peut présenter séparément le résultat d’un test et la décision finale du Directeur. Exemple conceptuel : un test `PASS` peut rester `REVIEW REQUIRED` si le critère métier ou le scope n’est pas accepté; un test `BLOCKED` peut conduire à différer la clôture; un test `FAIL` appelle une décision de correction/refus/dérogation. Il ne faut pas fusionner ces états dans une seule valeur ni déduire une acceptation du produit depuis des tests techniques.

### 5.4 Emplacement, accès et conservation

L’emplacement du dossier final, les accès, la durée de conservation, la suppression, la classification et le partage ne sont pas décidés. S7 ne dépose aucune preuve produit dans un service ou un dossier non approuvé et ne contacte aucune audience. Un document remis pour revue documentaire ne contient que des références et informations permises par le scope de cette tâche.

## 6. Écarts, incidents, défauts et risques résiduels

### 6.1 Fiche de constat candidate

Chaque constat éventuel devrait contenir : ID, critère/cas relié, version, mode, date observée, description factuelle minimale, preuve autorisée, impact connu/inconnu, limites, proposition de suite et décision du Directeur. Ne pas introduire une sévérité arbitraire; la gravité et les critères de priorité restent à approuver.

- **Défaut** : critère testé et non satisfait; préciser l’observation et la reproduction autorisée.
- **Écart** : différence entre le scope/critère approuvé et l’état observé; aucune dérogation implicite.
- **Incident** : événement réel couvert par la procédure applicable; aucun scénario d’intervention n’est lancé ici.
- **Risque résiduel** : risque non résolu, avec cause, effet et incertitude; seul le Directeur peut décider de l’accepter dans un scope précis.
- **Question ouverte** : information ou décision manquante; rester `UNKNOWN`/`REVIEW REQUIRED`/`BLOCKED` selon le statut approprié.

### 6.2 Correction et régression

S7 ne modifie pas le produit. Si le Directeur demande une correction ultérieure :

1. formuler le défaut et le critère de correction;
2. définir le cas de régression, les cas de non-régression, l’oracle et la preuve **avant toute correction de code**;
3. obtenir un mandat distinct pour la correction puis un mandat distinct pour les tests requis;
4. appliquer les tests au scope/version autorisés et conserver leurs statuts exacts;
5. mettre à jour la matrice sans remplacer ou effacer l’historique antérieur;
6. faire revoir la correction et les écarts par le Directeur.

Aucune correction de code n’est autorisée par la présence d’un défaut dans une matrice ou par ce plan de sortie.

## 7. Rétrospective, clôture et décision de V2

### 7.1 Questions de rétrospective

La rétrospective est un compte rendu documentaire à préparer par le stagiaire et à examiner par le Directeur. Elle peut couvrir :

- objectifs et critères que le Directeur avait approuvés, et leur disposition;
- ce qui a réellement été fait dans le scope autorisé et ce qui n’a pas été réalisé;
- écarts, incidents, retards, limites, dépendances et blocages, sans attribuer une cause sans preuve;
- décisions qui ont aidé ou retardé la tranche et éléments encore inconnus;
- coûts effectivement observés, avec sources autorisées, et coûts qui restent inconnus;
- leçons de workflow et propositions de correction ou d’évolution;
- obligations restantes de conservation/suppression et maintenance, si le Directeur les a décidées.

Une rétrospective ne crée pas une approbation, ne modifie pas rétroactivement les décisions et ne publie pas les constats hors du scope autorisé.

### 7.2 Décisions finales possibles

| Décision du Directeur | Effet dans le scope S7 | Limite |
|---|---|---|
| `CLOSE_WITHIN_SCOPE` | Clôture documentaire/produit limitée à la version et aux critères nommés. | Ne vaut pas production, conformité globale ou approbation d’un autre scope. |
| `REWORK` | Demande de correction ou de preuve supplémentaire. | Pas de correction/test sans mandat distinct. |
| `DEFERRED` | Décision reportée avec condition de reprise si indiquée. | Pas d’action pendant le report. |
| `NO-GO / ABANDON` | Arrêt du scope ou de la tranche. | Ne pas continuer sous un autre nom; conservation/suppression suit la décision autorisée. |
| `PLAN_V2` | Préparer une proposition distincte pour un scope futur. | Ne crée pas un backlog approuvé, une date, un budget ou un GO. |

Le Directeur peut aussi déclarer la matrice incomplète et laisser la recette ouverte. L’absence d’un choix écrit ne vaut pas clôture.

### 7.3 Déclencheurs candidats de V2

Une V2 peut être proposée si le Directeur constate, sur preuves et critères approuvés :

- une exigence métier acceptée mais non satisfaite dans la version examinée;
- un besoin non couvert ou un parcours qu’il décide d’ajouter;
- une limite de sécurité, données, performance ou exploitation qui exige un scope nouveau;
- des dépendances ou intégrations supplémentaires nécessitant une décision S0/S1 nouvelle;
- des coûts mesurés ou ressources dépassant un plafond réellement approuvé;
- une dette ou un défaut que le Directeur choisit de traiter;
- la nécessité d’une nouvelle autorisation de données, de test, de public, de service ou de production.

Ces points ne sont pas des priorités automatiques. Chaque déclencheur doit être analysé par le Directeur; une V2 nécessite son propre cadrage, ses critères, son budget si applicable et ses autorisations.

### 7.4 Maintenance et sortie d’exploitation

La maintenance, le support, les mises à jour, la destination des preuves et le traitement des risques doivent être explicitement décidés par le Directeur au sein des rôles existants. Si aucune responsabilité continue n’est acceptée par le Directeur ou assignée dans la mission du stagiaire, le produit ne peut pas être présenté comme remis à l’exploitation ou maintenu. S7 n’invente ni équipe d’exploitation, ni propriétaire, ni service continu.

## 8. Tests futurs et oracles de clôture

Les cas S7 ci-dessous sont des plans documentaires, non des tests exécutés. Toute vérification produit ou correction nécessite une autorisation R14, les préconditions et les oracles précis. Aucun statut R14 existant n’est remplacé.

| ID candidat S7 | Type futur | Précondition / scénario | Oracle à faire approuver avant code/test | Statut actuel |
|---|---|---|---|---|
| S7-T01 | Traçabilité | Exigence approuvée sans lien vers critère/cas/preuve. | Lacune visible; pas de clôture de ce critère. | `BLOCKED` |
| S7-T02 | Exigence candidate | Ligne R15 sans décision formelle du Directeur. | Conserver `CANDIDATE/OPEN`; ne pas la compter comme exigence acceptée. | `BLOCKED` |
| S7-T03 | Statuts test | `BLOCKED`, `NOT RUN`, `REVIEW REQUIRED`, `NOT APPLICABLE`, simulation et erreur présents. | Aucun statut converti en `PASS` par clôture ou résumé. | `BLOCKED` |
| S7-T04 | Critère non testé | Résultat absent ou test non exécuté. | Statut exact conservé; aucune acceptation par absence. | `BLOCKED` |
| S7-T05 | PASS borné | Cas `PASS` documenté avec environnement/version/scope. | Conclusion limitée à ce test et à cette version; pas de claim général. | `BLOCKED` |
| S7-T06 | FAIL et correction | Défaut vérifié avec preuve, demande de correction envisagée. | Cas de régression écrit avant code; correction et retest sous mandats séparés. | `BLOCKED` |
| S7-T07 | Simulation vs réel | Rapport/présentation contient des étapes simulées et réelles. | Modes clairement séparés; aucune simulation n’est présentée comme réelle. | `BLOCKED` |
| S7-T08 | R5 opaque | Tentative d’ajouter un mapping ou claim depuis `result=-1/1`. | Refus; `RAW_CODE_ONLY`; aucun artefact non-Markdown ouvert, lu, hashé ou parsé. | `BLOCKED` |
| S7-T09 | Décision sans autorité | Statut technique/score suggère `APPROVED`, sans décision datée du Directeur. | Pas d’acceptation; état `REVIEW REQUIRED`. | `BLOCKED` |
| S7-T10 | Décision hors scope | Approbation d’une version/usage, demande d’une autre version/finalité. | Revue antérieure non transférée; nouveau scope à décider. | `BLOCKED` |
| S7-T11 | Risque résiduel | Risque ouvert présenté comme accepté sans décision du Directeur. | Risque reste ouvert; aucune acceptation par le stagiaire ou la rédaction. | `BLOCKED` |
| S7-T12 | Coût inconnu | Dépense absente de pièces autorisées ou coût total incomplet. | Afficher `UNKNOWN`; ne pas utiliser zéro ou prix public comme facture. | `BLOCKED` |
| S7-T13 | `NOT APPLICABLE` | Critère exclu du scope sans justification. | Refuser la disposition; motif et décision du Directeur nécessaires. | `BLOCKED` |
| S7-T14 | Destination de preuve | Proposition de stocker/partager un dossier dans un emplacement non approuvé. | Pas d’écriture ni de transmission. | `BLOCKED` |
| S7-T15 | Accessibilité | Aucune UI ou cible WCAG décidée. | Ne pas revendiquer de conformité; applicabilité laissée à décision du Directeur. | `BLOCKED` |
| S7-T16 | Maintenance | Produit sans responsabilité continue décidée. | Pas de handoff d’exploitation ou promesse de support. | `BLOCKED` |
| S7-T17 | Décision de clôture | Matrice contient des critères ouverts/bloqués. | Clôture complète refusée ou explicitement limitée; éléments non résolus visibles. | `BLOCKED` |
| S7-T18 | V2 | Déclencheur V2 proposé sans décision du Directeur. | Reste proposition; aucun backlog, calendrier ou budget approuvé. | `BLOCKED` |
| S7-T19 | Revue documentaire | Le Directeur relit le dossier, les limites et les statuts. | Résultat de revue documentaire séparé de la recette produit. | `REVIEW REQUIRED` |

Les tests S7-T01–T18 sont des vérifications futures du produit ou de la recette; ils restent `BLOCKED` et non exécutés dans cette rédaction. S7-T19 est une revue documentaire proposée et attend la décision du Directeur. Aucun test produit `PASS` n’est créé ici.

## 9. Découpage en sous-sprints

Les sous-sprints sont séquencés pour commencer par le gate, inventorier les preuves, établir la matrice, puis préparer toute correction/test futur avant de demander une décision de clôture. L’enveloppe de la roadmap générale est conservée : **10–16 h**; attente et opérations non autorisées exclues.

| Sous-sprint | Sujet | Effort indicatif | Résultat principal |
|---|---|---:|---|
| **S7.1** | Porte d’entrée, scope et critères de recette | 1–2 h | Périmètre versionné; exigences approuvées séparées des candidates. |
| **S7.2** | Inventaire des preuves et traçabilité | 2–3 h | Matrice des pièces disponibles/manquantes, sans accès non autorisé. |
| **S7.3** | Revue d’acceptation par discipline | 1,5–2,5 h | Matrice de recette métier, données, ML, technique, sécurité, opérations et documents. |
| **S7.4** | Écarts, défauts, incidents et risques résiduels | 1,5–2 h | Registre de constats à examiner; aucun risque accepté par inférence. |
| **S7.5** | Coûts, maintenance et décision de handoff | 1,5–2 h | Coûts documentés ou `UNKNOWN`; aucune exploitation supposée. |
| **S7.6** | Tests de régression et oracles avant correction | 1,5–2,5 h | Plan de retest écrit avant code; aucun test exécuté par ce document. |
| **S7.7** | Rétrospective, décision finale et éventuelle V2 | 1–2 h | Décision datée du Directeur : clôture limitée, rework, report, no-go ou demande V2. |
| **Total** |  | **10–16 h** | **1–3 semaines indicatives à 6–10 h/semaine; attente exclue.** |

Charge basse : 1 + 2 + 1,5 + 1,5 + 1,5 + 1,5 + 1 = **10 h**. Charge haute : 2 + 3 + 2,5 + 2 + 2 + 2,5 + 2 = **16 h**. Ces valeurs reprennent la roadmap de référence; aucun taux ou coût monétaire du temps de travail n’est calculé.

## 10. Sous-sprints détaillés

### S7.1 — Porte d’entrée, scope et critères de recette

**But.** Confirmer ce qui peut être accepté et selon quels critères, avant d’examiner des preuves ou d’en déduire une réussite.

**Travail documentaire du stagiaire**
1. Relever les décisions datées S0–S6, la version et la portée; garder les documents préparatoires distincts des approbations.
2. Établir l’état des 25 exigences R15 sans convertir les lignes candidates en exigences adoptées.
3. Lister les critères, seuils, mode, versions et exclusions qui ont été explicitement décidés par le Directeur.
4. Définir les domaines de revue applicables et les critères manquants; ne pas inventer de seuil métier, de tolérance de risque ou de niveau de conformité.
5. Établir les états de sortie possibles : revue documentaire, recette limitée, corrections, report, no-go ou demande V2.
6. Préciser que la recette concerne une version et un scope déterminés; une modification ultérieure peut exiger une nouvelle décision.

**Questions adressées au Directeur**
- Quelle version et quel scope sont présentés à la recette?
- Quelles lignes R15 ont fait l’objet d’une décision formelle et quels critères en découlent?
- Quelles catégories sont applicables, lesquelles sont reportées ou explicitement non applicables?
- Quels seuils, oracles et niveaux d’acceptation ont été décidés, et lesquels restent inconnus?
- S7 doit-il seulement préparer une matrice documentaire, ou existe-t-il une autorisation séparée de recette produit?

**Livrables.** Fiche d’entrée S7; matrice décisions/exigences; liste des critères applicables et des blocages.

**Critère de sortie.** Chaque critère de recette est relié à une décision du Directeur ou demeure explicitement candidat/ouvert; aucune exigence n’est ajoutée par inférence.

**Dépend de.** S0–S6 et décisions du Directeur; aucune vérification de produit.

**Effort.** 1–2 h. **Coût :** aucun achat/service; budget `UNKNOWN`.

### S7.2 — Inventaire des preuves et traçabilité

**But.** Savoir quelles preuves existent dans le scope permis et ce qu’elles démontrent réellement.

**Travail documentaire du stagiaire**
1. Inventorier les références autorisées : critères, cas R14, versions, modes, rapports et décisions disponibles.
2. Pour chaque preuve, noter source, date/version, contexte, périmètre, statut, limites et emplacement seulement s’il est approuvé.
3. Distinguer document de planification, preuve de QA documentaire, fixture/simulation, run réel non-production et absence de preuve.
4. Signaler les références manquantes, incompatibles ou non résolues; ne pas rechercher de fichier ou ouvrir une donnée non autorisée.
5. Vérifier que les statuts R14 sont repris exactement, cas par cas, sans transfert de `PASS` documentaire au produit.
6. Vérifier que les artefacts R5 non-Markdown ne sont jamais ouverts, lus, hashés, parsés ou ajoutés à une nouvelle chaîne.

**Questions adressées au Directeur**
- Quelles références et preuves sont permises pour être reprises dans la matrice finale?
- La destination de preuve est-elle approuvée? Si non, le dossier reste-t-il seulement une liste de références?
- Quelles lacunes bloquent une conclusion et quelles pièces le Directeur souhaite-t-il exclure?
- Peut-on fermer une exigence si son test est `NOT RUN` ou `BLOCKED`? Par défaut, la réponse est non sauf décision limitée et explicite.

**Livrables.** Inventaire de preuves; carte `critère → cas → preuve → limite`; liste des absences/contradictions.

**Critère de sortie.** Chaque pièce est attribuée à ce qu’elle démontre et ne démontre pas; aucune preuve n’est fabriquée ou stockée par cette rédaction.

**Dépend de.** S7.1; accès limité aux documents déjà autorisés.

**Effort.** 2–3 h. **Coût :** coût de stockage/conservation `UNKNOWN`.

### S7.3 — Revue d’acceptation par discipline

**But.** Examiner chaque catégorie séparément et éviter qu’un domaine masque l’absence de preuve dans un autre.

**Travail documentaire du stagiaire**
1. Compléter la matrice de la section 4 pour les catégories que le Directeur a déclarées applicables.
2. Distinguer réponse au besoin, preuve de workflow, validation ML, sécurité, exploitation, accessibilité et qualité documentaire.
3. Pour chaque critère, inscrire observation réelle, mode, version, méthode, cas, preuve, limites et état R14.
4. Signaler tout critère pour lequel seuil, support, base de comparaison ou signataire manque.
5. N’utiliser `NOT APPLICABLE` qu’avec un motif factuel et une décision du Directeur; l’absence d’UI, de test ou de donnée ne suffit pas automatiquement.
6. Formuler des recommandations séparées de la disposition que seul le Directeur peut décider.

**Questions adressées au Directeur**
- Quels domaines sont acceptés dans le scope de recette et quels critères sont prioritaires?
- Une preuve est-elle suffisante pour son critère exact ou reste-t-elle exploratoire/simulée?
- Les seuils et supports sont-ils approuvés et applicables à l’environnement examiné?
- Souhaitez-vous un `NOT APPLICABLE` justifié ou conserver un critère ouvert?

**Livrables.** Matrice de revue par discipline; liste de critères acceptés/refusés/reportés ou ouverts; décision attendue.

**Critère de sortie.** Aucun `PASS` généralisé d’une discipline à une autre; chaque conclusion reste bornée au critère et au scope.

**Dépend de.** S7.1–S7.2 et critères approuvés; aucun test nouveau.

**Effort.** 1,5–2,5 h. **Coût :** aucun coût produit inféré.

### S7.4 — Écarts, défauts, incidents et risques résiduels

**But.** Rendre visibles les écarts et les limites sans les classer ou les accepter à la place du Directeur.

**Travail documentaire du stagiaire**
1. Créer une fiche factuelle par écart/défaut/incident connu, reliée au critère, version et mode concernés.
2. Séparer constat observé, hypothèse de cause, impact connu, impact inconnu et recommandation.
3. Garder la sévérité non chiffrée/non classée tant que le Directeur n’a pas défini sa méthode; ne pas attribuer un score de risque ad hoc.
4. Lister les risques résiduels, pièces manquantes, limites de généralisation et tâches de correction possibles.
5. Définir les tests de régression et de non-régression à écrire avant chaque correction future.
6. Présenter au Directeur les options : corriger, accepter le risque dans le scope, différer, refuser ou arrêter; ne pas exécuter ces actions dans S7 documentaire.

**Questions adressées au Directeur**
- Quel écart empêche la recette et quel critère le démontre?
- Quels risques sont inacceptables, lesquels doivent rester ouverts, et quels éléments pouvez-vous accepter explicitement?
- Quelles corrections ou retests exigent un nouveau mandat?
- Une dérogation est-elle réellement autorisée et pour quelle version/usage seulement?

**Livrables.** Registre de constats et risques; fiche de décision attendue; plan de régression candidat.

**Critère de sortie.** Aucun risque n’est accepté sans décision du Directeur; aucun défaut n’est masqué par le résumé final; les actions sont séparées du constat.

**Dépend de.** S7.2–S7.3; aucune modification de code ou test.

**Effort.** 1,5–2 h. **Coût :** aucun coût de remédiation calculé.

### S7.5 — Coûts, maintenance et décision de handoff

**But.** Établir ce qui est connu sur les coûts et la maintenance, sans supposer une facture, une responsabilité continue ou un transfert à l’exploitation.

**Travail documentaire du stagiaire**
1. Rassembler uniquement les montants effectivement consignés dans des sources autorisées, avec date, devise, période, nature et hypothèses.
2. Distinguer coût mesuré/payé, devis, prix public de référence, estimation, dépense inconnue et coût exclu; ne jamais traiter une cellule vide ou `UNKNOWN` comme zéro.
3. Documenter les catégories non vérifiées : matériel, électricité, stockage, licence, assistance, conservation, maintenance, temps de travail et taxes.
4. Faire décider au Directeur si un plan de maintenance est requis et s’il peut être assuré dans les deux rôles existants.
5. Si aucune responsabilité continue n’est acceptée, indiquer que le produit ne peut pas être remis à une exploitation ou présenté comme maintenu.
6. Ne pas accéder à des factures, comptes, contrats ou systèmes internes sans permission spécifique; ne pas solliciter d’achat ou service.

**Questions adressées au Directeur**
- Quelles sources de coûts sont autorisées et disponibles pour la synthèse?
- Un budget ou plafond a-t-il été réellement approuvé, avec devise, période et périmètre?
- Qui parmi les rôles projet prend en charge les mises à jour et corrections futures, si le Directeur choisit de maintenir?
- Le produit doit-il rester non exploité si aucun plan de maintien n’est décidé?

**Livrables.** Tableau coût réel/devis/référence/UNKNOWN; décision maintenance/hand-off; frais et responsabilités non établis.

**Critère de sortie.** Aucun coût total ou zéro n’est inféré; aucune maintenance ni exploitation n’est attribuée automatiquement.

**Dépend de.** S7.1, preuves S7.2 et décisions du Directeur; aucun accès facture/compte.

**Effort.** 1,5–2 h. **Coût :** aucun montant supplémentaire évalué; total `UNKNOWN`.

### S7.6 — Tests de régression et oracles avant toute correction

**But.** S’assurer que toute correction demandée est contrôlable sans modifier le produit avant que le test correspondant soit défini.

**Travail documentaire du stagiaire**
1. Pour chaque défaut que le Directeur choisit de corriger, rédiger le cas de reproduction autorisé, le critère, l’oracle, le mode, les fixtures et la preuve attendue avant le code.
2. Lier chaque correction à des tests de régression ciblés et aux tests non-régression affectés; ne pas supposer qu’une correction n’a pas d’effet ailleurs.
3. Prévoir des cas qui empêchent `SIMULATION`, `BLOCKED`, `NOT RUN`, `REVIEW REQUIRED`, `NO_DATA`, erreur ou `UNKNOWN` d’être convertis en `PASS`.
4. Séparer tests métier, ML, sécurité, accessibilité, exploitation et documentation; chacun exige sa propre permission et son oracle.
5. Ne planifier un scan, pentest, charge, test d’accessibilité avec participants ou restore que sous mandat distinct; ces activités ne sont pas autorisées ici.
6. Conserver exactement le statut R14 existant; un test prévu ou un plan relu ne devient pas `PASS`.

**Questions adressées au Directeur**
- Quelles corrections voulez-vous ouvrir et quels tests précis doivent précéder le code?
- Quels cas R14 peuvent être exécutés dans un mandat, et quelles limites d’environnement s’appliquent?
- Les tests de sécurité/accessibilité/restore sont-ils dans le scope, ou faut-il les laisser hors recette?
- Quelle preuve autorisée suffit pour le critère concerné?

**Livrables.** Matrice de régression; oracles pré-code; liens exigences/cas/preuve; liste des tests bloqués et des nouveaux mandats requis.

**Critère de sortie.** Les tests des corrections envisagées sont conçus avant le code; aucun code ou test n’est exécuté par ce sous-sprint.

**Dépend de.** S7.3–S7.4, décision de correction du Directeur et autorisation R14 distincte.

**Effort.** 1,5–2,5 h. **Coût :** aucune dépense de test ou d’outil autorisée.

### S7.7 — Rétrospective, décision finale et éventuelle V2

**But.** Remettre au Directeur un bilan factuel et obtenir une décision explicite sur le scope examiné et la suite.

**Travail documentaire du stagiaire**
1. Résumer ce qui a été décidé, préparé, autorisé, exécuté et non exécuté; ne pas attribuer un run ou un test absent.
2. Présenter une disposition par exigence approuvée, cas R14, preuve, défaut, risque et question ouverte.
3. Conserver les limites, dates, versions, modes, coûts inconnus et pièces manquantes dans la synthèse.
4. Proposer des options `CLOSE_WITHIN_SCOPE`, `REWORK`, `DEFERRED`, `NO-GO / ABANDON` ou `PLAN_V2`, sans les choisir à la place du Directeur.
5. Pour une V2, préciser les questions de besoin, exigences, ressources, budget, données, risques, tests et autorisations à cadrer à nouveau; ne pas créer une approbation/backlog par défaut.
6. Faire décider au Directeur le partage, la conservation/suppression des preuves et la maintenance dans les limites des permissions et des deux rôles projet.

**Questions adressées au Directeur**
- La recette est-elle complète pour la version et le scope examinés, ou reste-t-elle incomplète?
- Quels écarts/risques acceptez-vous explicitement, et lesquels imposent rework/no-go?
- Clôturez-vous dans le scope, différez-vous, abandonnez-vous ou souhaitez-vous seulement une proposition V2?
- Une responsabilité de maintenance est-elle acceptée parmi les deux rôles du projet? Sinon, le produit reste-t-il non remis à exploitation?
- La destination, la conservation et le partage des preuves sont-ils décidés?

**Livrables.** Rétrospective; matrice finale signée/validée par décision du Directeur ou marquée incomplète; décision de clôture/no-go/V2; liste d’actions futures non autorisées.

**Critère de sortie.** Une décision datée du Directeur couvre explicitement la version et le scope; sans réponse, état `REVIEW REQUIRED`/`BLOCKED`; aucune livraison à production ni à une exploitation supposée.

**Dépend de.** S7.1–S7.6 et décision du Directeur; aucune publication ou déploiement.

**Effort.** 1–2 h. **Coût :** aucun budget ou coût total supposé.

## 11. Questions d’arbitrage à adresser au Directeur

| ID documentaire | Question | Défaut prudent si aucune réponse |
|---|---|---|
| S7-Q01 | Quelle version et quel scope sont soumis à la recette? | Aucune conclusion globale. |
| S7-Q02 | Quelles exigences R15 sont effectivement approuvées et lesquelles restent candidates? | Les candidates ne sont pas des critères d’acceptation. |
| S7-Q03 | Quels critères/seuils/oracles sont confirmés pour chaque catégorie? | Critère non défini reste `REVIEW REQUIRED`/`BLOCKED`. |
| S7-Q04 | Quelles preuves disponibles sont autorisées et quelles limites ont-elles? | Aucune preuve n’est élargie à un usage nouveau. |
| S7-Q05 | Comment interpréter chaque statut R14 pour le scope exact? | Reprendre le statut exact; ne pas transformer absence en succès. |
| S7-Q06 | Les catégories métier, données, ML, sécurité, opérations et accessibilité sont-elles toutes applicables? | Aucune catégorie n’est supprimée sans motif et décision. |
| S7-Q07 | Quels défauts et risques empêchent la clôture? | Les éléments restent ouverts, sans sévérité inventée. |
| S7-Q08 | Quels risques résiduels acceptez-vous explicitement, sur quelle version et durée? | Aucun risque n’est accepté par défaut. |
| S7-Q09 | Quelles corrections souhaitez-vous; quelles régressions doivent être écrites avant le code? | Pas de correction ou retest non planifié. |
| S7-Q10 | Quels coûts réels et dépenses autorisez-vous à consigner? | `UNKNOWN`; aucun zéro ou TCO supposé. |
| S7-Q11 | Où les preuves sont-elles conservées, par qui (dans les deux rôles) et combien de temps? | Pas de stockage, partage ou transfert. |
| S7-Q12 | Qui maintiendra le produit dans les rôles existants si le Directeur décide de continuer? | Pas de promesse de maintenance/handoff. |
| S7-Q13 | Décision finale : clôture limitée, rework, report, no-go/abandon ou étude V2? | S7 reste `REVIEW REQUIRED`/`BLOCKED`. |
| S7-Q14 | Une audience au-delà du Directeur est-elle incluse et autorisée? | Pas de publication ou de partage externe. |

Ces questions sont locales au plan S7 et ne ferment aucune question centrale. Une réponse doit être datée, attribuée au Directeur et liée à la version et au scope concernés.

## 12. Risques et mesures de maîtrise

| Risque | Conséquence possible | Mesure documentaire / porte |
|---|---|---|
| Critères candidats pris pour baseline | Produit accepté contre des exigences jamais décidées. | Disposition R15 par ID; décision du Directeur avant critères. |
| `BLOCKED`, `NOT RUN` ou `REVIEW REQUIRED` converti en `PASS` | Fausse recette ou confiance excessive. | Statuts R14 exacts; un test non exécuté n’est jamais une réussite. |
| Simulation confondue avec run réel | Résultat ML ou valeur métier inventés. | Mode séparé; rapport `SIMULATION — PAS UN RÉSULTAT RÉEL`. |
| Preuve de test interprétée hors de son scope | Approbation généralisée à une autre version/usage. | Relier version, mode, environnement, critère et décision. |
| Risque résiduel accepté par le stagiaire | Décision hors autorité. | Seul le Directeur décide; constats et recommandations restent séparés. |
| Hash ou rapport pris pour preuve de qualité/droits | Reuse ou acceptation injustifiée. | Limites explicites; `R5` non-Markdown exclu. |
| Coût inconnu présenté comme zéro | Budget/TCO trompeur. | Distinguer facture, devis, prix de référence, estimation et `UNKNOWN`. |
| Handoff sans maintenance | Produit laissé sans responsabilité continue. | Pas de remise à exploitation sans décision claire parmi les rôles existants. |
| Correction sans test pré-code | Régression ou défaut non détecté. | Écrire oracle et tests avant code; mandat séparé. |
| V2 traitée comme suite automatique | Scope, budget ou données non autorisés. | Nouveau cadrage/décision/mandat avant plan d’exécution. |
| Preuve stockée ou partagée hors règle | Accès/rétention non maîtrisés. | Destination, accès, conservation et audience doivent être approuvés. |

## 13. Effort, calendrier et coûts

- **Enveloppe S7 de référence :** 10–16 h, inchangée par rapport à la roadmap générale; totalisation des sous-sprints en section 9.
- **Durée indicative :** 1–3 semaines à 6–10 h/semaine, hors attente du Directeur et dépendances.
- **Dépenses directes :** aucun achat, service, abonnement, compte, stockage ou outil payant n’est autorisé ou choisi par ce dossier.
- **Coûts réels/maintenance :** ne sont consignés que si des pièces datées sont disponibles et autorisées; aucun montant, budget ou zéro n’est inféré.
- **Coût total :** `UNKNOWN` tant que toutes les catégories, période, devise, taxes, support et charge de maintenance ne sont pas documentées.
- L’enveloppe horaire reprend la planification de référence; aucun taux ou montant monétaire du temps de travail n’est calculé.

## 14. Portes d’entrée, critères de sortie et décision

### Porte d’entrée de S7

Avant toute recette ou clôture future, le Directeur doit confirmer :

1. version, scope, mode et besoin concernés;
2. état approuvé des exigences R15 utilisées;
3. critères, seuils et oracles par domaine;
4. tests R14 et preuves admissibles;
5. destination, accès et conservation des preuves;
6. dispositions des défauts/écarts et autorité d’acceptation des risques;
7. données et mapping autorisés, si une recette ML est envisagée;
8. coûts ou postes à laisser `UNKNOWN`;
9. décision de maintenance, clôture, abandon ou préparation de V2.

Toute réponse partielle couvre seulement l’élément qu’elle nomme. Aucune signature, réponse ou preuve ne peut être étendue à une autre version, finalité ou mode.

### Critères de sortie documentaire

Le dossier S7 est prêt pour revue lorsque :

- la matrice relie les critères approuvés aux cas, preuves et statuts exacts;
- toute exigence non approuvée reste candidate ou ouverte;
- chaque domaine est séparé et chaque limitation est visible;
- les risques, défauts, coûts inconnus, besoins de maintenance et décisions restantes sont documentés;
- les plans de régression sont rédigés avant tout code correctif futur;
- le Directeur peut décider clôture, rework, report, no-go ou proposition V2 sans que la rédaction choisisse à sa place;
- aucun test produit R14 n’est présenté comme exécuté par ce document.

Cette sortie documentaire ne constitue ni une recette produit, ni une autorisation de correction/test, de partage, d’exploitation ou de production.

### Critères d’une clôture future dans un scope limité

Le Directeur peut décider une clôture uniquement si les critères approuvés ont une disposition explicite, les preuves sont suffisantes pour le scope, les statuts sont fidèles, les écarts/risques résiduels sont décidés et la maintenance/conservation sont clarifiées. Un critère bloqué ou non exécuté doit rester visible ou faire l’objet d’une décision de report/refus motivée; il ne devient pas `PASS`.

### États de sortie documentaire candidats

| État | Sens dans ce plan | Ce que l’état n’autorise pas |
|---|---|---|
| `READY_FOR_DIRECTOR_REVIEW` | Matrice et dossier cohérents à soumettre au Directeur. | Recette, transfert, publication ou déploiement automatique. |
| `REVIEW REQUIRED` | Une décision ou un critère du Directeur manque. | Accord tacite ou clôture. |
| `REWORK` | Corrections documentaires demandées. | Modification du produit sans nouveau mandat. |
| `DEFERRED` | Décision reportée explicitement. | Action pendant le report. |
| `NO-GO / ABANDON` | Le Directeur refuse le scope ou décide l’arrêt. | Continuer sous une autre étiquette. |
| `CLOSE_WITHIN_SCOPE` | Clôture limitée à la version et aux critères que le Directeur nomme. | Production, maintenance ou conformité générale si non décidé. |
| `PLAN_V2` | Une proposition future peut être préparée. | Backlog, budget, délai ou GO déjà approuvé. |
| `BLOCKED` | Une condition ou preuve indispensable manque. | `PASS`, acceptation ou passage à une phase opérationnelle. |

**État actuel :** `BLOCKED — planification documentaire seulement`.

## 15. Traçabilité vers R15, R14 et les phases précédentes

| Sujet S7 | Références candidates | Usage dans le plan | Limite conservée |
|---|---|---|---|
| Acceptation/recette humaine | R15-REQ-021/025; R14 `REC-001`, `REQ-001` | Matrice finale et décision datée du Directeur. | Critères et signataire non présumés; aucun test produit exécuté. |
| Statuts, absence, simulation et zéro | R15-REQ-010/013; R14 `UNIT-001`, `DEMO-001` | Empêcher la conversion de `BLOCKED`/`NOT RUN`/simulation en `PASS`. | Les modes et les statuts sont distincts; aucune valeur inventée. |
| Provenance et exactitude de versions | R15-REQ-007/008/020; R14 `INT-001`, `ML-004` | Relier la preuve à la version, au protocole et au scope réel. | Aucun run/lineage S7 réel présumé. |
| Autorisation et décisions sensibles | R15-REQ-009/012/024; R14 `UNIT-002`, `SEC-001` | Conserver autorité, scope et preuve des décisions. | Seuls le Directeur et le stagiaire/porteur sont les rôles projet; aucun contrôle testé ici. |
| Données et validation ML | R15-REQ-003–006; R14 `DATA-001`, `ML-001`–`ML-003` | N’accepter que les critères autorisés et le mapping/protocole validés. | R5 `RAW_CODE_ONLY`; `result=-1/1` opaque; pas de nouvel accès. |
| Risque, exploitation, coût | R8/R9/R11/R14 selon le scope | Documenter mesures, coûts, limites et questions ouvertes. | Aucun signal, contrôle, budget, service ou coût total adopté. |
| Accessibilité | R13 et R14, si interface/critère approuvés | Disposer le critère selon la cible décidée. | Aucune UI ou conformité présumée. |

Les identifiants `S7-T01–T19` et `S7-Q01–Q14` sont propres à ce plan; ils ne créent pas de cas officiels R14/R15 et ne modifient pas leurs statuts.

## 16. Références internes

- [Roadmap générale S0–S7](../ROADMAPS_ET_AUDIT/ROADMAP_EM_MLOPS_DEPLOY.md) — séquence et enveloppe de référence S7 à 10–16 h.
- [Sprint 0 — Cadrage, besoin et portes de décision](SPRINT_0_CADRAGE_ET_DECISIONS.md) et [Sprint 1 — Stack, versions, machine et coûts](SPRINT_1_STACK_VERSIONS_MACHINE_COUTS.md) — besoin et choix à arbitrer.
- [Sprint 2 — Contrats de domaine, manifeste et invariants](SPRINT_2_CONTRATS_MANIFESTE_INVARIANTS.md), [Sprint 3 — CLI, rapport lisible et workflow synthétique C0](SPRINT_3_CLI_RAPPORT_WORKFLOW_C0.md), [Sprint 4 — Runner local isolé et traitement C1 conditionnel](SPRINT_4_RUNNER_ISOLE_C1_CONDITIONNEL.md), [Sprint 5 — Provenance d’artefact et revue humaine](SPRINT_5_PROVENANCE_REVUE_HUMAINE.md) et [Sprint 6 — Démonstration batch non-production, arrêt, observabilité minimale et sécurité](SPRINT_6_DEMO_BATCH_NON_PROD_SECURITE.md) — plans préalables, non approbations ni preuves d’exécution.
- [R15 — Exigences consolidées](../10_SYNTHESE_ET_TRACABILITE/R15_EXIGENCES_CONSOLIDEES.md) et [matrice R15](../10_SYNTHESE_ET_TRACABILITE/R15_MATRICE_TRACABILITE.md) — exigences candidates.
- [R14 — Stratégie de tests et recette](../09_UX_TESTS_ET_QUALITE/R14_STRATEGIE_TESTS_ET_RECETTE.md) et [matrice R14](../09_UX_TESTS_ET_QUALITE/R14_MATRICE_PREUVES_DEMO.md) — statuts et autorisations de test à préserver.
- [R16 — Décisions et portes](../11_CAHIER_DES_CHARGES/R16_DECISIONS_ET_PORTES.md) — recommandations et questions, non décisions approuvées.

Ces références sont des documents Markdown; leur présence ne vaut ni approbation, ni autorisation, ni preuve produit. Aucun artefact R5 non-Markdown n’est consulté ou modifié.

## 17. Limites de la présente rédaction

S7 est un plan de recette et de clôture, pas une recette effectuée. Aucun critère R15 n’est approuvé par ce dossier, aucun test produit R14 n’est exécuté, aucun coût ou risque n’est accepté et aucune décision de clôture/V2 n’est prise. Le Directeur reste l’autorité d’arbitrage; le stagiaire prépare les éléments autorisés. `R5` demeure `RAW_CODE_ONLY`, `result=-1/1` reste opaque et les artefacts R5 non-Markdown ne sont pas ouverts, lus, hashés ou parsés.
