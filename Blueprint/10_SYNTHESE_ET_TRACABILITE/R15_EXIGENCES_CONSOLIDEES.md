# R15 — Exigences consolidées

**Version :** 1.0  
**Date :** 28 octobre 2026  
**Statut :** `IN PROGRESS` — synthèse documentaire proposée pour revue; aucune approbation métier/directeur des exigences produit n’est présumée.  
**Autorisation :** DEC-056 / SRC-206.  
**Sources de vérité :** preuves et instructions existantes R1–R14, registres centraux et matrice détaillée [`R15_MATRICE_TRACABILITE.md`](R15_MATRICE_TRACABILITE.md).

## 1. Synthèse exécutive

R15 rassemble les éléments vérifiables de R1–R14, sépare faits, instructions, propositions et décisions réservées, puis attribue des IDs locaux de traçabilité aux **exigences candidates**. Chaque ligne de la matrice possède une source/besoin, une priorité explicitement motivée ou à confirmer, un critère observable, un risque, un ou plusieurs cas R14 et leurs états, un owner à désigner ou confirmé, et un état d’approbation.

**Conclusion de statut :** il n’existe pas de baseline d’exigences métier formellement approuvée par le directeur/propriétaire métier. Les validations utilisateur déjà enregistrées portent sur des cadrages ou périmètres précis et ne valent pas approbation de produit, conformité, architecture, budget, acceptation du risque ou GO d’implémentation. Les IDs `R15-REQ-001` à `R15-REQ-025` sont des clés de synthèse dans R15 — **pas** des exigences déjà approuvées ni une nouvelle série de décisions.

Les critères sont formulés pour être observables, mais plusieurs ne sont pas encore exécutables faute de seuils, données/droits, cible, environnement, owner ou autorisation. Les cas R14 restent dans leurs statuts existants; aucune couverture ne devient un résultat. R14 n’a exécuté que la QA documentaire `DOC-001`; aucun test produit n’a été autorisé ou exécuté.

## 2. Règles de synthèse et niveaux de preuve

### 2.1 Classification des éléments

- **Fait vérifié** : preuve identifiée dans le workspace ou source citée, limitée à ce que cette preuve démontre.
- **Instruction/décision de portée utilisateur** : autorise un travail ou encadre un périmètre; n’est pas automatiquement une exigence métier ou une décision de l’autorité compétente.
- **Recommandation/proposition candidate** : à examiner; reste non adoptée tant qu’une autorité compétente ne l’a pas décidée.
- **Décision réservée/question ouverte** : owner, réponse, preuve et phase nécessaires sont nommés; la rédaction ne les clôt pas.
- **Inconnu/non vérifié** : absence de preuve disponible; ne signifie ni présence, ni absence, ni conformité.

### 2.2 Priorités utilisées dans cette synthèse

Les termes **Critique** et **Importante** sont des catégories de travail, non une analyse chiffrée de risque. `Critique` est réservé à une porte d’autorisation, de validité, de sécurité ou de décision sans laquelle traitement, exécution, promotion ou recette ne peut être considéré comme acceptable. `Importante` désigne une condition de conception/acceptation utile, mais dont l’urgence relative reste à confirmer. La justification renvoie aux priorités déjà inscrites dans les questions/risques ou à un objectif R3; aucune priorité n’est déduite d’un score arbitraire.

Si aucun owner n’a confirmé la criticité, la matrice le dit. Les valeurs numériques, seuils, budget, temps, niveaux de conformité et tolérances de risque restent `À APPROUVER` ou `INCONNU`.

### 2.3 IDs, tests et approbations

- Chaque `R15-REQ-nnn` est un identifiant stable **dans cette synthèse**; il ne remplace ni un ID de décision, ni une exigence contractuelle.
- Les IDs R14 cités sont des cas de vérification proposés. Leur état est reporté sans transformation; les statuts exacts demeurent ceux de la gouvernance (`BLOCKED`, `NOT RUN`, `REVIEW REQUIRED`, etc.).
- `Statut d’approbation` est un champ descriptif distinct des statuts d’exécution. Exemples : « aucune approbation formelle connue », « cadrage utilisateur limité », « décision réservée ».
- Une mention d’approbation utilisateur est toujours bornée à son message/source et à son objet précis. Elle ne peut pas être étendue par rédaction à une approbation du directeur ou d’un propriétaire de données/système.

