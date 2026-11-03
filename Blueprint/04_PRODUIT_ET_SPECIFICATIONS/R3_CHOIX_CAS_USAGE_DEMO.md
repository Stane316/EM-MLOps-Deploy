# Choix du cas d’usage de démonstration — EM MLOps Deploy

**Phase :** R3 — Cas d’usage, objectifs et indicateurs  
**Date :** 26 octobre 2026  
**Statut :** R3 documentaire autorisée par l’utilisateur ; recommandations préliminaires validées par l’utilisateur pour cadrer le projet. **Non approuvé par le directeur / propriétaire métier.**  
**Usage :** décision de cadrage pour les recherches suivantes ; ce document n’autorise ni données, ni entraînement, ni code, ni déploiement.

## 1. Décision de cadrage

### Cas principal retenu pour la démonstration documentaire

**C1 — démontrer le cycle MLOps d’un classificateur de sites de phishing à partir de caractéristiques tabulaires pré-calculées, avec UCI Phishing Websites (2015) comme candidat de données à auditer ultérieurement.**

Le but principal de la démonstration est de prouver la **traçabilité et le contrôle du cycle de vie d’un modèle** — entrée de données autorisée, run reproductible, évaluation, provenance, revue humaine et promotion contrôlée — et non de prétendre livrer un détecteur de phishing opérationnel.

### Repli, mode d’entraînement et périmètre

- **Repli : C0, cycle synthétique indépendant**, si le candidat UCI ne passe pas l’audit de fichier, de provenance, de licence/attribution, de pertinence ou d’autorisation. Un résultat synthétique montre le workflow, pas une qualité prédictive réelle.
- **Stratégie d’entraînement recommandée : hybride.** Exercices d’intégration/erreur sur fixtures synthétiques, complétés, seulement après les gates R5, par un entraînement baseline réel, limité et reproductible sur le candidat public autorisé. Si une condition manque, rester en simulation et le déclarer.
- **Périmètre démo MVP :** une organisation, une tâche de classification tabulaire, une version de modèle de référence, un utilisateur technique interne hypothétique, une approbation humaine et un parcours de promotion contrôlé. L’audience et les rôles réels restent à confirmer.
- **Sortie illustrative :** score/classe selon les labels du fichier et les métriques associées ; le mapping de la cible et la classe positive doivent être vérifiés dans les métadonnées/fichiers autorisés avant toute évaluation.
- **Action aval :** revue humaine de la preuve de modèle et de sa promotion. Aucune décision automatique de blocage, réponse à incident ou action contre un utilisateur/système.

**Validation :** l’utilisateur a donné son feu vert à R3 et validé les recommandations préparatoires en fonction de leur efficacité pour le projet. Cette validation permet de retenir C1/C0/hybride comme direction documentaire. Elle ne vaut pas approbation du directeur, permission du propriétaire des données, validation juridique, autorisation de télécharger/traiter le dataset, ni approbation d’un déploiement.

## 2. Pourquoi ce cas est le meilleur candidat documentaire à ce stade

1. Le brief du projet cite explicitement le **phishing** parmi les cas de cybersécurité envisagés, à côté des anomalies et de la classification d’alertes. Cela fournit un lien direct avec le besoin fourni, sans supposer un incident ou client réel (R1, `ETAT_DES_LIEUX_BESOINS.md`).
2. La fiche UCI décrit un jeu **tabulaire de classification** de 11 055 instances et 30 caractéristiques entières, déposé en 2015, sous CC BY 4.0. Ce profil est plus simple à cadrer pour une preuve de cycle que des pages Web collectées en direct ou des logs d’entreprise (SRC-025, reconsultation SRC-079).
3. Le format pré-calculé peut limiter l’exposition aux risques propres à la collecte en direct (requêtes réseau, contenu actif ou secret, URL identifiantes). Cela doit toutefois être confirmé par l’audit ultérieur du fichier : la fiche publique ne suffit pas à qualifier toutes les colonnes ou droits.
4. L’objectif MLOps demeure valable même si les scores sont modestes : le succès de cette phase de projet est la preuve vérifiable de provenance, d’évaluation, d’approbation et de gestion du cycle, pas un record de précision.
5. La page UCI elle-même rapporte la difficulté à disposer de jeux d’entraînement fiables et l’absence d’accord sur des caractéristiques définitives du phishing. Le jeu est donc un **support pédagogique daté**, pas une référence terrain ni une validation de capacité de détection (SRC-079).

