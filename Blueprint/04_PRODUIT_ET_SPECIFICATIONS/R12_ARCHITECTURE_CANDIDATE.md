# R12 — Architecture candidate (agnostique en technologie)

**État au :** 28 octobre 2026  
**Statut :** `IN PROGRESS — DOCUMENTATION ONLY / REVIEW REQUIRED`; remise pour revue, pas une architecture approuvée.  
**Autorisation :** DEC-052/SRC-199; portée neutre/générique confirmée par DEC-053/SRC-200.  
**Décisions prises :** aucune. **Composants, fournisseur, protocole, stockage, identité, région et environnement :** aucun choix.

> Ce document décrit une architecture logique candidate d’un produit MLOps générique. Il n’affirme pas qu’EM Consulting dispose de ces composants, processus, données ou rôles. Il ne définit pas d’architecture physique, de service, d’endpoint, de réseau, de schéma physique ou de déploiement exécutable. Aucun dépôt ou composant externe n’a été recherché dans R12, conformément à la clarification de l’utilisateur.

## 1. Portée, base documentaire et règles de preuve

R12 transforme les éléments déjà documentés en frontières, flux et responsabilités logiques. La base choisie pour ce livrable est un cycle MLOps générique; C1/C0 et les éléments R4/R7 restent des recommandations ou comparateurs non adoptés. L’architecture demeure un **candidat à discuter**, pas une recommandation de stack ni une décision de conception.

| Niveau | Éléments utilisables | Ce qu’ils n’établissent pas |
|---|---|---|
| Objectif fourni | Étudier l’industrialisation d’un cycle de vie ML pour le projet, avec une démonstration simulée et un déploiement réel contrôlé comme attentes à examiner. Voir [R1 — besoins](../01_CONTEXTE_PROJET/R1_ETAT_DES_LIEUX_BESOINS.md). | Un processus interne actuel, un service obligatoire, un utilisateur final, une API, un déploiement production ou un besoin client. |
| Cadrage produit | R3 a documenté le cycle traçable, la revue humaine et C1/C0 comme scénarios de démonstration conditionnels. Voir [choix de cas](R3_CHOIX_CAS_USAGE_DEMO.md) et [objectifs/KPI](R3_OBJECTIFS_ET_KPI.md). | Un cas métier final, des labels sémantiques, des seuils, une baseline ou une approbation du directeur. |
| Contraintes R5–R6 | R5 reste `RAW_CODE_ONLY`; `result=-1/1` demeure opaque. R6 est `IN PROGRESS`; métadonnées, workflow et états ne sont que des propositions documentaires. Voir [R6 workflow](../05_ML_TRACKING_ET_ARTEFACTS/R6_WORKFLOW_TRACKING_ARTEFACTS.md). | Un modèle promu, un registry, un format d’artefact, un ID de run opérationnel, une base ou un stockage disponible. |
| Déploiement/sécurité | R7 a une shortlist conditionnelle en attente de validation; R8/R9 restent ouvertes et documentaires. Voir [workflow R7](../06_DEPLOIEMENT_ET_OBSERVABILITE/R7_WORKFLOW_DEPLOIEMENT_ROLLBACK.md) et [modèle de menace R9](../07_CYBERSECURITE_ET_SUPPLY_CHAIN/R9_MODELE_DE_MENACE.md). | Un composant choisi, une cible, des contrôles internes, des identités, des owners, une surface réseau ou une procédure approuvée. |
| Infrastructure/coût | R11 a comparé des scénarios et des prix publics sans choisir de fournisseur/région; les faits internes restent `UNKNOWN`. Voir [R11 scénarios](../08_INFRASTRUCTURE_ET_COUTS/R11_SCENARIOS_HEBERGEMENT.md). | Capacité, budget, domaine, SLA, résidence, sauvegardes, réseau, stockage ou opérateur réels. |
| Instruction R12 | L’utilisateur autorise le cadrage documentaire neutre, sans recherche de composants, et choisit le cycle MLOps générique (SRC-199–200). | Un choix final ou une autorisation d’exécution, de code produit, de service, d’accès interne ou de déploiement. |

