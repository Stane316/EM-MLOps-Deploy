# R14 — Stratégie de tests et recette

**Version :** 1.0  
**Date :** 28 octobre 2026  
**Statut :** `IN PROGRESS` — documentation uniquement; exécution produit non autorisée et non effectuée.  
**Périmètre :** critères observables, stratégie par discipline, attribution d’un owner et d’un environnement (ou constat explicite qu’ils sont inconnus), preuves attendues et limites.  
**Décision de portée :** DEC-055 / SRC-205.

## 1. Résumé et limites d’autorisation

R14 transforme les éléments documentés R2–R13 en une stratégie de vérification et en un registre de cas de test. Les preuves sont séparées par discipline : exigences, contrats/modèle, validation ML, sécurité, exploitation, accessibilité, démonstration et recette. La matrice associée est [`R14_MATRICE_PREUVES_DEMO.md`](R14_MATRICE_PREUVES_DEMO.md).

**Seuls les travaux documentaires et la QA locale non destructive de ces documents sont autorisés. Aucun test produit n’a été exécuté ou autorisé.** Pour commencer un test produit, il faudra une autorisation distincte et spécifique indiquant au minimum : phase, système/cible, environnement, données ou artefacts exacts, opérateur et owner, actions/méthodes permises et exclues, critères d’arrêt, critères d’acceptation et preuve à conserver. Cette règle vaut aussi pour les tests unitaires/intégration, appels API, E2E, validation ML, tests d’accessibilité sur UI, restore/rollback, scan de sécurité, pentest, charge ou test en production. Aucun pentest ou test de charge sur une cible réelle n’est autorisé par défaut.

La QA du présent dossier ne vaut donc ni résultat sur le produit, ni vérification d’un contrôle interne, ni preuve d’accessibilité/conformité, ni approbation métier. Les champs de propriétaire ou d’environnement inconnus restent explicitement non attribués; aucune personne, stack ou capacité interne n’est inventée.

### Garde-fous hérités

- **R5 reste `RAW_CODE_ONLY`** : `result=-1/1` demeure opaque. Aucun mapping de classe, métrique métier, rerun, chargement de modèle, ouverture/parsing/hash d’un autre artefact R5 ou nouvel accès au dataset n’est entrepris dans R14. Les références déjà documentées ne sont pas une autorisation d’en refaire l’audit.
- **R8 reste `IN PROGRESS / REVIEW REQUIRED`**. Ses seuils, owners, canaux et signaux ne sont pas validés par ce plan.
- **R9 reste documentaire et non vérifié**. Une check-list ou couverture ne constitue pas une preuve de sécurité, un audit, une autorisation ni une acceptation de risque.
- **R12 reste conceptuelle et sans technologie retenue**. Ses contrats ne sont pas des routes, API ou endpoints exécutables; aucun framework, base, runner, CI, identité ou composant n’est adopté par R14.
- **R13 reste préliminaire / `REVIEW REQUIRED`**. Aucun rôle, utilisateur, UI ou parcours critique n’est approuvé. Les tests qui en dépendent restent bloqués jusqu’à une revue autorisée ou une non-approbation explicite par l’autorité compétente. Aucun utilisateur n’a été contacté/testé et aucune permission ou consentement n’est établi.
- Les décisions R2–R13 sur droits, données, seuils, risque, critères métier, owners, environnements et signataire de recette restent des dépendances. Voir questions [`Q-065` à `Q-071`](../03_EXIGENCES_ET_DECISIONS/REGISTRE_QUESTIONS_OUVERTES.md) et risques [`RSK-075` à `RSK-080`](../03_EXIGENCES_ET_DECISIONS/REGISTRE_RISQUES.md).

## 2. Outils et sources : état réel

### 2.1 Aucun outil de test n’a été retenu par R12

R12 a explicitement choisi une documentation neutre, fondée sur les éléments déjà présents, sans recherche composant-spécifique (DEC-053 / SRC-200). Aucun framework, test runner, système CI, environnement d’exécution ou outil de sécurité/accessibilité n’y a été sélectionné. Par conséquent :