## 3. Conclusion par phase R1–R14

| Phase | Élément conservé pour la synthèse | Ce qui n’est pas approuvé ou établi |
|---|---|---|
| R1 — besoins et contexte | Objectif général : étudier l’industrialisation du cycle de vie ML; traçabilité, gouvernance et démonstration simulée/réelle contrôlée comme intentions du brief. | Problème métier concret, processus actuel, utilisateurs, valeur, baseline, budget, ressources, audience externe/client et seuils. R1 reste partielle; les rôles proposés sont hypothétiques. |
| R2 — gouvernance/données/droit | Obligations légales conditionnelles, recommandations et preuves attendues sont séparées dans les matrices R2. | Applicabilité juridique, responsable du traitement, droits/provenance amont, formalités, flux, localisation et contrôles internes; aucune conclusion de conformité. |
| R3 — cas/objectif/KPI | L’utilisateur valide C1/C0 et l’approche hybride **pour le cadrage documentaire**; objectifs O-01–O-05 et familles de métriques sont documentés. | Approbation métier/directeur, seuils, coûts d’erreur, classe positive, utilisateur aval et baseline opérationnelle. |
| R4 — outils | Comparaisons et recommandations de phase existent. | Aucune option/stack n’est adoptée ou installée; recommandations R4 ne sont pas des décisions. |
| R5 — données/modèle | Le CSV UCI exact a été sélectionné/autorisé pour l’audit R5-B; split groupé seed12000 accepté; un run assistant-side a été exécuté puis accepté pour documentation `RAW_CODE_ONLY` seulement. | `result=-1/1` opaque; aucun claim phishing/légitime; droits/provenance amont, usage élargi, seuil métier, run PC par l’assistant et artefact prêt à servir non établis. Ne pas ouvrir/hash/parse d’autres artefacts R5. |
| R6 — tracking/provenance | Documentation conceptuelle; contrôle taille/SHA-256 `MATCH` limité au rapport R5 et au JSON paramètres, selon autorisation spécifique. | Aucun registre/manifeste opérationnel ni chaîne version→run→artefact end-to-end; aucune approbation; R6 reste `IN PROGRESS`. |
| R7 — déploiement/démo | Workflow et shortlist publique conditionnelle documentés. | Candidat, composant, target, owner, environnement, API/service, health-check et rollback non choisis/testés; opération réelle bloquée. |
| R8 — observabilité | 16 signaux conceptuels avec sémantique missing-vs-zero, estimé-vs-observé. | Aucun signal réel, stack, seuil, owner, canal, fréquence opérationnelle, politique ou simulation approuvés. |
| R9 — sécurité | Modèle de menace, contrôles et matrices de traçabilité candidats. | Scénarios non attribués à un système interne; aucun contrôle vérifié, risque résiduel accepté ou test autorisé. |
| R10 — supply chain | `PASS` limité à la revue documentaire comparative des cinq candidats (MLflow, DVC, FastAPI, BentoML, KServe), selon l’acceptation utilisateur. | Aucun usage/version EM, adoption, SBOM, scan, installation, résolution, correction ou acceptation de risque. Les avis sont des snapshots datés et bornés par package/version/conditions. |
| R11 — infrastructure/coût | Prix publics officiels et calculs illustratifs; gabarit d’inventaire vierge. | Aucun provider, région, budget, domaine, devis, TCO, SLA, système, owner, backup ou responsabilité validé. Un prix de liste ne devient pas une exigence d’acceptation. |
| R12 — architecture/API/domaine | Cycle MLOps générique et architecture conceptuelle technologiquement neutre. | Aucun composant, transport, route, API déployable, identité, intégration, stockage ou modèle physique choisi; acteurs/objets hypothétiques. |
| R13 — UX/accessibilité | Spécification et wireframes textuels; sources W3C officielles consignées. | Aucun rôle/utilisateur confirmé, parcours critique approuvé, UI, revue utilisateur, session, consentement ou conformance claim. WCAG 2.2 est une référence candidate. |
| R14 — tests/recette | Stratégie et matrice produites; DOC-001 `PASS` pour QA documentaire bornée. | Aucun test produit autorisé/exécuté; 30 cas de matrice restent `BLOCKED`, `NOT RUN`, `REVIEW REQUIRED` ou `NOT APPLICABLE` selon la ligne. Le gate R13 reste ouvert. |

