# R16 — PRD conceptuel (Product Requirements Document)

**Version :** 1.1 · **Date :** 28 octobre 2026  
**Statut :** proposition `RECOMMENDED / CONDITIONAL`; `PRÊT SOUS RÉSERVE` documentaire; aucune approbation produit.  
**Autorisation :** DEC-057/SRC-207, complétée par SRC-217/DEC-058 pour comparaisons et recommandations. **Baseline :** R15, 25 exigences candidates non approuvées.

> Ce PRD propose une tranche MVP cohérente pour décision; il ne confirme ni l’existence d’un problème métier, ni des utilisateurs, ni une capacité, ni une autorisation de construire. Le directeur seul peut approuver le dossier et autoriser l’implémentation. Aucune recommandation ci-dessous n’étend la permission d’usage des données R5.

## 1. Résumé produit

**Hypothèse de vision :** permettre à des acteurs dûment identifiés et habilités de conserver et examiner la provenance, les évaluations et les décisions d’un cycle ML, puis de préparer une exécution contrôlée et bornée, en séparant état technique, qualité métier, revue humaine et action opérationnelle.

**Recommandation MVP (non adoptée) :** un vertical slice mono-scope, une tâche et un candidat modèle, avec un registre documentaire sous forme de manifeste versionné, un runner local isolé, revue humaine et démonstration d’inférence batch/CLI sur une cible locale non-production après les autorisations requises. La modalité d’interaction recommandée par défaut est CLI locale + rapport lisible pour la revue humaine; une interface locale légère n’est à envisager que si des tâches/reviewers confirmés la justifient, sans commande de déploiement active. Aucun endpoint public, cloud, multi-tenant ou auto-promotion.

Le cadrage R3 recommande C1/UCI comme candidat principal de démonstration, C0 synthétique en repli et une stratégie hybride. R16 conserve ce cadrage, mais le nouvel usage MVP de C1 est **conditionnel** à une confirmation distincte des droits/finalité et à une autorisation; `result=-1/1` reste opaque. Les fixtures C0 peuvent exercer des branches de workflow, sans prouver la qualité d’un modèle.

## 2. Problème et opportunité à valider

| Question de produit | État actuel | Preuve/décision requise |
|---|---|---|
| Quel problème récurrent doit être résolu? | `UNKNOWN`; le prompt décrit un objectif, pas un processus observé. Hypothèse à vérifier : provenance, revue et passage contrôlé d’un modèle sont difficiles à démontrer de bout en bout. | Confirmation par owner métier, avec fréquence, conséquences, processus actuel et permission de revue. |
| Qui subit le problème et décide? | Utilisateurs/rôles inconnus; capacités R12/R13 hypothétiques. | Identification fonctionnelle/nominative, tâches et délégation; aucune recherche utilisateur sans autorisation/consentement. |
| Quelle valeur est attendue? | Traçabilité, reproductibilité et gouvernance sont des objectifs de cadrage; aucune baseline ou valeur mesurée. | Définition d’un résultat attendu et d’une méthode de mesure approuvés; ne pas revendiquer une amélioration. |
| Une plateforme dédiée est-elle nécessaire? | `UNKNOWN`; aucun inventaire d’outils/processus internes consulté. | Comparer la recommandation au processus/outillage réel par canal autorisé. |
| Usage interne ou client-facing? | Usage interne est une hypothèse de travail; usage client non confirmé. | Décision de scope, données, audience, exposition et obligations avant architecture. |

**Condition d’arrêt de cadrage :** si le propriétaire métier ne confirme pas un problème et un bénéfice mesurable ou explicite, ne pas convertir le workflow générique en engagement de produit; recadrer ou arrêter.

## 3. Utilisateurs et tâches candidates

Les catégories ci-dessous servent à concevoir la proposition uniquement; aucun utilisateur n’a été contacté.

| Capacité candidate | Tâche MVP possible | Décision non résolue |
|---|---|---|
| `Submitter/Operator` | Préparer un dossier de run, contrôler les gates et demander une exécution batch locale bornée. | Titulaire, machine, responsabilités et permissions inconnus. |
| `Reviewer` | Examiner provenance, méthode, mesures, limites et statuts avant décision. | Fonction, indépendance, critères et accès inconnus. |
| `Approver` | Autoriser/refuser un usage précis et une version donnée. | Autorité et séparation des rôles à prouver; aucune permission par défaut. |
| `Reader` | Comprendre état, mode, preuve et limites. | Audience et visibilité par scope inconnues. |
| `Administrator/identity` | Administrer un scope limité si une interface persistante est justifiée. | Aucun IdP, compte, rôle ou service identity confirmé. |

