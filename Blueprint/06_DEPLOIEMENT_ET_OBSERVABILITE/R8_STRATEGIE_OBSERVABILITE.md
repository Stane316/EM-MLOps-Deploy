# R8 — Stratégie d’observabilité

**Mise à jour :** 28 octobre 2026  
**Statut :** recherche publique et spécification documentaire livrées pour revue; `IN PROGRESS` jusqu’à validation des owners, seuils, cadences, canaux et politiques.  
**Autorisation / décision :** SRC-141 / DEC-047.  
**Registres :** signaux [`R8_REGISTRE_SIGNAUX.md`](R8_REGISTRE_SIGNAUX.md); alertes et intervention [`R8_ALERTES_ET_REPONSE.md`](R8_ALERTES_ET_REPONSE.md).  
**Limites :** aucun outil choisi, installé ou testé; aucun monitoring interne, log ou donnée EM consulté; aucune simulation effectuée.

## 1. Résumé et décision actuelle

R8 définit un **contrat de signaux** indépendant d’une plateforme. Il sépare sans fusion les quatre classes demandées :

1. **santé technique** — disponibilité, latence, erreurs, ressources et disponibilité de la télémétrie;
2. **données** — arrivée, complétude, schéma et dérive de distributions;
3. **qualité prédictive** — qualité observée lorsque les labels sont arrivés, plus une éventuelle estimation explicitement marquée comme telle;
4. **sécurité** — événements d’identité, d’autorisation, de changement privilégié et continuité des journaux de sécurité.

**Aucun stack d’observabilité n’est adopté.** L’utilisateur a confirmé qu’aucun des éléments d’infrastructure R7 discutés (Kubernetes/Gateway API, BentoCloud, registre/backend MLflow) n’est en place et qu’aucun candidat n’est sélectionné. Cela ne prouve pas l’absence de tout autre système; l’inventaire interne reste inconnu. Les composants examinés ci-dessous sont des références conditionnelles seulement. Ils n’ont pas été installés, testés ni déclarés compatibles avec EM MLOps.

La proposition ne crée pas d’objectif de disponibilité ou de qualité, d’astreinte, de permanence 24/7, de délai de réponse, de politique de conservation ou de seuil métier. Ces décisions restent réservées aux responsables compétents. R5 demeure `RAW_CODE_ONLY`; `result=-1/1` reste opaque. Aucun résultat R5 n’est relu ou réinterprété ici.

## 2. Portée, dépendances et principes

### 2.1 Portée

- Spécifier des signaux minimaux, leur interprétation, leur producteur, leur consommateur et l’action possible.
- Décrire le chemin de mesure et de notification **à titre conceptuel**, sans postuler des endpoints, des journaux, des labels, des opérateurs ou des outils internes.
- Comparer les fonctions et limites publiées par les projets officiels Prometheus, OpenTelemetry, Grafana, Evidently et NannyML (SRC-142–147).
- Préparer au plus une simulation synthétique, mais ne pas l’exécuter avant validation explicite de son protocole. Aucun log ou jeu interne n’est autorisé.

### 2.2 Dépendances non résolues

- **R3 :** objectifs, criticité du service, coût d’erreur et SLO/KPI acceptés non fixés.
- **R5 :** cible/label métier et mapping de `result` inconnus; aucune qualité sémantique ne peut être affirmée.
- **R6 :** pas de registry, stockage, owner, classification ou rétention approuvés.
- **R7 :** aucun service, environnement ou outil de serving choisi; pas de monitoring existant confirmé.
- **R11 :** capacité, coûts, région, hébergement et responsable d’exploitation inconnus.
- **Q-042 / Q-001 / Q-031–Q-033 :** responsabilités, canaux, politique de données/logs, retention et cible restent des gates.

### 2.3 Principes d’architecture