Références principales : [état R1](../01_CONTEXTE_PROJET/R1_ETAT_DES_LIEUX_BESOINS.md), [matrices R2](../03_EXIGENCES_ET_DECISIONS/), [objectifs R3](../04_PRODUIT_ET_SPECIFICATIONS/R3_OBJECTIFS_ET_KPI.md), [plan R5](../05_ML_TRACKING_ET_ARTEFACTS/R5_PLAN_EVALUATION_CODE_BRUT.md), [workflow R6](../05_ML_TRACKING_ET_ARTEFACTS/R6_WORKFLOW_TRACKING_ARTEFACTS.md), [workflow R7](../06_DEPLOIEMENT_ET_OBSERVABILITE/R7_WORKFLOW_DEPLOIEMENT_ROLLBACK.md), [signaux R8](../06_DEPLOIEMENT_ET_OBSERVABILITE/R8_REGISTRE_SIGNAUX.md), [contrôles R9](../07_CYBERSECURITE_ET_SUPPLY_CHAIN/R9_CONTROLES_SECURITE_CANDIDATS.md), [revue R10](../07_CYBERSECURITE_ET_SUPPLY_CHAIN/R10_REGISTRE_COMPOSANTS_VULNERABILITES.md), [registre R11](../08_INFRASTRUCTURE_ET_COUTS/R11_REGISTRE_PRIX_ET_RESPONSABILITES.md), [architecture R12](../04_PRODUIT_ET_SPECIFICATIONS/R12_ARCHITECTURE_CANDIDATE.md), [UX R13](../09_UX_TESTS_ET_QUALITE/R13_SPECIFICATION_UX_PRELIMINAIRE.md), [stratégie R14](../09_UX_TESTS_ET_QUALITE/R14_STRATEGIE_TESTS_ET_RECETTE.md) et [matrice R14](../09_UX_TESTS_ET_QUALITE/R14_MATRICE_PREUVES_DEMO.md).

## 4. Contradictions apparentes et résolution documentaire

Aucun désaccord métier n’est arbitré ici. Les écarts suivants sont résolus uniquement au niveau de la preuve et de la portée; si l’autorité propriétaire souhaite un autre état, il faut une nouvelle décision datée.

