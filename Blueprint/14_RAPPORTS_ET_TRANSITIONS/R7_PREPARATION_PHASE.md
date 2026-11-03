# Fiche de préparation R7 — Déploiement, promotion, rollback et démonstration réelle contrôlée

**Mise à jour :** 28 octobre 2026  
**Statut :** workflow/plan documentaire sous SRC-130/DEC-045; première recherche publique composant-spécifique et recommandations conditionnelles réalisées sous SRC-131/DEC-046. R7 est `IN PROGRESS — shortlist à valider`; aucune sélection, aucun prototype, service, endpoint, test, implémentation ou déploiement n’a été exécuté pour EM MLOps.  
**Dépendances du Plan directeur :** R1, R4–R6 et R11; gates spécifiques Q-001/Q-031–Q-033. Les livrables R6-A–F sont documentés, mais R6 global demeure `IN PROGRESS`; aucune stack, registry, destination de stockage ou cible interne n’est approuvée. R5 reste incomplète; previews assistant-side et PC rapporté seed12000 concordent; split accepté (SRC-115/DEC-039). Après GO distinct DEC-040, un run raw-code-only a réussi côté assistant (SRC-117); l’utilisateur accepte les chiffres rapportés pour documentation seulement (SRC-129/DEC-044), tandis que le mapping de `result` reste inconnu. Aucun run modèle sur le PC utilisateur; aucune validation/versioning de modèle.

## 1. Objectif de R7

Préparer un workflow qui distingue clairement :

1. **simulation** d’étapes ou de décisions, sans prétendre qu’un service a été déployé ;
2. **démonstration réelle contrôlée**, sur une cible non-production explicitement identifiée, isolée, autorisée et dotée d’un propriétaire ;
3. **production**, qui exige une approbation future séparée et des preuves plus larges, jamais une extension tacite d’une démo.

R7 vise à spécifier l’artefact et sa promotion, le contrôle humain, les vérifications post-déploiement, le rollback et l’arrêt d’urgence. La présence d’un endpoint actif, d’un alias registry, d’un `health check` vert ou d’un score ne constitue pas à elle seule une approbation d’usage.

## 2. État des prérequis — faits, recommandations, inconnues

| Élément | État connu | Conséquence pour R7 |
|---|---|---|
| **R5, source et labels** | Seul CSV UCI `data.csv` audité ; l’utilisateur autorise maintenant une évaluation `RAW_CODE_ONLY` des codes opaques `-1`/`1`, sans mapping phishing/légitime (SRC-112, DEC-036). | Tout résultat reste nommé par code brut ; aucun claim de détection phishing/légitime ou métrique métier. Le mapping sémantique demeure inconnu. |
| **R5, méthode** | Group-split par vecteur exact des 30 caractéristiques et conservation des groupes conflictuels confirmés ; 70/15/15 seulement si faisable, sinon arrêt et décision. | Le split seed12000 a servi au run R5 assistant-side autorisé sous DEC-040, avec métriques acceptées pour documentation `RAW_CODE_ONLY` seulement (SRC-129/DEC-044). Ne pas assimiler ce run exploratoire à une validation/version R7 ni à une approbation de déploiement. |
| **R5, expérience** | Previews groupés assistant-side et PC rapporté seed12000 concordants; split accepté (SRC-114/115, DEC-039). Après GO DEC-040, le run assistant-side a réussi (SRC-117), avec métriques `RAW_CODE_ONLY`; aucun run PC par l’assistant. L’utilisateur a demandé le guide local. | La préparation R7 ne suppose pas que les paramètres JSON produits sont un modèle prêt/versionné/validé. R5 reste ouverte malgré l’acceptation documentaire des métriques, jusqu’à résolution du mapping/droits et décisions métier; aucune action R7 technique. |
| **R6** | Documents R6-A–F livrés ; pas de registre opérationnel, outil, manifeste réel ou stockage adopté. Q-031–033 sur rôles, emplacement et rétention restent ouvertes. | Aucun registry/backend/artifact store ou mécanisme interne ne peut être désigné comme déjà existant. |
| **Cible réelle** | Aucun environnement, réseau, compte, service, propriétaire, domaine, région ou endpoint EM MLOps confirmé. | Aucune cible de déploiement, exposition réseau ou identité de service ne peut être supposée. |
| **Permissions R7** | SRC-112/DEC-036 limitait initialement R7 à la fiche préparatoire; SRC-130/DEC-045 autorise les spécifications de workflow et la matrice simulé/réel/production; SRC-131/DEC-046 lève le gate de recherche publique composant-spécifique et permet une shortlist/recommandation à valider. | Recherche publique read-only et comparaison seulement; voir `R7_RECHERCHE_CANDIDATS_TECHNIQUES.md`. Aucun composant/plateforme sélectionné; aucun clone, installation, exécution, prototype, compte, accès interne, transfert, endpoint, service, test, déploiement, health-check réel ou rollback. Toute opération réelle exige une permission écrite distincte, cible précise et owner; Q-001/Q-031–Q-033/R6/R11 restent ouverts. |