- **Mesure distincte de l’inférence.** Une métrique ne donne pas automatiquement une cause, une qualité métier ou une autorisation d’agir.
- **Symptômes avant causes pour l’alerte.** Alerter d’abord sur l’impact utilisateur ou un événement de sécurité justifiant réellement une intervention; éviter de notifier séparément chaque cause corrélée.
- **Absence de donnée ≠ zéro.** Tout signal doit exposer un état de couverture/validité, pas seulement un nombre.
- **Dérive ≠ verdict de qualité.** Une distribution qui change invite à examiner les entrées, les segments, le modèle et les labels; seule une évaluation pertinente peut établir une dégradation.
- **Label manquant/différé ≠ erreur modèle.** Le statut de collecte/retard des labels est un signal séparé. Les estimations restent étiquetées `ESTIMATED`, jamais `OBSERVED`.
- **Minimisation.** Favoriser compteurs, distributions agrégées, fenêtres, tailles d’échantillon et versions de référence. Ne pas exporter contenu brut, features ligne par ligne, prédictions/labels individuels, URL, prompt, identifiant utilisateur, secret ou chemin local dans les labels de métriques.
- **Pas d’action automatique.** Pas de retraining, rollback, blocage, changement de route ou alerte externe déclenché par un seuil non approuvé. Toute réponse à effet métier ou sécurité requiert un runbook autorisé et un responsable.

## 3. Contrat commun des mesures

Chaque point de mesure ou rapport doit, si applicable, contenir :

- horodatage UTC et fenêtre (`start`, `end`); nom logique du service/pipeline et environnement *s’ils sont définis*;
- classe et ID du signal du registre; unité; source/producteur; version du code/modèle et de la référence lorsque pertinente;
- valeur agrégée, `sample_count`/dénominateur, fréquence attendue et profil de seuil;
- état parmi `MEASURED`, `NO_DATA`, `STALE`, `QUERY_ERROR`, `NO_TRAFFIC`, `INSUFFICIENT_SAMPLE`, `LABELS_PENDING`, `ESTIMATED`, `NOT_APPLICABLE`;
- état de l’alerte, owner rôle (ou `UNASSIGNED`), règle/version, décision et référence de runbook après approbation.

Une valeur numérique zéro n’est publiée comme `MEASURED` que si la source attendue a répondu, la fenêtre est complète et le dénominateur existe quand il en faut un. Exemples :

| Observation | État à afficher | Interprétation interdite |
|---|---|---|
| 200 requêtes mesurées, 0 erreur utilisateur | `MEASURED`, erreur `0`, trafic `200` | « zéro erreur » sans connaître le dénominateur ou la couverture |
| Aucun échantillon de latence pendant la fenêtre | `NO_TRAFFIC` ou `NO_DATA`, selon l’instrumentation | latence `0 ms` ou service sain |
| Série/collecteur attendue mais absente | `NO_DATA`/`STALE` et alerte de couverture distincte | dérive `0`, erreur `0` ou absence d’incident |
| Requête de monitoring en échec | `QUERY_ERROR` | mesure saine ou valeur égale à zéro |
| Cohorte de prédictions sans labels arrivés | `LABELS_PENDING`/`NO_LABELS` | précision, rappel ou accuracy à `0` |
| Test de dérive sous-échantillonné ou invalide | `INSUFFICIENT_SAMPLE`/`NO_DATA` | « pas de dérive » |

Le registre détaille les cas par signal. Les états `No Data`, série manquante et erreur de requête doivent rester distincts (SRC-144); un contrôle de heartbeat/metamonitoring est nécessaire pour détecter un collecteur silencieux (SRC-142).

## 4. Signaux attendus et règle d’interprétation

La source de vérité est le registre [`R8_REGISTRE_SIGNAUX.md`](R8_REGISTRE_SIGNAUX.md), où chaque ligne inclut classe, seuil, fréquence, rôle responsable, action et retention, avec `RESERVED` quand un fait/owner interne manque.

### 4.1 Santé technique

- **Disponibilité :** test de bout en bout ou health-check approuvé, pas seulement processus vivant; définir les dépendances critiques et le point de vue utilisateur.
- **Latence :** histogramme de durée par opération; p95/p99 seulement avec trafic et support suffisants. Une moyenne seule peut masquer une queue lente.
- **Erreurs :** erreurs visibles côté requête, délais d’attente et taux par dénominateur; distinguer erreurs clients attendues des erreurs serveur/dépendances.
- **Ressources/saturation :** utilisation et capacité CPU/mémoire/disque/file; alerter sur saturation soutenue susceptible d’affecter le service, non sur chaque fluctuation.
- **Métamonitoring :** disponibilité des scrapes/exportateurs/collecteurs/règles de notification, fraîcheur de la dernière observation et test de chemin de notification après sélection d’un système.