1. R14 ne choisit ni n’installe d’outil;
2. aucune nouvelle recherche Web/GitHub de framework ou de dépôt d’exemple n’a été faite — aucun choix R12 ne la rend pertinente;
3. des pages officielles et dépôts déjà recensés dans les phases antérieures sont cités comme contexte seulement; leurs exemples de tests/CI ne sont pas repris mécaniquement, relancés ou présentés comme preuve EM MLOps;
4. toute sélection ultérieure exigera les décisions et autorisations applicables, ainsi qu’une revalidation des versions et sources à la date de sélection.

### 2.2 Références officielles déjà au registre

| Source | Version/date conservée dans le registre | Usage limité dans R14 | Limite |
|---|---|---|---|
| NIST CSF 2.0 — SRC-149 | CSF 2.0 publié en 2024; page consultée le 28-10-2026 | Organiser à haut niveau des objectifs de gouvernance/détection/récupération et les preuves attendues. | Cadre volontaire; ni baseline choisie ni preuve de contrôle interne. |
| NIST AI RMF 1.0 — SRC-150 | Publié le 26-01-2023; NIST indiquait une révision en cours au 28-10-2026 | Repères de gouvernance/mesure/gestion du risque ML; pas un oracle de score. | Aucune adoption; aucun claim de conformité ou classification du projet. |
| NIST SP 800-53 Rev. 5 — SRC-151 | Release 5.2.0 annoncée le 27-08-2025 | Familles de contrôle comme repères de traçabilité pour une revue future. | Aucun contrôle choisi comme baseline; les crosswalks ne prouvent pas l’équivalence. |
| NIST SP 800-218 SSDF — SRC-152 | Version 1.1, publiée en février 2022 | Repère général pour une future preuve de développement sécurisé si un build est confirmé. | Ne certifie aucun dépôt, pipeline ou release EM; aucun build évalué. |
| OWASP Threat Modeling Cheat Sheet — SRC-153 | Page évolutive, sans version/date d’édition affichée; état consulté le 28-10-2026 | Structure de revue du périmètre, des actifs, flux et menaces avant des tests de sécurité autorisés. | Guidance éditoriale; aucun système réel ni test de menace interne vérifié. |
| OWASP Secure AI/ML Model Ops Cheat Sheet — SRC-154 | Page évolutive sans version/date d’édition affichée; état consulté le 28-10-2026 | Questions de revue conditionnelles sur données, artefacts, accès, journaux et cycle ML. | Non normative; ne confirme pas les composants/risques internes et n’autorise aucun red-team. |
| MITRE ATLAS — SRC-155 | Données v2026.09, changelog daté du 14-09-2026; consulté le 28-10-2026 | Taxonomie de menace candidate, si le modèle/architecture réel est ultérieurement confirmé. | Catalogue général; ne prouve aucune menace locale et ne vaut pas permission d’exercice. |
| W3C WCAG 2.2 — SRC-202 | W3C Recommendation mise à jour le 12-12-2024 (première Recommendation le 05-10-2023) | Référence candidate pour formuler des critères d’accessibilité observables. | Cible de conformité, niveau et applicabilité juridique non décidés; aucune UI testée. |
| WAI-ARIA APG, Dialog (Modal) Pattern — SRC-204 | Guide vivant sans version fixe affichée; consulté le 28-10-2026 | Repère complémentaire de focus/clavier **si** une interface utilise un dialogue modal. | Guide de conception, non norme de conformité WCAG; aucune modal ou interface choisie. |
| Comparateurs MLflow/DVC — SRC-120–126 | MLflow v3.17.2 publiée le 21-10-2026; DVC v3.67.1 publiée le 31-03-2026; consultation 28-10-2026 | Exemples amont de formats, tests/CI et suivi, uniquement comme comparateurs déjà étudiés. | Ni sélection R12, ni installation, ni test, ni preuve pour EM MLOps. Les limites des snapshots GitHub sont celles inscrites au registre. |
| Dépôts/tests de candidats R7 — SRC-132–140 | Versions, tags et dates spécifiques conservés dans le registre R7, consultation 28-10-2026 | Contexte conditionnel, si un candidat R7 est un jour confirmé. | Aucun candidat R7 n’est retenu; aucun test d’exemple n’est exécuté ou transposé. |

