# R16 — Cahier des charges et recommandation documentaire

**Version :** 1.1  
**Date :** 28 octobre 2026  
**Statut du dossier :** `PRÊT SOUS RÉSERVE` — prêt pour revue, non approuvé et non prêt à implémenter.  
**Autorité d’approbation :** directeur d’EM Consulting Benin uniquement; aucune approbation du directeur n’est enregistrée.  
**Portée :** cahier des charges conceptuel avec recommandation MVP et comparaisons pondérées; aucune implémentation, adoption, décision formelle d’architecture ou autorisation d’action produit.  
**Autorisation documentaire :** DEC-057 / SRC-207, étendue aux recommandations/scorings documentaires par SRC-217 / DEC-058.  
**Traçabilité :** R15 BPL-116–117; matrice de cohérence R16 BPL-124.

> **Lecture impérative.** Ce dossier formule maintenant une recommandation principale, un repli et des conditions d’évolution afin d’éviter une liste de choix indéfiniment ouverte. `RECOMMENDED`, `CONDITIONAL` et `REQUIRES_BUSINESS_VALIDATION` décrivent des propositions, jamais une adoption. Les 25 IDs `R15-REQ-001` à `R15-REQ-025` restent candidats en attente d’approbation du directeur/owners. La revue ou la réception par l’utilisateur ne remplace pas cette approbation.

## 1. Résumé exécutif

Les phases R1–R15 cadrent **EM MLOps Deploy** comme une initiative documentaire visant à étudier la gestion du cycle de vie de modèles ML, dans un contexte de cybersécurité encore hypothétique. Le problème métier, le processus actuel, les utilisateurs, la valeur, l’audience, les ressources et les droits ne sont pas confirmés. La formulation de travail est donc une hypothèse : l’organisation pourrait avoir besoin de relier de façon gouvernée données, code, configuration, exécution, évaluation, artefact, revue humaine et action contrôlée; ce besoin doit être confirmé par un owner.

**Recommandation MVP R16 (non approuvée) :** un vertical slice local-first, mono-scope, une tâche et un candidat modèle; topologie modulaire simple avec un runner de tâche isolé; manifeste versionné comme format de provenance; revue humaine explicite; démonstration d’inférence **batch/CLI locale, isolée et non-production**, sans listener réseau ni exposition publique. C1/UCI est le candidat technique conditionnel, sous droits/finalité/autorisation propres au nouvel usage; C0 synthétique sert aux fixtures et au repli de workflow, pas à une revendication de qualité ML. Si le target ou l’autorisation manque, rester en simulation et déclarer que l’objectif de démonstration réelle n’est pas satisfait.

Les comparaisons pondérées recommandent ce périmètre M1 à **77/100**, une topologie noyau modulaire + runner isolé à **89/100**, manifeste-first à **82/100**, C1 conditionnel à **76/100** (C0 : 74/100), batch local à **79/100** et CLI + rapport pour la revue humaine à **84/100** (UI locale : 66; UI web : 58). Ces notes sont des jugements de comparaison au regard des preuves actuelles, non des benchmarks ou approbations; critères, poids, sources, sensibilité et alternatives sont dans [`R16_DECISIONS_ET_PORTES.md`](R16_DECISIONS_ET_PORTES.md).

Le fallback crédible est une simulation C0 sans modèle/target réel si une autorisation, une ressource ou un artefact manque; elle ne vaut pas réussite du critère de déploiement réel. Une interface/API de service, MLflow, DVC, BentoML, KServe, Kubernetes, un fournisseur ou un stockage restent conditionnels selon les déclencheurs documentés. Aucun composant, version, fournisseur, environnement ou usage n’est adopté.

R16 a revalidé publiquement et en lecture seule des sources critiques déjà citées; ce n’est pas un audit exhaustif ni un inventaire EM. Voir [`R16_REGISTRE_REVALIDATION_SOURCES.md`](R16_REGISTRE_REVALIDATION_SOURCES.md). Aucun nouveau dépôt n’a été ajouté; les cinq comparateurs R10 restent inchangés. Aucun code, test produit, service, transfert ou déploiement n’est réalisé/autorisé par ce dossier.

**Conclusion de préparation :** `PRÊT SOUS RÉSERVE`. Le paquet est cohérent pour une revue décisionnelle, mais les réserves substantielles empêchent de le traiter comme une baseline produit approuvée ou un GO d’implémentation.

## 2. Document de référence, statut et gouvernance de preuve

### 2.1 Statut documentaire

- `PRÊT À SOUMETTRE` — paquet documentaire cohérent, sans défaut matériel connu empêchant une revue; ne constitue toujours ni approbation ni autorisation d’action.
- `PRÊT SOUS RÉSERVE` — paquet cohérent pour revue, avec décisions, gates ou inconnues matérielles qui empêchent une baseline approuvée ou une mise en œuvre; statut retenu pour R16.
- `NON PRÊT` — défaut documentaire, de cohérence ou de preuve empêchant une revue éclairée.

Ces valeurs qualifient la **préparation documentaire** seulement. Elles ne sont pas les statuts des cas gouvernés R14 et ne prouvent aucun résultat produit. Un verdict de revue favorable ne vaut ni décision du directeur ni autorisation d’implémenter. Le libellé historique anglais `READY WITH RESERVATIONS` est conservé uniquement dans l’historique antérieur; la présentation courante emploie `PRÊT SOUS RÉSERVE`.

### 2.2 Classes de preuve employées