Les inconnues transversales, notamment R1, R6–R11, Q-001, Q-031–Q-033 et Q-046–Q-052, ne sont pas résolues par un schéma logique. L’architecture doit être revalidée après les décisions correspondantes.

## 2. Vue logique candidate

Les blocs entre crochets sont des **capacités conceptuelles**. Les noms ne désignent ni des logiciels ni des services existants.

```text
Acteurs / consommateurs à confirmer
  auteur de demande | reviewer/approbateur | opérateur | administrateur (rôles proposés)
                                   |
                                   v
                    [Client de présentation optionnel]
                                   |
                                   v
              [Frontière API logique — protocole à décider]
               identité, autorisation, validation, limites
                                   |
                                   v
                     [Plan de contrôle logique]
        catalogue | orchestration | états | revue/promotion | audit
                       |                    |
                       | commandes          +------> [Journal d’audit]
                       v
          [Coordination de travaux — mode à décider]
             | requête courte / synchrone, si bornée
             + file/événement facultatif pour tâches longues
                                   |
                                   v
               [Workers isolés — uniquement si requis]
       préparation | entraînement | évaluation | paquetage (candidats)
             |                 |                 |
             +-----------------+-----------------+
                               |
                    références et résultats
                      /                 \
                     v                   v
          [Métadonnées]             [Artefacts immuables]
          technologie TBD           stockage/type TBD
                      \                 /
                       \               /
                        [Revue humaine]
                               |
                   intention de déploiement séparée
                               |
                 [Cible d’inférence éventuelle]
               optionnelle, non sélectionnée, non active

 Frontières d’intégration possibles (aucune connexion établie) :
 identité | contrôle de version/CI | outil de suivi | stockage | secrets
 observabilité | environnement de démonstration | systèmes aval éventuels
```

### Interprétation

- Le **plan de contrôle** gère des références, états et décisions. Il ne contient pas par défaut les données d’apprentissage ou le contenu binaire des artefacts.
- Les **workers** sont une frontière candidate pour les tâches exécutant du code/dépendances ou manipulant des entrées. Leur existence, leur isolation, leurs permissions et leur capacité doivent être justifiées; aucun worker n’est créé ou choisi.
- Métadonnées et artefacts sont des responsabilités logiques distinctes. Base relationnelle, stockage objet, registry ou système managé ne sont pas décidés.
- Le serving, l’API de prédiction, le multi-tenant, l’entraînement en libre-service et les intégrations avec des initiatives d’entreprise sont **hors hypothèse par défaut**. Ils ne sont inclus que si un besoin confirmé les justifie.
- Les références vers les sources/artefacts devraient être logiques et versionnées; une empreinte d’intégrité ne prouve pas la provenance, les droits ou la sécurité.

## 3. Modules logiques et responsabilités candidates