Séparation recommandée : la personne qui évalue ou prépare ne doit pas automatiquement s’auto-approuver. Cette séparation est un objectif de contrôle, pas un fait organisationnel ni une exigence approuvée.

## 4. Résultats attendus et mesure

Les objectifs R3 O-01–O-05 restent des candidates. Les cibles proposées ci-dessous sont des critères logiques de MVP à approuver; seules les deux cibles structurelles (`100 %` et `0`) sont recommandées comme invariants de recette, pas comme performance constatée. Toutes les valeurs actuelles sont `NOT MEASURED`.

| Résultat candidat | Mesure / oracle proposé | Cible provisoire / dépendance |
|---|---|---|
| Traçabilité O-01 | Pour chaque run déclaré terminé, vérifier présence et résolution des références obligatoires : données autorisées, code, configuration, environnement, run, évaluation, artefact et décision. | `100 %` des runs acceptés dans le MVP doivent avoir le jeu complet de références approuvé; sinon le run ne peut être déclaré complet. À confirmer dans R15-REQ-007/020. |
| Promotion contrôlée O-04 | Nombre de transitions/intentions réelles sans autorisation humaine vérifiée. | `0` promotion ou exécution sans autorisation; test d’invariant à concevoir après approbation. |
| Démonstration contrôlée | Réalisation d’un trajet batch local non-production réellement autorisé de l’entrée approuvée jusqu’au reçu/état et à la preuve. | Une tranche complète au minimum; impossible à accepter si la cible/l’artefact/owner n’est pas autorisé. Une simulation seule ne satisfait pas ce critère. |
| Reproductibilité O-02 | Vérifier qu’un run est relié aux versions et paramètres réellement utilisés; documenter les écarts. | Aucun rerun autorisé par R16; tolérance/identité de l’environnement à fixer par owner. |
| Évaluation lisible O-03 | Présenter méthode, support, classe/mapping si autorisé, valeur et limites. | Pas de seuil de précision/rappel/accuracy tant que mapping, coût d’erreur, baseline et signataire ne sont pas approuvés. |
| Valeur temporelle O-05 | Comparer durée de cycle à une baseline définie. | Baseline et définition de début/fin `UNKNOWN`; ne pas promettre un gain. |
| Utilisabilité/accessibilité | Revue autorisée des tâches, compréhension des statuts et critères applicables. | Aucun utilisateur testé; WCAG 2.2 est candidate seulement, aucun claim de conformité. |

Un `NO_DATA`, `BLOCKED`, `NOT RUN`, résultat inconnu ou mode simulé ne doit jamais être transformé en zéro, succès ou preuve de valeur.

## 5. Périmètre produit hypothétique

### 5.1 Tranche MVP recommandée — à valider

| Capacité proposée | Limite du MVP | R15 de référence |
|---|---|---|
| Enregistrer une demande et des références exactes | Un scope, une tâche, un candidat modèle; aucune importation automatique de payload; toutes les références doivent être autorisées. | 003–005, 007, 024–025 |
| Préparer/exécuter un run contrôlé | Un runner local isolé pour une tâche batch, uniquement après gate de données, owner, environnement et autorisation; sinon `BLOCKED`. | 005, 008, 010, 014 |
| Conserver l’évidence de run | Manifeste versionné avec entrée, code, configuration, environnement, méthode, statuts, mesures réellement obtenues et références d’artefact. Emplacement de stockage à approuver. | 007–008, 013, 020 |
| Revue humaine | Afficher les lacunes, la portée et la décision pour une version exacte; pas d’approbation automatique basée sur un score ou tag. | 009, 012, 021, 024 |
| Intention et démo locale | Intention distincte de l’action; mode principal proposé : batch/CLI isolé, non-production, sans listener réseau. Stop et retour manuel documentés; un exercice de rollback reste soumis à autorisation. | 010, 016, 022, 025 |
| Interface de revue | CLI locale + rapport lisible par défaut; une UI locale minimale seulement si les tâches/reviewers confirmés la justifient. Aucun bouton/action opérationnel. | 018–019, 021 |
| Fixtures C0 | Données synthétiques pour les états, blocages et erreurs autorisés; elles ne valident pas des résultats de détection. | 004–006, 010 |
| C1/UCI | Candidat de démonstration technique uniquement après réexamen des droits/finalité et nouvelle autorisation; codes restent bruts. | 003–006 |