| Marqueur | Sens dans R16 |
|---|---|
| `INFORMATION FOURNIE` | Élément de cadrage utilisateur/prompts, non vérifié indépendamment. |
| `OBSERVATION PUBLIQUE` | Page/source publique directement consultée à la date notée; portée limitée au contenu observé. |
| `FAIT VÉRIFIÉ` | Élément établi par une preuve identifiée, limité à ce qu’elle démontre. |
| `HYPOTHÈSE` | Interprétation de travail à confirmer; aucune propriété organisationnelle n’en découle. |
| `RECOMMENDED` | Option recommandée par l’analyse documentaire; non adoptée. |
| `CONDITIONAL` / `REQUIRES_BUSINESS_VALIDATION` | Recommandation suspendue à un gate ou à un arbitrage d’autorité. |
| `INCONNU` / `NON VÉRIFIÉ` | Aucune preuve suffisante ou aucun fait interne consulté. |
| `DÉCISION RÉSERVÉE` | Décision à prendre par le directeur ou un owner habilité, non par l’auteur du dossier. |
| `NON AUTORISÉ` | Action exclue tant qu’une autorisation distincte n’en définit pas la portée. |

Les notes pondérées des matrices sont une **méthode de comparaison analytique** autorisée par SRC-217; elles ne sont ni des probabilités, ni des mesures de risque, ni des tests ou preuves de résultat.

### 2.3 Statuts d’essai et modes

Les statuts des cas R14 sont conservés exactement dans la matrice R16 : `PASS`, `FAIL`, `BLOCKED`, `NOT RUN`, `REVIEW REQUIRED`, `NOT APPLICABLE`, `PARTIAL`, `INCONCLUSIVE`. Ils ne sont jamais combinés ni remplacés par les statuts de revue documentaire. `SIMULATION`, `RÉEL NON-PRODUCTION` et `PRODUCTION` sont des modes, non des statuts. `NOT RUN` n’est pas un succès; une absence de résultat n’est pas une valeur zéro.

## 3. Contexte et formulation du besoin

### 3.1 Éléments de cadrage fournis

Le prompt maître décrit une plateforme MLOps orientée cycle de vie de modèles de cybersécurité, l’intérêt d’industrialiser ce cycle, une démonstration simulée et éventuellement réelle contrôlée, et l’étude de l’entraînement. Les modèles, données, environnements, comptes, ressources, budgets, audiences et processus réels y sont explicitement inconnus. Ce sont des informations fournies, pas un état de l’entreprise.

R3 propose O-01 à O-05 et C1/C0. L’utilisateur a validé C1 comme candidat principal, C0 synthétique comme repli et une stratégie hybride **pour le cadrage documentaire** (DEC-018/021); ce n’est pas une exigence métier ou une autorisation d’usage. À la suite de SRC-217, R16 recommande un MVP avec C1 conditionnel et C0 comme fixture/repli de workflow, tout en maintenant tous les gates. R5 reste `RAW_CODE_ONLY`; `result=-1/1` demeure opaque. Aucun autre artefact R5 non-Markdown n’est consulté, interprété, hashé ou parsé.

### 3.2 Problème à confirmer

**Énoncé de travail — HYPOTHÈSE, non fait :** si l’organisation doit gérer des modèles au-delà d’expériences isolées, elle pourrait avoir besoin de conserver et examiner les références, la provenance, les évaluations et les décisions, puis de distinguer une simulation d’une exécution réelle contrôlée. Le possible déficit de traçabilité ou de gouvernance n’a pas été observé dans un processus interne.

Le dossier ne démontre ni qu’un processus actuel est inefficace, ni qu’un utilisateur identifié demande une plateforme dédiée, ni qu’un client est visé. La valeur/délai, le coût d’erreur et les capacités opérationnelles sont inconnus. **Gate préalable :** un propriétaire métier confirme le problème, le bénéficiaire, la fréquence et le résultat attendu. À défaut, la recommandation est à recadrer ou à abandonner; une architecture cohérente ne prouve pas un besoin.

### 3.3 Objectifs candidats

Les objectifs O-01–O-05 sont repris de R3 sans les élever au rang d’exigences approuvées. Aucun indicateur ni seuil n’est calculé dans R16.

| Objectif candidat | Interprétation documentaire | Mesure future envisageable — propriétaire et cible inconnus |
|---|---|---|
| O-01 — traçabilité de bout en bout | Relier références d’entrée, code/configuration/environnement, run, évaluation, artefact et décision. | Complétude d’un dossier de preuve défini et approuvé. |
| O-02 — répétition contrôlée | Pouvoir expliquer les versions et écarts d’une répétition autorisée. | Rejouabilité sur un périmètre/une tolérance préalablement acceptés; aucun rerun autorisé par R16. |
| O-03 — évaluation lisible | Présenter méthode, supports, métriques et limites distinctement du statut de promotion. | Mesures par classe uniquement après autorisation, mapping primaire et protocole validé; aucune sémantique `result` n’est inférée. |
| O-04 — séparation évaluation/promotion | Exiger une décision humaine distincte, liée à une version et un usage précis, avant toute promotion réelle. | Revue des transitions et preuves dans un environnement qui serait autorisé ultérieurement. |
| O-05 — valeur temporelle | Mesurer une valeur opérationnelle seulement par comparaison à une baseline appropriée. | Durée de cycle définie par un owner et mesurée sur des périmètres comparables; baseline actuelle `UNKNOWN`. |

## 4. Vision produit candidate et limites

### 4.1 Recommandation de périmètre MVP à arbitrer

