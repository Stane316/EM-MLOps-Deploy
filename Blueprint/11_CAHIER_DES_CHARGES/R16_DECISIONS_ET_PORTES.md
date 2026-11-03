# R16 — Recommandations, comparaisons pondérées et portes de décision

**Version :** 1.1 · **Date :** 28 octobre 2026  
**Statut :** recommandations documentaires `RECOMMENDED / CONDITIONAL / REQUIRES_BUSINESS_VALIDATION`; aucune sélection ou approbation formelle.  
**Base :** exigences candidates R15; registres Q-001–075/RSK-001–090 (questions/risques R1–R16); DEC-057/SRC-207 et extension documentaire SRC-217/DEC-058; preuves R3–R11 et SRC-208–216.

> Ce document propose une baseline cohérente et compare des options; il ne prend aucune décision à la place du directeur ou des owners. Les scores sont des jugements d’analyse, pas des benchmarks ni une mesure de risque. Les 25 exigences R15 restent des candidates non approuvées. Aucune recommandation n’autorise un traitement de données, une exécution, un achat, une adoption, une installation ou un déploiement.

## 1. Lecture des états de décision

- `RECOMMENDED` — option recommandée par R16 au vu des preuves disponibles; non adoptée.
- `CONDITIONAL` — recommandation utilisable seulement après satisfaction des gates explicitement cités.
- `REQUIRES_BUSINESS_VALIDATION` — arbitrage réservé au directeur/owner métier ou à une autorité compétente.
- `OPEN` / `BLOCKED` / `RESERVED` — question non tranchée, précondition manquante ou décision non délégable à l’auteur documentaire.
- `PRÊT SOUS RÉSERVE` — état du dossier documentaire uniquement; ne signifie ni acceptation des réserves ni approbation du produit.

Les repères `DA-01` à `DA-16` sont des clés locales de revue, **pas** des IDs `DEC-*` ni des exigences produit. `DEC-058` consigne uniquement l’autorisation de proposer et de comparer; son statut ne transforme pas la proposition en décision approuvée.

## 2. Méthode de comparaison pondérée

### 2.1 Échelle et formule

Chaque note de 1 à 5 est un jugement qualitatif relatif au périmètre documentaire connu au 28-10-2026 :

| Note | Interprétation de travail |
|---:|---|
| 1 | Mauvais ajustement ou prérequis/risque majeur non résolu dans le contexte actuel. |
| 2 | Ajustement faible; plusieurs prérequis importants ne sont pas établis. |
| 3 | Option plausible, avec conditions substantielles ou preuves partielles. |
| 4 | Bon ajustement documentaire; limites et conditions gérables si les gates sont levés. |
| 5 | Ajustement direct au périmètre visé et soutenu par les éléments disponibles, sans prétendre qu’il est autorisé. |

Pour chaque option : **score pondéré = `somme(note / 5 × poids)`**, les poids totalisant 100 %. Le score maximal est 100. Une note d’« effort opérationnel » est orientée favorablement : 5 signifie charge/prérequis réduits, 1 signifie charge élevée. Pour tout critère de disponibilité/prérequis, l’absence de preuve ne vaut pas absence ni présence; sans confirmation, la note ne dépasse pas 2. Le score n’a pas de seuil « PASS » et ne compense jamais un gate obligatoire manquant.

Les poids privilégient l’ajustement au besoin documentaire, la maîtrise des données/risques et la faisabilité réelle plutôt que la richesse fonctionnelle théorique, car utilisateurs, owners, cible et capacité ne sont pas confirmés. Les critères, poids, notes et justifications restent amendables par la direction; la sensibilité est indiquée après les matrices. Les chiffres ne sont pas des coûts, une probabilité de risque ou une performance mesurée.

### 2.2 Approches de MVP

**Poids :** adéquation au brief/démonstration 25 %; minimisation de l’exposition et contrôle des données 20 %; prérequis actuellement vérifiables 20 %; gouvernance/traçabilité 20 %; réversibilité et absence d’engagement financier irréversible 15 %.