| Sujet / apparente contradiction | Sources comparées | Résolution retenue dans R15 | Décision/revue restante |
|---|---|---|---|
| « C1 sélectionné » vs « aucune exigence métier/data approuvée » | R3 et DEC-021; R5/DEC-029; R12/DEC-053 | C1/UCI est le candidat de cadrage R3 et le CSV exact a reçu une autorisation spécifique pour R5-B. Cela ne sélectionne pas le cas métier final, ne donne pas des droits amont, ni ne permet un usage élargi du dataset. | Direction/owner métier et data owner doivent approuver cas, finalité et droits; Q-004/Q-021/Q-067. |
| Métriques R3 par classe vs `result=-1/1` opaque | R3 O-03; R5 audit/plan; DEC-036/044; SRC-129 | Les métriques ont un objectif candidat. L’exécution R5 a été limitée aux codes bruts `RAW_CODE_ONLY`; aucun nom de classe ou claim phishing/légitime n’est transféré. | Mapping primaire autorisé, métriques/thresholds et protocole métier; Q-067/Q-065. |
| Run R5 réel vs absence de registre R6 opérationnel | R5 run evidence; R6 state/workflow; R6 manifest | Un run assistant-side existe comme élément de preuve documentaire limité. Il ne crée ni registry opérationnel, run record R6, modèle sérialisé, promotion ou approbation. | Owners, outil/stockage et preuves de traçabilité end-to-end; R6 demeure ouvert. |
| Recommandations d’outils R4/R7 vs neutralité R12 | R4 matrix; R7 shortlist; DEC-053/SRC-200 | Les documents antérieurs restent recommandations/comparateurs; R12 n’a sélectionné aucun composant et a choisi un modèle générique. | Toute décision de technologie nécessite une autorité et un contexte confirmés; aucune ADR produite. |
| Intention de démo réelle vs absence de cible/permission | R1 prompt; R7; R11; DEC-055 | L’intention de démonstration est un objectif de planification. Le mode réel non-production reste bloqué; la production est hors portée actuelle. | Cible, owner, données, environnement et autorisation distincte; Q-001/Q-066/Q-070. |
| Signaux/contrôles R8–R9 vs absence de mesures/contrôles confirmés | R8/R9 | Les signaux et contrôles sont des propositions documentaires; aucune valeur mesurée, implémentation, règle de sécurité ou réponse opérationnelle n’est constatée. | Revue owner/risque, seuils, identité, politique, canal et autorisation; Q-042/Q-043/Q-068. |
| `PASS` R10 vs aucune adoption ou scan | R10/DEC-050 | `PASS` ferme seulement la revue comparative documentaire acceptée; il ne valide pas l’outillage EM, une SBOM, une absence de CVE ou un contrôle. | Inventaire/versions internes et autorisation de scan distincte; Q-044/Q-045. |
| Prix R11 vs budget/coût projet inconnu | R11/DEC-051 | Les prix et calculs sont des références publiques illustratives; devis, factures, profil, TCO, taxes/FX, opérateur et budget restent inconnus. | Décision finance/achats/infra; Q-046–Q-052. |
| Contrat/API R12 vs absence d’endpoint réel | R12 API/architecture | Le contrat reste logique et transport-neutre; les opérations/champs et rôles ne sont pas des routes ou capacités actives. | Besoin, transport, cible, owner, sécurité et revue métier avant API. |
| WCAG candidate R13 vs absence d’audit | R13/SRC-202–204 | Référence candidate de conception, sans niveau légal adopté ni preuve de conformance. Aucune UI/user review; parcours critiques non approuvés. | Juridiction/niveau, UI et revue autorisée; Q-061/Q-063. |
| QA documentaire R14 `PASS` vs tests produit non exécutés | R14/DEC-055 | Le PASS porte uniquement sur documents/liens/tables/IDs/empreintes au périmètre rapporté; les tests produits gardent leurs états individuels. | Autorisation et prérequis par test; Q-065–Q-071. |

### Recouvrements entre phases — comparaison sans fusion silencieuse

Les recouvrements ci-dessous décrivent un même thème vu sous des objectifs distincts. Ils sont consolidés pour faciliter la lecture, mais les sources R1–R14 et leurs historiques ne sont ni supprimés, ni réécrits, ni déclarés redondants.