**MVP recommandé (`RECOMMENDED / CONDITIONAL`) :** un parcours vertical pour un scope interne à confirmer, une tâche, un candidat modèle et un run à la fois; collecte de références versionnées sans importer les payloads par défaut; manifeste-first; runner local isolé; décision humaine liée à la version exacte; exécution de démonstration batch/CLI locale et non-production seulement si les données, l’artefact, le target, l’opérateur, les droits et l’autorisation sont confirmés. Pour la revue humaine, la modalité par défaut proposée est CLI locale + rapport lisible (84/100); une UI locale minimale (66/100) n’est envisagée que si reviewers/tâches réels la justifient. Aucune UI web interne n’est dans le MVP par défaut.

Le modèle de détection et l’API réseau ne sont pas des objectifs du MVP. Le mode batch n’est pas un endpoint permanent. Un chemin API local privé n’est qu’une option si l’usage synchrone est confirmé, après revue de dépendances, identité, réseau, health-check et rollback. Les scores d’interface sont des jugements documentaires; ils ne prouvent ni préférence utilisateur ni accessibilité. La recommandation ne crée aucune permission.

### 4.2 Périmètre couvert par la spécification

- consolidation des 25 exigences candidates R15 et de leur traçabilité;
- scénarios d’usage documentaires, modèle logique, contrat conceptuel et architecture candidate neutre;
- règles de statut/mode, provenance, autorisation, séparation des rôles, erreur, absence et mesure;
- étapes et décisions à clarifier avant toute conception exécutable;
- revalidation read-only ciblée des sources publiques critiques déjà citées;
- exigences de revue, recette, preuve, exploitation et sécurité formulées comme gates futurs conditionnels.

### 4.3 Hors périmètre et interdictions maintenues

R16 ne réalise ni n’autorise :

- code produit, prototype fonctionnel, API, UI, service, endpoint, base ou intégration;
- test, entraînement, benchmark, simulation, démonstration, scan, SBOM, test utilisateur, pentest, test de charge, backup/restore ou accès à une cible;
- dépôt/clonage/installation d’un outil, recherche de nouveau dépôt, sélection/adoption d’un composant, ou accès privé/interne;
- consultation ou réanalyse des artefacts R5 non-Markdown; transfert/traitement de données supplémentaires;
- compte, fournisseur, région, budget, devis, achat, domaine, DNS, certificat, réseau, exposition ou infrastructure-as-code;
- publication, commit/push, transmission au directeur non attestée, ou acceptation de risque.

R10 reste une comparaison documentaire bornée des seuls cinq comparateurs MLflow, DVC, FastAPI, BentoML et KServe. Elle n’autorise pas adoption, SBOM, scan ou mise en œuvre.

### 4.4 Parcours MVP recommandé — chaque étape reste conditionnelle

1. **Confirmer besoin et scope.** Le owner métier valide tâche, audience, résultat attendu et limite de démonstration; sans cela, ne pas démarrer une baseline.
2. **Référencer les entrées autorisées.** Enregistrer l’identifiant/version exacts, la provenance et les droits de la donnée, du code, de la configuration et de l’environnement; le dossier reste `BLOCKED` si une permission manque.
3. **Préflight.** Vérifier autorité, finalité, mode, cible, opérateur, limites et preuve attendue avant tout travail. C0 synthétique peut servir à des fixtures autorisées; C1 ne peut être réutilisé pour le nouveau MVP qu’après autorisation distincte.
4. **Exécuter un run borné.** Un runner local isolé traite une seule tâche après autorisation; chaque état/date/mesure est observé, pas simulé. `RAW_CODE_ONLY` demeure obligatoire si mapping inconnu; aucun claim de classe métier.
5. **Évaluer et relier un artefact.** Méthode, supports, limites, références de code/configuration/environnement et artefact exact sont consignés dans le manifeste; les JSON R5 existants ne sont pas un modèle prêt à servir.
6. **Revue et décision.** Un reviewer/approver habilité examine le dossier exact. Le score technique ne peut pas approuver ou promouvoir automatiquement.
7. **Intention puis exécution batch locale.** Une intention documentée ne lance rien. Après autorisation indépendante, l’opérateur peut effectuer une exécution batch sur cible non-production isolée, sans listener public; cible et owner sont aujourd’hui inconnus.
8. **Vérifier, arrêter et rendre compte.** Consigner l’issue réelle, erreurs, preuve, limites et état d’arrêt; un retour à l’artefact précédent suit un runbook approuvé. Tout exercice de rollback est `NOT RUN` tant qu’il n’est pas autorisé et réalisé.
9. **Repli si une porte manque.** Rester `BLOCKED` ou faire seulement une simulation C0 autorisée. Le repli n’est pas une démonstration réelle, une recette produit ou une preuve de qualité.

## 5. Parties prenantes et fonctions candidates

Aucun nom, rôle réellement exercé, mandat, disponibilité, séparation des tâches, équipe, opérateur, approbateur ou utilisateur n’a été confirmé. Les capacités ci-dessous sont des hypothèses fonctionnelles reprises de R12/R13.