Les URLs, titres complets, dates de consultation et limites sont conservés dans le [`REGISTRE_SOURCES.md`](../02_RECHERCHE_ET_SOURCES/REGISTRE_SOURCES.md). R14 n’ajoute aucune source externe nouvelle. Les exemples publics pytest/CI recensés pour certains dépôts amont (SRC-122, SRC-125 et sources R7) sont des pratiques de mainteneur, pas des critères de recette ni des tests relancés pour le projet.

## 3. Règles de statut et de preuve

Chaque ligne de la matrice porte **un seul** statut de gouvernance, écrit exactement comme ci-dessous. La précondition et le blocage sont des champs séparés : ne pas mettre deux statuts dans une cellule et ne jamais convertir l’absence de résultat en succès.

| Statut exact | Application dans R14 |
|---|---|
| `NOT STARTED` | Aucun travail substantiel n’a commencé sur l’objet indiqué. |
| `IN PROGRESS` | Le travail autorisé a commencé mais n’est pas achevé. |
| `PASS` | Critère vérifié pour un périmètre nommé seulement; ici réservé à la QA documentaire effectivement réalisée. |
| `FAIL` | Critère testé et non satisfait, avec observation, contexte et preuve. Aucun test produit R14 n’a ce statut. |
| `BLOCKED` | Une permission, entrée, décision, cible ou owner indispensable manque; préciser séparément la condition de levée. |
| `NOT RUN` | Aucune exécution n’a eu lieu; décrire séparément les préconditions et blocages connus. |
| `NOT APPLICABLE` | Critère hors périmètre de R14, avec motif; ne signifie pas qu’il a été vérifié. |
| `REVIEW REQUIRED` | Un document/proposition existe, mais une autorité humaine doit le revoir avant acceptation. |

Pour éviter l’ambiguïté, le type d’environnement/mode (`DOCUMENTAIRE`, `SIMULATION SYNTHÉTIQUE`, `RÉEL NON-PRODUCTION`, `PRODUCTION`) n’est jamais utilisé comme statut. Ces modes sont distincts et leurs preuves ne sont pas substituables.

## 4. Stratégie par niveau de test