| Option | Adéquation 25 | Exposition/données 20 | Prérequis 20 | Gouvernance 20 | Réversibilité 15 | Score / 100 |
|---|---:|---:|---:|---:|---:|---:|
| **M1 — MVP vertical, local-first, un scope/une tâche/un modèle, manifeste, revue humaine, batch local isolé** | 5 | 4 | 2 | 4 | 4 | **77** |
| M2 — simulation uniquement avec fixtures C0; aucun modèle/target réel | 1 | 5 | 5 | 3 | 5 | 72 |
| M3 — plateforme multi-composants managée/cloud (provider non précisé) | 4 | 2 | 2 | 3 | 2 | 54 |
| M4 — orchestration distribuée Kubernetes/KServe | 4 | 3 | 1 | 4 | 1 | 55 |

**Calcul M1 :** `5/5×25 + 4/5×20 + 2/5×20 + 4/5×20 + 4/5×15 = 77`. M1 est **RECOMMENDED / CONDITIONAL** : son score reflète l’alignement de la tranche locale, pas la disponibilité d’une machine/équipe; ces prérequis restent à vérifier. M2 est un repli documentaire si une autorisation ou un artefact n’existe pas, mais **ne satisfait pas** l’objectif de démonstration réelle contrôlée et ne prouve aucune qualité de modèle. M3 et M4 sont pénalisées par les inconnues de contrat, région, coût, transferts, capacité et exploitation; l’utilisateur a confirmé l’absence des éléments Kubernetes/Gateway API, BentoCloud et backend/registry MLflow discutés (SRC-141), sans que cela constitue un inventaire complet.

### 2.3 Topologie d’architecture

**Poids :** adéquation à un workflow unique 20 %; séparation des privilèges 20 %; faible charge opérationnelle/prérequis 25 %; traçabilité et séparation des décisions 15 %; réversibilité/portabilité 10 %; chemin d’évolution 10 %.

| Option | Workflow 20 | Séparation 20 | Charge 25 | Traçabilité 15 | Réversibilité 10 | Évolution 10 | Score / 100 |
|---|---:|---:|---:|---:|---:|---:|---:|
| **A1 — noyau modulaire (monolithe modulaire) + un runner de tâche isolé** | 5 | 4 | 5 | 4 | 4 | 4 | **89** |
| A2 — services distribués, queue et workers multiples | 4 | 5 | 1 | 4 | 2 | 5 | 67 |
| A3 — plateforme managée intégrée, fournisseur non déterminé | 3 | 2 | 3 | 3 | 1 | 3 | 52 |
| A4 — plateforme entièrement construite sur mesure | 4 | 3 | 1 | 3 | 4 | 2 | 54 |

**Calcul A1 :** `5/5×20 + 4/5×20 + 5/5×25 + 4/5×15 + 4/5×10 + 4/5×10 = 89`. Recommandation : A1, limitée à un contrôle logique simple et un worker/batch isolé; aucune queue distribuée ni microservice pour le MVP. La séparation d’un processus de calcul est une exigence de conception proposée, pas la preuve qu’un sandbox ou worker existe. A2 peut devenir pertinent si concurrence, séparation de confiance ou plusieurs équipes sont confirmées; A3 exige une décision provider/données/contrat; A4 crée une charge d’exploitation sans besoin démontré. Voir R12 et SRC-199/200.

### 2.4 Traçabilité et suivi des expériences

**Poids :** ajustement à un run/une tâche 20 %; provenance explicite 20 %; séparation de l’approbation humaine 15 %; faible charge opérationnelle au vu des inconnues 25 %; portabilité/réversibilité 10 %; collaboration/évolution 10 %.

| Option | Ajustement 20 | Provenance 20 | Gouvernance 15 | Charge 25 | Portabilité 10 | Évolution 10 | Score / 100 |
|---|---:|---:|---:|---:|---:|---:|---:|
| **T1 — manifeste de run versionné + dépôt contrôlé à choisir par owner** | 5 | 4 | 4 | 4 | 5 | 2 | **82** |
| T2 — MLflow OSS + runner simple et backend/stores gouvernés | 4 | 5 | 3 | 3 | 4 | 5 | 78 |
| T3 — DVC/Git-natif pour données/pipelines + remote/Studio éventuels | 3 | 4 | 3 | 2 | 3 | 4 | 61 |
| T4 — registry sur mesure | 3 | 3 | 2 | 1 | 4 | 3 | 49 |