| Capacité candidate | Contribution possible | Confirmation / autorité |
|---|---|---|
| `Reader` | Lire un dossier d’état et les références autorisées. | Non confirmée; aucun utilisateur ou scope. |
| `Submitter` | Préparer une demande ou une référence de ressource. | Non confirmée; aucun droit réel. |
| `Reviewer` | Examiner les preuves et signaler une lacune. | Non confirmé; indépendance et accès inconnus. |
| `Approver` | Enregistrer une décision liée à une version/usage déterminés. | Non confirmé; l’autorité réelle doit être prouvée. |
| `Operator` | Suivre un travail ou intervenir selon un runbook autorisé. | Non confirmé; aucune capacité d’exploitation établie. |
| `Administrator` / identité de service | Administrer des paramètres ou effectuer un traitement limité si retenu. | Non confirmé; aucun compte, IdP, service ou privilège. |
| Directeur | Seul approbateur final du dossier selon la demande utilisateur. | Autorité de décision explicitement réservée; aucune décision communiquée. |
| Data owner, sécurité, finance, juridique, IT, UX/accessibilité | Avis et approbations relevant de leurs domaines. | Individus et délégations à nommer; l’existence de chaque fonction n’est pas postulée. |

## 6. Scénarios d’usage candidats

Les IDs `UC-01` à `UC-06` sont des repères locaux de scénario, pas des exigences métier. Aucun n’a été observé ou testé avec un utilisateur.

| ID / scénario | Acteur candidat | Chemin principal conceptuel | Arrêt / garde-fou |
|---|---|---|---|
| UC-01 — consulter un dossier de cycle | Reader | Lire le mode, l’état, la version, les références visibles, la date mesurée et les limites. | Une ressource absente ou non visible ne permet aucune conclusion hors scope; pas de données brutes implicites. |
| UC-02 — préparer une demande d’entraînement/évaluation | Submitter | Référencer les entrées exactes, code, configuration, environnement, mode et autorisation. | Droits, mapping, protocole, version ou autorisation manquants → `BLOCKED`; R5 reste opaque. |
| UC-03 — examiner une exécution et sa preuve | Reader / Operator | Lire le reçu, le statut d’exécution, l’évaluation, les supports, la référence d’artefact et les erreurs sûres. | Une simulation n’est pas un run réel; `SUCCEEDED` technique n’est pas validation qualité ou approbation. |
| UC-04 — examiner et décider | Reviewer / Approver | Examiner un objet/version exacte, les preuves et le scope; demander une correction, refuser ou décider si l’autorité est établie. | Aucun rôle ou résultat de modèle ne peut approuver à lui seul; décision absente = pas de promotion. |
| UC-05 — préparer une intention de déploiement | Submitter / Operator | Documenter version, cible candidate, environnement, owner, durée, arrêt/rollback et préconditions. | L’intention n’exécute rien; cible/owner inconnus; production non approuvée. |
| UC-06 — suivre un signal et répondre | Operator | Examiner la source, fraîcheur, support et fenêtre d’un signal, puis appliquer seulement une action prévue par un runbook approuvé. | Aucun signal/source/owner/runbook confirmé; absence de signal ≠ état sain; aucune action automatique proposée. |

### Parcours traversant recommandé — proposition documentaire, non exécutée

| Étape | Résultat observable attendu après une approbation future | Blocage / distinction obligatoire |
|---|---|---|
| 1. Demande | Références exactes aux sources, code, configuration, environnement, finalité et autorisation. | Droit, mapping, owner ou permission absent → `BLOCKED`; ne pas lire/importer le contenu par défaut. |
| 2. Préflight | État et mode explicités; limites d’exécution, données et cible. | Pas d’owner/cible/autorisation → aucun run, pas de pseudo-reçu de succès. |
| 3. Exécution | Run local batch isolé, avec début/fin réellement observés et référence corrélable. | Seule une exécution nouvelle et expressément autorisée peut avoir lieu; aucun run produit R16. |
| 4. Évaluation | Méthode, support, mesures observées et limites reliés au même run. | `result=-1/1` reste code brut; aucune métrique métier sans mapping/oracle autorisé. |
| 5. Candidat et revue | Référence exacte d’artefact et décision humaine associée au scope/version. | Un score ou hash n’est pas une décision; une décision absente empêche la promotion. |
| 6. Intention et action | Intention séparée; exécution batch non-production seulement après un mandat dédié. | Pas d’endpoint public/production; un batch local ne prouve pas un service en ligne. |
| 7. Vérification et retour | Statut final, preuve, runbook d’arrêt/retour et responsabilité documentés. | Pas de rollback déclaré testé sans exercice autorisé; simulation reste simulée. |

Le diagramme métier détaillé et les opérations logiques se trouvent dans les documents associés. Aucune étape du parcours n’a été exécutée dans R16.

## 7. Exigences candidates de la baseline R15

Les intitulés sont abrégés pour la lecture; le texte observable complet et les sources restent dans [`R15_MATRICE_TRACABILITE.md`](../10_SYNTHESE_ET_TRACABILITE/R15_MATRICE_TRACABILITE.md). L’état d’approbation des 25 lignes est **non approuvé / à examiner**.