| Niveau / discipline | Question à vérifier et oracle prévu | Preuve minimale d’une exécution future | État et prérequis actuels |
|---|---|---|---|
| QA documentaire | Liens locaux, structure/largeur des tableaux, continuité des IDs, citations enregistrées, références de manifeste et cohérence des statuts sont-ils valides dans le périmètre relu? | Périmètre et date, commande/méthode, compte exact, exceptions non vérifiées et résultat; journal de QA. | Autorisée pour R14 seulement; environnement workspace local; ne touche pas aux artefacts R5 non-Markdown. |
| Unitaire | Les fonctions/invariants isolés respectent-ils les valeurs limites, erreurs, permissions et distinctions de statuts spécifiées? | Version source, cas/fixtures autorisés, environnement, résultat reproductible et sortie. | `BLOCKED` — aucun code produit ni runner adopté; propriétaire et environnement non désignés. |
| Intégration | Les échanges entre composants préservent-ils identité, schéma, droits, corrélation, limites et erreurs/reprises? | Versions des deux côtés, contrat, fixtures, traces expurgées et résultat. | `BLOCKED` — composants, intégrations, identité et environnements non confirmés. |
| API/contrat | Chaque entrée/sortie conceptuelle est-elle validée; les erreurs, accès refusés, limites et états asynchrones sont-ils distingués? | Contrat versionné, cas positifs/négatifs, version du service/client et réponse observée. | `BLOCKED` — R12 n’a ni route, ni URL, ni endpoint réel; transport non choisi. |
| E2E | Un parcours de bout en bout reste-t-il traçable et arrêté aux portes humaines prévues, sans promotion/effet non autorisé? | Identifiants de test, mode/environnement, versions/entrées autorisées, traces expurgées et approbateur. | `BLOCKED` — R7, R12 et les parcours critiques R13 ne sont pas approuvés; aucune cible/owner. |
| Validation ML | Les données, labels, partitions, baseline, métriques et seuils rendent-ils le résultat valide pour le cas approuvé? | Provenance/droits, mapping primaire autorisé, protocole/split, versions, métriques pertinentes, seuils approuvés et limites. | `BLOCKED` — R5 `RAW_CODE_ONLY`; mapping `result` inconnu; seuils métier et permissions restent ouverts. Aucun artefact R5 supplémentaire inspecté. |
| Sécurité autorisée | Le périmètre, l’autorité, les préconditions et la méthode sont-ils expressément permis, puis les contrôles prévus testés sans dépasser le mandat? | Autorisation, cible/version, opérateur, méthode, exclusions, journaux expurgés, constats et reviewer sécurité. | `BLOCKED` — aucun test/scan autorisé, aucun système/cible/composant confirmé. Pas de pentest, charge ou test réel par défaut. |
| Exploitation / backup-restore / rollback | Le service récupère-t-il correctement après incident; restauration et rollback sont-ils cohérents et mesurés? | Backup source/heure, destination isolée, intégrité fonctionnelle, mesures RPO/RTO réellement approuvées, owner et rapport. | `BLOCKED` — aucune solution de backup/service/owner, politique, RPO/RTO ou cible définie; rien n’a été sauvegardé/restauré. |
| Accessibilité | Les critères applicables de la version/niveau approuvés sont-ils observables avec essais automatisés et manuels pertinents? | Version UI, navigateur/OS/AT, étapes, résultat par critère, limites; revue humaine consentie si prévue. | `NOT RUN` — aucune UI; cible/niveau et plateformes non confirmés; aucun participant autorisé. WCAG/APG ne sont pas une conformité établie. |
| Démonstration simulée | Chaque étape annonce-t-elle le mode, les fixtures synthétiques autorisées, les portes humaines et les preuves, sans impliquer de données/cible réelle? | Script daté, fixtures autorisées, sandbox, captures/états et limites. | `NOT RUN` — scénario, owner, fixtures et sandbox non approuvés; voir DEMO-001 dans la matrice. |
| Démonstration réelle non-production | Les étapes réelles sont-elles autorisées, bornées et distinguées de toute simulation, avec cible/version et retrait traçables? | Mandat, script, target/version, données, traces réelles et simulées séparées, plan d’arrêt/retrait. | `BLOCKED` — cible, owner, environnement et autorisation distincte manquent; voir DEMO-002. |
| Recette métier | Les critères critiques ont-ils un résultat acceptable ou une décision explicite de dérogation signée par l’autorité compétente? | Matrice finale, seuils approuvés, rapport, limites/risques et signature datée. | `BLOCKED` — critères/seuils/signataire réservés; voir REC-001. |

Les niveaux sont complémentaires. Des tests unitaires passants ne prouvent ni un contrat API réel, ni un flux d’intégration, ni un E2E, une validation ML, un contrôle de sécurité, un restore ou une acceptation métier. La couverture du code n’est jamais un substitut à une preuve de sécurité.

## 5. Critères d’acceptation transversaux

1. **Traçabilité** — chaque exigence candidate/critique connue pointe vers une source R2–R13, un critère observable, un ou plusieurs tests, une preuve attendue et un statut unique. Si le critère, l’owner ou le test ne peut pas encore être fixé, le blocage est explicite.
2. **Oracle objectif** — le résultat doit être vérifiable par une sortie, un état, une mesure, un événement ou une revue identifiée. Aucun seuil métier n’est créé par R14; les valeurs réservées restent `À APPROUVER`.
3. **Owner et environnement** — chaque cas nomme un owner/exécutant confirmé ou `NON DÉSIGNÉ`, puis un environnement confirmé ou `INCONNU / À DÉFINIR`. Une proposition d’environnement isolé n’est pas un environnement réel disponible.
4. **Séparation de modes** — une preuve de simulation porte un marqueur explicite `SIMULATION`, et identifie les fixtures synthétiques approuvées. Une preuve réelle indique cible, environnement, statut non-production/production et autorisation. Ne jamais mélanger les deux jeux de résultats ou les présenter sous le même libellé.
5. **Répétabilité et limites** — consigner version exacte, commande/configuration, données/entrées et provenance, date, opérateur, résultat, limites et reviewer. Un hash vérifie l’identité de bytes seulement; il ne prouve pas les droits, la sûreté, la qualité ou la validité métier.
6. **Pas de PASS par absence** — un résultat vide, une alerte absente, un test non lancé, une exception, un échantillon trop petit ou une page de CI manquante n’équivaut pas à un succès.
7. **Acceptation humaine** — la recette exige le critère métier approuvé, les seuils applicables, une autorité/signataire nommé et une décision datée. Aucun testeur ou rédacteur R14 ne peut se substituer à ce signataire.