| Thème récurrent | Sources comparées | Consolidation R15 | Pourquoi ce n’est pas une fusion de décisions |
|---|---|---|---|
| Provenance, reproductibilité et lien source→run→artefact | R3 O-01/O-02; R5 protocole/run; R6 métadonnées, hash et workflow; R14 INT-001/ML-004 | R15-REQ-005/007/008/020 : validité du protocole, lineage, reproductibilité et gouvernance des preuves restent des critères distincts. | Un split accepté, un hash `MATCH` ou un run réussi ne démontre pas à lui seul toute la chaîne, les droits ou l’approbation. |
| Revue humaine, statut de registre et promotion/recette | R3 O-04; R6 états; R7 workflow; R12 rôles conceptuels; R14 UNIT-002/REC-001 | R15-REQ-009/021 : séparer autorité d’une transition, résultat de test et recette finale. | Les rôles R12 sont hypothétiques; aucun owner ou signataire n’est nommé et aucune promotion réelle n’a eu lieu. |
| Métriques, seuils et états de mesure | R3 KPI; R5 `RAW_CODE_ONLY`; R8 signaux; R12 états génériques; R14 ML-003/ML-005/UNIT-001 | R15-REQ-005/006/013 : distinguer le protocole, l’oracle métier et la sémantique d’observation. | Le mapping `result` et seuils sont inconnus; des signaux R8 candidats ne sont pas mesures. |
| Sécurité et supply chain | R2 obligations conditionnelles; R9 contrôles candidats; R10 comparateurs/advisories; R14 SEC-001–005 | R15-REQ-014/015 : séparer l’autorisation du test, l’inventaire exact et le contrôle futur. | R10 `PASS` ne veut pas dire adoption, SBOM, scan ou contrôle EM; aucun système interne n’est constaté. |
| UX/accessibilité et critères de recette | R13 wireframes/référence WCAG; R14 ACC-001–003/REQ-001/REC-001 | R15-REQ-018/019/021 : séparer cible normative, parcours validé avec personnes concernées et signature métier. | WCAG 2.2 n’est qu’une référence candidate; aucune UI ou revue utilisateur n’existe. |

Aucun doublon exact d’**exigence produit approuvée** n’a pu être identifié puisque la baseline métier n’existe pas. Les exigences R15 sont une indexation consolidée des thèmes candidats; elles n’altèrent pas l’historique des documents sources ni les lignes déjà inscrites dans les registres.

### Éléments périmés, datés ou à revalider

- Les statuts figurant dans les bilans R1–R4 sont des photographies historiques; quand le statut a évolué, R15 utilise les bilans/decisions ultérieurs (notamment R5/R6) et conserve l’état historique dans ses addenda. Les changements d’autorisation de phase ne sont pas appliqués rétroactivement.
- Les versions, CI/advisories, prix, disponibilité et conditions d’usage sont des snapshots aux dates indiquées dans le registre des sources, pas des affirmations garanties « actuelles » par R15. Revalidation avant choix, budget, scan ou implémentation (R15-REQ-023).
- WCAG 2.2 est versionnée et datée; la guidance APG est une page dynamique consultée le 28-10-2026. Aucune cible de conformité n’en découle.
- La QA R14 est un snapshot borné : 26 liens externes/ancres n’étaient pas retestés. `DOC-001 PASS` porte sur R14, pas sur les livrables R15 ni le produit.

## 5. Sources externes et besoin de recherche nouvelle

R15 réutilise les références officielles et versions déjà inscrites dans le [registre central des sources](../02_RECHERCHE_ET_SOURCES/REGISTRE_SOURCES.md), notamment NIST/OWASP/MITRE, WCAG/WAI, les snapshots R6/R7 et les pages de prix R11. **Aucune nouvelle recherche Web/GitHub n’a été nécessaire pour produire cette synthèse** : les propositions retenues ne dépendent pas d’une assertion externe actuelle non enregistrée, et les sources publiques ainsi que leurs dates de publication/consultation sont déjà consignées dans le registre (plusieurs dates de capture; notamment R4 au 26-10 et R6–R13 au 28-10-2026). Aucune affirmation de prix, support, vulnérabilité ou « dernière version » n’est promue en exigence. Revalider les éléments dynamiques avant toute sélection, estimation finale ou implémentation; un trou critique devra être démontré et recevoir l’autorisation de recherche applicable.

Les preuves de dépôts/tests amont déjà citées restent des observations publiques des mainteneurs, pas des essais répétés par R15 ni des preuves d’EM MLOps. Aucun clone, installation, scan, code produit, accès interne ou opération sur cible n’a eu lieu.

## 6. Décisions, questions et risques à garder ouverts

### Décisions

- DEC-056 autorise la synthèse documentaire et les contrôles locaux de traçabilité seulement; elle ne crée aucune exigence métier approuvée.
- Aucune décision d’architecture, d’outil, de provider, de budget, de seuil, de risque accepté, de rôle, de cible, de conformité ou d’implémentation n’est prise dans R15.