| ID R15 conservé | Domaine candidat | Résumé de l’oracle à confirmer |
|---|---|---|
| R15-REQ-001 | Gouvernance/traçabilité | Chaque exigence a source, priorité, critère, risque, test/statut, owner et autorité; lacunes expliquées. |
| R15-REQ-002 | Besoin/valeur | Problème, bénéficiaires, baseline et méthode de succès définis par owner. |
| R15-REQ-003 | Données/droits | Provenance, finalité, droits, sensibilité, juridiction, destination et conservation autorisés avant traitement. |
| R15-REQ-004 | Portée C1/C0/R5 | C1/C0 restent des cadres; `RAW_CODE_ONLY`; `result=-1/1` opaque; aucune extension implicite. |
| R15-REQ-005 | Évaluation ML | Protocole, mapping permis, split et contrôles de fuite approuvés avant toute exécution. |
| R15-REQ-006 | Métriques/recette | Métriques, supports, baseline, seuils, coûts d’erreur et signataire choisis. |
| R15-REQ-007 | Provenance bout en bout | Références exactes de données, code, config, environnement, run, évaluation, artefact et décision reliées. |
| R15-REQ-008 | Reproductibilité | Répétition autorisée, versions exactes, méthode et tolérance documentées; pas de rerun implicite. |
| R15-REQ-009 | Rôles/transitions | Transitions sensibles autorisées et décision humaine distincte d’un résultat de test. |
| R15-REQ-010 | Modes de preuve | Documentation, simulation, réel non-production et production séparés; preuve liée au mode et à l’autorisation. |
| R15-REQ-011 | Contrat API conditionnel | Si une API est choisie, contrat versionné et autorisé; aucune route supposée active. |
| R15-REQ-012 | Authentification/autorisation | Identités, permissions, scope et séparation des tâches approuvés avant accès. |
| R15-REQ-013 | États/télémétrie | Zéro mesuré, absent, inconnu, périmé, erreur, estimé, simulé et faible support distingués. |
| R15-REQ-014 | Mandat de sécurité | Toute vérification technique est bornée par une autorisation distincte. |
| R15-REQ-015 | Supply chain | Tout inventaire futur est lié à package, version, runtime, artefact, provenance et reviewer. |
| R15-REQ-016 | Exploitation/rollback | Santé, incidents, arrêt et rollback attribués à un owner et une preuve post-action. |
| R15-REQ-017 | Sauvegarde/restauration | Données, owner, destination, rétention, objectifs et autorisation de restore définis. |
| R15-REQ-018 | UX/accessibilité | Juridiction, cible, critères et méthode validés si une UI est approuvée; pas de claim actuel. |
| R15-REQ-019 | Parcours utilisateurs | Rôles, tâches et parcours critiques approuvés; toute recherche utilisateur a son propre protocole. |
| R15-REQ-020 | Preuves | Chaque preuve future est liée au critère, mode, autorisation, version, owner, statut et conservation approuvée. |
| R15-REQ-021 | Acceptation finale | Recette signée par autorité habilitée; aucun état bloqué ou simulé masqué en succès. |
| R15-REQ-022 | Infrastructure/coûts | Provider, région, charge, dépenses, support, responsabilités et budget vérifiés avant engagement. |
| R15-REQ-023 | Fraîcheur des sources | Claims dynamiques revalidés pour la décision réelle; source, date, version et limites présentes. |
| R15-REQ-024 | Gestion de baseline | Approbation/changement versionnés, auteur et autorité; contradictions laissées ouvertes. |
| R15-REQ-025 | Limites/autorisation | Aucune action exclue n’est inférée de R16; toute nouvelle action exige mandat dédié. |

### 7.1 Application proposée au MVP (sans créer de nouvelles exigences)

| R15 existantes | Décision MVP proposée | Critère candidat observable | État actuel |
|---|---|---|---|
| R15-REQ-003–006 | Gates de données et protocole avant tout run. | Aucune exécution/claim métier si droits, finalité, mapping ou oracle nécessaire manquent; état `BLOCKED` expliqué. | Non approuvées; droits/mapping inconnus. |
| R15-REQ-007/008/020 | Manifeste versionné reliant toutes les références nécessaires. | 100 % des runs acceptés ont les références exactes et la preuve attendue; sinon le run n’est pas accepté. | Cible structurelle recommandée; non mesurée. |
| R15-REQ-009/012/024 | Décision humaine explicite, rôle et version vérifiés. | 0 transition sensible sans autorité, scope et version vérifiés. | Aucun owner/IdP/mandat confirmé. |
| R15-REQ-010/013 | Mode et états exacts; non-exécution/absence/erreur distinctes. | `SIMULATED`, `NOT RUN`, `BLOCKED`, zéro mesuré et résultat réel ne sont jamais confondus. | À tester seulement après autorisation; R14 non exécutée. |
| R15-REQ-016/022 | Exécution batch locale, arrêt/retour et ressources. | Une preuve complète associe cible, owner, opérateur, résultat observé, coûts/ressources et runbook. | Cible/owner/ressources inconnus. |
| R15-REQ-021/025 | Recette et contrôle de portée. | Signataire habilité et preuve signée; aucune simulation ou action hors mandat assimilée à succès. | Aucun signataire/GO connu. |

Les 25 exigences R15 restent candidates; les cas/statuts R14 ne changent pas. Les critères `100 %`/`0` sont des invariants de conception recommandés, non des résultats déjà mesurés.

Aucune nouvelle ID d’exigence produit n’est créée dans R16. Toute évolution des critères ou priorités R15 doit être décidée par le directeur/owners et tracée comme changement formel.

## 8. Exigences non fonctionnelles et qualité — propositions de conception, sans nouvelle baseline

Les catégories ci-dessous organisent des préoccupations déjà reliées aux R15-REQ-001–025; elles ne créent pas de `NFR` approuvé ni de seuil chiffré.