**Calcul T1 :** `5/5×20 + 4/5×20 + 4/5×15 + 4/5×25 + 5/5×10 + 2/5×10 = 82`. T1 est **RECOMMENDED** pour un unique parcours de démonstration : format manifeste d’abord, stocké uniquement dans un emplacement que le propriétaire aura autorisé; cela ne choisit ni filesystem, base, repo, région ou partage. T2 est le **fallback crédible** si le besoin de recherche multi-runs/collaboration/versions est confirmé et si backend, artifact store, accès, backup, owner et coût sont approuvés. MLflow fournit des fonctions utiles, mais son registry auto-hébergé requiert un backend SQL selon SRC-121; les alias sont des pointeurs, pas une preuve de rollback actif (SRC-136). T3 reste conditionnel au besoin Git-natif confirmé; remotes/Studio et leurs accès sont des gates, et l’issue DVC-data #674/PR #675 restent ouverts (SRC-210). Pas de registry custom pour le MVP.

### 2.5 Données de démonstration

**Poids :** adéquation au brief/cas R3 30 %; valeur pour démontrer la chaîne MLOps 25 %; provenance/droits établissables 15 %; sémantique des labels validable 15 %; minimisation/confidentialité/ressources 15 %.

| Option de cadrage | Adéquation 30 | Valeur workflow 25 | Provenance/droits 15 | Sémantique 15 | Minimisation 15 | Score / 100 |
|---|---:|---:|---:|---:|---:|---:|
| **D1 — C1/UCI Phishing Websites, uniquement comme démonstration technique conditionnelle** | 5 | 5 | 2 | 1 | 4 | **76** |
| D0 — fixtures synthétiques C0 | 2 | 4 | 5 | 4 | 5 | 74 |
| D2 — PhiUSIIL (C2) | 4 | 3 | 2 | 3 | 3 | 63 |
| D3 — données/logs internes (C3) | 5 | 4 | 1 | 2 | 1 | 62 |

**Calcul D1 :** `5/5×30 + 5/5×25 + 2/5×15 + 1/5×15 + 4/5×15 = 76`. D1 est **CONDITIONAL**, de peu devant D0, car le cadrage R3 désigne C1 comme candidat principal pour la démonstration. Cela ne valide pas l’usage du CSV pour la nouvelle portée MVP : l’autorisation R5 existante couvre son périmètre antérieur seulement. Il faut confirmation de finalité, droits/provenance et autorisation distincte avant toute utilisation future. `result=-1/1` reste opaque; aucune classe « phishing/légitime », qualité métier, seuil ou performance n’est revendiquée. D0 sert aux fixtures et aux tests documentaires/synthétiques autorisés ultérieurement; seul D0 disponible signifie simulation, pas validation d’un vrai modèle. D2/D3 ne sont pas recommandés pour le MVP au vu des enjeux de provenance, URL/données internes et droits (R3/R5, SRC-079/080, Q-021/Q-067).

### 2.6 Mode de déploiement/démonstration

**Poids :** adéquation à une démonstration contrôlée un modèle 25 %; prérequis confirmés 20 %; minimisation des flux/exposition 20 %; faible charge et retour arrière 15 %; gouvernance/traçabilité humaine 10 %; portabilité et absence d’engagement de coût 10 %.

| Mode | Ajustement 25 | Prérequis 20 | Exposition 20 | Charge/retour 15 | Gouvernance 10 | Portabilité/coût 10 | Score / 100 |
|---|---:|---:|---:|---:|---:|---:|---:|
| **E1 — exécution batch/CLI locale, non-production et isolée; aucun listener réseau** | 5 | 2 | 5 | 4 | 4 | 3 | **79** |
| E2 — serving local MLflow, privé/non-public | 4 | 2 | 4 | 3 | 4 | 3 | 67 |
| E3 — endpoint local FastAPI mince, privé/non-public | 4 | 2 | 4 | 3 | 3 | 4 | 67 |
| E4 — service BentoML local, orchestration/rollback externe | 4 | 2 | 3 | 2 | 3 | 3 | 58 |
| E5 — KServe/Kubernetes + Gateway API | 4 | 1 | 3 | 1 | 4 | 1 | 49 |

