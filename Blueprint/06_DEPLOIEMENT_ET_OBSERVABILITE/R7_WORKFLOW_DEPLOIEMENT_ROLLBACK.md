# R7 — Workflow conceptuel de déploiement, promotion, rollback et retrait

**Mise à jour :** 28 octobre 2026  
**Autorisation :** spécifications documentaires sous `SRC-130` / `DEC-045`; recherche publique composant-spécifique, comparaison et recommandations conditionnelles sous `SRC-131` / `DEC-046`.  
**État R7 :** `IN PROGRESS — SHORTLIST PUBLIQUE À VALIDER`; première recherche comparative read-only documentée, aucune technologie sélectionnée. Aucun clone, package installé, code ou prototype exécuté, modèle chargé, service, endpoint, test, déploiement ou rollback réel n’a été créé/exécuté.

> **Nature de ce document :** workflow candidat à valider par les autorités compétentes. Il ne décrit pas un système existant, n’approuve aucune architecture et ne constitue pas une procédure exécutable. Les libellés d’acteurs sont des fonctions proposées, non des rôles internes confirmés.

## 1. Invariants et périmètre

1. Distinguer explicitement **SIMULATION PÉDAGOGIQUE**, **DÉMONSTRATION RÉELLE CONTRÔLÉE non-production** et **PRODUCTION**. Un scénario simulé ne peut jamais être présenté comme un déploiement ou un health-check réel.
2. Aucun endpoint, service ou flux réseau n’est exposé par défaut. La préparation actuelle n’effectue aucune action sur une cible réelle.
3. Une autorisation générale ne suffit pas à lancer un test. Toute opération réelle doit nommer par écrit l’owner, l’opérateur, la cible exacte, l’environnement, l’artefact, les données, le réseau, la fenêtre, les commandes/actions et les conditions d’arrêt.
4. Une démonstration n’est pas une promotion en production. La production exige une décision/autorisation distincte, de nouvelles preuves et une revue opérationnelle séparée.
5. Un hash établit seulement une identité binaire relativement à une référence; il ne prouve ni provenance, droits, sûreté, compatibilité, test réussi ou approbation.
6. R5 reste incomplète et `RAW_CODE_ONLY`; les codes `-1`/`1` de `result` sont opaques. Les chiffres acceptés sous `Q-038` valent pour la documentation brute seulement; ils ne valident aucun modèle ou usage métier. Les JSON de paramètres R5 ne sont pas un modèle sérialisé ou prêt à servir.
7. Q-001, Q-031–Q-033, les gates R6 et la shortlist R11 restent des dépendances. Les propriétaires, politiques, outils, contrôles et capacités internes sont `UNKNOWN` tant qu’ils ne sont pas établis par une source autorisée.

## 2. États candidats — à ne pas confondre avec des statuts observés

Séquence conceptuelle d’une **démonstration réelle contrôlée** :

```text
SPECIFICATION_DOCUMENTAIRE
  → SIMULATION_ONLY
  → BLOCKED_FOR_REAL_TARGET (état de fait actuel)
  → AUTHORIZATION_RECORDED
  → PRECHECKS_PASSED
  → DEPLOYED_NONPRODUCTION
  → HEALTHY_UNDER_OBSERVATION
  → STOPPED / ROLLBACK_REQUESTED
  → ROLLED_BACK_OR_WITHDRAWN
  → CLOSED_WITH_EVIDENCE
```

Chaque transition est `PROPOSED`, pas adoptée. Les états courants prouvés sont : spécifications documentaires rédigées; première recherche publique read-only/comparaison documentée; shortlist conditionnelle à valider. La phase d’implémentation/exécution R7 reste `NOT STARTED`; aucun déploiement, contrôle de santé ou rollback d’EM MLOps n’a été exécuté. `HEALTHY_UNDER_OBSERVATION` ne peut être inscrit qu’après des contrôles réellement exécutés et consignés sur une cible autorisée.

Une éventuelle production suit une **décision séparée** (`PRODUCTION_REVIEW_REQUIRED` → décision explicite d’un owner habilité → prérequis opérationnels distincts). Aucun passage de `DEPLOYED_NONPRODUCTION` ou d’un tag/alias vers la production n’est automatique.

## 3. Portes de workflow proposées

