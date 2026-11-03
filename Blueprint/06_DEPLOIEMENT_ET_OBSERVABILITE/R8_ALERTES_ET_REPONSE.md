# R8 — Alertes et réponse opérateur

**Mise à jour :** 28 octobre 2026  
**Statut :** spécification documentaire proposée; `REVIEW REQUIRED` par les owners/ops/sécurité. Aucun canal, outil, service, opérateur, planning ou SLA confirmé.  
**Décision / question / risque :** DEC-047 / Q-042 / RSK-054.  
**Dépendance :** [`R8_STRATEGIE_OBSERVABILITE.md`](R8_STRATEGIE_OBSERVABILITE.md) et [`R8_REGISTRE_SIGNAUX.md`](R8_REGISTRE_SIGNAUX.md).

## 1. Limites et règles d’usage

Ce document décrit le comportement attendu d’une future procédure, pas une procédure active. Aucune notification n’est configurée, aucun signal EM n’est collecté et aucun opérateur réel n’a été nommé. Les rôles ci-dessous sont des rôles proposés, pas des personnes ou des postes confirmés.

- Pas de promesse de disponibilité, d’astreinte ou de réponse **24/7**. Canaux, horaires, capacité, escalade et délais sont `RESERVED` jusqu’à confirmation.
- Pas de changement automatique de modèle, de service, de trafic, de firewall, de décision métier ou de données sur la base d’un drift/score. Les actions à effet requièrent une approbation et un runbook autorisés.
- Pas de données internes ni de logs bruts dans cette phase. Pas de simulation tant que son protocole synthétique n’a pas été validé.
- `result=-1/1` reste opaque (R5 `RAW_CODE_ONLY`). Aucune métrique de qualité métier n’est créée ou interprétée dans cette procédure.

## 2. Niveaux de notification proposés

Les niveaux sont des catégories de conception; ils ne sont pas des SLA. Une alerte ne devient un « page » qu’après validation d’un canal et d’un opérateur couvrant réellement la période visée.

| Niveau proposé | Quand l’envisager | Route/échéance actuelle | Action attendue |
|---|---|---|---|
| **P1 — critique** | Impact utilisateur confirmé ou panne étendue; événement de sécurité crédible à gravité élevée; perte de la visibilité nécessaire sur un service critique si l’owner a défini ce risque. | Aucun page/on-call confirmé. À traiter dans la prochaine plage opérée; délai, astreinte et destination `RESERVED`. Ne pas présenter comme immédiat/24×7. | Vérifier la source/portée, assigner un incident owner, appliquer uniquement le runbook autorisé et escalader au responsable habilité. |
| **P2 — élevé** | Dégradation soutenue, échec significatif de lot, violation de schéma/data quality, dépassement d’une attente de labels approuvée, anomalie sécurité à investiguer. | Ticket/revue humaine dans une fenêtre de travail à convenir; délai et canal `RESERVED`. | Triage par l’owner de service/données/modèle/sécurité; corriger, mettre en quarantaine ou escalader seulement si le plan de réponse l’autorise. |
| **P3 — à examiner** | Drift d’entrée/prédiction, tendance qualité ou estimation, baisse de couverture non urgente, dérive de distribution sans preuve d’impact. | Tableau ou ticket de revue selon la capacité; cadence et owner à confirmer. Pas de page par défaut. | Examiner référence, taille, saisonnalité, données, segments et labels; déclencher si nécessaire une revue/collecte de labels. Pas de verdict automatique. |
| **INFO / ÉTAT** | Mesure, rapport de batch, récupération, événement normal, fenêtre silencieuse planifiée ou signal non critique. | Journal/tableau selon politique; aucun canal choisi. | Rendre l’état et sa couverture visibles; ne pas créer une notification actionnable sans action réelle. |

**Règle de sécurité de couverture :** si un signal critique n’a pas d’owner ou de destinataire, marquer `UNASSIGNED/BLOCKED` et faire remonter ce manque dans le point de gouvernance. Ne pas laisser croire qu’une alerte « page » quelqu’un.

## 3. Cycle d’une alerte future