| Module logique | Responsabilité candidate | Entrées/sorties de haut niveau | Statut et gate |
|---|---|---|---|
| Présentation / client | Permettre à un acteur autorisé de consulter des états et de soumettre une demande. | Commandes conceptuelles et vues filtrées de ressources. | Interface, audience, accessibilité et rôles inconnus; peut être absente du MVP. |
| Frontière d’API | Valider contrat, identité, autorisation, limites, corrélation et erreurs. | Références logiques; aucun fichier, secret ou chemin local transmis par défaut. | Protocole et mécanisme d’identité non choisis; voir [API conceptuelle](R12_API_CONCEPTUELLE.md). |
| Catalogue / domaine | Représenter projets/scope, références de données, code, runs, candidats, artefacts et décisions. | Métadonnées minimisées; les objets métier sont des propositions R12. | Terminologie, portée d’organisation et états à valider; voir [modèle de domaine](R12_MODELE_DOMAINE.md). |
| Coordination de workflow | Ordonner validation, exécution, suivi d’état et fin des tâches. | Demandes idempotentes, événements d’état et références d’artefacts. | Orchestrateur/queue non choisis; toute exécution réelle bloquée par ses autorisations. |
| Workers | Exécuter des tâches de préparation, d’apprentissage, d’évaluation ou de construction, si elles sont approuvées. | Références de version et configuration contrôlée; sorties liées au run. | Pas de runtime, image, machine, GPU ou permission confirmés. Workers séparés à justifier par menace/charge. |
| Métadonnées / audit | Conserver statuts, parentage, provenance, revues et événements minimisés. | IDs opaques, horodatages, identité de l’acteur issue de la couche de confiance. | Persistance, droits, rétention et immutabilité restent ouverts sous Q-031–Q-033. |
| Stockage d’artefacts | Gérer références/versionnement des fichiers volumineux séparément des métadonnées. | Artifact reference, type, taille/hash si mesuré, permission et durée. | Produit, région, chiffrement, ACL, coûts, sauvegarde et restore inconnus sous Q-032/Q-050. |
| Revue / promotion | Exiger une décision humaine définie avant toute promotion ou demande d’exposition. | Ressource, décision motivée, portée, acteur/autorité, date et expiration. | Les approbateurs internes et leurs pouvoirs ne sont pas établis (Q-031/Q-051). |
| Serving / intégration aval | Fournir un modèle à un consommateur seulement si cette fonction est retenue. | Version précise, contrat d’inférence, access scope et arrêt. | Optionnel et non sélectionné; API, réseau, consumer, SLA et cible inconnus. |
| Observabilité / réponse | Décrire santé, erreurs, coûts, sécurité et état de collecte; permettre triage par owner. | Événements minimisés avec couverture/retention explicites. | R8 reste ouverte; aucun outil, signal réel, seuil, canal ou opérateur confirmé. |
| Adaptateurs d’intégration | Isoler les interfaces vers identité, Git/CI, tracking, stockage ou déploiement. | Contrats versionnés et mapping d’erreurs. | Aucun système cible, credential, repository ou interface interne confirmé; aucune connexion autorisée. |

## 4. Flux conceptuels — séparés par mode

### A. Préparer et enregistrer une référence

1. Un auteur habilité (à nommer) soumet une référence logique à une source/version, code/configuration et portée d’autorisation.
2. Le plan de contrôle valide format, permission et existence de la référence sans importer automatiquement le contenu.
3. Il enregistre une fiche candidate et un événement d’audit minimisé; les champs inconnus restent absents ou `UNKNOWN`.
4. Le workflow attend une décision humaine avant tout travail qui traite des données ou exécute du code.

### B. Travail long ou apprentissage — seulement après gates distincts

1. Une demande conceptuelle référence des versions exactes de données, code, configuration et environnement.
2. Le système retourne un identifiant/état logique si elle est acceptée; une tâche potentiellement longue pourrait être asynchrone.
3. Un worker isolé valide les mêmes références puis exécute uniquement la portée autorisée; changement de contenu ou d’empreinte crée un nouveau parent/enregistrement.
4. Les résultats et artefacts sont liés au run; la réussite d’exécution ne vaut ni validité métier, ni approbation, ni promotion.

**État R12 :** ce flux n’est ni implémenté ni testé. R5 demeure strictement `RAW_CODE_ONLY`; aucun mapping de `result=-1/1` ni classe « phishing/légitime » n’est ajouté.

### C. Revue, promotion et éventuel serving

La revue humaine produit une décision délimitée. Une intention de déploiement est distincte de l’exécution; elle doit référencer la version, la cible, les permissions, l’owner, la fenêtre, l’arrêt et le rollback. Le serving est optionnel et exige un gate R7/R11 distinct. Un tag, un score, un artefact ou une architecture candidate ne déclenche pas de promotion.

### D. Simulation vs réel contrôlé vs production

| Mode | Effet autorisé par R12 | Données / cible | Statut R12 |
|---|---|---|---|
| Documentation/concept | Dessiner des flux, contrats et alternatives. | Aucune donnée de run ni système. | Autorisé; seuls les documents sont produits. |
| Simulation future | Non exécutée par cette autorisation. | Fixtures synthétiques uniquement si protocole/permission ultérieure. | `NOT RUN`; aucune donnée synthétique créée dans R12. |
| Démo réelle contrôlée | Aucune action réelle autorisée ici. | Owner, machine/service, réseau, data et fenêtre encore inconnus. | `BLOCKED / NOT AUTHORIZED`. |
| Production | Hors décision R12. | Exigences, SLA, support, sauvegardes, région, opérateur et acceptation risque inconnus. | `NOT APPROVED`. |