Les cadences de 30–60 s pour une collecte métrique et 1 min pour une évaluation sont des **points de départ à examiner pour un pilote seulement**; elles ne sont ni configurées ni validées. SLO, charge, coûts et architecture déterminent l’intervalle réel.

### 4.2 Données et dérive

- Surveiller l’arrivée et la fraîcheur des lots, leur volume, le schéma, les types et les valeurs manquantes/invalides avant toute comparaison statistique.
- Pour la dérive, versionner la population de référence, la fenêtre courante, les colonnes/types et la méthode. Vérifier taille d’échantillon, saisonnalité et baseline avant de fixer le seuil.
- Les distributions de features et de prédictions sont des **proxys**. Un changement peut être normal, saisonnier, un changement de collecte ou un problème de modèle; il ne prouve pas à lui seul une perte de qualité ou un incident sécurité.
- Distinguer « champ absent », « champ présent avec valeur nulle », « lot vide » et « lot non reçu ». Certains tests de dérive ignorent les valeurs nulles; la complétude doit être testée séparément (SRC-145).
- Une cadence par lot complet est le point de départ le plus naturel; un batch horaire/quotidien ne peut être fixé avant de connaître le pipeline et le volume réel.

### 4.3 Qualité prédictive et labels différés

- Conserver un lien contrôlé entre prédiction et label pour former une cohorte; la clé et son traitement sont réservés à la gouvernance des données. Ne pas exporter une clé brute ou un label individuel vers les métriques.
- Suivre couverture des labels, délai d’arrivée, cohortes encore ouvertes et dénominateurs. Comparer des périodes/cohortes dont les règles de clôture sont explicites pour éviter le biais des labels précoces.
- Calculer les mesures **observées** uniquement lorsque la cible, le mapping, les droits et la qualité des labels sont établis et que les métriques R3 adaptées au coût d’erreur sont acceptées.
- Si les labels ne sont pas disponibles, rapporter `LABELS_PENDING` et proposer un travail de collecte/revue. Si une estimation est étudiée, afficher méthode, hypothèses, taille, date de référence et `ESTIMATED`; elle ne remplace pas une mesure sur labels.
- Aujourd’hui, `result=-1/1` reste opaque selon R5. R8 n’établit aucune classe positive, aucun modèle ou seuil de qualité.

### 4.4 Sécurité

- Les signaux candidats sont émis par des sources d’identité, d’autorisation, de changement privilégié ou d’audit que l’organisation aura approuvées; aucune SIEM, IAM ou source de logs n’est postulée.
- Distinguer un vrai événement `0` dans une source fonctionnelle d’une source d’audit muette/non connectée. La disponibilité des journaux et l’événement de sécurité sont deux signaux distincts.
- Garder le contenu détaillé d’enquête dans un dépôt d’audit autorisé à accès restreint; publier dans les métriques seulement le minimum (type, sévérité, fenêtre, compte agrégé) selon politique. Exclure secrets, tokens, payloads et identifiants personnels non nécessaires.
- Les seuils d’anomalie sont fixés avec la fonction sécurité à partir de politique et baseline; une détection publiée par un outil ne vaut ni investigation, ni preuve d’incident, ni autorisation de réponse intrusive.

## 5. Revue conditionnelle des composants publics (aucune adoption)

Les versions ci-dessous sont des **instantanés publics observés le 28-10-2026**, pas des pins de dépendances ni une validation de support/compatibilité interne. Revalider version, licence complète, avis de sécurité, dépendances, support, coût et politique de données avant toute sélection ou test (SRC-142–147).