Le modèle exact, les formats/colonnes utilisables, l’environnement, le stockage et l’interface ne sont pas choisis. Le run R5 assistant-side et ses JSON ne constituent pas un package de modèle prêt à servir.

### 5.2 Non-objectifs du MVP

- détection phishing/légitime, performance de sécurité ou seuil métier avant mapping/oracle autorisé;
- accès, inspection, hash, parsing ou chargement d’un autre artefact R5 non-Markdown;
- production, endpoint public, trafic réel, collecte/visite d’URL, données clients ou données internes;
- multi-tenant, plusieurs organisations/équipes, traitement distribué, GPU, queue, entraînement automatisé ou promotion automatique;
- cloud/provider, base/registry persistant, CI/CD, stockage distant, monitoring/alerting opérés, SLA ou support 24/7;
- conformité juridique, sécurité, supply chain ou WCAG attestée;
- budget, fournisseur, achat, compte, région, domaine, DNS, exposition ou responsabilité d’exploitation.

## 6. C1/C0 et données : décision non implicite

C1/UCI reste le candidat principal du cadrage documentaire R3 seulement. Pour l’usage MVP recommandé, sa note est 76/100 contre 74/100 pour C0; l’écart est faible et sensible aux poids. Les droits/provenance du contenu amont et le mapping restent des gates. L’autorisation passée pour R5 n’autorise pas un nouvel usage du même CSV dans une autre phase; une confirmation séparée est requise.

C0 synthétique sert de repli pour exercer des parcours/états, pas à démontrer une qualité ML ou un modèle entraîné sur des données réelles. Si le mapping `result=-1/1` reste inconnu, aucune classe métier ne sera nommée et les métriques ne seront pas présentées comme détection phishing. C2/C3 ne sont pas recommandés au MVP au vu des inconnues de provenance, URL/données personnelles/tiers ou permission interne.

## 7. Parcours et principes d’expérience

Parcours proposé : préparer une demande → vérifier gates/références → exécuter un run autorisé → examiner un dossier exact → consigner une décision humaine → créer une intention → effectuer, si permis, une exécution batch locale non-production → vérifier état/preuve → arrêter ou revenir à un artefact antérieur selon un runbook autorisé. Le détail UI est dans [`R16_SPECIFICATION_UX_UI.md`](R16_SPECIFICATION_UX_UI.md).

Principes :
- distinguer `INCONNU`, `AUCUNE DONNÉE`, zéro mesuré, erreur, périmé, bloqué, simulé, non exécuté et succès technique;
- joindre méthode, unité, source, période, support et limites à chaque mesure;
- séparer évaluation, décision, intention et action;
- rendre visibles les portes manquantes sans proposer de contournement;
- ne jamais activer par défaut une cible ou une permission;
- en timeout, relire la même référence/clé avant toute répétition d’une mutation.

## 8. Fonctionnalités candidates et traçabilité

Ces domaines regroupent les R15-REQ-001–025, sans leur attribuer d’approbation ou de priorité officielle.

| Domaine | Contenu possible | R15 | MVP proposé |
|---|---|---|---|
| Gouvernance/baseline | Sources, statut d’approbation, propriétaire, critères et changement versionné. | 001, 002, 024 | Gate obligatoire; disposition de chaque exigence réservée. |
| Données/protocole | Droits, provenance, mapping, split, métriques et critères. | 003–006 | Bloquer l’exécution si une condition essentielle manque. |
| Cycle/provenance | Références immuables, runs, artefacts, décisions et version exacte. | 007–010 | Une seule tâche/un run; manifeste-first. |
| Contrat/accès | Opérations logiques, permissions, erreurs sûres et idempotence. | 009, 011–012 | Conceptuel; transport/API réelle non sélectionné. |
| États/qualité/exploitation | Statuts exacts, preuve, batch local, arrêt et retour. | 013, 016–017 | Aucun signal ni SLA opérationnel tant que source/owner inconnus. |
| Sécurité/supply chain | Mandats et version de dépendance si une analyse future est autorisée. | 014–015 | Aucun scan/SBOM/adoption. |
| UX/preuves/recette | Tâches confirmées, accessibilité applicable, preuves et signature. | 018–021 | Revue nécessaire; pas de test utilisateur/UI exécuté. |
| Finances/limites | Inventaire, charges, coûts, responsabilités et fraîcheur des sources. | 022–023, 025 | Pas d’engagement financier ni de provider. |