## 3. Comparaison des familles de cas citées dans le brief

| Famille | Lien au brief | Données, labels et évaluation | Faisabilité/risque relatif | Conclusion R3 |
|---|---|---|---|---|
| **Classification de phishing** | Explicitement citée ; un candidat public tabulaire documenté existe. | UCI offre des caractéristiques et une tâche de classification, mais la distribution des labels, les doublons, la provenance au niveau des fichiers et le mapping exact de la cible restent à auditer. Le jeu date de 2015. | Comparativement simple et bornable en calcul si une baseline tabulaire suffit ; risques de données/validité modérés tant que le fichier est non audité. Aucun coût ou temps chiffré. | **Recommandé comme cas principal de démonstration**, avec claims strictement limités. |
| **Détection d’anomalies** | Explicitement citée. | Il faut définir l’événement rare, la notion de normalité, les périodes/sous-populations, la vérité terrain et la réponse opérateur. Aucun flux, dataset ou baseline n’est confirmé. | Peut nécessiter une définition du comportement normal et des labels différés ; les métriques et faux positifs sont difficiles à interpréter sans contexte d’exploitation. | À différer faute de scénario et de données/labels documentés ; réévaluable si le propriétaire métier démontre un besoin prioritaire. |
| **Classification/triage d’alertes** | Explicitement citée et potentiellement proche d’une opération cyber. | Exige une taxonomie d’alertes, une source, des labels cohérents, un propriétaire, des règles de confidentialité et une mesure du coût d’erreur. Aucun de ces éléments internes n’est fourni. | Plus de travail d’autorisation, d’intégration, d’étiquetage et de gouvernance ; risque élevé avec alertes/logs réels. Une version synthétique testerait l’interface, pas la pertinence opérationnelle. | À ne pas retenir pour le MVP préparatoire sans besoin, propriétaire et données autorisées. |

La comparaison ne signifie pas que le phishing soit le besoin actuel de l’entreprise ; elle priorise seulement le candidat le plus justifiable par les éléments disponibles pour une démo reproductible.

## 4. Comparaison des sources de données candidates

| Option | Faits publics vérifiés | Valeur pour le workflow | Risques/conditions | Position |
|---|---|---|---|---|
| **C0 — données synthétiques indépendantes** | Jeu à générer éventuellement plus tard ; aucune génération faite. | Contrôle complet du schéma et utile pour les scénarios d’échec, d’approbation et de promotion. | Ne prouve ni labels réels, ni pertinence, ni généralisation. Ne pas dériver les exemples de données réelles. | **Repli approuvé comme option de prudence** si C1 est bloqué ; pas une preuve de performance de phishing. |
| **C1 — UCI Phishing Websites** | 11 055 instances, 30 caractéristiques entières, classification, fiche déposée en 2015 ; absence de valeurs manquantes annoncée sur la fiche ; CC BY 4.0 (SRC-079). | Dataset statique petit en comparaison des autres options documentées ; bon support pour versionner une entrée, entraîner une baseline, évaluer et tracer un run, sous réserve d’audit. | Ancien et non représentatif à lui seul d’attaques actuelles. La fiche exprime elle-même les limites de fiabilité des jeux du domaine. Pas de téléchargement, inspection des colonnes/fichier, licence complète ou présence de données/tiers vérifiés. | **Candidat principal recommandé pour R5**, mais statut data `NOT AUTHORIZED / NOT AUDITED`. |
| **C2 — UCI PhiUSIIL** | 235 795 instances, 54 caractéristiques ; les instances représentent URLs et pages Web ; la fiche annonce une colonne URL, un CSV de 54,2 MB, un ZIP de 14,7 MB, une classe 1 légitime/0 phishing, et CC BY 4.0 (SRC-080). | Plus récent (dépôt 2024) et plus proche d’un contexte URL/Web ; peut permettre une étude ultérieure si un tel flux est réellement visé. | Contient des URLs/pages et des caractéristiques issues d’URL/code source ; audit plus exigeant de provenance, identifiants, droits, fuites et fraîcheur. Plus volumineux et plus coûteux en revue. La licence ne règle pas vie privée ou droits tiers. | Alternative V2/recherche, **pas retenu pour le MVP** faute de besoin d’URL/Web et d’audit. |
| **C3 — alertes, logs ou télémétrie internes** | Aucun dataset, propriétaire, contrat, traitement ou rôle interne confirmé. | Pourrait être plus proche d’un flux opérationnel seulement si le besoin est confirmé. | `BLOCKED` : permission, classification, personnes, clients, rétention, destination et obligations inconnus. | Exclu du MVP préparatoire ; aucun accès/copie/traitement. |

