# R7 — Plan de démonstration réelle contrôlée et matrice des modes

**Mise à jour :** 28 octobre 2026  
**Sources de portée :** demande utilisateur de spécifications `SRC-130` / `DEC-045`, puis autorisation de recherche publique read-only et recommandations `SRC-131` / `DEC-046`.  
**Statut :** plan/matrice documentaires rédigés; recherche publique comparative initiale et shortlist conditionnelle produites, en attente de validation utilisateur. Aucun composant, environnement, owner, service, endpoint, cible ou jeu de données de démonstration n’est approuvé. Aucun prototype, test, endpoint, service ou déploiement n’a été exécuté pour EM MLOps.

> Ce plan ne donne pas de permission d’accéder à une cible réelle. Toute démonstration réelle, y compris isolée/non-production, exige une autorisation écrite distincte et bornée. L’estimation de 16–28 h concerne la recherche et la spécification; les essais, déploiements et remédiations sont exclus.

## 1. Matrice de distinction — simulé / réel contrôlé / production

| Dimension | Simulation pédagogique | Démonstration réelle contrôlée (non-production) | Production |
|---|---|---|---|
| **Finalité** | Expliquer les étapes et portes avec données/états fictifs ou texte conceptuel. | Démontrer une fonction autorisée dans un environnement explicitement non-production et isolé. | Servir un usage opérationnel approuvé; hors du présent scope R7. |
| **État aujourd’hui** | Peut être spécifiée documentairement; aucun run ou exemple simulé n’a encore été exécuté. | `BLOCKED / NOT AUTHORIZED` — aucune cible/owner/environnement fourni. | `OUT OF SCOPE / NOT AUTHORIZED`. |
| **Cible** | Aucun système; maquette narrative ou diagramme documentaire. | Cible exacte, propriétaire, région/réseau, fenêtre et accès à confirmer; rien n’est présumé. | Plateforme et domaines approuvés par l’entreprise; inconnus et non recherchés avant R11. |
| **Composant** | Aucun produit à installer ou exécuter. | Composant/version approuvé après shortlist R6/R11 et revue officielle ciblée. | Stack/version décidée et exploitée selon approbations futures; non sélectionnée. |
| **Artefact** | Aucun artefact modèle déployable; placeholders doivent être explicitement marqués fictifs. | Modèle/package/version réellement évalué, autorisé, traçable par R6 et hash/référence confirmés. | Artefact promu distinctement, signé/stocké/maintenu selon décisions futures. Aucun artefact prêt à servir n’est actuellement établi. |
| **Données / requêtes** | Données fictives sans secret/PII; pas de requêtes vers un service réel. | Entrées synthétiques ou autres entrées explicitement autorisées, précisées avant exécution; aucun trafic utilisateur/client par défaut. | Données et traitement approuvés selon classification, droits, consentements et obligations; inconnus. |
| **Réseau / exposition** | Aucun binding, port, DNS, service ni appel externe. | Isolation, réseau, binding, audiences, quotas, TLS/auth et exposition bornés par écrit; aucun endpoint par défaut. | Exposition et disponibilité soumises à architecture, sécurité, DNS, IAM et approbations distinctes. |
| **Autorisation** | Spécifications sous DEC-045; recherche publique read-only et recommandations conditionnelles sous DEC-046. | GO séparé nommant action, cible, owner, opérateur, artefact, données, fenêtre et limites. | Décision/approbation production séparée; aucune autorisation de recherche ou de démo ne s’étend jamais à ce mode. |
| **Health-check** | Liste conceptuelle de signaux; aucune vérification réellement lancée. | Vérifications prédéfinies et sorties minimisées sur la cible autorisée; seuils établis à l’avance. | SLO, monitoring, incident et support propres à l’exploitation; non définis. |
| **Rollback / arrêt** | Décrire les conditions et responsabilités comme hypothèses, sans prétendre à un test. | Plan et owner approuvés; exercice/rollback seulement sur autorisation explicite; enregistrer `NOT RUN` si non exercé. | Plan de restauration/résilience vérifié selon décisions d’exploitation et obligations; non exécuté. |
| **Résultat / claim** | Toujours étiqueté `SIMULÉ`/`PROPOSÉ`; pas de métrique, health status ou approbation inventés. | Résultat limité à la cible, version, données et fenêtre réellement testées; pas de claim général/production. | Claims limités à preuves d’exploitation et validation métier/risque réellement approuvées. |
| **Retrait / conservation** | Aucune ressource réelle à retirer; contenus fictifs clairement identifiés. | Révocation, arrêt, logs, backups, suppression et rétention traités par owners selon politiques confirmées. | Procédures d’exploitation, archivage, effacement et restauration approuvées. Q-032/Q-033 restent ouverts. |