1. **Émettre avec contexte minimal.** `signal_id`, classe, niveau proposé, fenêtre, source, état de mesure, valeur/échantillon si applicable, règle/profil de seuil, versions de modèle/référence pertinentes et lien vers runbook. Ne pas inclure le payload, un token, une URL personnelle ou des features ligne par ligne.
2. **Valider l’observabilité.** L’alerte provient-elle d’une série complète et récente? Le collecteur, la requête, le label mapping et le dénominateur sont-ils valides? Distinguer `MEASURED 0`, `NO_DATA`, `STALE`, `QUERY_ERROR`, `NO_TRAFFIC`, `INSUFFICIENT_SAMPLE`, `LABELS_PENDING` et `ESTIMATED`.
3. **Déterminer le périmètre et l’impact.** Identifier le service/batch/cohorte/référence; vérifier si le signal est unique, segmenté, corrélé à une panne ou durant une fenêtre de maintenance autorisée. Ne pas attribuer une cause sur le seul nom d’un signal.
4. **Assigner le bon rôle.** Plateforme/service pour la santé technique; data/pipeline owner pour qualité/arrivée; model owner et responsable métier pour qualité prédictive; sécurité/IT pour incident sécurité. Le nom réel et le canal doivent être inscrits avant mise en service.
5. **Agir selon le runbook approuvé.** Observer/diagnostiquer d’abord; choisir parmi action réversible, arrêt, mise en quarantaine, escalade ou simple revue uniquement si l’action, l’autorité, le périmètre et la fenêtre sont autorisés. Toute décision de rollback R7 doit suivre le propriétaire et le gate propres à R7.
6. **Documenter l’issue.** État à l’ouverture, vérifications, hypothèses, décision/approbateur, action autorisée, résultat, heures, cause si établie, faux positif et travaux à suivre. Ne jamais écrire `RESOLVED` sur la seule disparition de la série; vérifier le signal de récupération.
7. **Clore et ajuster le bruit.** Réviser le seuil, la fenêtre, l’échantillonnage et les routages avec l’owner; conserver la raison/version du changement et vérifier qu’une correction ne masque pas un vrai incident.

## 4. Réponse par classe de signaux

### 4.1 Santé technique

**Déclencheurs candidats :** panne d’une sonde user-facing, latence/erreur soutenue au-delà d’un SLO approuvé, saturation avec impact à court terme, perte de collecte/notification lorsque la visibilité est essentielle.

**Triage :** commencer par l’expérience utilisateur et la fenêtre complète; distinguer panne du service, du chemin réseau, d’une dépendance et de la télémétrie. Confirmer que le compteur d’erreurs a un dénominateur; un `up=0`, un heartbeat absent ou une requête d’alerte en erreur n’est pas un zéro de service.

**Action :** suivre le runbook service/plateforme. Aucune relance, restauration, promotion ou modification réseau n’est autorisée par le présent document. Si la télémétrie elle-même est en panne, afficher le service « non vérifié » et escalader à l’owner plateforme, plutôt que déclarer le système sain.

### 4.2 Données et dérive

**Déclencheurs candidats :** lot attendu non arrivé, data freshness hors fenêtre, colonne/type/schema invalide, missingness inhabituelle, drift statistique au-delà d’un seuil validé avec un échantillon suffisant.

**Triage :** vérifier le manifeste/l’arrivée, le schéma, les comptages, les nulls et la version de la référence; distinguer valeur manquante d’une colonne absente, lot vide et absence de collecte. Confirmer la méthode, le nombre d’observations et les effets saisonniers.

**Action :** informer le propriétaire du pipeline/données; retarder ou bloquer **l’évaluation du lot** si les contrôles de données ne passent pas et si une telle mesure est autorisée. Drift seul = revue/collecte de labels/analyse; ne pas prétendre à une baisse de qualité, ne pas réentraîner ni basculer automatiquement.

### 4.3 Qualité prédictive et labels retardés

**Déclencheurs candidats :** taux/latence d’arrivée des labels hors attente approuvée; métrique observée sur une cohorte complète en dehors d’un seuil métier validé; dérive d’une estimation distinctement étiquetée.

**Triage :** confirmer l’appariement autorisé, le mapping de labels, la complétude et la maturité de la cohorte; publier couverture et délai; identifier les observations non étiquetées. Une estimation sans vérité terrain n’est pas une mesure.