## 9. Priorités et évolution proposée

Ordre indicatif de décision, **pas** un backlog ou une date de livraison :

1. **Gate 0 — décision de besoin :** directeur/owner confirme problème, audience, C1/C0 et priorité; sinon recadrer/arrêter.
2. **MVP conditionnel :** après approbation du dossier et autorisations distinctes, une seule tranche locale manifeste + runner + revue humaine + batch non-production. Exiger les portes data/sécurité/cible/owner avant tout travail.
3. **Repli :** si ressources/permission/artifact manquent, fixtures synthétiques uniquement; le résultat reste `SIMULATION` et n’accepte pas l’objectif de démonstration réelle.
4. **V2 déclenchée par besoin confirmé :** collaboration/multi-run → réexaminer MLflow; Git-natif de données volumineuses → réexaminer DVC après diligence; endpoint interactif → comparer API/serving et sécurité; revue interactive explicitement demandée par des reviewers confirmés → comparer CLI/rapport à une UI locale; concurrence/distribution/plateforme Kubernetes/KServe existante avec owner → réexaminer une topologie distribuée; exigences d’hébergement externe → due diligence R11 et nouvelle comparaison financière/juridique.

Aucune échéance, sprint, budget ou date de release n’est proposé. L’évolution est déclenchée par besoins mesurés/confirmés, pas par la simple disponibilité d’un outil.

## 10. Acceptation documentaire vs acceptation produit

La revue du dossier R16 vérifie le problème/hypothèses, la cohérence, les décisions ouvertes, la traçabilité et la distinction entre recommandation et approbation. Elle ne constitue pas l’acceptation produit.

Les oracles candidats du MVP renvoient aux exigences R15 existantes :

| Vérification proposée | Oracle observable candidat | État actuel |
|---|---|---|
| R15-REQ-003–006 | Aucun run ne commence si droits/finalité, données, mapping/protocole ou seuil nécessaire manquent; état `BLOCKED` explicite. | À approuver; aucune exécution/recette. |
| R15-REQ-007/008/020 | 100 % des runs acceptés possèdent les références exactes exigées et une preuve liée au mode/version. | Cible structurelle proposée; non mesurée. |
| R15-REQ-009/012/024 | 0 transition sensible sans acteur/autorité vérifiée, scope et version exacts. | Cible structurelle proposée; aucun IdP/rôle/transition. |
| R15-REQ-010/013 | Simulation, réel non-production, production, `NO_DATA`, zéro, inconnu et erreur restent distinguables dans états et preuves. | À tester après conception/autorisation; R14 demeure non exécutée. |
| R15-REQ-016/022 | Un run batch local autorisé a un opérateur, cible, résultat observé, arrêt et procédure de retour documentés; coûts/ressources vérifiés. | Cible et owner inconnus; aucune exécution/rollback. |
| R15-REQ-021 | Recette finale signée par l’autorité habilitée, avec exigences approuvées et preuves au statut exact. | Aucun signataire ni approbation connus. |

Ces oracles ne créent pas de nouvelle ID d’exigence, ne changent pas les 25 lignes R15 et ne confèrent pas d’autorisation de test. Les cas R14 gardent leurs statuts exacts.

## 11. Questions produit ouvertes

Les arbitrages essentiels sont : problème/bénéficiaires/baseline; audience; mode batch vs API interactive; scope C1/C0 et nouveaux droits; mapping; owners, identité et rôles; critères/seuils/signataire; interface justifiée ou CLI; stockage; sécurité; budget/provider/région; disponibilité/charge; exploitation/backup; conservation/preuve; juridiction/accessibilité; acceptation des scores/poids et triggers d’évolution.

`Q-075` porte sur la disposition de la recommandation MVP. Le tableau [`R16_DECISIONS_ET_PORTES.md`](R16_DECISIONS_ET_PORTES.md) expose les matrices et gates. Aucun choix ne peut être inféré du fait qu’un classement soit publié.