## 5. Alternatives de structure — décision réservée

| Alternative | Quand elle pourrait être étudiée | Avantages/risques à examiner | État |
|---|---|---|---|
| Monolithe modulaire | Si un MVP limité, une équipe réduite et des frontières de domaine stables sont confirmés. | Moins d’opérations distribuées; demande toujours modularité, isolation des jobs, gouvernance et disponibilité. Risque de couplage si les frontières ne sont pas gardées. | Option conceptuelle, non recommandée/choisie; vérifier charge/ownership avant décision. |
| Services séparés | Si des besoins mesurés d’échelle indépendante, d’isolation de confiance, d’équipe/ownership distincte ou de disponibilité l’exigent. | Peut isoler plan de contrôle, workers et serving; augmente réseau, IAM, observabilité, déploiements, coûts et charge d’exploitation. | À justifier par des contraintes réelles; aucune preuve actuelle. |
| Tâches synchrones | Pour opérations courtes et bornées, après définition des budgets de délai et de taille. | Contrat plus simple; risque de timeouts, retry dupliqué et blocage sur des tâches longues. | Durées et exigences `UNKNOWN`. |
| Tâches asynchrones | Pour apprentissage, évaluation ou packaging dépassant les délais d’interaction, si capacité d’opérer une file/état est confirmée. | Réponse de soumission rapide, suivi et reprise séparés; complexité d’état, idempotence, annulation et file. | Candidat logique; durée de workload, queue et opérateur inconnus. |
| Stockage combiné vs séparé | Après volumes, recherche, contrôles d’accès, rétention et coût connus. | Distinguer métadonnées de gros artefacts peut faciliter les politiques; deux backends augmentent les dépendances et opérations. | Aucun moteur/produit choisi. |
| Déploiement local / cloud / hybride | Après confirmation des données, réseau, résidence, capacités, support, coûts et responsabilités. | Contraintes très différentes d’accès, exposition et exploitation; voir R11. | Aucune option/fournisseur/région retenu. |

### Critères pour une future décision d’architecture

Une comparaison future devrait au minimum disposer de : scénario d’usage et utilisateurs approuvés, charge mesurée/estimée, classification et résidence, exigences de disponibilité/latence, budget/TCO, inventaire existant, identité/roles, owner et compétence d’exploitation, sauvegarde/RPO/RTO, exposition réseau et dépendances autorisées. À défaut, documenter la branche comme `UNKNOWN / RESERVED` plutôt que choisir un pattern par mode.

## 6. Frontières de confiance et contrôle d’architecture

Les frontières ci-dessous héritent du modèle R9 comme hypothèses de revue, pas comme topologie vérifiée.

| Frontière candidate | Actif/risque | Exigence de conception à considérer | Validation future requise |
|---|---|---|---|
| Client → API logique | Identité et données d’entrée; accès horizontal/abus. | Authentification et autorisation par objet/action, validation, quotas, erreurs non révélatrices. | Audience, identité, rôles, réseau et SLO confirmés (Q-053/054/056). |
| Plan de contrôle → worker | Code/dépendances/données potentiellement non fiables; privilèges d’exécution. | Séparer contrôle et exécution; workers éphémères/isolés selon risque, filesystem minimal et egress explicitement défini. | Modèle de menace, runner, images et besoin de réseau à valider; aucun runner choisi. |
| Worker → données/artefacts | Exfiltration, modification, contamination, secrets. | Références contrôlées, scopes temporaires, hash/provenance séparés, éviter secrets dans payload/logs. | Classification, ACL, chiffrement, provenance et backup (Q-032/033/050). |
| Revue → promotion | Confusion entre test, approbation et release. | Décision humaine signée/traçable, portée limitée, version immuable, rollback et expiration séparés. | Autorité/owners, gates et critères (Q-031/051). |
| Intégration tierce → produit | Tokens, changements de schéma, indisponibilité ou transferts. | Adaptateur explicite, auth minimale, version et timeout, allowlist, idempotence, audit et circuit de panne à décider. | Systèmes, versions, interfaces et contrats internes inconnus (Q-055). |
| Runtime de serving éventuel → consommateurs | Exposition, modèle erroné, effets aval. | Serving séparé du control plane; auth, validation et limites; aucune action autonome sans approbation. | Besoin serving, consumer, cible et autorisation R7/R11 inconnus. |