Les recommandations de préparation ne sont pas des décisions d’architecture ni des faits organisationnels. Voir `../01-pilotage/REGISTRE_QUESTIONS_OUVERTES.md` Q-001, Q-008, Q-022, Q-031–Q-036 et `REGISTRE_RISQUES.md`.

## 3. Workflow candidat à spécifier (pas un run ni un exemple opérationnel)

```text
Modèle/artifact réellement évalué et autorisé
   → identité/version/hash + source, commit et preuve d’évaluation liés
   → revue humaine de sécurité, données et usage demandé
   → package/build reproductible et configuration sans secret
   → cible non-production identifiée + permissions minimales
   → mise en service contrôlée sous fenêtre et scope limités
   → tests de santé, accès, sortie et sécurité autorisés
   → décision humaine de garder, rétrograder ou arrêter
   → retrait/rollback tracé + règles de rétention appliquées
```

Ce schéma est une séquence conceptuelle ; ce n’est ni une sortie de run, ni une preuve qu’une étape existe ou a été exécutée. Il ne fournit aucun ID, modèle, image, endpoint, score ou résultat fictif.

## 4. Portes de préparation recommandées

| Porte | Éléments à définir dans une phase R7 autorisée | Condition d’arrêt |
|---|---|---|
| **G0 — périmètre et cible** | Usage et population, rôle d’assistance, scope de démo, environnement, propriétaire, fenêtre d’exposition, réseau, pays/région, données autorisées, opérations permises/interdites. | Cible, owner, permission ou classification inconnus : rester documentaire, `BLOCKED`. |
| **G1 — artefact** | Identité immuable du modèle/package, SHA-256, parents source/code/env, format/version, provenance, droits et permission d’exécution. | Des paramètres JSON de run R5 existent, mais ne sont ni validés ni promus/versionnés; ne pas les traiter comme modèle prêt à servir, packager ou charger. |
| **G2 — qualité/évaluation** | Rapport de R5 qui correspond au même modèle/version, split/supports, mapping réel ou décision raw-code, métriques calculées et limites. | Résultat absent/incompatible ou claim non défendable : pas de promotion. |
| **G3 — sécurité du package** | Lock/SBOM et versions, base image/build, entrées, secrets externes au package, restrictions d’exécution, identité de service, permissions réseau et stockage. | Secrets présents, format exécutable non fiable, vulnérabilité critique ou config non connue : bloquer. |
| **G4 — revue humaine** | Rôles, conflits d’intérêt, approbateur, décision motivée, scope (démo seulement), restrictions, date, expiration, rollback owner. | Aucun mandat/approbateur interne confirmé (Q-031) : pas d’approbation ni de statut de registry réel. |
| **G5 — test de non-production** | Protocole santé, test fonctionnel et sécurité, test sans données personnelles réelles, journal minimisé, critères de succès et arrêt. | Pas d’autorisation écrite pour cible/service/traffic : aucun test ni endpoint. |
| **G6 — exposition contrôlée** | Route, audience, durée, quotas, monitoring humain, arrêt d’urgence, contact incident, restauration et retrait. | Toute exposition non voulue, fuite, dérive critique ou résultat inattendu : couper, préserver les preuves autorisées et escalader. |
| **G7 — promotion/retrait** | Événements de registre append-only, version/alias exacts, décision séparée, plan de rollback vérifié, rétention/suppression du package, logs et backups. | Un tag, alias, hash ou test réussi ne remplace pas la décision humaine. |

## 5. Scénarios à distinguer

### A. Simulation pédagogique

- Peut décrire les étapes, les rôles hypothétiques et les transitions comme une maquette de processus.
- Étiqueter chaque élément **SIMULÉ** ou **PROPOSÉ** ; ne pas inventer de run, métrique, endpoint, journal ou approbation.
- Ne pas injecter de données internes/clients, de secrets ou de vrais tokens.
- Ne pas décrire une simulation comme un « déploiement réel ».

### B. Démonstration réelle contrôlée

À considérer uniquement après autorisation R7 précise : environnement explicitement choisi et non-production, owner, données/fichier scope, autorisation réseau/service, identités minimales, version d’artefact, fenêtre de test, contrôles avant/après, procédure d’arrêt et de rollback. Aucun de ces paramètres n’est actuellement confirmé.

### C. Production

Hors de la présente préparation. `APPROVED_FOR_DEMO` n’autorise pas une exposition réelle au public, aux clients ou aux workflows opérationnels ; `APPROVED_FOR_PRODUCTION` exigerait une revue/autorisation et des exigences de disponibilité, sécurité, droit, risque, support et exploitation distinctes, à traiter plus tard.