**Action :** solliciter le label owner, prolonger l’état `LABELS_PENDING` ou déclencher une revue humaine. La qualité observée ne peut être calculée que lorsque les labels et la métrique métier sont validés; les scores estimés restent `ESTIMATED` et ne déclenchent pas seuls une page, un rollback, une action métier ou une décision de qualité.

### 4.4 Sécurité

**Déclencheurs candidats :** événement d’identité/autorisation de sévérité approuvée, changement privilégié non rattaché à une modification approuvée, alerte haute confiance d’un contrôle existant, rupture de collecte des journaux de sécurité.

**Triage :** traiter l’état de source (`NO_DATA`/retard/erreur) séparément de l’événement. Consulter uniquement les détails nécessaires dans le système d’audit autorisé; préserver la chaîne de preuve et limiter l’accès. Ne pas reproduire secrets/tokens/logs complets dans cette conversation ou un ticket non approuvé.

**Action :** transmettre au responsable sécurité désigné par canal autorisé et appliquer la procédure interne d’incident, si elle existe et est approuvée. Aucune investigation intrusive, connexion à une cible, révocation de compte ou collecte additionnelle n’est comprise dans cette spécification.

## 5. Réduction du bruit et garde-fous des règles

- **Actionnabilité obligatoire :** chaque alerte doit répondre à « qui agit, sur quoi, dans quel délai convenu, et quelle décision est autorisée? ». Sinon : tableau ou rapport, pas de notification prioritaire.
- **Éviter le paging sur cause secondaire :** alerter sur symptôme user-facing; regrouper les causes corrélées. Inhiber les alertes de composants dépendants si un incident parent explique leur état, tout en gardant la perte de télémétrie visible.
- **Fenêtres/périodes d’attente :** utiliser une période de persistance ou des fenêtres consécutives pour les signaux bruyants; l’exception est un événement sécurité validé dont la politique exige une remontée immédiate. Les durées numériques restent à définir.
- **Échantillon suffisant :** pas de verdict statistique sur une cohorte trop petite; exposer `INSUFFICIENT_SAMPLE` et le support.
- **Regrouper et dédupliquer :** clés stables à faible cardinalité (service, environnement, classe, signal); pas d’ID utilisateur, email, URL, requête ou id de ligne comme label.
- **Dérive :** ne pas créer une alerte de page par feature; regrouper les contrôles par lot/segment pertinent et présenter la référence, le support et l’incertitude.
- **Silences limités :** toute fenêtre de maintenance a owner, justification et expiration; éviter les silences génériques permanents. La règle continue à être évaluée pendant le silence.
- **Revue périodique du bruit :** fréquence à confirmer; examiner alertes sans action, doublons, faux positifs, sources manquantes et délai de rétablissement après un pilote. Ne pas supprimer un contrôle sans trace de décision.
- **Chemin de notification :** après choix d’un outil, réaliser un test synthétique de bout en bout uniquement avec approbation et sans destinataire externe réel non autorisé; cette vérification n’a pas été faite.

Ces principes sont cohérents avec les pratiques officielles Prometheus (alertes symptômes/action, tolérance aux petits blips, métamonitoring) et les fonctions de groupement/dédoublonnage/routage décrites par Alertmanager/Grafana (SRC-142, SRC-144). Ils n’établissent pas que ces composants sont présents.

## 6. Rôles et escalade proposés

| Rôle à désigner | Périmètre proposé | Destinataire/escalade si indisponible | État |
|---|---|---|---|
| Owner plateforme/service | Disponibilité, latence, erreurs, ressources, collecte technique | Responsable technique/IT à nommer | Non confirmé |
| Owner données/pipeline | Arrivée, fraîcheur, schéma, valeurs manquantes et référence | Responsable données / data steward à nommer | Non confirmé |
| Owner modèle / ML | Distribution de prédictions, cohorte, qualité observée/estimée | Responsable métier/ML habilité à nommer | Non confirmé; qualité R5 limitée `RAW_CODE_ONLY` |
| Responsable sécurité/IT | Identité, changements privilégiés, journaux/audit, incident | Canal officiel sécurité à nommer | Non confirmé |
| Coordinateur d’incident / autorité d’approbation | Gravité, priorisation, coordination, action à effet | Direction/owner de service à confirmer | Non confirmé |