**Calcul E1 :** `5/5×25 + 2/5×20 + 5/5×20 + 4/5×15 + 4/5×10 + 3/5×10 = 79`. E1 est **RECOMMENDED / CONDITIONAL** comme démonstration batch locale non-production, sans endpoint public et après autorisations propres à la donnée, au modèle, à l’opérateur et à la cible. La disponibilité matérielle locale n’est pas vérifiée (note 2). Le mode batch n’équivaut pas à un service en ligne : si le métier exige une API synchrone, la portée doit être arbitrée (Q-075). E3 est un fallback de modalité seulement si cette exigence est confirmée, si la revue de dépendances (dont Starlette/CVE-2026-48710) passe et si une stratégie distincte d’authentification, de health-check et de rollback est autorisée. E2 n’est pertinent que si le modèle est vraiment empaqueté au format MLflow et si backend/store/autorisation sont approuvés; un alias MLflow seul n’est pas rollback. E4 garde l’incertitude CGNAT 1.4.40 et ne fournit pas de rollback auto-hébergé établi; les fonctions BentoCloud sont managées et impliqueraient un provider/transfert. E5 est différé faute de cluster/Gateway API et d’une release de correctif SSRF confirmée. Sources : R7, SRC-132–140 et SRC-208–212. Si E1 ne peut être autorisé, E0 simulation seule est un **fallback de préparation**, non une réussite de démonstration réelle.

### 2.7 Modalité de revue humaine : CLI/rapport ou interface

**Poids :** adéquation à une revue humaine mono-scope 30 %; faible effort/prérequis d’interface 25 %; minimisation de l’exposition et complexité d’accès 20 %; accessibilité et clarté des retours 15 %; réversibilité/évolution 10 %.

| Option | Revue 30 | Prérequis 25 | Exposition 20 | Accessibilité/feedback 15 | Évolution 10 | Score / 100 |
|---|---:|---:|---:|---:|---:|---:|
| **I1 — CLI locale + rapport lisible pour la revue humaine** | 4 | 5 | 5 | 3 | 3 | **84** |
| I2 — petite interface de revue locale, sans action active | 5 | 2 | 3 | 2 | 4 | 66 |
| I3 — interface web interne avec service/réseau | 5 | 1 | 1 | 3 | 5 | 58 |

**Calcul I1 :** `4/5×30 + 5/5×25 + 5/5×20 + 3/5×15 + 3/5×10 = 84`. I1 est la **modalité d’interaction recommandée par défaut** pour le MVP étroit, à confirmer avec les personnes qui feront la revue : elle ne nécessite ni UI/front-end ni listener réseau et produit une sortie humaine inspectable. Le fondement est documentaire (R13 BPL-111–113; Q-059–064; R15-REQ-018/019/021) : aucun utilisateur, tâche, rôle ou test n’est confirmé. Ce score ne prouve ni disponibilité d’un terminal, ni compétence, ni accessibilité adaptée aux utilisateurs réels. I2 est une **alternative conditionnelle** si la validation des tâches montre un besoin d’interaction/lecture persistante et si un owner, l’identité, l’accessibilité et les ressources sont autorisés; son score faible en prérequis reflète l’absence de tout utilisateur/UI déjà confirmé. I3 est différée, car elle ajoute une frontière réseau, des rôles/session, sécurité et exploitation sans besoin établi. Le batch d’inférence reste CLI/local dans E1; le rapport sert à la revue, pas à l’exécution.

## 2.8 Sensibilité et limites des notes

- Les scores **D1 = 76** et **D0 = 74** sont quasi ex aequo; une pondération plus forte des droits ou de la validité sémantique ferait gagner D0. La recommandation reste donc un hybride séquencé : fixtures C0 pour la logique et C1 seulement après gates. Aucun score ne résout `result=-1/1`.
- T1 = 82 et T2 = 78 sont proches. Si plusieurs équipes, requêtes historiques, comparaison multi-runs ou collaboration sont confirmées et qu’un backend/owner existe, MLflow peut devenir le choix recommandé; sinon le coût opérationnel documenté favorise le manifeste.
- E1 gagne car aucun besoin d’API en ligne n’est confirmé. Une exigence métier de prédiction interactive peut changer le classement, mais nécessite identity, réseau, versionnage, support et rollback au niveau de la cible.
- I1 CLI + rapport gagne sur I2/I3 surtout parce qu’aucune tâche/revue ni utilisateur UI n’est établi. Une préférence documentée des reviewers, un besoin de comparaison persistante ou des contraintes d’accès terminal pourraient changer les notes; aucun score ne remplace une consultation autorisée.
- M1 n’est recommandé que si son blocage local (ressources/owner/permissions) est levé. Si ce n’est pas possible, M2 garde les portes fermées et reste clairement étiquetée simulation; elle ne doit pas être présentée comme démonstration réelle ou modèle validé.
- Ces classements sont sensibles aux préférences et informations manquantes; aucune valeur chiffrée ne remplace une décision de l’autorité. Les owners devraient revoir les critères/poids et consigner les objections avant adoption.