**Point licence :** CC BY 4.0 exige notamment une attribution et ne tranche pas la présence de données personnelles, de droits de tiers, d’obligations contractuelles, de la provenance ni l’autorisation interne. La page UCI ne constitue pas à elle seule une approbation d’usage par EM MLOps (SRC-062, SRC-079–080).

## 5. Comparaison des méthodes de démonstration de l’entraînement

| Mode | Utilité démonstrative | Coût/effort relatif | Limite | Décision de cadrage |
|---|---|---|---|---|
| **Simulation seule** | Montre orchestration, états, métadonnées et approbations ; peut tester les erreurs d’intégration. | Risque de données et acquisition le plus bas ; calcul minimal si fixtures statiques. | Ne démontre pas qu’un apprentissage/une évaluation réels fonctionnent ni que la tâche est utile. | Repli si le dataset ou l’autorisation est indisponible ; marquer `SIMULÉ` et ne pas appeler cela entraînement réel. |
| **Entraînement réel limité et reproductible** | Prouve qu’un modèle de référence peut être entraîné/évalué et relié à son entrée, sa configuration et son résultat. | Le plus direct, probablement modeste pour un tableau et une baseline simple ; aucun benchmark, machine ou coût réel évalué. | Nécessite permission/audit et contrôle fuite/labels ; dataset ancien ; aucun résultat ne prouve la production. | Possible en R5 seulement après gates séparées d’autorisation et d’audit. |
| **Hybride** | Synthetic/fixtures pour intégrer et tester les étapes, puis un run réel petit et borné sur C1 si autorisé. | Un peu plus de préparation que simulation seule ; meilleure séparation entre fiabilité du système et qualité prédictive. | Le run réel demeure conditionnel et doit être présenté comme académique/pédagogique. | **Mode recommandé et validé par l’utilisateur pour le cadrage du MVP**, sous conditions. Si une gate échoue, revenir à simulation seule. |

Aucune estimation de prix, de durée ou de capacité n’est avancée : calendrier, matériel, comptes, versions, coûts d’exploitation et ressources demeurent inconnus. Le catalogue commercial de matériel n’est pas un inventaire interne (SRC-073).

## 6. Frontières du cas d’usage et exclusions

### Inclus dans le scénario à spécifier

- Référencer une source de données et une version/configuration sans déposer de contenu confidentiel.
- Décrire un pipeline de préparation/entraînement/évaluation de référence, avec version du code, configuration, environnement et métriques.
- Enregistrer un modèle/artefact et ses métadonnées, évaluation et limites.
- Montrer une étape de revue/approbation humaine et des statuts de promotion explicites.
- Distinguer chaque action simulée de toute action réellement exécutée ; définir une cible de démonstration contrôlée ultérieurement avec autorisation distincte.

### Exclus du MVP proposé

- Détection en direct d’URL/page Web ou collecte réseau.
- Données client, logs internes, alertes de production, emails, secrets ou identifiants.
- Décision automatique de blocage, réponse à incident ou action sur une personne/système.
- Promesse de détection opérationnelle, disponibilité 24/7, SLA ou performance actuelle.
- Multi-tenant, intégration avec EM-AUTH, EM-CYBERSENTINEL AI ou EM-DEVPILOT AI, réentraînement automatique ou choix de cloud/stack.

## 7. Acteurs, objectifs opérationnels et indicateurs à définir