Une personne peut porter plusieurs rôles dans une petite équipe, mais il faut expliciter son pouvoir, son remplacement, sa couverture, le canal accepté et le risque de conflit. Tant que ces éléments manquent, l’escalade est `BLOCKED` et aucune astreinte n’est implicite.

## 7. Journal d’incident minimal et rétention

Conserver seulement les champs nécessaires à l’investigation et à la preuve : référence d’alerte et signal, état de source/couverture, fenêtre, agrégat/support, versions pertinentes, owner, niveau proposé, actions et approbations, début/fin et statut de résolution. Ne pas recopier données d’entrée, prédictions/labels individuels, logs complets, secrets ou identifiants superflus.

La durée et le lieu de conservation sont `RESERVED` (Q-032/Q-033), à décider avec responsable données, sécurité, juridique et IT. Séparer :

1. métriques agrégées d’exploitation;
2. rapports résumés de données/dérive/qualité;
3. notification et historique de décision opérateur;
4. preuves d’audit sécurité, à accès restreint.

Chaque catégorie doit avoir owner, finalité, contrôle d’accès, délai de suppression et éventuelle sauvegarde avant tout stockage réel. La possibilité technique de garder les valeurs brutes dans un produit ne signifie pas qu’elles sont nécessaires ou autorisées. Le batch Evidently peut envoyer des résumés sans données brutes dans son exemple/documentation `include_data=False` (SRC-145), mais la destination et sa configuration doivent encore être approuvées.

## 8. Simulation synthétique — proposée, non exécutée

**Statut : `NOT RUN / validation préalable requise`.** Un seul exercice isolé pourra être proposé après revue de ce protocole. Il utiliserait exclusivement quelques événements inventés, sans modèle, données, labels, logs, réseau, notification réelle ou service EM. Toute sortie porterait un bandeau `SIMULÉ — DONNÉES SYNTHÉTIQUES — NON PRODUCTION`.

Scénarios couverts dans ce seul exercice :

1. trafic mesuré avec zéro erreur → valeur zéro valide si couverture complète;
2. série ou heartbeat absent → état `NO_DATA`, jamais zéro sain;
3. drift de distribution avec labels encore absents → revue de drift et `LABELS_PENDING`, aucun verdict qualité;
4. label arrivé ultérieurement → calcul observé uniquement dans une cohorte simulée complète et clairement séparée;
5. événement sécurité synthétique de sévérité définie → routage logique vers rôle fictif, sans envoi de message externe.

La validation demandée doit préciser l’acceptation du protocole, le format et les critères; en l’absence de validation, ne pas écrire ou exécuter la simulation. Même après exercice, il ne prouvera ni disponibilité d’un outil, ni comportement d’un environnement réel, ni capacité opérateur.

## 9. Revue requise avant clôture opérationnelle R8 / toute action technique ultérieure

Le propriétaire/commanditaire et les owners techniques doivent confirmer ou réserver explicitement :

- niveau de service, SLO, seuils numériques et raisons; fréquence réelle/attendue et fenêtres de persistance;
- owners nominaux, suppléants, canaux, calendrier, capacité et limites d’escalade (aucune couverture 24/7 par défaut);
- source et disponibilité des labels, délai admissible, qualité/mapping et métriques acceptées;
- source d’audit et politique de sécurité, système de données, destination et classification;
- retention/suppression/backups, accès et champs minimaux;
- si une simulation synthétique unique est souhaitée et le protocole ci-dessus validé.

R8 peut rester documentaire avec ces champs explicitement `RESERVED`, mais la validation opérationnelle n’est pas acquise. DEC-048 autorise R9 uniquement pour la recherche et la rédaction documentaires malgré les gates ouverts; R8 reste `IN PROGRESS / REVIEW REQUIRED`, et aucune action technique n’est permise par cette exception.

## 10. Références

- SRC-142–147 dans [`REGISTRE_SOURCES.md`](../02_RECHERCHE_ET_SOURCES/REGISTRE_SOURCES.md); règles de séparation et états dans [`R8_STRATEGIE_OBSERVABILITE.md`](R8_STRATEGIE_OBSERVABILITE.md).
- Aucun operator review interne n’était disponible au moment de cette rédaction; propriétaire, canaux et capacité restent `UNKNOWN/REVIEW REQUIRED`.