## 2.9 Historique des alternatives examinées (non retenues comme recommandation principale)

Le tableau conserve les alternatives, raisons et triggers de réexamen. **« Différée » ou « non retenue » décrit le classement de cette recommandation, pas un rejet ou une décision de l’organisation.** Les scores sont ceux calculés au 28-10-2026; une nouvelle décision peut modifier critères, poids et rang.

| Domaine / option | Score ou statut comparatif | Disposition de la recommandation actuelle | Motif et condition de réexamen |
|---|---:|---|---|
| MVP M2 — simulation C0 uniquement | 72/100 | Repli quand un gate d’usage réel manque; ne satisfait pas la démonstration réelle. | Fixtures utiles aux états/workflow; réexaminer la démo réelle après data/runner/cible/owner autorisés. |
| MVP M3 — plateforme managée/cloud | 54/100 | Différée, aucun provider envisagé comme choisi. | Contrat, région, coûts/transferts, identité et owner inconnus; R11 + due diligence si besoin externe confirmé. |
| MVP M4 — orchestration Kubernetes/KServe distribuée | 55/100 | Différée. | Cluster, Gateway API, équipe/capacité et release de correctif établis manquants; réexaminer si environnement existant et owner prouvés. |
| Topologie A2 — services + queue/workers | 67/100 | Différée pour le MVP. | Surcoût d’exploitation/concurrence; réexaminer avec volume, équipes ou séparation de confiance établis. |
| Topologie A3/A4 — service managé / construit sur mesure | 52/54 | Non retenues comme recommandation principale. | A3 requiert un provider/contrat; A4 crée charge d’architecture/ops; réexaminer à partir d’une exigence et capacité réelle. |
| Traçabilité T2 — MLflow | 78/100 | Fallback crédible au manifeste, pas le choix courant. | Collaboration, historique multi-run ou registry confirmé + backend/store/access/backup/owner approuvés. |
| Traçabilité T3 — DVC; T4 — registry custom | 61/49 | Conditionnel / non recommandé. | DVC si besoin Git-natif confirmé et remotes gouvernés; custom uniquement avec capacité d’entretien démontrée. |
| Données D0 — fixtures C0; D2/D3 — PhiUSIIL/données internes | 74/63/62 | C0 reste repli/fixtures; D2/D3 hors MVP. | C1 ne dépasse C0 que de 2 points et reste soumis aux gates R5; D2/D3 exigent des preuves distinctes de droits, mapping et minimisation. |
| Modalité I2/I3 — UI locale / web interne | 66/58 | Non requise dans le MVP par défaut; I2 conditionnelle aux tâches. | Besoin confirmé par les reviewers, owner, identité, accessibilité et ressources; I3 exige en plus un mandat réseau/service. |
| Serving E2–E5 — MLflow, FastAPI, BentoML, KServe | 67/67/58/49 | Non retenu par défaut face au batch local E1 (79); E3 n’est qu’une option si besoin synchrone confirmé. | Satisfaire les besoins réels de serving et les gates identité/réseau/dépendances/rollback/capacité selon la technologie. |

Aucune alternative n’a été installée, exécutée, achetée ou formellement rejetée par le directeur. Cette table garde l’historique analytique et évite qu’une option différée soit confondue avec un choix approuvé.

## 3. Tableau des décisions/gates