| Préoccupation candidate | Attente de conception conditionnelle | État / oracle réservé |
|---|---|---|
| Sécurité et permissions | Refus par défaut, scope objet/action, identité fiable, permissions minimales, séparation revue/approbation. | IdP, roles, threat model réel, preuve et owner inconnus; aucun contrôle interne attesté. |
| Confidentialité/minimisation | Références plutôt que payloads; secrets et valeurs brutes absents des erreurs/journaux. | Classification, finalité, pays/flux, rétention et suppression à valider. |
| Traçabilité/intégrité | Versions immuables et chaîne de références; changement produit une nouvelle version. | Système, format, conservation, anti-altération et auditabilité à décider/tester. |
| Résilience | Erreur, retry, timeout, interruption et état inconnu explicités; aucune action non idempotente rejouée à l’aveugle. | SLA, RTO/RPO, budget de retries et capacité inconnus. |
| Performance/capacité | Mesures seulement sur une cible, un workload et un environnement nommés. | Charge, concurrence, latence, quota, ressources et SLO non fournis; aucun seuil inventé. |
| Observabilité | Source, fenêtre, dénominateur, fraîcheur et couverture affichés; `NO_DATA` distinct de zéro. | R8 est ouvert; aucun signal, stack, seuil ou canal confirmé. |
| Accessibilité | Concevoir avec une référence candidate WCAG 2.2, critères applicables et test manuel adapté si UI décidée. | Juridiction/niveau inconnus; aucune UI, revue utilisateur ou attestation. |
| Coût/exploitation | Calcul séparant consommation, travail humain, logs, stockage, support, backup, réseau et taxes. | Inventaire/budget/provider/owner inconnus; les tarifs publics sont non contractuels. |

## 9. Données, entraînement, évaluation et artefacts

- Aucune nouvelle donnée, ligne, label ou artefact n’est nécessaire à la présente spécification. Aucune permission d’accès/traitement n’est créée par les termes du modèle.
- R5 demeure `RAW_CODE_ONLY`; `result=-1/1` n’est pas interprété. Les deux fichiers R5 non-Markdown strictement exclus restent hors revue R16.
- Toute étude future doit obtenir, avant traitement, la provenance, le droit, la finalité, la classification, la destination, les restrictions et l’autorisation propres au fichier exact (R15-REQ-003/004).
- Une éventuelle exécution distinguerait entraînement, réglage, test, évaluation et préparation d’artefact; ses labels, métriques, supports, baseline et critères doivent être approuvés. Aucun score R5 n’est transformé en performance métier ou seuil de production.
- Un hash ou un manifeste de fichiers établit au plus une identité/version de représentation; cela ne prouve ni permission, sécurité, absence de malware, qualité, provenance juridique ou approbation.
- **Recommandation de données :** C1/UCI est le chemin technique principal uniquement après vérification des droits/finalité et autorisation pour le nouvel usage; C0 est le repli pour fixtures et simulation. La comparaison pondérée 76/100 vs 74/100 est sensible aux poids et n’attribue aucune classe au champ `result`.

## 10. Sécurité, gouvernance et contrôles candidats

Les risques R9 sont hypothétiques; aucun contrôle interne n’est attesté et aucun risque résiduel n’est accepté. Les exigences R15-REQ-003, 009, 012, 014, 015, 020, 021 et 025 servent de points de revue.

Un scénario futur ne devrait être étudié qu’après nomination d’un owner et d’une autorité, définition de cible/version/données, mode, fenêtre, actions, exclusions, seuil d’arrêt, incident et emplacement de preuve. La portée d’une revalidation documentaire publique ne permet pas d’inférer qu’un candidat est présent chez EM Consulting. R10 n’autorise pas de SBOM, scan ou adoption.

Le signal Starlette CVE-2026-48710 est listé par CISA KEV à la date de consultation; cela peut affecter la priorisation d’une **revue de versions si un lockfile autorisé existe ultérieurement**, mais ne prouve pas d’exposition EM. Voir SRC-209.

## 11. Architecture, API, interface et intégrations

### 11.1 Baseline technique recommandée, non sélectionnée

- **Topologie :** noyau modulaire simple + un runner de tâche isolé, local-first; 89/100 dans la comparaison documentaire. Pas de queue distribuée ou microservices au MVP sans besoin de concurrence, de séparation de confiance ou de scale confirmé.
- **Traçabilité :** manifeste de run versionné et lisible en premier choix (82/100), dans un emplacement que le propriétaire autorise; cela ne choisit pas un repo, une base, un filesystem ou un store. MLflow OSS + runner est le fallback crédible (78/100) si recherche collaborative/multi-run est confirmée et si backend, store, contrôle d’accès, backup et owner sont décidés. DVC reste conditionnel à un besoin Git-natif.
- **Exécution/déploiement :** batch/CLI local isolé non-production sans listener réseau (79/100), si cible/ressources/owner et permissions sont disponibles. Cela ne satisfait pas une exigence de serving interactif. Si une API est réellement requise, une mince façade locale privée (FastAPI) est une modalité de repli à examiner après revue de dépendances, identité, auth, health-check et rollback; elle n’est pas choisie.
- **Revue humaine :** CLI locale + rapport lisible par défaut (84/100), car aucun utilisateur/tâche UI n’est confirmé; UI locale légère (66/100) seulement si reviewers/tâches et owner sont validés. Une UI web interne (58/100) est différée faute de besoin/réseau/identité. Aucun frontend ou service n’est sélectionné.
- **Évolution :** MLflow si besoin de collaboration/registry; DVC si besoin Git-natif confirmé; Kubernetes/KServe distribué seulement si cluster, Gateway API, capacité/owner et versions de sécurité sont prouvés; tout service cloud exige une nouvelle due diligence R11.