## 7. Exigences de qualité et statuts

| Concern | Proposition de conception à valider | État actuel |
|---|---|---|
| Sécurité | Moindre privilège, séparation control/worker, secret references, journaux minimisés, revue de dépendances selon décision R10 et contrôle d’egress. | Contrôles candidats seulement; aucun en place n’est confirmé. |
| Traçabilité | Lier source, code, configuration, environnement, exécution, métriques, artefact, décision et cible par références/version. | Proposé en R6; aucun système intégré ni chaîne end-to-end. |
| Fiabilité | État explicite, appels mutateurs idempotents, timeouts/retry sûrs, file optionnelle pour tâches longues. | Besoin/charge et tolérances inconnus. |
| Observabilité | Traces corrélées, absence de données distincte de zéro, coûts et alertes avec owner. | R8 ouverte; aucun stack/seuil/canal/owner. |
| Confidentialité | Stocker des références, pas de payload par défaut; définir classification/retention/suppression avant ingestion/logging. | R2/Q-032/Q-033 non confirmées. |
| Portabilité | Contrats et adaptateurs de domaine indépendants du provider; décider explicitement avant toute abstraction multi-cloud. | Hypothèse de conception seulement; pas d’architecture/provider choisi. |
| Coût/exploitation | Budget, garde-fous de dérive, coût d’opérateur et de reprise mesurés. | R11 documente seulement des prix illustratifs; TCO/inventaire/owners inconnus. |
| Disponibilité/récupération | Définir SLO, RPO/RTO, backup/restore et test autorisé en fonction de la criticité. | Aucun niveau, politique ou test confirmé. |

## 8. Traçabilité vers objectifs et risques

| Besoin / exigence de cadrage | Élément candidat | Preuve attendue ultérieurement | Limite actuelle |
|---|---|---|---|
| Rendre une version de modèle vérifiable (`O-01`, R3) | Source/version, run, evaluation, artifact, review. | Chaîne traçable et autorisée dans un flux de test. | R6 `IN PROGRESS`; pas de registry opérationnel. |
| Répéter une expérience autorisée (`O-02`) | Références immuables, config/env déclarés, worker isolé si besoin. | Comparaison reproductible avec limites documentées. | Aucune exécution R12; R5 gates persistent. |
| Promotion humaine (`O-04`) | Review decision séparée d’un deployment intent. | Owner et approbation définis, états horodatés. | Aucun approbateur/pouvoir confirmé. |
| Frontières/sécurité | API, worker, données, artifacts, tiers et serving optionnel. | Revue de périmètre, threat model actualisé, preuves réelles sous autorisation. | R9 documentaire; aucune frontière interne vérifiée. |
| Opérations et reprise | Queue optionnelle, monitoring, rollback/backup gates. | Charge mesurée, RPO/RTO et restore/rollback autorisés/testés. | R7/R8/R11 ouverts. |

Risques liés : `RSK-033–035` (architecture/composant pris comme interne ou coût nul), `RSK-046` (autorisation trop large), `RSK-051–055` (simulation, exposition, rollback, télémétrie et menace générique) et nouveaux `RSK-064–068` (hypothèses d’architecture, usage/API/intégration et état). Le registre maintient les risques comme ouverts ou conditionnels, non comme constats.

### 8.1 Traçabilité de chaque module et flux

La table ci-dessous relie chaque bloc et flux du schéma à une exigence, un document de phase ou un risque déjà enregistré. Le lien exprime une motivation documentaire, pas une exigence d’implémentation ni une preuve qu’un composant existe.