| Repère | Décision à prendre par l’autorité compétente | Questions/risques liés | Preuve ou sortie nécessaire avant gate suivant | Autorité/fonction à désigner | État actuel |
|---|---|---|---|---|---|
| DA-01 | Confirmer le problème, le processus actuel, les bénéficiaires et la valeur. | Q-005/Q-010/Q-059; RSK-082/087. | Problème défini, source, baseline mesurée ou explicitement indisponible, méthode et critères. | Directeur/owner métier. | OPEN — aucune validation métier. |
| DA-02 | Approuver, modifier ou rejeter chacune des 25 exigences R15 et sa portée. | Q-072/Q-073/Q-074; RSK-081/082/088. | Disposition datée par ID, motif, version, owner, critère, priorités et exceptions. | Directeur; owners par domaine. | OPEN — toutes non approuvées. |
| DA-03 | Nommer l’autorité de baseline, change control, arbitrage et signataire de recette. | Q-065/Q-072; RSK-088. | Autorité/délégation écrite, règles de versionnage, revues et recours. | Directeur/commanditaire. | OPEN — aucune autorité/owner nominatif fourni. |
| DA-04 | Confirmer ou rejeter l’hypothèse de plateforme, son audience et son usage. | Q-005/Q-008/Q-059. | Scope, parties prenantes, processus, catégories de données et conséquences. | Directeur/owner produit/métier. | OPEN — aucun utilisateur/usage confirmé. |
| DA-05 | Statuer sur C1/C0 et la portée des données de démonstration; ne pas étendre R5 implicitement. | Q-002/Q-021/Q-034/Q-067; RSK-084/085. | Source primaire, droits, finalité, mapping et autorisation propre au fichier exact. | Directeur, data owner, juridique/sécurité. | BLOCKED — C1 recommandé conditionnellement; `result=-1/1` opaque. |
| DA-06 | Approuver les critères ML, protocole, baseline, supports, seuils et coûts d’erreur. | Q-010/Q-065/Q-067; RSK-087. | Mapping autorisé, protocole versionné, population et oracle signé. | Owner métier + ML/data owner + signataire. | BLOCKED — aucune valeur métier approuvée. |
| DA-07 | Nommer les rôles, permissions, séparation des tâches, identité et délégations. | Q-031/Q-054/Q-060; RSK-085/088. | Matrice d’accès/autorité, révocation, durée et mécanisme d’identité. | Directeur, IT/IAM, sécurité, owners métier. | OPEN — aucun IdP, compte ou rôle confirmé. |
| DA-08 | Décider s’il faut adopter la recommandation de topologie locale modulaire, manifeste-first et runner isolé, ou la modifier. | Q-031–033/Q-053–058; RSK-064/083/090. | Besoin, ressources, store/owner, isolation, accès, coût et conditions d’évolution revus; ADR uniquement après décision réelle. | Directeur/architecture/IT à désigner. | RECOMMENDED — pas de sélection/ADR; décision réservée. |
| DA-09 | Définir provider, région, compte, domaine, budget, achat, support et charges, si un service externe est retenu. | Q-046–052; RSK-059/060/062. | Inventaire autorisé, devis/prix revalidés, volumes, taxes/change, responsabilité et plafond. | Direction, finance/achats, owner infra. | OPEN — aucun fournisseur, budget, compte ou devis. |
| DA-10 | Confirmer la cible batch non-production, son propriétaire, l’exposition, le plan d’arrêt et le mandat de démo. | Q-001/Q-066/Q-070/Q-068; RSK-003/085/089. | Cible/version, environnement, mode, fenêtre, données, opérateur, limites, incident et retrait. | Owner de cible/sécurité/commanditaire. | BLOCKED — aucun target ni mandat réel. |
| DA-11 | Définir classification, stockage, logs, preuves, rétention, suppression et lieu. | Q-032/Q-033/Q-069; RSK-083. | Politique approuvée, scope minimal, owner et destination autorisée. | Data owner/sécurité/juridique/records. | OPEN/BLOCKED — aucune destination ou rétention confirmée. |
| DA-12 | Fixer accessibilité, juridiction, langue, audience, UI et revue autorisée. | Q-059–064; RSK-072/088. | Juridiction/niveau/critères, tâches, plateforme, protocole et permission. | Direction/produit/accessibilité/juridique. | OPEN — WCAG 2.2 candidate; aucun test/user. |
| DA-13 | Fixer exploitation, monitoring, incidents, support, horaires et disponibilité. | Q-042/Q-051/Q-066; RSK-088. | RACI nominatif, compétences/capacité, runbook, sources et SLA si besoin. | Directeur, owner service/ops/sécurité. | OPEN — aucun owner/canal/astreinte/SLA. |
| DA-14 | Fixer backup/restore, propriétaire, fréquence/rétention et RPO/RTO. | Q-050/Q-071; RSK-087/088. | Politique, cible isolée, autorisation distincte de restore, critères/mesures et preuve. | Data owner/plateforme/ops/sécurité. | BLOCKED — aucune backup ni cible confirmée. |
| DA-15 | Décider la disposition officielle du dossier R16 et autoriser ou refuser explicitement une prochaine phase. | Q-072/Q-074; RSK-089. | Décision du directeur sur la version exacte; portée, réserves, owners, échéance et actions permises. | Directeur exclusivement pour approbation finale du dossier/GO. | OPEN — dossier `PRÊT SOUS RÉSERVE`; aucune décision directeur. |
| DA-16 | Examiner ou réviser les options, les poids, les notes et les déclencheurs de changement de la recommandation MVP. | Q-075; RSK-090. | Disposition par option (adopter/modifier/rejeter/différer), owners, preuves, conditions et scores révisés si nécessaire. | Directeur et owners métier/technique/données/sécurité/finance. | OPEN — scores proposés, non validés. |