| Porte | Vérification documentaire / décision attendue | Condition d’arrêt |
|---|---|---|
| **G0 — usage et mode** | Nommer le mode : simulation, démo contrôlée non-production ou demande de production. Définir audience, usage prévu, usages interdits, succès et critères de sortie. | Mode, audience ou besoin non défini : rester en `SPECIFICATION_DOCUMENTAIRE`. |
| **G1 — autorisation et cible** | Autorisation écrite propre à l’action; propriétaire et opérateur identifiés; environnement, machine/service, fenêtre, réseau, région, DNS/sous-domaine et accès documentés selon le besoin. | Q-001 ou propriétaire/cible/permissions non résolus : `BLOCKED_FOR_REAL_TARGET`; aucune connexion ni action. |
| **G2 — artefact et provenance** | Identité exacte/version/hash du modèle/package, source/code/environnement, évaluation liée, droits d’usage, format accepté, dépendances et chaîne R6. | Artefact absent, non relié, droit inconnu ou test non représentatif : ne pas construire/pousser/charger. |
| **G3 — composant et plateforme** | Recherche publique comparative read-only autorisée sous DEC-046; soumettre la shortlist conditionnelle. Après validation d’un candidat et confirmation de plateforme/version, vérifier les détails d’implémentation ciblés. | Recherche publique comparative consignée sous SRC-132–140; aucun composant, cluster, compte ou cible approuvé. Clone, installation, exécution, test et accès interne restent hors autorisation. |
| **G4 — sécurité et configuration** | Revue de l’image/package, dépendances, configuration, identité de service, permissions minimales, ports/bindings, entrées, secrets séparés du code, journaux, stockage, backups et retrait. | Secret inclus, exposition non souhaitée, droits larges, vulnérabilité non acceptée ou configuration inconnue : bloquer. |
| **G5 — approbation avant action** | Décision motivée, portée démo-only, durée/expiration, owner du rollback, limites trafic/données/réseau, critères d’arrêt et contact d’escalade. Rôles proposés uniquement; mandat réel à confirmer (Q-031). | Aucune personne habilitée ou approbation traçable : pas de promotion. |
| **G6 — préchecks** | Confirmer l’artefact et la configuration approuvés, la cible isolée, l’accès, les probes privées/autorisées, les journaux minimisés, le plan de retour et l’arrêt d’urgence. Enregistrer les résultats sans secrets/PII. | Un précheck échoue, est non vérifiable ou hors périmètre : ne pas lancer; documenter `BLOCKED`/`NOT RUN`. |
| **G7 — mise en service limitée** | Exécutable uniquement après autorisation écrite distincte et plan exact approuvé. Commencer selon le trafic minimal expressément permis; aucun trafic client/public par défaut. | Dérive de cible, trafic inattendu, erreur critique, divulgation ou perte de visibilité : arrêt selon le propriétaire habilité. |
| **G8 — health-check et observation** | Vérifier les critères définis à l’avance : identité/version servie, disponibilité/liveness, readiness des dépendances requises, réponse fonctionnelle sûre, erreurs et ressources. Les chemins, fréquences, seuils et observateurs doivent être approuvés. | Aucun seuil métier/technique arbitraire; résultat manquant/ambigu ou anomalie : `NOT HEALTHY`/`BLOCKED`, décision d’arrêt. |
| **G9 — promotion ou rollback** | Promotion de démo vers démo seulement après revue humaine; retour arrière vers une version explicitement identifiée, selon procédure attribuée à un owner. La production reste un gate séparé. | Un hash, tag, alias, test vert ou accord de démo ne vaut pas approbation de production. Rollback non exercé = `PLAN DOCUMENTÉ, TEST NOT RUN`. |
| **G10 — retrait et clôture** | Retirer le route/service selon l’autorisation, révoquer les accès par owner, traiter les secrets, données, artifacts, sauvegardes et logs selon Q-032/Q-033; consigner décision et preuves autorisées. | Rétention, effacement, révocation ou owner inconnus : ne pas prétendre à la fermeture complète. |

## 4. Health-check, promotion et critères de décision

### Health-check — spécification à compléter après choix de composant

- **Identité** : la version réellement servie correspond à l’artefact/configuration approuvés; vérifier la référence approuvée, pas une valeur fournie librement par la requête.
- **Liveness** : le processus peut répondre à une sonde non-métier; la sonde ne doit pas révéler d’informations sensibles.
- **Readiness** : le service ne reçoit du trafic permis que lorsque les dépendances obligatoires sont prêtes.
- **Fonctionnel** : entrée synthétique ou autre entrée expressément autorisée; réponse dans le contrat attendu, sans action métier/cyber automatique.
- **Sécurité / observabilité** : auth et réseau conformes au scope; aucun secret, token, donnée personnelle ou payload sensible dans les réponses/logs; erreurs et ressources visibles selon les politiques approuvées.
- **Seuils** : taux d’erreur, temps, disponibilité, fenêtres et volume ne sont pas inventés ici; ils seront fixés par les owners avant le test. Un statut vert générique n’est pas une preuve de qualité du modèle.

### Décision de promotion

La décision requiert au minimum : version et artefact immuables identifiés; évaluation correspondante et limites affichées; permissions et scope connus; approbateur habilité identifié; vérifications de sécurité/exploitation adaptées; décision distincte documentée pour la démo. Les métriques R5 raw-code-only ne satisfont pas à elles seules les critères métier.

### Déclencheurs de retour / arrêt