Les scores, critères, arbitrages, sources et alternatives sont dans [`R16_DECISIONS_ET_PORTES.md`](R16_DECISIONS_ET_PORTES.md). L’architecture, le transport, l’API, la base, le stockage, l’identité, le fournisseur, la région, l’intégration et les versions restent non sélectionnés/non approuvés. Aucun ADR n’est créé en l’absence de décision réelle.

### 11.2 Spécifications conceptuelles associées

- [`R16_SPECIFICATION_API_CONCEPTUELLE.md`](R16_SPECIFICATION_API_CONCEPTUELLE.md) — opérations logiques, schémas abstraits, autorisation et erreurs; aucune route, méthode, protocole, OpenAPI ou payload JSON.
- [`R16_SPECIFICATION_UX_UI.md`](R16_SPECIFICATION_UX_UI.md) — tâches candidates; CLI + rapport recommandé par défaut, UI locale conditionnelle (scores comparatifs); aucun rôle/parcours confirmé, aucune UI/session utilisateur.
- [`R16_ARCHITECTURE_BACKEND.md`](R16_ARCHITECTURE_BACKEND.md) — frontières, composants, alternatives pondérées; aucune stack, cloud, store, IdP ou architecture finale.
- [`R16_MODELE_DOMAINE.md`](R16_MODELE_DOMAINE.md) — entités, relations, invariants et diagrammes; aucune base, schéma physique ni enum adoptée.

Un nom de composant ou d’adaptateur ne signifie ni système connu ni connexion active. R10 reste bornée aux cinq comparateurs et n’autorise ni adoption ni scan.

## 12. Environnement, coûts, accessibilité juridique et responsabilités

R11 reste un benchmark illustratif et un inventaire vierge. La revalidation SRC-213–216 confirme uniquement des pages publiques/prix unitaires à la date indiquée; elle ne crée pas de devis ou de TCO.

La recommandation `local-first` concerne un **mode de démonstration technique**, pas une machine existante ni un hébergement approuvé. Elle reste conditionnelle à la vérification autorisée des ressources, de l’owner, de la confidentialité et du coût de travail/électricité. Aucun provider, région, compte, budget, domaine, SLA ou TCO n’est choisi. Si les ressources locales ne sont pas disponibles, le repli synthétique est simulé et ne valide pas l’objectif de déploiement réel.

| Sujet | Évidence/limite au 28-10-2026 | Décision réservée |
|---|---|---|
| Azure Container Apps Johannesburg | Tarifs publics `southafricanorth` pour calcul actif: 0,000024 USD/vCPU-s, 0,000003 USD/GiB-s et 0,40 USD/million de requêtes standard; exemples/brackets de R11 restent partiels. | Aucun provider, compte, profil, quota ou fonction ACA choisi; recalculer avant décision. |
| Google Cloud Run Johannesburg | La classification de prix/tier reste contradictoire entre Pricing et Locations; pas de prix régional retenu. | Ne pas substituer Iowa; revalider via calculateur/catalogue officiel au besoin. |
| AWS EC2 Cape Town | La page appelée avec `af-south-1` a rendu le prix Ohio; aucun SKU tarifaire Cape Town vérifié. | Aucun prix EC2 régional intégré, compte ou service choisi. |
| DNS, support, certificats et sauvegardes | Prix publics partiels et conditions service-spécifiques; les pages backup dynamiques n’établissent pas un devis régional. | Domaine, DNS, SLA, support, backup, RPO/RTO, owner et coût total inconnus. |
| Électricité SBEE | Tarif professionnel BT observé sur page publique; catégorie/contrat/site et coût réel non confirmés. | Ne pas le traiter comme coût d’un workload cloud ou comme facture du projet. |
| Accessibilité/légal | WCAG 2.2 reste candidate; aucune analyse juridique locale ou de conformité n’a été menée. | Juridiction, obligation, niveau et reviewer à déterminer. |

RACI, support applicatif, couverture, opérateur, maintenance, sauvegarde, réponse incident, coût et responsabilité sont à attribuer; aucun owner ou SLA n’est connu. `UNKNOWN` n’est jamais zéro.

## 13. Tests, démonstration et recette

R14 est la source de référence pour les statuts de cas et les preuves. Aucun test produit n’est autorisé ou exécuté par R16. Aucun test R14 ne devient `PASS` par la production documentaire. Les statuts restent dans [`R16_MATRICE_TRACEABILITE.md`](R16_MATRICE_TRACEABILITE.md).

### 13.1 Critères candidats de sortie du MVP

Ils réutilisent les IDs existants; ce ne sont pas des exigences approuvées ou de nouveaux tests exécutés.

| Référence R15 | Critère d’acceptation proposé pour revue | Dépendance / statut |
|---|---|---|
| R15-REQ-003–006 | Le système bloque toute tâche si droits/finalité, mapping/protocole ou critères métier nécessaires ne sont pas autorisés; aucune classe ou mesure métier inférée. | Data owner, source primaire, permission et oracle requis. |
| R15-REQ-007/008/020 | 100 % des runs acceptés pointent vers les versions exactes des entrées, code, configuration, environnement, méthode, résultats et preuve. | Cible structurelle recommandée; store/owner/conservation à choisir. |
| R15-REQ-009/012/024 | 0 transition sensible sans identité/autorité, scope, version et décision vérifiés; absence d’approbation = blocage. | Rôles, IdP, délégation non confirmés. |
| R15-REQ-010/013 | Simulation, réel non-production, production, `NO_DATA`, inconnu, zéro mesuré, erreur et `NOT RUN` ont des représentations distinctes. | Conception future; à vérifier dans une cible autorisée. |
| R15-REQ-016/022 | Une exécution batch locale autorisée a owner, opérateur, cible, ressources/coût, preuve d’état, arrêt et procédure de retour définis. | Aucun target/owner/charge/backup actuel; rollback test non exécuté. |
| R15-REQ-021/025 | Recette signée par l’autorité habilitée; aucune simulation, couverture ou action hors scope présentée comme réussite. | Aucun signataire, baseline ou mandat approuvé. |