## 4. Questions ouvertes à ne pas confondre

Q-072/Q-073 restent les questions R15 sur l’autorité de baseline et l’arbitrage des priorités. `Q-074` porte la disposition officielle du dossier et l’autorisation de suite. `Q-075` porte spécifiquement sur l’acceptation, la modification ou le rejet du MVP recommandé (notamment C1 conditionnel/C0 repli, manifeste-first, batch local, CLI + rapport vs UI), des critères/poids/notes et des conditions qui feraient évoluer le choix. Ni Q-074 ni Q-075 ne suppose que le directeur a été contacté.

Les questions R1–R14 restent ouvertes selon leurs registres. Leur reprise ici ne les clôt pas. Les statuts `BLOCKED`, `NOT RUN`, `REVIEW REQUIRED` et `NOT APPLICABLE` des cas R14 sont immuables dans cette matrice tant qu’aucun nouvel essai autorisé n’est prouvé.

## 5. Séquence de décision proposée pour revue (non approuvée)

1. **Confirmer le problème et la valeur** : propriétaire métier, processus actuel, bénéficiaires et mesure de succès; si le problème n’est pas démontré, arrêter ou recadrer.
2. **Décider le périmètre et les données** : C1/C0, finalité, droits, mapping et labels; l’autorisation R5 ne s’étend pas à un nouvel usage.
3. **Réviser la recommandation** : comparer les matrices/poids et décider batch local vs simulation; documenter tout besoin d’API ou de service.
4. **Approuver exigences et responsabilités** : disposition de chaque R15-REQ, priorité, owner, approbateur, sécurité, exploitation, UX et budget.
5. **Versionner la décision** : modifier les registres, exigences et documents touchés; préserver notes, scores et alternatives rejetées dans l’historique.
6. **Autoriser séparément la phase suivante** : tout travail/test/implémentation exige un mandat qui nomme actes, systèmes, versions, environnement, données, limites, opérateur, preuve et arrêt.

Cette séquence est une recommandation documentaire, pas un processus adopté. Aucun acte ne démarre par la seule acceptation de la recommandation ou la lecture du dossier.

## 6. Réponse minimale attendue de la direction

Pour éviter une approbation tacite, consigner au minimum :

- décision sur le dossier : approuvé / approuvé sous réserves explicites / refusé / corrections requises;
- identité et rôle de l’autorité, date et référence/version exacte examinée;
- statut de chacune des 25 exigences R15, y compris les rejets et exigences différées;
- décision séparée sur M1–M4 et la tranche MVP, données C1/C0, T1/T2, E1/E3 et I1/I2 (CLI/rapport vs UI); modifications de poids, notes ou critères si demandées;
- justification des conditions, trigger/fallback, owners et échéance de revue; aucun choix implicite de fournisseur, stockage, identité, endpoint ou environnement;
- réserves/risques acceptés uniquement par l’autorité habilitée, avec durée/revue;
- portée de toute activité suivante et actions qui restent interdites.

Sans cette réponse vérifiable, garder le dossier et les exigences non approuvés et s’arrêter. La revue par l’utilisateur ou la présence du fichier dans le workspace n’équivaut pas à cette décision.