## 2. Gate de dépendances — aucun test ne peut être cadré précisément aujourd’hui

| Dépendance | État établi | Gate nécessaire avant la suite |
|---|---|---|
| **R5 — évalué et utilisable** | Run assistant-side exploratoire; chiffres acceptés pour documentation `RAW_CODE_ONLY` uniquement. `result=-1/1` reste opaque; droits/provenance et approbations R5 ouverts; aucun modèle sérialisé prêt à servir établi. | Ne pas traiter le JSON de paramètres comme modèle; clarifier les réserves métier/droits et définir un artefact réel/versionné si usage ultérieur autorisé. |
| **R6 — provenance / gouvernance d’artefact** | R6 `IN PROGRESS`; documentation présente, mais preuve opérationnelle end-to-end/registry et décisions internes manquent. | Résoudre ou formaliser les blockers concernés avant sélection et preuve d’artefact. |
| **Q-001 — cible et propriétaire** | `BLOCKED`; aucun environnement, service, owner, domaine ou sous-domaine confirmé. | Obtenir uniquement les informations nécessaires auprès du propriétaire compétent : nom logique, owner, classification, environnement, audience, réseau, région, fenêtre et périmètre autorisé. |
| **Q-031 — rôles/approbation** | `UNKNOWN / REVIEW REQUIRED`; aucune autorité ou séparation de rôles confirmée. | Obtenir les fonctions décisionnelles réellement habilitées et leurs limites; ne pas fabriquer de noms ou rôles. |
| **Q-032 — stockage/IAM/backups/région** | `UNKNOWN / REVIEW REQUIRED`; aucune destination ou identité confirmée. | Définir où l’artefact/config/logs peuvent résider, qui accède, région, chiffrement, sauvegardes et restore. |
| **Q-033 — classification/logs/rétention** | `UNKNOWN / REVIEW REQUIRED`; politique non fournie. | Confirmer les champs permis/interdits, minimisation, accès aux logs, durée, effacement et owner. |
| **R11 — infrastructure/exploitation** | `NOT STARTED`; aucune shortlist d’infrastructure validée. | Produire une shortlist/option R11 et faire confirmer la sélection avant documentation propre à l’outil ou au provider. |
| **Composant de serving** | La recherche publique read-only compare FastAPI, BentoML/BentoCloud, MLflow Serving et KServe 0.21+ dans `R7_RECHERCHE_CANDIDATS_TECHNIQUES.md`; aucun choix n’est présumé et aucune plateforme interne n’est confirmée. | Faire valider/rejeter la shortlist par l’utilisateur; vérifier ensuite plateforme/version/CRD/compte et contraintes réelles. Toute opération de prototype ou de test est un gate séparé. |

## 3. Informations internes minimales à demander — uniquement via owner/canal autorisé

Aucun de ces faits n’est actuellement établi. Les réponses doivent être des références/logical IDs et décisions minimales; **ne pas envoyer** de mot de passe, token, clé privée, secret de production, donnée personnelle, payload ou dump de configuration.