| Composant examiné | Fonction documentée et adéquation possible | Support / version / licence observés | Collecte, sécurité et limites | Statut R8 |
|---|---|---|---|---|
| **Prometheus + Alertmanager** | Séries temporelles numériques; scrape HTTP pull, PromQL, règles et routage/groupement/dédoublonnage/silences. Candidat pour santé technique et alertes numériques. | Prometheus `3.15.1` publié le 21-10-2026; dépôt Apache-2.0. La branche LTS `3.13` est annoncée supportée jusqu’au 31-07-2027, correctifs sélectionnés et engagement communautaire *best effort*. | Métriques, pas un dépôt général de logs ou une source de vérité par requête; labels à faible cardinalité. Les docs recommandent alerte symptomatique et métamonitoring. Une release actuelle et sa politique publique ne garantissent pas un SLA d’exploitation. | Comparateur conditionnel; aucun serveur, exporter ou route d’alerte configuré. |
| **OpenTelemetry Collector** | Collecte, traitement et export vendor-neutral des signaux; peut filtrer/minimiser avant un backend. Candidat d’instrumentation/transport si le besoin multi-backend le justifie. | `v0.164.0` publié le 26-10-2026; dépôt Apache-2.0. La stabilité est mixte selon composants; consulter la version et la stabilité de chaque composant, ainsi que la politique de support de l’artefact. | Configuration recommandée : authentification et chiffrement, secrets protégés, privilèges minimaux, peu de composants, endpoints non exposés inutilement. Le Collector n’est ni stockage long terme ni interface d’alerte. Les distributions/contrib/components demandent une revue de licence et de sécurité propres. | Comparateur conditionnel; aucun receiver/exporter/distro choisi. |
| **Grafana OSS Alerting** | Dashboards et règles; contact points, politiques de routage, groupement et états `No Data`/`Error`. Candidat d’affichage/routage, pas nécessairement de stockage des métriques. | `13.3.0` publiée le 27-10-2026. Licence par défaut du dépôt `AGPL-3.0-only` (exceptions de sous-répertoires/licences tierces documentées); revue juridique exigée avant adoption. La release contient des correctifs de sécurité, ce qui n’est pas un audit. | Interroge des datasources configurées; les destinations/credentials et permissions doivent être sécurisées. No Data et séries manquantes doivent être traités explicitement; un résultat `Error` n’est pas un zéro. | Comparateur conditionnel; aucun dashboard, contact point ou secret créé. |
| **Evidently OSS** | Bibliothèque Python pour évaluations par batch, rapports/tests de qualité, dérive features/prédictions et rapports de qualité lorsqu’un label arrive; peut produire des résumés sans raw data si cela est configuré (`include_data=False`). | `0.7.23` publiée le 11-09-2026; dépôt Apache-2.0. Le dépôt consulté n’affiche pas de `SECURITY.md` ni d’avis publiés — ce constat public ne prouve pas l’absence de vulnérabilités. | L’exécution des rapports relève d’un job/scheduler séparé. Les docs indiquent que le SaaS Cloud n’est plus disponible; une page README/PyPI continue de le promouvoir : contradiction officielle à résoudre avant tout examen de service hébergé. La télémétrie d’usage indiquée est activée par défaut pour l’UI, pas pour l’usage comme bibliothèque; `DO_NOT_TRACK` est documenté pour l’UI. Le drift preset peut écarter les nulls : contrôler le missingness séparément. | Candidat de bibliothèque batch, non de stack global; pas de package/UI installé. |
| **NannyML** | CBPE/DLE peuvent **estimer** certaines performances en l’absence de labels; utile à étudier uniquement si le modèle et les hypothèses sont établis. Le résultat reste estimé. | Release observée `0.13.1` du 12-07-2025; Apache-2.0. Aucun `SECURITY.md` n’est détecté sur le dépôt consulté. Recence de maintenance et compatibilité à revalider. | CBPE suppose notamment des probabilités bien calibrées, une taille suffisante et l’absence de concept drift; l’outil ne corrige pas ces limites. DLE entraîne un modèle auxiliaire. Une estimation n’est pas une mesure labelisée et ne doit pas déclencher seule un arrêt/rollback. | Comparateur spécialisé à risque de diligence élevé; pas de test ni de recommandation d’adoption. |

### 5.1 Découpage fonctionnel possible, à ne pas confondre avec un choix

Un futur ADR pourrait comparer : instrumentation/transport (OpenTelemetry ou SDK direct) → backend métrique/alerte (par exemple Prometheus) → visualisation/routage (par exemple Grafana); en parallèle, jobs batch ML (par exemple la bibliothèque Evidently) pour qualité/dérive. Ce schéma n’est **ni sélectionné, ni déployé, ni confirmé compatible**. Il exige plusieurs composants et responsables d’exploitation. Aucun candidat de sécurité/identité n’est choisi.

NannyML n’est pas une alternative à la collecte de vérité terrain : il s’agit d’un estimateur dont les hypothèses doivent être validées. Un résultat Evidently/NannyML, une page de release ou un test du mainteneur ne constitue pas une validation EM MLOps.