À définir avec les owners avant toute opération : health-check hors seuil approuvé; version/hash inattendu; exception ou comportement non sûr; accès non autorisé; trafic, réseau ou donnée hors scope; secret exposé; perte de journaux/contrôle; fenêtre expirée; demande du propriétaire/opérateur autorisé. Aucun seuil numérique n’est présumé dans ce document.

## 5. Rollback, retrait et arrêt d’urgence — procédure candidate

1. **Préparer avant tout test** : version précédente exacte et disponible; owner du retour; commande ou procédure approuvée par l’opérateur compétent; impact, délai/conditions, vérification de retour et limites d’accès consignés. Ne pas inclure de secrets dans le document.
2. **Déclencher** : l’owner/opérateur désigné arrête l’admission de nouvelles requêtes selon l’autorisation, informe le contact d’escalade et consigne l’heure/raison. Si une action d’arrêt ne peut pas être exécutée par l’acteur autorisé, ne pas improviser un accès; escalader.
3. **Revenir** : router vers la version antérieure approuvée ou retirer le service selon la méthode retenue; vérifier l’identité et l’état de la version restaurée. La méthode réelle dépend du composant et reste `NOT DEFINED`.
4. **Contrôler et fermer** : vérifier qu’aucun nouveau trafic ne rejoint la version retirée; préserver uniquement les preuves autorisées et minimisées; traiter tokens/secrets, logs, données et sauvegardes avec l’owner selon politiques confirmées.
5. **Qualifier correctement** : `ROLLBACK PLANNED` si seulement décrit; `ROLLBACK TESTED` uniquement après exercice autorisé avec preuve; `ROLLBACK EXECUTED` uniquement si réellement survenu. Un plan documentaire ne prouve ni restauration ni arrêt réel.

**Arrêt d’urgence** : le mécanisme, l’acteur habilité, l’accès hors bande, l’escalade et les délais restent à décider avec l’IT/sécurité/owner. Aucun bouton, service, compte ou accès d’urgence n’est supposé exister.

## 6. Preuves à conserver si une action réelle est ultérieurement autorisée

| Preuve | Minimum attendu | État actuel |
|---|---|---|
| Autorisation | Auteur habilité, date, scope/action, cible, environnement, fenêtre, data, réseau, limites et expiration | `ABSENTE — aucun test réel autorisé` |
| Propriétaires/acteurs | Owner du service/artefact, opérateur, approbateur, réviseur sécurité/données, rollback/escalade | `UNKNOWN — Q-001/Q-031` |
| Artefact | Identifiant de version, référence source/code/env, hash et permission; lien R6 | `NON ÉTABLI POUR SERVING` |
| Configuration | Dépendances, paramètres sans secrets, exposition réseau, identité et stockage approuvés | `NOT RUN / UNKNOWN — Q-032/Q-033` |
| Préchecks / santé | Procédure et sortie minimale expurgée, critères préapprouvés, version contrôlée | `NOT RUN` |
| Promotion | Décision humaine/portée, identifiant exact, moment et limites | `ABSENTE` |
| Rollback / retrait | Plan, owner, preuve d’essai si autorisé, résultat réel uniquement si exécuté | `NOT RUN` |
| Clôture | Journaux minimisés, rétention/suppression/révocation selon règles approuvées; incident/escalade le cas échéant | `UNKNOWN / NOT RUN` |

Ne pas conserver dans ces preuves secrets, tokens, credentials, données client/personnelles, payloads, chemins privés ou journaux complets sans autorisation/classification explicite.

## 7. Dépendances et gate actuel

- **Q-001** : cible, owner, périmètre, accès/exposition et sous-domaine — `BLOCKED`.
- **Q-031–Q-033** : approbateurs/roles, stockage/IAM/backups/région, classification/logs/rétention — `BLOCKED / UNKNOWN / REVIEW REQUIRED`.
- **R6** : traçabilité et gouvernance d’artefact toujours incomplètes; R6 reste `IN PROGRESS`.
- **R11** : shortlist d’infrastructure/exploitation non réalisée. Aucune infrastructure ou plateforme d’hébergement n’est confirmée; FastAPI, BentoML, MLflow Serving et KServe 0.21+ figurent dans la comparaison documentaire R7 comme pistes conditionnelles, non comme choix.
- **R5** : `RAW_CODE_ONLY`, mapping et droits/provenance ouverts; aucun modèle sérialisé ou artefact prêt à servir démontré.

**Décision courante :** poursuivre la recherche publique/comparaison read-only et remettre la shortlist conditionnelle à l’utilisateur pour validation (DEC-046). La recherche initiale est consignée dans `R7_RECHERCHE_CANDIDATS_TECHNIQUES.md`; elle ne vaut pas sélection ni preuve sur une cible interne. Aucun clone, commande, exécution, endpoint, test de santé, rollback réel, promotion ou déploiement n’a eu lieu. Une validation de composant ne suffira pas à autoriser une opération réelle : les gates, owner, cible, artefact et autorisations spécifiques resteront à régler.