| Champ minimal | Pourquoi nécessaire | Réponse actuelle |
|---|---|---|
| Objectif de démonstration, audience autorisée et usages interdits | Déterminer ce qui est montré et empêcher l’assimilation à une validation métier/production. | `UNKNOWN` |
| Mode souhaité (simulation ou réel contrôlé) et critère de succès | Empêcher une action réelle par défaut et fixer l’arrêt. | Aucune décision de mode réel; simulation documentaire seulement pour l’instant. |
| Owner et approbateur autorisés; opérateur; contacts d’escalade/arrêt | Définir qui peut décider, agir et arrêter; Q-031. | `UNKNOWN` |
| Environnement et cible logique, classification, owner technique | Séparer staging/non-production et production; Q-001. | `UNKNOWN` |
| Portée réseau/exposition, audience, domaine/sous-domaine et région | Éviter endpoint/traffic/DNS non autorisé. | `UNKNOWN` |
| Artefact/version, provenance, permissions et preuve d’évaluation | Rattacher la démo à un objet réel autorisé; dépend de R5/R6. | Aucun modèle sérialisé/serving artefact démontré. |
| Entrées autorisées et non autorisées; origine, minimisation et durée | Réduire transfert, privacy et risque de données. | `UNKNOWN`; aucun dataset de démo additionnel autorisé. |
| Stockage, accès, secrets, logs, backup/restore, rétention et effacement | Préparer l’exploitation et le retrait; Q-032/Q-033. | `UNKNOWN` |
| Fenêtre, limites d’exécution/trafic, critères santé/arrêt | Faire un protocole exact et réversible. | `UNKNOWN`; aucun seuil chiffré inventé. |

Les informations R11 et Q-001/Q-031–Q-033 doivent être recueillies par les acteurs autorisés. Si la réponse implique un accès interne, un secret ou une donnée protégée, demander une attestation synthétique plutôt qu’un accès ou un transfert de contenu sensible.

## 4. Recherche publique officielle et limites

La recherche Web/GitHub publique R7 a été effectuée en lecture seule sous SRC-131/DEC-046; la comparaison conditionnelle est consignée dans [`R7_RECHERCHE_CANDIDATS_TECHNIQUES.md`](R7_RECHERCHE_CANDIDATS_TECHNIQUES.md) (sources SRC-132–140). Elle a examiné les surfaces de serving, health-check, tests, promotion/canary/rollback et dépendances de version publiées par FastAPI, BentoML/BentoCloud, MLflow et KServe. Les preuves des mainteneurs sont séparées des preuves EM MLOps; aucune infrastructure d’entreprise n’a été vérifiée.

Axes de comparaison :

- interface de serving/inférence, conteneurisation et versionnement des artefacts;
- liveness/readiness, timeouts, signaux d’erreur et health endpoints;
- version pinning, build/release, compatibilité et publication des images;
- méthodes documentées de déploiement non-production, promotion, rollback et retrait;
- authentification/autorisation, réseau, secrets, logs, politique de sécurité/advisories, licence et support;
- exemples officiels uniquement pour comprendre la configuration, sans les cloner ni les exécuter.

La documentation détaillée d’une cible/version précise reste à vérifier après validation du candidat et confirmation de la plateforme existante. La recherche publique ne constitue pas une autorisation d’installer, cloner, créer un compte, tester un serveur ou déployer. FastAPI, BentoML/BentoCloud, MLflow Serving et KServe restent candidats non sélectionnés; les preuves des mainteneurs ne sont pas des tests d’EM MLOps.

## 5. Séquence documentaire et gates ultérieurs