| Bloc / flux du schéma | Base existante | Risque(s) ou question(s) associés | Pourquoi il figure dans le candidat / limite |
|---|---|---|---|
| Présentation / client optionnel | R1 besoins et parcours; R3 `O-01`, `O-04` (traçabilité et décision humaine, sans cas C1 imposé). | RSK-001, RSK-013; Q-008, Q-053. | Un consommateur est nécessaire seulement si un parcours validé l’exige; audience et UI restent hypothétiques. |
| Frontière API logique | R12 livrable demandé (SRC-199); R6 contrat de métadonnées/workflow; R9 frontières et acteurs. | RSK-007, RSK-046, RSK-055, RSK-065; Q-054, Q-056. | Nécessaire pour exposer une boundary conceptuelle et ses erreurs/permissions; protocole, identité et endpoint ne sont pas décidés. |
| Catalogue / domaine | R3 `O-01`; R6 schema/états/workflow. | RSK-001, RSK-041, RSK-066; Q-031, Q-057. | Permet de nommer références et états sans store ni schéma physique; vocabulaire et objets restent à valider. |
| Coordination des travaux | R6 workflow et états; R3 `O-02` (rejouabilité comme objectif candidat). | RSK-046, RSK-064, RSK-068; Q-056. | Représente l’ordre et les reprises d’un travail potentiel; aucun orchestrateur, queue, délai ou policy retry n’est choisi. |
| Workers potentiels | R6 workflow (exécution sous autorisation); R9 TB-02/TM-05; RSK-006. | RSK-006, RSK-044, RSK-046, RSK-068; Q-055/Q-056. | La séparation d’exécution est motivée par l’exécution de code/dépendances possibles; existence, isolation, réseau et hardware restent inconnus. |
| Métadonnées / audit | R6 schema, manifeste et workflow; R8 contrat de signaux. | RSK-041, RSK-042, RSK-045, RSK-054; Q-032/Q-033/Q-058. | Traçabilité et preuve requises; aucun journal append-only, stockage, retention ou source d’horloge vérifiés. |
| Stockage logique d’artefacts | R6 manifeste/intégrité; R11 coûts et responsabilités. | RSK-042, RSK-043, RSK-045, RSK-059/061; Q-032/Q-050/Q-058. | Séparer métadonnées des binaires peut être une alternative; aucun backend/provider/région ou ACL choisi. |
| Revue / promotion humaine | R3 `O-04`; R6 cycle de vie; R7 workflow de promotion/rollback. | RSK-007, RSK-013, RSK-051, RSK-053; Q-031/Q-057. | Empêche une promotion implicite par score/tag; réviseur, autorité et transition réelle restent inconnus. |
| Serving / cible optionnelle | R1 attente de démonstration contrôlée; R7 plan de démo/workflow; R11 scénarios. | RSK-003, RSK-051–053, RSK-060; Q-001/Q-049. | Seulement si un besoin réel le justifie; aucun consumer, endpoint, audience, cible ou rollback autorisé n’existe dans R12. |
| Observabilité / réponse | R8 stratégie/registre de signaux; R9 scénario de logs. | RSK-008, RSK-054–055; Q-042/Q-043. | Répond aux catégories de signal et risques documentés; aucun signal, outil, seuil, owner ou canal opérationnel confirmé. |
| Adaptateurs d’intégration | R4 comparateurs, R10 diligence, R11 responsabilités; aucun choix résultant. | RSK-005/006/009, RSK-067; Q-007/Q-044/Q-045/Q-055. | Permet d’isoler une intégration future si elle est autorisée; aucun système, contrat, credential ou binding actif n’est présumé. |
| Référence et enregistrement d’une source/version (flux A) | R6 workflow étapes 1–3; R2 matrices de flux/permissions; R5 règles d’artefact exact. | RSK-004, RSK-023, RSK-041/042; Q-004/Q-020/Q-028/Q-032/Q-033. | La source est une référence logique et doit être autorisée; la requête n’importe pas le contenu et n’accorde aucun droit. |
| Soumission, exécution et évaluation potentielle (flux B) | R3 `O-01/O-02`; R6 workflow étapes 4–8; R5 `RAW_CODE_ONLY`. | RSK-038, RSK-046, RSK-064/068; Q-021/Q-035/Q-056. | Le flux est conditionnel et non exécuté; `result=-1/1` reste opaque; le succès technique ne vaut pas validité métier. |
| Revue, intention et serving éventuel (flux C) | R3 `O-04`; R6 états; R7 promotion/rollback. | RSK-003, RSK-007, RSK-051–053; Q-001/Q-031/Q-049. | L’intention est séparée de l’action; aucun déploiement ni endpoint n’est lancé ou autorisé. |
| Documentation vs simulation vs réel/production (flux D) | R1 attente de démonstration; R3 limites de cas; R7 matrice des modes. | RSK-003, RSK-020, RSK-051. | Préserve l’étiquette des modes; R12 n’exécute même pas une simulation et n’autorise pas le réel ou la production. |