**Succès MVP recommandé :** une chaîne complète et vérifiable sur une cible batch non-production réelle autorisée, plus absence de transition non autorisée. Une simulation seule est un prérequis de workflow ou un repli, non l’acceptation du chemin réel. Aucun SLA, temps de réponse, accuracy, seuil, charge ou taux d’erreur n’est inventé; owner et méthode doivent les fixer avant test.

### 13.2 Garde avant toute phase future

1. R15 baseline/décisions, owners, critères, données/droits, version d’artefact et cible explicitement approuvés.
2. Nouvelle autorisation écrite propre au test/démonstration, précisant environnement, opérateur, action, données, limites, fenêtres, preuve et arrêt.
3. Mode indiqué pour chaque étape; simulation synthétique distincte de réel non-production; production exclue sauf mandat ultérieur distinct.
4. Preuves classifiées/minimisées, conservées selon policy et revues par l’autorité; recette signée par la personne habilitée.
5. Cas `BLOCKED`, `NOT RUN`, `REVIEW REQUIRED`, simulés ou sans preuve ne sont jamais présentés comme succès.

## 14. Risques et décisions à prendre

| Risque | Conséquence possible | État / traitement de revue |
|---|---|---|
| Candidat pris pour baseline | Fonctionnalités/concepts imposés sans besoin ni autorité. | RSK-081/082/088; garder les 25 R15 candidats jusqu’à décision datée. |
| Cas ou mapping inféré | Résultats ML trompeurs, mauvaise décision métier ou usage non autorisé. | RSK-084/087; C1/C0 restent cadrages candidats et R16 recommande C1 seulement sous gate; R5 `RAW_CODE_ONLY`. |
| Score pris pour vérité ou approbation | Notes subjectives lues comme benchmark, seuil ou décision adoptée. | RSK-082/090; afficher poids/formule/sensibilité; décision du directeur/owners requise (Q-075). |
| Rôle ou contrôle supposé | Accès/décision non mandatés. | RSK-088/085; nommer les owners et prouver la délégation. |
| Sources/prix/advisories mal lus | Décision technique/financière ancrée sur un snapshot incomplet. | Revalidation ciblée SRC-208–216; revalider encore juste avant tout choix. |
| Gate absent assimilé à autorisation | Test, scan, exposition ou déploiement non autorisé. | RSK-085/089; DEC-057 n’autorise que ce travail documentaire. |
| Simulation affichée comme réel | Faux résultat de qualité ou déploiement. | RSK-086; statuts/modes séparés selon R14. |

Les décisions attendues, comparaisons pondérées et preuves d’approbation sont dans [`R16_DECISIONS_ET_PORTES.md`](R16_DECISIONS_ET_PORTES.md). Q-072–075 et RSK-089–090 restent ouvertes; aucune acceptation de risque n’est créée. Les scores peuvent être révisés par les owners avant toute adoption.

## 15. Conditions de revue et de clôture documentaire

Pour une décision éclairée, le directeur/owners devraient examiner le problème et sa valeur, les objectifs O-01–O-05, les 25 exigences R15 une par une, la recommandation MVP et ses scores/poids, C1/C0, la portée réelle batch vs service, les droits/labels, les acteurs, les critères/seuils, les risques, l’architecture/stockage non sélectionnés, le budget, la responsabilité d’exploitation, les coûts/sources datés et les statuts de test.

Le statut R16 `PRÊT SOUS RÉSERVE` signifie que le paquet documentaire peut être soumis à revue sous réserve; **il ne signifie pas** que le directeur a accepté les réserves, les notes, la solution ou le besoin. Une décision d’approbation, rejet ou renvoi pour corrections doit être consignée par le directeur avec portée, version, date et commentaires. Tout travail d’implémentation, test produit, sourcing, achat ou déploiement demeure suspendu jusqu’à décision et autorisation adaptées.

## 16. Documents liés

- [`R16_PRD_EM_MLOPS_DEPLOY.md`](R16_PRD_EM_MLOPS_DEPLOY.md)
- [`R16_SPECIFICATION_API_CONCEPTUELLE.md`](R16_SPECIFICATION_API_CONCEPTUELLE.md)
- [`R16_SPECIFICATION_UX_UI.md`](R16_SPECIFICATION_UX_UI.md)
- [`R16_ARCHITECTURE_BACKEND.md`](R16_ARCHITECTURE_BACKEND.md)
- [`R16_MODELE_DOMAINE.md`](R16_MODELE_DOMAINE.md)
- [`R16_MATRICE_TRACEABILITE.md`](R16_MATRICE_TRACEABILITE.md)
- [`R16_REGISTRE_REVALIDATION_SOURCES.md`](R16_REGISTRE_REVALIDATION_SOURCES.md)
- [`R16_DECISIONS_ET_PORTES.md`](R16_DECISIONS_ET_PORTES.md)
- [`R16_RAPPORT_QA_ET_AUDIT_PROMPT.md`](R16_RAPPORT_QA_ET_AUDIT_PROMPT.md)

**Aucun développement, test, publication, achat ou action produit ne démarre à la suite de ce cahier des charges.**