1. **Maintenant — revue de la shortlist :** présenter les recommandations conditionnelles de `R7_RECHERCHE_CANDIDATS_TECHNIQUES.md` à l’utilisateur pour validation/rejet; aucune technologie n’est retenue par défaut.
2. **Après réponse/option choisie :** établir si la plateforme existe déjà; résoudre les dépendances de gouvernance, artefact et R11. Toute vérification ciblée à une version/cible reste read-only jusqu’à nouvelle autorisation, et aucun prototype/test n’est lancé avant un scope technique explicitement borné.
3. **Avant un test réel :** préparer une fiche d’essai exacte indiquant opérateur, approbateur, date/fenêtre, cible, environnement, version/hash, entrée, réseau, commandes, critères, health-check, limite d’exposition, arrêt, rollback, retrait, rétention et preuve attendue. Soumettre pour autorisation écrite distincte.
4. **Après autorisation seulement :** si la demande est acceptée, exécuter uniquement le test qui correspond à l’autorisation; consigner `PASS/FAIL/BLOCKED/NOT RUN` et ce qui a réellement été observé. Un rollback n’est `TESTED` qu’après exercice autorisé.
5. **Production :** hors de ce gate R7. Exiger une décision distincte et des contrôles d’exploitation appropriés; aucun passage automatique depuis une démo.

## 6. Risques et contrôles de communication

| Risque | Contrôle documentaire / opérationnel proposé | État |
|---|---|---|
| Démo simulée décrite comme réelle | Étiquettes visibles `SIMULÉ`, `PROPOSÉ`, `RÉEL — PROUVÉ`; ne jamais créer de faux IDs, logs, métriques ou health status. | `OPEN` jusqu’à revue et utilisation contrôlée. |
| Permission trop large / cible non identifiée | Autorisation précise par action, cible, owner, environnement, données, réseau, durée, opérateur et arrêt; refuser toute extension tacite. | `OPEN`; R7 technique non autorisée. |
| Secret/credential exposé | Ne pas demander/coller des secrets; séparer secret et artefact; permissions minimales; revue config/logs avant action autorisée. | `OPEN`; aucun système inspecté. |
| Rollback non testé ou réussite exagérée | Status distinct `PLAN DOCUMENTÉ` vs `TESTÉ` vs `EXÉCUTÉ`; noter `NOT RUN` si aucun exercice autorisé. | `OPEN`; aucun rollback exécuté. |
| Staging confondu avec production | Identifiants/URLs/identités séparés si l’organisation les fournit; bannière et approbation distinctes; pas de production dans la présente autorisation. | `OPEN`; environnements internes inconnus. |

## 7. Critères de sortie documentaires et techniques

### Sortie de la spécification documentaire

- workflow décrit avec chaque étape étiquetée conceptuelle/simulée/réelle/production;
- gates d’owner, identité, environnement, exposition, approbation, health-check, promotion, rollback, urgence, retrait et logs couverts;
- matrice des modes présente; inconnues Q-001/Q-031–Q-033/R6/R11 explicites;
- aucun service ou endpoint exposé, aucun outil sélectionné, aucune preuve opérationnelle revendiquée.

### Sortie d’une démonstration réelle éventuelle (non atteinte)

- cible, owners, opérateur, mode, réseau, région, données, version/artefact et autorisation écrite confirmés;
- critères réussite/arrêt et health-check fixés avant exécution;
- preuves réelles des vérifications autorisées et journaux minimisés;
- rollback/restauration réellement exercé et attesté, si exigé, sinon `NOT RUN`;
- retrait, révocation, rétention et fermeture documentés par les owners;
- aucun claim de production sans autorisation et preuves production distinctes.

## 8. Décision actuelle

Les livrables de workflow et de plan sont des **spécifications documentaires**; la recherche publique technique initiale est documentée et sa shortlist conditionnelle attend la validation utilisateur. Aucun prototype, test, service, endpoint ou démonstration n’a été exécuté pour EM MLOps; aucun outil n’est sélectionné. L’estimation utilisateur de **16–28 heures** concernait la recherche et la spécification documentaire; elle n’inclut ni un choix d’outil, ni les réponses internes, ni un test réel, ni un déploiement. Le prochain gate est la validation de la shortlist par l’utilisateur et la confirmation de la plateforme/owner; tout test ou déploiement demandera une autorisation distincte, une cible précise et les prérequis R6/R11. Aucun service exposé par défaut.