### Questions ouvertes

- Le registre conserve le statut individuel de Q-001–Q-071; R15 ne clôt ni ne réinterprète une question antérieure. Les questions déjà résolues le restent dans leur portée précise; celles encore ouvertes gardent leurs owners/gates.
- **Q-072** : autorité, version et méthode formelles pour approuver/gérer les changements de la baseline d’exigences R15; arbitrage des conflits et exceptions.
- **Q-073** : priorité relative des exigences candidates et trade-offs approuvés par le directeur/owners.

### Risques R15

- **RSK-081** : formulation candidate prise pour exigence approuvée ou obligation juridique.
- **RSK-082** : priorité déduite par l’auteur sans source/owner et utilisée comme décision métier.
- **RSK-083** : référence décorative, hors portée, non versionnée ou non reliée au critère présenté.
- **RSK-084** : contradiction, historique ou blocage fusionné/supprimé, ou décision imputée à une personne non habilitée.

Ces IDs sont détaillés dans les registres centraux [`questions`](../03_EXIGENCES_ET_DECISIONS/REGISTRE_QUESTIONS_OUVERTES.md) et [`risques`](../03_EXIGENCES_ET_DECISIONS/REGISTRE_RISQUES.md).

## 7. Critères de sortie R15

R15 peut être remise **pour revue documentaire**, non comme baseline approuvée, lorsque :

1. chaque exigence candidate a un ID de synthèse, une source/besoin, priorité justifiée ou à confirmer, formulation vérifiable, critère observable, risque, test R14 ou blocage explicite;
2. la trace des tests conserve exactement le statut R14 et les limites, sans transformer un test bloqué/non exécuté en succès;
3. la colonne approbation distingue instruction utilisateur, recommandation, revue attendue, décision réservée et approbation formelle; aucune approbation manquante n’est inférée;
4. les écarts apparents ont une explication documentaire ou restent explicitement ouverts;
5. aucune source ou valeur externe instable n’est présentée sans sa date, version et limite;
6. QA de documents, IDs, liens locaux, citations et cohérence de la matrice passe.

**Gate restant :** validation formelle de la baseline par le directeur/owners; réponse à Q-072/Q-073; résolution ou attribution des critères, seuils, données, sécurité, environnement, rôle, risque et recette réservés. R15 ne vaut ni cahier des charges final R16, ni GO d’implémentation.

## 8. QA documentaire R15 — preuve et limites

Contrôle statique, local et non destructif sur les documents Markdown; aucun contenu produit, dataset, artefact R5 non-Markdown, code produit, service, cible ou lien externe n’a été exécuté/récupéré.

- **103 fichiers Markdown** parcourus; **512 destinations locales**, **0 cible manquante**.
- **26 destinations externes/ancres** non retestées.
- **205 blocs de tableaux** contrôlés, **0 incohérence de largeur**.
- Séquences continues et sans doublon : **SRC-001–206, DEC-001–056, Q-001–073, RSK-001–088 et BPL-001–117**.
- Les deux livrables R15 contiennent **25 exigences** séquentielles, à 7 champs renseignés par ligne; **0 citation R15 non enregistrée** dans les registres contrôlés.
- La matrice contient **63 références cas/statut**; les **30 cas produit R14 et DOC-001** sont tous reliés et leurs statuts correspondent exactement à la matrice R14 : 24 `BLOCKED`, 3 `NOT RUN`, 2 `REVIEW REQUIRED`, 1 `NOT APPLICABLE`; DOC-001 reste l’unique `PASS`, borné à la QA documentaire R14.
- Les empreintes des ressources Markdown du manifeste ont été synchronisées et vérifiées : **102 fichiers Markdown**, **0 mismatch**; le manifeste lui-même est exclu de sa propre empreinte.

Cette QA démontre uniquement cohérence/traçabilité documentaire selon les contrôles décrits. Elle ne valide ni le besoin, les exigences, les sources externes, le produit, les droits, la sécurité, l’accessibilité, l’exploitation ou une approbation formelle.