| Élément | Proposition de cadrage | Statut |
|---|---|---|
| Utilisateur primaire | Ingénieur/technicien ML/MLOps interne qui soumet et suit un run. | Hypothèse de persona ; existence et identité à confirmer. |
| Rôle de contrôle | Approbateur technique/sécurité avant promotion ; possiblement une personne qui cumule un rôle dans un MVP restreint. | Proposition ; pouvoir de décision et séparation réels à confirmer. |
| Utilisateur d’une prédiction | Aucun utilisateur/analyste aval pour la démonstration initiale ; l’action consiste à examiner la preuve du modèle. | Limite de portée proposée. |
| Objectif principal de plateforme | Démontrer la traçabilité d’un modèle cyber depuis un run de référence jusqu’à une promotion contrôlée, sans masquer les étapes simulées ou non exécutées. | Recommandation acceptée par l’utilisateur pour le cadrage ; propriétaire métier/directeur à confirmer. |
| Valeur métier | Réduire les transferts opaques et rendre une version vérifiable ; mesurer un éventuel gain de délai seulement après baseline du processus actuel. | Valeur candidate, non mesurée. |

Les mesures et cibles sont précisées dans `OBJECTIFS_ET_KPI.md`. Aucune performance numérique n’est promise par ce choix de cas.

## 8. Conditions avant une étape ultérieure

1. **R5 — données et modèle :** nouvelle autorisation de phase, audit du fichier/schema/labels/provenance/droits/fuites, confirmation de l’attribution, propriétaire et autorisation écrite pour le cas d’usage ; environnement de calcul identifié. Aucun téléchargement/entraînement n’est autorisé par ce document R3.
2. **R7 — déploiement :** identifier cible non-production, propriétaire, compte, exposition, opérations permises, healthcheck, rollback et autorisation écrite distincte. Aucun endpoint ou sous-domaine n’est sélectionné.
3. **Cahier des charges/code :** validation par le directeur requise avant tout code produit (DEC-005).
4. **Juridique/APDP :** appliquer les gates R2 au contenu et au flux réellement envisagés ; demander avis si le scénario le déclenche.

## 9. Critères R3 et décision

| Critère | Résultat R3 |
|---|---|
| Un cas principal recommandé | **Satisfait au niveau documentaire : C1/UCI, validé par l’utilisateur comme recommandation de cadrage.** L’approbation du propriétaire métier/directeur reste à confirmer. |
| Population, tâche, labels, erreurs, métriques définis ou signalés comme bloqués | Tâche candidate de classification décrite ; population réelle, mapping et distribution des labels, coût d’erreur et seuils `À CONFIRMER / R5`. |
| Objectifs de plateforme séparés des métriques du modèle | **Satisfait** dans `OBJECTIFS_ET_KPI.md`. |
| Repli et conditions de données | **Satisfait :** C0 synthétique si C1 n’est pas autorisé/adéquat ; aucun fichier inspecté. |
| Coût/effort sans chiffres inventés | **Satisfait :** comparaison qualitative ; ressources et coûts restent inconnus. |
| Approbation et limites clairement distinguées | **Satisfait :** validation utilisateur du cadrage, aucune approbation directeur/data/legal/deployment. |

**Décision R3 :** recommandation de cas et de chemin de démonstration livrée. La phase R3 documentaire peut être clôturée avec réserve d’approbation métier formelle ; R5/R7 et toute exécution sont des phases/gates ultérieures. Cette conclusion ne constitue pas un avis juridique ou une approbation de données.

## 10. Sources principales

- `ETAT_DES_LIEUX_BESOINS.md` et plan directeur : besoins fournis et périmètre R3.
- `SRC-025`, `SRC-062`, `SRC-079` : UCI Phishing Websites, licence et fiche reconsultée.
- `SRC-026`, `SRC-027`, `SRC-045`, `SRC-080` : PhiUSIIL, article et limites de l’audit communautaire.
- `SRC-074`–`SRC-078` : objectifs ML, métriques, fuite de données et fiabilité du système.
- `SRC-067`–`SRC-073` : contexte EM-AUTH transmis et pages publiques EM Consulting ; aucune exigence MLOps dérivée automatiquement.
- R2 : `BILAN_R2.md`, matrices et `REGISTRE_EXIGENCES_JURIDIQUES.md` pour les conditions d’usage et gates.