## 6. Protocole de preuve par discipline

### 6.1 Exigences, modèle de domaine et API

- Partir des sources R2–R13 et conserver les formulations candidates comme telles.
- Vérifier l’exhaustivité du lien source → critère observable → cas de test → preuve; signaler tout conflit ou critère réservé.
- Pour le domaine R12, contrôler le sens des états et invariants seulement après revue de l’autorité métier; pour une API future, obtenir un contrat approuvé et une cible avant les tests de transport.
- Ne pas transformer les noms de rôle, champs, opérations ou flux hypothétiques en exigences d’implémentation.

### 6.2 Validation ML

Une recette ML future ne peut commencer qu’après confirmation des droits/provenance et du jeu exact, de la cible et du mapping à une source primaire autorisée, du split/protocole, du baseline, des métriques, des seuils et du responsable. Elle doit examiner séparément validité des données, risque de fuite/doublons, résultats pertinents par classe (seulement après mapping), reproductibilité, traçabilité d’artefact et limites de généralisation. Les chiffres existants R5 sont acceptés pour la documentation `RAW_CODE_ONLY` seulement; ils ne sont pas une validation métier ni une permission de rouvrir les fichiers.

### 6.3 Sécurité

Avant tout contrôle technique, consigner une permission distincte, propriétaire de cible, cible/version et plage, opérateur autorisé, données autorisées, méthodes exactes, horaires, exclusions, limites réseau, arrêt d’urgence, gestion des constats et personne à notifier. Aucun test sur cible réelle, pentest, scan, fuzzing, test adversarial ou charge ne démarre par défaut. Une revue documentaire/une déclaration de mainteneur n’est pas un résultat de test interne.

### 6.4 Exploitation, backup/restore et rollback

La recette future doit mesurer le résultat réel d’une restauration/du rollback sur une cible isolée et autorisée; l’existence d’une politique, d’un snapshot ou d’une procédure écrite ne suffit pas. Définir avant l’essai source, version, intégrité fonctionnelle, conséquences de l’essai, méthode de retour, RPO/RTO requis et limites de données. Le propriétaire d’exploitation et le plan de communication restent à nommer.

### 6.5 Accessibilité

WCAG 2.2 est une référence candidate versionnée, non une cible de conformité adoptée. Après apparition d’une interface, confirmer juridiction, niveau, technologies/plateformes et méthode; combiner examens pertinents automatiques et manuels, clavier/focus, contenu/formulaires/messages, zoom/contraste et technologies d’assistance. Un outil automatisé ne suffit pas. Toute revue avec des personnes requiert participants, permission, consentement et protocole appropriés. La guidance APG n’est utile que si un dialogue modal est réellement retenu.

### 6.6 Démonstration et recette

La démo doit étiqueter son mode à chaque étape :

- **Documentaire** : ce plan, les wireframes ou des sources sont présentés comme documents; aucune preuve de comportement du produit.
- **Simulation synthétique** : seulement après un protocole et des fixtures explicitement approuvés; aucune donnée réelle, cible ou connectivité ne doit être sous-entendue. Résultat actuel : `NOT RUN`.
- **Réel non-production contrôlé** : seulement après une autorisation séparée couvrant système, cible, owner, données, fenêtre, audience, actions, retrait et preuves. Résultat actuel : `BLOCKED`.
- **Production** : hors de la recette R14 actuelle et sans autorisation; aucune preuve de production n’est attendue ou revendiquée.

La présence d’un écran, d’un log, d’une prédiction ou d’un run isolé ne suffit pas à démontrer le cycle de vie, l’approbation humaine, le déploiement, le rollback ou la valeur métier. La liste de preuves et critères de la démo figure dans la [`matrice R14`](R14_MATRICE_PREUVES_DEMO.md).

## 7. Fiche obligatoire d’un futur résultat

Pour chaque exécution ultérieure, ajouter une entrée versionnée contenant :