## 6. Décisions internes et risques à lever

- **Rôles et pouvoir d’approbation :** Q-031 ; nommer owner du modèle, opérateur, réviseur sécurité/données et décideur habilité, avec séparation si possible.
- **Environnement / artefacts / logs :** Q-032–Q-033 ; emplacement, IAM, stockage, chiffrement, backups, restore, région, classification, journaux, retention et effacement.
- **Type de serving :** batch, CLI locale, API locale, ou autre ; choix non fait. Chaque mode a des accès, données, logs, exposition et tests différents.
- **Identité / secrets :** aucun compte de service, gestionnaire de secret, certificats, clés ou réseau n’est confirmé.
- **Rollback :** propriétaire, artefact précédent, critères de déclenchement, limites de temps et preuve de restauration doivent être définis puis testés seulement après permission.
- **Risque d’overclaim :** métriques tabulaires UCI et une démonstration contrôlée ne valident pas une détection de phishing en conditions réelles ni une aptitude production.
- **Risque d’action involontaire :** les prédictions ne doivent pas déclencher un blocage, un email ou une action cyber réelle sans autorisation distincte et supervision humaine.

## 7. Livrables R7 documentaires — versions initiales

- [`06_DEPLOIEMENT_ET_OBSERVABILITE/R7_WORKFLOW_DEPLOIEMENT_ROLLBACK.md`](../06_DEPLOIEMENT_ET_OBSERVABILITE/R7_WORKFLOW_DEPLOIEMENT_ROLLBACK.md) — workflow conceptuel, portes, health-check, promotion, rollback, arrêt et retrait; aucun mécanisme réel configuré ou testé.
- [`06_DEPLOIEMENT_ET_OBSERVABILITE/R7_PLAN_DEMO_REELLE_CONTROLEE.md`](../06_DEPLOIEMENT_ET_OBSERVABILITE/R7_PLAN_DEMO_REELLE_CONTROLEE.md) — plan documentaire et matrice simulé/réel/production, critères/gates et preuves; aucune cible ou démonstration autorisée.
- Références de dépendance : R5, livrables R6, R11, Q-001, Q-031–Q-033 et registres de risques/sources/décisions.

Ces versions sont des **spécifications conceptuelles initiales**, pas des procédures approuvées ni une preuve de tests; les gates internes, la shortlist R6/R11 et l’artefact utilisable restent indisponibles.

## 8. Conditions pour démarrer la phase R7 complète

1. L’artefact exact choisi pour une éventuelle démonstration existe réellement, est autorisé et lié à une évaluation traçable sous R6; ses limites sont visibles. Si l’artefact envisagé est celui de R5, les métriques restent `RAW_CODE_ONLY`, `-1`/`1` opaques et le JSON de paramètres n’est pas un modèle prêt à servir.
2. La provenance, les droits, le format de serving et les limites d’usage de cet artefact sont établis; aucun résultat ou modèle n’est fabriqué pour satisfaire ce critère.
3. Le directeur/owner confirme l’objectif de la démo, la cible, l’environnement, le type de trafic, les données et les usages interdits.
4. L’IT/sécurité valide identité, accès, réseau, stockage/logs, secrets, backups, incident, retrait et rollback.
5. Les permissions précisent exactement qui peut lire/écrire/exécuter, quel code/artefact, quelles dépendances, quelle machine/cible, période et données ; mentionner explicitement les tests autorisés.
6. Les critères de succès/arrêt/rollback et les responsables sont approuvés ; l’approbation de démo reste distincte d’une approbation de production.
7. SRC-130/DEC-045 autorise les spécifications; SRC-131/DEC-046 autorise la recherche publique read-only, la comparaison et les recommandations conditionnelles. Toute implémentation, clone, installation, test exécuté, accès, endpoint, service ou déploiement réel nécessite une autorisation écrite distincte, cible/version/owner et critères documentés.

## 9. Prochaine étape

Les spécifications initiales du workflow et du plan de démonstration sont rédigées; la recherche publique comparative FastAPI, BentoML/BentoCloud, MLflow et KServe est documentée sous DEC-046. En réponse ultérieure SRC-141, l’utilisateur confirme qu’aucun des éléments d’infrastructure discutés (Kubernetes/Gateway API, BentoCloud, registre/backend MLflow) n’est en place; aucun candidat n’est sélectionné. Cette déclaration ne constitue pas un inventaire complet d’autres systèmes. R7 reste `IN PROGRESS — SHORTLIST À VALIDER`. Aucun dépôt cloné, logiciel installé/lancé, test/prototype/endpoint/service/déploiement/rollback réel pour EM MLOps. Le prochain gate demeure la décision sur un candidat et la confirmation de l’owner, de l’artefact et des dépendances Q-001/Q-031–Q-033/R6/R11 avant tout test. Toute opération exige une autorisation exacte et indépendante.