## 9. Décisions réservées et suites

- Aucun ADR n’est créé dans cette tranche : aucune décision finale d’architecture n’a été prise. Si le commanditaire choisit plus tard une frontière, une technologie ou un stockage, documenter une ADR avec contexte, options, critères, preuve et autorité.
- Aucune base, framework, ORM, transport, protocol, identity provider, queue, registry, artifact store, model-serving framework, cloud, région ou deployment pattern n’est sélectionné.
- Aucune recherche composant-spécifique ou de dépôt n’a été faite en R12; la clarification utilisateur retient une architecture neutre. Un futur besoin de recherche doit nommer les composants/plages autorisés et rester read-only sauf accord distinct.
- Q-053–Q-058 et dépendances R1–R11 restent ouvertes; voir le [registre des questions](../03_EXIGENCES_ET_DECISIONS/REGISTRE_QUESTIONS_OUVERTES.md). La suite utile est de faire valider le cas, les utilisateurs, intégrations, rôles, NFR, stockage et cible avant R13 ou toute implémentation.
- Code produit, service, endpoint réel, accès interne, test, import de données, création de compte ou déploiement sont hors de cette phase documentaire.

## 10. Sources internes au Blueprint

- R1 : [besoins](../01_CONTEXTE_PROJET/R1_ETAT_DES_LIEUX_BESOINS.md), [inventaire](../01_CONTEXTE_PROJET/R1_INVENTAIRE_RESSOURCES.md).
- R3 : [cas candidat](R3_CHOIX_CAS_USAGE_DEMO.md) et [objectifs/KPI](R3_OBJECTIFS_ET_KPI.md).
- R6 : [workflow](../05_ML_TRACKING_ET_ARTEFACTS/R6_WORKFLOW_TRACKING_ARTEFACTS.md), [schéma candidat](../05_ML_TRACKING_ET_ARTEFACTS/R6_SCHEMA_METADATA.md), [états](../05_ML_TRACKING_ET_ARTEFACTS/R6_MODELE_ETATS_CYCLE_VIE.md).
- R7/R8 : [workflow de déploiement candidat](../06_DEPLOIEMENT_ET_OBSERVABILITE/R7_WORKFLOW_DEPLOIEMENT_ROLLBACK.md) et [stratégie d’observabilité](../06_DEPLOIEMENT_ET_OBSERVABILITE/R8_STRATEGIE_OBSERVABILITE.md).
- R9/R10/R11 : [modèle de menace conceptuel](../07_CYBERSECURITE_ET_SUPPLY_CHAIN/R9_MODELE_DE_MENACE.md), [comparaison R10 acceptée](../07_CYBERSECURITE_ET_SUPPLY_CHAIN/R10_REVUE_DEPOTS_GITHUB.md), [infrastructure/coûts](../08_INFRASTRUCTURE_ET_COUTS/R11_SCENARIOS_HEBERGEMENT.md).
- Sources de décisions et autorisations : `SRC-199–200`, `DEC-052–053`; le présent lot n’ajoute aucune source externe.