## 6. Alertes, réponse et rétention — contrat proposé

- Toute alerte doit comporter un signal attendu, un seuil justifié, un owner nommé, un niveau, une action et un runbook approuvé. Sans ces éléments, elle reste une observation/dashboard ou `REVIEW REQUIRED`, pas une page opérateur.
- Les règles de routage, le regroupement, la déduplication, l’inhibition des alertes en cascade et les silences temporaires avec motif/expiration réduisent le bruit. Les seuils de dérive et de qualité ne doivent pas créer une page par colonne.
- Cadence de départ à examiner : fréquence technique liée à l’objectif de service; rapports de données à chaque lot complet; qualité observée à l’arrivée des labels; événement sécurité à partir d’une source approuvée. Aucun horaire ou SLA réel n’est fixé.
- Aucun opérateur, canal, planning ou capacité d’astreinte n’est confirmé. **Aucune couverture 24/7 ni aucun temps de réponse n’est promis.** Une escalade n’est effective qu’après désignation du destinataire et essai contrôlé du chemin de notification.
- La durée de conservation est réservée à Q-033. Par défaut de conception, n’envoyer au backend que des agrégats minimaux; aucun log brut, label individuel, requête utilisateur, feature, secret ou payload ne doit être stocké par ce plan.
- Distinguer durée de métriques opérationnelles, rapport de dérive/qualité, alertes/incident et audit de sécurité; définir owners d’accès et suppression avant tout stockage.

Le détail du triage, des niveaux de sévérité proposés et des runbooks se trouve dans [`R8_ALERTES_ET_REPONSE.md`](R8_ALERTES_ET_REPONSE.md).

## 7. Conditions de validation et sortie R8

Avant d’installer, configurer ou brancher un composant :

1. confirmer le service, l’environnement, le propriétaire, la criticité, l’audience et la conséquence d’indisponibilité (R3/R7/R11);
2. fixer les SLO, fenêtres, volumes, références et critères d’acceptation avec l’owner; documenter les seuils numériques ou les laisser explicitement `RESERVED`;
3. confirmer provenance, schéma, mapping autorisé, disponibilité/latence des labels et taille minimale d’échantillon (R5/R6); aucun accès à des artefacts R5 supplémentaires;
4. nommer owners et opérateurs, canaux, couverture horaire, autorité d’escalade et actions permises; sans capacité, ne pas annoncer de 24/7;
5. résoudre classification, destination, rétention, suppression, sécurité de collecte et télémétrie d’usage (Q-032/Q-033); vérifier support/licence/version/sécurité du candidat choisi;
6. revoir chaque ligne du registre avec un owner métier/technique/sécurité. À défaut de revue interne disponible, l’état reste `REVIEW REQUIRED`;
7. ne proposer qu’ensuite une simulation synthétique, explicitement étiquetée, pour accord. Une simulation ne démontre pas le comportement d’un service réel.

**Critère documentaire vérifié dans les livrables :** le registre couvre chaque classe et attribue explicitement seuil, fréquence, owner/rôle, action et retention; lorsqu’un chiffre ou un fait interne manque, il est marqué réservé et la raison est donnée. **Cela ne signifie pas que les seuils, owners, politiques ou cadences ont été approuvés ou déployés.**

R8 reste `IN PROGRESS / REVIEW REQUIRED` jusqu’à la revue et à la résolution/attribution des gates critiques. La règle antérieure de blocage est limitée par DEC-048 : R9 est ouverte pour la recherche et la rédaction documentaires seulement malgré ces gates; cette autorisation ne ferme aucune inconnue R8 et ne permet aucune action technique.

## 8. Références

- Sources techniques : SRC-142–147 dans [`REGISTRE_SOURCES.md`](../02_RECHERCHE_ET_SOURCES/REGISTRE_SOURCES.md).
- Instruction utilisateur et absence d’outillage : SRC-141 / DEC-047; question opérationnelle : Q-042; risque de confusion entre absence, zéro, dérive et qualité : RSK-054.
- Les pages « latest », versions, licences, politiques de sécurité et fonctionnalités sont des états observés le 28-10-2026. Elles devront être revérifiées avant tout choix, installation, service ou partage de données.