- ID du test, source/exigence, but, critère attendu et seuil approuvé le cas échéant;
- autorisation/DEC correspondante et son périmètre;
- date/heure, opérateur, owner, environnement/mode, versions exactes;
- entrées/fixtures et origine/autorisation; hash uniquement si l’objet peut être légalement et techniquement traité;
- commande/configuration, préconditions et résultat observé;
- **un statut gouverné exact** parmi les huit valeurs de la section 3;
- référence à la preuve, accès/stockage/retention approuvés, limites et anomalies;
- reviewer/signataire, décision et prochaine action.

Ne pas placer secrets, données personnelles, payloads sensibles ou artefacts non autorisés dans les journaux/rapports. Le format, l’accès, la conservation et le dépôt officiel des preuves ne sont pas décidés (Q-069); aucun registre opérationnel n’existe. Le présent workspace ne constitue pas une destination approuvée pour des données produit.

## 8. Gates d’entrée et critères de sortie R14

### Entrée d’un test produit

Test bloqué tant que tous les prérequis pertinents ne sont pas satisfaits :

1. exigence et critère observable revus, seuil métier approuvé si nécessaire;
2. owner/approbateur, opérateur, système/cible et environnement explicitement désignés;
3. permission couvrant les actions, données/artefacts, outils et fenêtre exacts;
4. risques/données/droits classifiés et protocole d’arrêt/retour défini;
5. modalités de collecte, preuve, accès, conservation et revue autorisées;
6. gates R5/R7/R8/R9/R11/R12/R13 propres au test explicitement levés ou maintenus comme blocage.

### Sortie documentaire

R14 peut être considérée complète **uniquement pour sa portée documentaire** si la matrice relie chaque exigence critique connue à un test/critère observable ou à un blocage explicite; chaque cas a un owner et un environnement confirmés ou explicitement inconnus; les disciplines/preuves sont séparées; simulation et réel sont distincts; les statuts sont exacts et uniques; les limites, sources/version et questions ouvertes sont traçables; la QA documentaire autorisée passe. Une telle sortie ne clôt aucune dépendance R2–R13 et n’autorise aucun test produit. Les tests restent `BLOCKED` ou `NOT RUN` jusqu’à une autorisation et des prérequis distincts.

## 9. Questions et risques ouverts

- Q-065 : critères métier, valeurs/seuils et signataire de recette.
- Q-066 : cible/environnement/owner/opérateur et permission d’un test produit.
- Q-067 : droits/provenance, mapping et protocole de validation ML.
- Q-068 : scope et méthodes de sécurité autorisés.
- Q-069 : format, accès, conservation et reviewer des preuves.
- Q-070 : scénario de démonstration et séparation simulation/réel.
- Q-071 : propriétaire, politique et cibles backup/restore/RPO/RTO.
- RSK-075 à RSK-080 : couverture prise pour assurance, environnement non représentatif, absence interprétée comme succès, dépassement d’autorisation, fuite de preuve ou validation ML invalide.

Les registres centraux demeurent la source de vérité pour le statut et les répondants : [`questions ouvertes`](../03_EXIGENCES_ET_DECISIONS/REGISTRE_QUESTIONS_OUVERTES.md), [`risques`](../03_EXIGENCES_ET_DECISIONS/REGISTRE_RISQUES.md), [`décisions`](../03_EXIGENCES_ET_DECISIONS/REGISTRE_DECISIONS.md) et [`sources`](../02_RECHERCHE_ET_SOURCES/REGISTRE_SOURCES.md).

## 10. État d’exécution au 28-10-2026

**Aucun test produit, intégration, appel API, entraînement/évaluation, contrôle sécurité, test d’accessibilité, sauvegarde/restauration, démonstration simulée ou réelle, recette utilisateur ou test de charge n’a été exécuté dans R14.** Seule la QA documentaire locale et non destructive de R14 est autorisée et passée (`PASS`) pour son périmètre borné : 101 Markdown, 455 liens locaux/0 manquant, 255 blocs de tableaux/0 erreur de largeur, séries SRC-001–205/DEC-001–055/Q-001–071/RSK-001–080/BPL-001–115 continues, 0 citation non enregistrée dans les documents R14/navigation/plan et 100 empreintes Markdown de manifeste/0 mismatch. Les 26 liens externes/ancres n’ont pas été retestés. Ces résultats sont consignés dans la matrice, le journal et le changelog. Les faits d’exécution antérieurs de R5/R6 ne sont ni réexécutés ni réinterprétés par cette phase.
