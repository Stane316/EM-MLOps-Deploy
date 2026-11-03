# Sprint 6 — Démonstration batch non-production, arrêt, observabilité minimale et sécurité

**Projet :** EM MLOps Deploy  
**Version du document :** 0.1 — rédaction préparatoire  
**Date :** 28 octobre 2026  
**Statut :** proposition documentaire à présenter au Directeur; S6 n’est pas lancé et aucune démonstration ou réalisation produit n’est autorisée par ce document.  
**Référence de séquencement :** roadmap générale S0–S7, Sprint 6 « Démo batch non-production, arrêt, observabilité minimale et sécurité ».  
**Charge planifiée conservée :** 16–24 h de préparation/validation autorisée, environ 2–4 semaines à 6–10 h/semaine, hors attente et opérations non autorisées. Cette enveloppe n’est ni un engagement ni un coût monétaire.

> **Portée stricte.** Ce dossier planifie S6 et ses sous-sprints S6.1–S6.8. Il ne réalise ni démo, ni code, ni test produit, ni inspection machine/interne, ni scan, ni pentest, ni test de charge, ni backup/restore, ni accès à une cible, ni installation, ni compte, service, achat, téléchargement/exécution de modèle, transfert, publication ou déploiement. Les démonstrations et tests cités sont des activités futures conditionnées à des décisions distinctes; aucun n’est exécuté ou autorisé par ce document.

## 1. But et résultat attendu de S6

S6 prépare les conditions d’une éventuelle démonstration **batch, bornée et non-production**, mais uniquement si le Directeur a approuvé le besoin et le scope exacts, la cible, l’environnement, le mode, les données/fixtures, les fenêtres, les actions permises/interdites, les limites, l’arrêt/retour et les preuves. L’option locale est une hypothèse de planification issue de la roadmap; ni une machine ni sa disponibilité ne sont confirmées.

Le sprint vise aussi à spécifier une observabilité minimale et honnête : une valeur absente, périmée, inconnue, en erreur, non exécutée ou égale à zéro ne doit jamais être confondue avec une autre. Les signaux R8, seuils, canaux et politiques ne sont pas approuvés par ce document. Aucun statut ne devient `PASS` par simple affichage ou parce qu’une démo s’est terminée.

### Modes de démonstration à garder séparés

1. **Documentaire** — présent plan, gabarits et décisions en préparation; aucune exécution produit. C’est le seul mode utilisé dans cette rédaction.
2. **Simulation synthétique C0** — possible seulement si le Directeur autorise séparément les fixtures et leur exécution. Elle démontre un parcours, jamais une performance ML ou le comportement d’un run réel.
3. **Batch réel non-production** — possible seulement après un mandat distinct couvrant cible, version, données/entrées, environnement, fenêtre et preuves. Si la tâche nécessite C1, toutes les portes de S4 et les permissions nouvelles s’appliquent. `R5` ne sert pas de raccourci.
4. **Production** — exclue de S6 et non autorisée.

Aucun scénario ne mélange des étapes simulées et réelles sous un même libellé. La simulation n’est pas une preuve de résultat réel; un run réel non-production ne vaut pas un déploiement ou une approbation de production.

### Livrables visés si un S6 ultérieur est autorisé

- Un plan de démonstration versionné, avec mode, cible, fenêtre, préconditions, actions autorisées/interdites et critère d’arrêt.
- Une fiche de préflight révisée par le Directeur, qui peut aboutir à `BLOCKED` sans lancer la tâche.
- Un runbook d’arrêt contrôlé et de retour à la version précédente, sans action destructive ni restauration présumée.
- Une spécification d’observabilité minimale avec signaux, sources, unité/support/fenêtre et sémantique `NO_DATA`/`STALE`/erreur/zéro définis par le Directeur.
- Une matrice de risques et un rapport de preuve à destination approuvée; toute preuve réelle est bornée à la cible et au mandat.
- Des tests de préflight, d’arrêt, d’erreur, de portée, de statut et de version écrits avant le code et l’essai; leurs exécutions restent soumises à un mandat R14 distinct.
- Si aucune porte n’est levée : le dossier indique les états exacts `BLOCKED` ou `NOT RUN` et ne présente aucune démo comme réalisée.

## 2. Dépendances, préconditions et état actuel

### 2.1 Préconditions obligatoires

| Précondition | Preuve attendue du Directeur avant l’activité liée | Règle si absente |
|---|---|---|
| Besoin et périmètre S0 | Décision datée et portée; objectif de démonstration et exclusions. | Pas de cible ou de critère final; rester en documentation. |
| Décisions S1/S2 | Stack/environnement, contrats, états et références décidés ou explicitement laissés ouverts. | Ne pas faire tourner un composant sur un choix supposé. |
| S3 et S4 | Mode/sortie C0 et conditions de runner examinés; C1 reste une décision distincte. | Pas de réutilisation automatique d’une CLI, fixture ou runner candidat. |
| S5 et dossier de preuve | Références, décision humaine, destination, accès et rétention approuvés si une preuve réelle doit être conservée. | Pas de collecte, persistance ou partage de preuve produit. |
| Cible et environnement non-production | Système ou machine exacte, version et mode; confirmation de disponibilité par le Directeur. | Pas d’accès ou d’inspection; cible reste `UNKNOWN/BLOCKED`. |
| Mandat de démo | Date/fenêtre, objectif, audience si applicable, étapes, données, actions, exclusions et arrêt. | Aucune démonstration réelle; une autorisation de planification ne suffit pas. |
| Données/entrées | Fixture C0 autorisée ou fichier exact approuvé pour une nouvelle finalité, selon le mode. | Pas d’accès, lecture, transformation, copie ou run. |
| Limites et arrêt | Limites de temps/ressources, conditions d’arrêt, version de retour et conditions de reprise décidées. | Ne pas lancer; aucune valeur par défaut non approuvée. |
| Réseau et exposition | Politique explicite, cible et exclusions; aucune route ou écoute publique. | Aucun trafic ou listener; si la limite ne peut être garantie, bloquer. |
| Tests et oracles | Cas, critères, preuve et conditions d’arrêt relus avant code/essai; mandat R14 distinct. | Les tests restent `BLOCKED`/`NOT RUN`. |
| Rôles du projet | Le Directeur décide; le stagiaire/porteur agit uniquement sous son mandat. | Aucun tiers, opérateur ou observateur de projet n’est inventé. |

### 2.2 État actuel

La documentation S0–S5 constitue une planification et ne prouve ni approbation, ni mise à disposition d’une cible, ni existence d’un runner, ni permission de C0/C1, ni mandat de démonstration ou de test. La machine rapportée n’a pas été vérifiée; aucune cible ou audience n’est confirmée. S6 démarre donc au statut **`BLOCKED — planification documentaire seulement`**. Une réponse future du Directeur ne lève que la porte explicitement visée.

### 2.3 Ce qui ne vaut pas autorisation

- Une estimation locale dans la roadmap ne confirme pas qu’une machine est disponible ou suffisamment isolée.
- Un résultat S4 ou une simulation C0, s’ils existaient ultérieurement, ne constituent pas un mandat S6.
- Une cible qualifiée de « test » ou de « démonstration » reste une cible réelle et nécessite une permission exacte.
- Une validation du plan ou une présentation au Directeur ne permet pas le partage à une autre audience.
- Un run local terminé ne vaut pas acceptation métier, certification de sécurité, déploiement ou production.

## 3. Gouvernance et garde-fous

### 3.1 Les deux seuls rôles du projet

| Rôle | Mandat proposé pour S6 | Décisions réservées |
|---|---|---|
| **Directeur d’EM Consulting Bénin** | Bénéficiaire, référent métier et technique/ML; décide de la portée, de la cible, du mode, des données, de l’audience, des limites, du mandat et de l’acceptation. | Autorise ou refuse toute démo, tout test, toute donnée, cible, partage, arrêt/reprise, retour de version et décision de sortie. |
| **Stagiaire / porteur** | Prépare le plan, le préflight, les textes et le runbook; exécute uniquement les tâches explicitement autorisées par le Directeur. | Ne choisit pas la cible, ne s’auto-autorise pas, ne modifie pas le scope et ne signe pas une acceptation à la place du Directeur. |

Aucun rôle d’owner/propriétaire générique, d’opérateur tiers, d’observateur, de sécurité, d’IT, de testeur indépendant ou d’approbateur externe n’est ajouté à l’équipe. Si une participation externe devenait nécessaire, le Directeur l’étudierait dans une décision distincte; elle ne constitue pas un troisième rôle projet dans ce plan.

### 3.2 Contraintes immuables

- `R5` demeure strictement `RAW_CODE_ONLY`; `result=-1/1` reste opaque. Ne pas ouvrir, lire, hasher ou parser les artefacts R5 non-Markdown.
- Aucun nouveau droit sur C1, les données internes, des logs, alertes ou URL n’est inféré des décisions passées. C1 reste conditionnel à une autorisation spécifique au nouvel usage.
- Aucun test produit R14 n’est documenté comme exécuté. Les cas S6 sont des plans futurs; aucun `PASS` n’est créé par cette rédaction.
- Les exigences R15 restent candidates et les recommandations/scores R16 restent non décisionnels.
- Le mode, la cible, la version, la fenêtre, l’acteur du projet, les données, le réseau, les actions, l’arrêt et la preuve doivent être couverts par un mandat daté et précis.
- Pas d’accès réseau, de listener, d’endpoint public, de transfert ou de service externe dans le plan de base. Toute évolution du réseau exige un cadrage et une autorisation nouveaux.
- Pas de pentest, scan, charge, backup/restore ou action en production par défaut; chacun demanderait un mandat distinct et spécifique.
- Aucun indicateur n’est interprété sans source, unité, support, fenêtre et seuil décidés; `UNKNOWN`, `NO_DATA`, `STALE`, erreur et zéro observé restent différents.
- Aucun risque n’est accepté par le stagiaire ou par la rédaction; les décisions et acceptations réservées appartiennent au Directeur.
- Aucun prix, coût total, disponibilité machine ou localisation physique n’est supposé.

## 4. Modes, cible et périmètre de la démonstration

### 4.1 Mode documentaire

Le plan, le runbook, les matrices et les exemples textuels sont présentés comme documents de préparation. Ils ne démontrent pas qu’un runner existe, qu’un contrôle fonctionne ou qu’une cible est accessible. Aucun résultat n’est simulé dans ce mode.

### 4.2 Simulation synthétique C0

Une simulation future peut servir à expliquer le flux, les états, les erreurs, les portes et le rapport si le Directeur autorise le protocole C0 et son exécution. Elle doit être identifiée à chaque étape comme simulation et ne pas être dérivée de données réelles. Elle ne contient pas d’entraînement, de prédiction ou de score ML.

### 4.3 Run batch réel non-production

Un run réel ne pourrait être envisagé que sur la cible et le mode exacts nommés dans le mandat. Si une donnée C1 est concernée, la permission de nouvel usage, les droits/provenance, le mapping primaire et le protocole S4 doivent être établis; l’autorisation R5 précédente ne se transfère pas. Les données internes/client et les URL en direct restent hors scope S6.

Avant tout run réel, le Directeur doit déterminer si les actions prévues sont réellement non-production, quelles conséquences sont possibles et quelle procédure arrête/retourne l’état. Le terme « non-production » n’est pas une garantie de faible risque.

### 4.4 Production

Production, service continu, listener, promotion automatique, test sous trafic et exposition à des utilisateurs/clients sont hors périmètre et sans autorisation. Aucun script de démonstration S6 ne doit proposer un chemin qui bascule vers la production.

### 4.5 Carte des modes

| Mode | État actuel | Entrées | Règle de présentation |
|---|---|---|---|
| Documentaire | Mode de la présente livraison | Documents de planification | « Planification seulement — aucune exécution produit ». |
| Simulation C0 | `NOT RUN`/`BLOCKED` | Fixtures synthétiques seulement, si autorisées | « SIMULATION — PAS UN RÉSULTAT RÉEL » à chaque écran/rapport. |
| Réel non-production | `BLOCKED` | Cible/version/données/mandat exacts, si autorisés | Afficher mode, cible, fenêtre et autorisation; séparer toute étape simulée. |
| Production | Hors scope / non autorisée | Aucune | Ne pas l’exposer comme option exécutable. |

## 5. Préflight avant toute démonstration

Le préflight contrôle les conditions et peut produire un refus; il ne constitue jamais un GO automatique. Une tâche réelle ne démarre qu’après que le Directeur a explicitement autorisé le lancement dans la portée vérifiée.

| Contrôle | Vérification future candidate | Comportement si absent/ambigu |
|---|---|---|
| Décision et mandat | Date, portée, tâche, cible, mode, fenêtre, actions permises/interdites et conditions d’arrêt. | Pas de lancement; `BLOCKED`. |
| Identité de la cible | Système/environnement exact et version confirmés par le Directeur. | Pas d’accès; cible `UNKNOWN`. |
| Statut non-production | Limite entre environnement autorisé et production documentée. | Aucun essai réel si le statut est incertain. |
| Entrée et provenance | Fixture C0 explicitement approuvée ou référence C1 exacte avec nouveau droit d’usage. | Pas de lecture, copie ou traitement. |
| Mapping/protocole | Source primaire, mapping, protocole, métriques/supports et critères approuvés pour l’action ML éventuelle. | Pas de run ML ou de claim métier; C0 seulement si autorisé. |
| Code/configuration | Versions exactes couvertes par le mandat; pas d’option ou de branche non approuvée. | Dossier incomplet; pas d’exécution. |
| Environnement/ressources | Capacité de la machine confirmée, limites de durée/CPU/mémoire/disque autorisées. | Pas d’inspection; si données inconnues, ne pas lancer. |
| Isolation et privilèges | Méthode justifiée pour la cible, l’entrée et l’action. | Pas de run réel si l’isolation ne peut être établie. |
| Réseau | Aucune route/listener/appel non autorisé; politiques d’accès explicites. | Bloquer si une dépendance réseau imprévue existe. |
| Fenêtre et limites | Début/fin, conditions d’arrêt, ressources et effets acceptés par le Directeur. | Hors fenêtre ou seuil indécidable : arrêter avant run. |
| Retour de version | Version antérieure connue et procédure de retour approuvée, si nécessaire. | Aucune modification ou démonstration si le retour est obligatoire mais absent. |
| Preuves | Sorties, logs minimisés, destination, accès et rétention approuvés. | Pas de collecte/persistance de preuve réelle. |
| Statut de test | Cas R14 et oracles relus, autorisation de test distincte. | Test `BLOCKED`/`NOT RUN`; un mandat de démo seul n’autorise pas tous les tests. |

Le préflight doit distinguer « documents présents », « contrôles vérifiés » et « action autorisée ». La présence des deux premiers ne vaut pas le troisième.

## 6. Runbook d’arrêt, de retour et de reprise

### 6.1 Principes d’arrêt

Le runbook futur doit décrire l’arrêt avant le lancement. Les seuils, déclencheurs, personnes de l’équipe qui peuvent demander l’arrêt, commandes et conséquences seront décidés par le Directeur; aucune commande ni valeur n’est choisie ici.

Déclencheurs candidats à faire approuver :

- scope, cible ou version ne correspondent pas au mandat;
- entrée inattendue, référence non autorisée ou provenance douteuse;
- mapping, protocole, permission ou destination de preuve manquante;
- limite de durée/ressource atteinte ou état impossible à interpréter;
- tentative de réseau, listener, accès à une ressource hors scope ou fuite potentielle;
- différence entre mode affiché et action observée;
- erreur, timeout, processus restant actif ou sortie partielle;
- critère d’arrêt nommé dans le mandat, ou instruction du Directeur.

Le comportement candidat est : stopper la tâche selon la méthode autorisée; empêcher tout redémarrage/retry automatique; préserver l’état et les éléments de preuve minimaux autorisés; consigner l’état exact sans secret/donnée; informer le Directeur selon la procédure décidée; ne pas reprendre avant sa décision. Si l’arrêt lui-même risque d’endommager l’état, ne pas improviser une action destructive; appliquer uniquement le runbook approuvé.

### 6.2 Retour de version

Le « rollback » dans S6 signifie au plus le retour à une version antérieure connue de code/configuration dans un environnement autorisé; il ne signifie pas un rollback de production. Avant un essai futur, le Directeur doit décider la version de référence, les changements permis, l’état à comparer, la procédure de retour et la preuve attendue.

- Aucun retour destructif, suppression ou restauration de données n’est exécuté dans cette tâche.
- Backup/restore, récupération d’un service, modification de production et restauration de données sont exclus; ils nécessitent un mandat distinct.
- Si le code/config n’a pas de version antérieure approuvée ou si la procédure de retour n’est pas claire, le run réel est bloqué.
- Un test du retour de version est lui-même un test produit, à planifier avant le code/essai et à autoriser séparément selon R14.

### 6.3 Reprise après arrêt

Une reprise n’est pas automatique. Le Directeur décide si un run peut être relancé, dans quel mode et après quelle correction; chaque nouveau run reçoit un nouveau dossier de preuve seulement s’il a réellement lieu et est autorisé. Un run interrompu ne devient pas complet; ses mesures partielles ne sont pas utilisées comme résultat final sans critère préalable.

## 7. Observabilité minimale et sémantique des mesures

R8 reste documentaire / `IN PROGRESS / REVIEW REQUIRED`; aucun signal, seuil, canal ou rythme de surveillance n’est adopté ici. S6 peut seulement préparer une proposition limitée à ce qu’un run batch autorisé pourrait réellement rapporter.

### 7.1 Signaux candidats, à faire décider

| Signal candidat | Définition/évidence nécessaire | Limite |
|---|---|---|
| Mode | Documentaire, C0 simulation ou run réel non-production, affiché explicitement. | Le mode ne donne pas un statut de succès. |
| Statut d’exécution | État réellement observé : non lancé, bloqué, en cours, terminé, erreur ou inconnu, selon vocabulaire S2 décidé. | `COMPLETED` ne signifie ni qualité, ni approbation. |
| Heure de début/fin | Horodatages observés, fuseau/précision décidés. | Ne pas reconstruire un temps absent. |
| État de préflight | Contrôles exécutés/autorisés, ceux refusés et raisons. | Préflight positif ne donne pas le GO. |
| Erreur/arrêt | Catégorie, étape, déclencheur et résultat de l’arrêt, sans contenu sensible. | Pas de trace brute ou chemin personnel. |
| Ressources consommées | CPU/RAM/espace/temps réellement mesurés seulement si méthode et collecte permises. | Pas de mesure sans instrument autorisé; aucun seuil inventé. |
| Entrées/références | Références exactes qui ont réellement été utilisées ou `NOT USED`. | Une référence ne prouve ni droits ni qualité. |
| Mesure ML éventuelle | Valeur/support/unité/fenêtre/protocole/source et mapping autorisés. | Hors démonstration C0; aucune valeur d’un ancien run n’est réutilisée comme preuve S6. |

### 7.2 Missing-versus-zero et fraîcheur

- `NO_DATA` signifie qu’aucune observation/donnée n’est disponible dans le scope observé; il n’équivaut pas à zéro.
- `UNKNOWN` signifie que l’état n’a pas pu être établi; il n’équivaut ni à « absent » ni à « sans risque ».
- `STALE` ne peut être attribué que si le Directeur approuve une règle de fraîcheur, une source, une fenêtre et une comparaison à une heure observée. Sans seuil, l’état reste `UNKNOWN` ou le signal est omis.
- Une erreur représente une défaillance observée; elle ne doit pas être rendue comme un zéro ou une absence normale.
- Un zéro n’est une mesure que si la méthode, l’unité, le support/dénominateur et la fenêtre sont connus et autorisés. Un compteur absent ne devient pas `0` par défaut.
- Une simulation ou une fixture porte toujours le mode simulé; ses valeurs ne deviennent pas des valeurs mesurées de données réelles.

### 7.3 Journaux et preuves

Les logs éventuels doivent rester minimaux, locaux si la destination est approuvée, sans payload, secret, identifiant personnel, URL signée, chemins utilisateurs ou données d’entrée. Canaux, durée, accès et suppression restent `UNKNOWN` jusqu’à décision du Directeur. Un journal présent ne prouve pas qu’aucun autre événement n’a eu lieu et un rapport complet ne prouve pas une sécurité générale.

## 8. Limites de sécurité et de portée

### 8.1 Mesures de conception proposées

- Cible nominativement identifiée et versionnée dans le mandat, sans adresse publique ou cible tierce ajoutée par la rédaction.
- Une tâche batch à la fois, pas de tâche périodique, queue, API ou listener.
- Privilèges minimum et entrées/sorties limitées au scope autorisé; aucune inspection de machine dans ce dossier.
- Pas de réseau sortant par défaut; aucune télémétrie centrale ou service externe.
- Aucune donnée réelle dans C0; C1 seulement sous permission nouvelle et exacte.
- Gestion des secrets hors du rapport, sans création ou consultation de secret ici.
- Arrêt et retour documentés; pas de retry, restart, promotion ou déploiement automatique.
- Toute modification cible, version, fenêtre, données ou activité invalide le mandat concerné jusqu’à nouvelle décision du Directeur.

Ces éléments sont des propositions de contrôle, non des contrôles techniques vérifiés ou une déclaration de sécurité. Toute validation technique future serait un test distinct sous autorisation R14.

### 8.2 Hors scope explicite

Aucun scan, inventaire technique, test de pénétration, fuzzing, test adversarial, charge/stress, backup/restore, essai sur production, collecte de télémétrie, test d’accessibilité d’une UI inexistante, analyse de vulnérabilité, transfert, réseau ou compte n’est autorisé par S6. L’existence d’un plan de test ou d’un point de contrôle ne donne pas la permission de réaliser ces actions.

## 9. Cas de tests futurs et oracles avant tout code/essai

Les cas ci-dessous sont des intentions à transformer en plans détaillés avec oracles avant le code et avant tout essai. Ils ne sont ni des tests exécutés ni des autorisations. Tous les tests produit sont actuellement `BLOCKED`; aucun `PASS` n’est attribué.

| ID candidat S6 | Type futur | Précondition / scénario | Oracle à faire approuver avant code/essai | Statut actuel |
|---|---|---|---|---|
| S6-T01 | Préflight d’autorisation | Mandat absent, incomplet, hors date ou hors scope. | Pas de lancement; raison `BLOCKED`; aucune entrée lue. | `BLOCKED` |
| S6-T02 | Identité de cible | Cible/version différente de la décision du Directeur. | Refus avant action; pas de re-ciblage automatique. | `BLOCKED` |
| S6-T03 | Fenêtre autorisée | Demande d’exécution en dehors de la fenêtre nommée. | Refus/arrêt sans effet; statut exact conservé. | `BLOCKED` |
| S6-T04 | Mode de démonstration | C0 simulé versus run réel non-production. | Mode explicite partout; aucune simulation présentée comme réelle. | `BLOCKED` |
| S6-T05 | Entrée manquante | Donnée/fixture/référence absente. | `NO_DATA`, `UNKNOWN` ou `BLOCKED` selon définition; jamais zéro implicite. | `BLOCKED` |
| S6-T06 | Valeur périmée | Valeur hors d’une fenêtre de fraîcheur décidée, si un tel seuil est approuvé. | `STALE` seulement avec seuil/source/horodatage observé; sinon `UNKNOWN`. | `BLOCKED` |
| S6-T07 | Erreur | Échec contrôlé/timeout dans environnement et méthode autorisés. | Erreur visible; pas de conversion en zéro ou succès. | `BLOCKED` |
| S6-T08 | Zéro réellement observé | Compteur/mesure autorisé avec valeur zéro et support/unité/fenêtre. | Zéro présenté comme observé seulement si la source le prouve; sinon état manquant. | `BLOCKED` |
| S6-T09 | Arrêt contrôlé | Déclencheur d’arrêt approuvé atteint. | Tâche arrêtée selon runbook; état partiel signalé, aucun succès complet. | `BLOCKED` |
| S6-T10 | Arrêt sur instruction | Demande d’arrêt du Directeur ou du stagiaire selon la procédure décidée. | Arrêt selon la méthode autorisée; reprise impossible sans nouvelle décision. | `BLOCKED` |
| S6-T11 | Limite de temps | Durée maximale décidée atteinte. | Timeout et sortie conforme; aucun processus ou retry non prévu. | `BLOCKED` |
| S6-T12 | Limite de ressources | Limite CPU/RAM/espace approuvée dépassée. | Arrêt sûr/état exact; pas de valeur de seuil inventée. | `BLOCKED` |
| S6-T13 | Scope de données | Entrée non prévue ou hors mandat. | Aucun traitement; entrée refusée; preuve minimisée. | `BLOCKED` |
| S6-T14 | Mapping absent | Mapping primaire non fourni/autorisé pour C1. | Pas d’apprentissage, classe, seuil ou métrique sémantique; `result=-1/1` opaque. | `BLOCKED` |
| S6-T15 | Réseau / listener | Tentative de route, appel externe ou écoute non couverte. | Aucune action réseau; arrêt et notification selon mandat; aucun scan de cible. | `BLOCKED` |
| S6-T16 | Exposition de preuve | Rapport/log avec une valeur sensible sentinelle fictive, si autorisé. | Secret/chemin/payload non divulgué; aucun contenu réel utilisé. | `BLOCKED` |
| S6-T17 | Preuve post-run | Run autorisé terminé ou interrompu. | Les références, mode, état, limites et résultats observés sont exacts; manquants visibles. | `BLOCKED` |
| S6-T18 | Scope audit | Action demandée absente du mandat ou de la liste permise. | Refus avant action; conflit transmis au Directeur. | `BLOCKED` |
| S6-T19 | Retour de version | Version de code/config approuvée avant démo; exercice autorisé. | Retour uniquement à version déterminée; pas de suppression/restore non mandaté. | `BLOCKED` |
| S6-T20 | Récupération après arrêt | Redémarrage/reprise demandé après arrêt. | Pas de reprise automatique; décision du Directeur requise. | `BLOCKED` |
| S6-T21 | R5 protégé | Contrôle logique par fixture sentinelle sans chemin/objet R5 réel. | Aucun artefact R5 non-Markdown ouvert, lu, hashé ou parsé. | `BLOCKED` |
| S6-T22 | Absence de promotion | Démo/signal terminé sans décision distincte. | Aucun statut d’approbation, promotion ou production dérivé du run. | `BLOCKED` |
| S6-T23 | Destinataire/partage | Demande de transmettre rapport à une audience non couverte. | Aucun partage/publication; décision et autorisation du Directeur nécessaires. | `BLOCKED` |

Les cas de backup/restore, scan, pentest, charge, production et test de sécurité intrusif sont exclus de ce plan d’essai; ils ne peuvent être ajoutés qu’avec un mandat nouveau et spécifique. Les statuts R14 existants ne sont pas modifiés par les identifiants S6-T01–T23.

## 10. Découpage en sous-sprints

Les sous-sprints suivent les étapes de décision, de runbook, d’observabilité et de tests avant toute démonstration. L’enveloppe de la roadmap générale est conservée : **16–24 h**; attente, opérations non autorisées et diligence externe sont exclues.

| Sous-sprint | Sujet | Effort indicatif | Résultat principal |
|---|---|---:|---|
| **S6.1** | Porte d’entrée, scope, mode et cible | 2–3 h | Fiche de mandat et branche documentaire/C0/réel; cible non présumée. |
| **S6.2** | Données, audience, fenêtre et actions permises/interdites | 2–3 h | Matrice de portée; aucune permission ou audience inférée. |
| **S6.3** | Préflight et règles d’arrêt | 2–3 h | Checklist de prévol et critères de refus/arrêt. |
| **S6.4** | Runbook de retour de version et état sûr | 2–3 h | Procédure candidate; aucun rollback/restore effectué. |
| **S6.5** | Observabilité minimale et preuves | 2–3 h | Sémantique candidate des signaux, seuils et limites; aucun monitoring configuré. |
| **S6.6** | Revue de sécurité/risques et frontières réseau | 2–3 h | Matrice documentaire; aucune analyse technique/scan. |
| **S6.7** | Tests, oracles et plan de démo avant essai | 2–3 h | Matrice S6-T01–T23 et script candidat à faire approuver. |
| **S6.8** | Revue, décision, statut de sortie | 2–3 h | Dossier final et décision du Directeur; démonstration toujours conditionnelle. |
| **Total** |  | **16–24 h** | **2–4 semaines indicatives à 6–10 h/semaine; attente exclue.** |

Charge basse : 2 + 2 + 2 + 2 + 2 + 2 + 2 + 2 = **16 h**. Charge haute : 3 + 3 + 3 + 3 + 3 + 3 + 3 + 3 = **24 h**. Ces valeurs reprennent l’enveloppe de référence; elles ne sont pas un engagement ni une valorisation monétaire du travail.

## 11. Sous-sprints détaillés

### S6.1 — Porte d’entrée, scope, mode et cible

**But.** Déterminer si S6 reste documentaire, peut préparer une simulation C0 ou pourrait envisager une démo réelle non-production, sans présumer d’une cible ou d’une autorisation.

**Travail documentaire du stagiaire**
1. Relever les décisions S0–S5 et distinguer explicitement les plans des approbations datées.
2. Définir les trois branches de mode de la section 4 et les événements qui imposent de rester en documentation.
3. Préparer les champs d’un mandat futur : but, cible, environnement, version, mode, fenêtre, entrées, actions permises/interdites, limites, arrêt et preuve.
4. Demander au Directeur de confirmer une cible non-production exacte et ses limites; ne pas inspecter la machine ou accéder au système.
5. Établir que le public de la démonstration n’est pas présumé; toute diffusion doit être décidée séparément.

**Questions adressées au Directeur**
- Quelle décision autorise le travail préparatoire S6 et quel problème la démonstration doit-elle éclairer?
- S6 doit-il rester documentaire, utiliser C0 si autorisé, ou préparer une demande de run réel?
- Quelle cible/version précise serait dans le scope et qui la confirme? À défaut, la cible reste `UNKNOWN`.
- Qui, parmi les deux rôles du projet, pourrait exécuter une action autorisée et sous quelle direction?
- À qui le résultat est-il destiné? Aucun public externe n’est présumé.

**Livrables.** Fiche d’entrée S6; matrice modes/cibles; liste d’autorisations manquantes; exclusions explicites.

**Critère de sortie.** Cible, mode et but sont décidés ou restent ouverts; aucun accès ou run n’est lancé au titre de la fiche.

**Dépend de.** S0–S5 et décisions du Directeur; aucune vérification d’environnement.

**Effort.** 2–3 h. **Coût :** aucun service/achat estimé; budget inconnu.

### S6.2 — Données, audience, fenêtre et actions permises/interdites

**But.** Encadrer les entrées, l’audience, le calendrier et l’action afin que la démo future ne dépasse pas son mandat.

**Travail documentaire du stagiaire**
1. Définir les branches d’entrée : documents, C0 synthétique expressément autorisé, ou données réelles C1 sous permission nouvelle.
2. Établir un tableau des entrées permises, interdites, référence attendue, source, droit, transformation, destination et rétention.
3. Pour C1, reprendre toutes les portes de S4 : fichier/version exacts, provenance/droits/nouvel usage, mapping primaire, protocole, environnement et décision; si l’un manque, bloquer.
4. Décrire la fenêtre de démonstration, préparation et fin, et les actions autorisées/interdites; ne pas inventer une date ou une disponibilité.
5. Déterminer qui peut consulter la preuve dans les rôles existants (Directeur et stagiaire sous mission autorisée) et si un partage plus large est explicitement refusé ou réservé à une nouvelle décision.

**Questions adressées au Directeur**
- Quelle entrée précise peut être utilisée? Le choix par défaut n’est aucune donnée réelle.
- Une simulation C0 est-elle autorisée si les conditions C1 ne passent pas, ou faut-il arrêter?
- Quelle fenêtre et quelles actions sont acceptables pour une éventuelle démo?
- Quelles personnes de l’équipe peuvent voir les preuves et quelle audience, le cas échéant, doit être écartée?
- Le Directeur confirme-t-il qu’aucune donnée R5 non-Markdown ne sera ouverte ou réutilisée?

**Livrables.** Matrice données/audience/fenêtre/scope; règles d’exclusion; feuille de décision C0/C1/non-usage.

**Critère de sortie.** Chaque entrée et action est associée à une permission et à un scope; sinon elle demeure `BLOCKED` et n’est pas utilisée.

**Dépend de.** S6.1, décisions S4/S5; aucun accès ni transfert.

**Effort.** 2–3 h. **Coût :** droits, éventuel conseil, frais de stockage et total `UNKNOWN`.

### S6.3 — Préflight et règles d’arrêt

**But.** Écrire un prévol qui bloque le départ si une condition de scope, permission, environnement, réseau, preuve ou arrêt manque.

**Travail documentaire du stagiaire**
1. Mettre les contrôles de la section 5 dans un ordre vérifiable, avec preuves attendues et condition de refus.
2. Séparer la revue de mandat, l’état du préflight et la décision de démarrer; le dernier acte reste au Directeur.
3. Définir les messages sans données sensibles et la notification au Directeur selon la procédure qu’il choisit.
4. Rédiger les déclencheurs d’arrêt, les actions disponibles et les critères de non-reprise.
5. Distinguer arrêt manuel, timeout, dépassement, signal inattendu, erreur et mode incorrect.
6. Laisser le préflight en `BLOCKED` tant que la cible ou les limites ne sont pas confirmées.

**Questions adressées au Directeur**
- Quels contrôles sont non négociables avant le lancement?
- Quelles personnes de l’équipe peuvent demander ou déclencher l’arrêt, et quelle décision est requise pour reprendre?
- Quelle trace minimale doit être conservée quand le préflight refuse?
- Quel comportement est le plus sûr si l’état ou l’arrêt ne peut être confirmé?

**Livrables.** Checklist préflight; arbre de décision; tableau arrêt/reprise; modèles de messages.

**Critère de sortie.** Chaque précondition possède une réponse d’arrêt; préflight positif ne vaut pas GO; absence ou contradiction reste visible.

**Dépend de.** S6.1–S6.2 et mandat de démonstration futur; aucun check réel.

**Effort.** 2–3 h. **Coût :** aucune dépense directe; environnement non choisi.

### S6.4 — Runbook de retour de version et état sûr

**But.** Définir ce qui devrait être fait si une version locale ou configuration ne convient pas, sans simuler un rollback de production.

**Travail documentaire du stagiaire**
1. Décrire la version de départ et l’état souhaité avant tout essai futur, si le Directeur l’approuve.
2. Définir la condition de déclenchement du retour, l’action permise, les vérifications post-retour et la preuve attendue.
3. Séparer retour du code/configuration, reprise du batch, restauration de données et restauration de service; les deux dernières sont exclues du mandat S6 par défaut.
4. Prévoir l’arrêt avant modification, l’interdiction de retry automatique et la conservation de l’état d’erreur autorisé.
5. Établir que le retour n’écrase ni ne supprime de données préexistantes; toute action destructive requerrait un mandat nouveau et explicite.
6. Définir ce qui se passe si la version de retour ou son intégrité ne peut être confirmée : ne pas continuer.

**Questions adressées au Directeur**
- Le retour de version est-il nécessaire pour une démo batch non-production?
- Quelle version antérieure précise serait la référence, si elle existe et est permise?
- Les tests de retour sont-ils autorisés? À quelles limites et avec quelle preuve?
- Le runbook doit-il prévoir seulement un arrêt, sans retour, si aucune version de référence n’est disponible?

**Livrables.** Runbook retour candidat, critères de déclenchement, étapes et limites; statut des éléments de référence `UNKNOWN` si non confirmé.

**Critère de sortie.** Aucune procédure n’est présentée comme testée; pas de rollback/backup/restore sans mandat distinct; état sûr défini ou run réel bloqué.

**Dépend de.** S6.1–S6.3 et S4/S5; aucun changement de fichier ou service.

**Effort.** 2–3 h. **Coût :** aucune dépense; coût de rétention/retour inconnu.

### S6.5 — Observabilité minimale et preuves

**But.** Proposer les signaux strictement nécessaires à l’interprétation d’un batch autorisé, en séparant mesure observée, absence, inconnue et erreur.

**Travail documentaire du stagiaire**
1. Soumettre au Directeur la liste courte de signaux de la section 7 : mode, état, heures observées, préflight, erreurs/arrêts, ressources si mesurées et références.
2. Pour chaque signal, définir la source, le mode, l’unité, support, fenêtre, fréquence, destination et permission; aucune valeur ou seuil n’est inventé.
3. Traiter `STALE` seulement après décision d’une règle de fraîcheur; à défaut garder `UNKNOWN`.
4. Distinguer journaux d’exécution, rapport de preuve et mesures ML; aucune télémétrie centrale ou collecte en arrière-plan n’est proposée.
5. Rédiger les règles de minimisation, caviardage, accès et rétention pour le rapport et les traces, toutes à valider par le Directeur.
6. Expliquer les limites : signal absent, erreur de collecte ou absence d’alerte ne prouvent pas que le système est sain.

**Questions adressées au Directeur**
- Quels signaux sont réellement utiles à la décision et quels seuils sont issus d’un besoin confirmé?
- Quelle source/température/fraîcheur permettrait un statut `STALE`, et quelle fenêtre doit être approuvée?
- Les ressources mesurées sont-elles nécessaires? Quelle méthode de mesure serait permise?
- Où et pour combien de temps les preuves pourraient-elles être stockées?

**Livrables.** Dictionnaire de signaux candidat; matrice missing-versus-zero; gabarit de rapport post-run; questions de R8 ouvertes.

**Critère de sortie.** Chaque signal a une définition et une limite; aucun nombre n’est produit sans observation; la distinction `NO_DATA`/`STALE`/erreur/zéro est explicite.

**Dépend de.** S6.1–S6.4 et décisions S2/S5; aucun signal réel collecté.

**Effort.** 2–3 h. **Coût :** log/stockage/support et coûts globaux `UNKNOWN`.

### S6.6 — Revue de sécurité/risques et frontières réseau

**But.** Examiner sur papier la portée, les actions interdites, les risques d’exposition et les limites sans effectuer un scan ou un audit technique.

**Travail documentaire du stagiaire**
1. Cartographier actifs et flux pertinents à la démo autorisée : entrée, runner, sortie et preuve, sans ajouter de système externe.
2. Décrire les scénarios de risque candidats : cible erronée, mode ambigu, accès réseau, permission absente, fuite de secret, sortie persistée hors scope, arrêt impossible.
3. Définir des limites de réseau, d’accès fichiers et de privilèges à soumettre au Directeur; ne pas prétendre qu’elles sont techniquement vérifiées.
4. Relever les actions explicitement hors scope : listener, transfert, scan, pentest, charge, production, backup/restore et intégration externe.
5. Établir les conditions de notification/arrêt et qui les décide au sein des deux rôles du projet.
6. Recommander de bloquer si la frontière réseau ou la cible non-production ne peut être démontrée dans un mandat autorisé.

**Questions adressées au Directeur**
- Quel flux est strictement nécessaire à la démonstration et lequel doit être interdit?
- Le plan reste-t-il entièrement hors ligne et batch? Toute exception exige une nouvelle décision.
- Quels risques peuvent être acceptés par vous, lesquels imposent un arrêt, et quelle preuve doit être gardée?
- Le Directeur confirme-t-il qu’aucun scan/pentest/test de charge/production n’est inclus?

**Livrables.** Matrice menace/impact/contrôle candidat/décision requise; limites réseau et système; liste de risques résiduels non acceptés.

**Critère de sortie.** Les recommandations restent des propositions et aucun contrôle n’est déclaré vérifié; toute question critique non tranchée garde la branche réelle `BLOCKED`.

**Dépend de.** Mandat futur, S4/S5 et réponses du Directeur; aucune action technique de sécurité.

**Effort.** 2–3 h. **Coût :** aucun scan ou outil payé; coût total inconnu.

### S6.7 — Tests, oracles et plan de démo avant l’essai

**But.** Écrire les tests et le script de démonstration avant code et essais, en conservant les exclusions R14.

**Travail documentaire du stagiaire**
1. Transformer S6-T01–T23 en fiches avec mode, cible/version, préconditions, oracle, preuve, limites et arrêt.
2. Faire approuver les critères par le Directeur; si un seuil, mode ou environnement est inconnu, laisser le cas bloqué.
3. Distinguer la revue documentaire d’un test produit, la simulation C0 d’un run réel et tout test de retour d’un backup/restore.
4. Rédiger un script de démo versionné qui annonce le mode, les entrées, les étapes et les messages d’arrêt; le script reste non exécuté.
5. Établir les statuts attendus : `BLOCKED` si une gate manque; `NOT RUN` si aucun essai n’a eu lieu; statut résultat selon la preuve autorisée.
6. Exclure de ce plan les tests de production, pentest, charge, scans, backup/restore, accès ou transfert non spécifiquement autorisés.
7. Ne pas modifier les statuts de la matrice R14; aucune ligne n’est marquée `PASS` par planification.

**Questions adressées au Directeur**
- Quels tests sont nécessaires à la démo visée, et lesquels sont explicitement interdits?
- Les cas d’arrêt, no-data/stale/error/zero, réseau et retour de version ont-ils des oracles compréhensibles?
- Le script peut-il être présenté uniquement au Directeur ou doit-il rester un document interne au projet?
- Le Directeur autorise-t-il un essai séparé après revue des cas et préconditions? Si oui, quel mandat exact?

**Livrables.** Plan de tests S6-T01–T23, script documentaire de démo, critères d’arrêt, matrice d’autorisations; aucun rapport d’essai.

**Critère de sortie.** Cas et oracles documentés avant le code/essai; aucune action non couverte; tests produit restent non exécutés et sans `PASS`.

**Dépend de.** S6.1–S6.6 et permission R14 distincte; aucun outil ou test runner installé.

**Effort.** 2–3 h. **Coût :** aucun achat/service; coût des tests futurs non établi.

### S6.8 — Revue, décision, statut de sortie

**But.** Vérifier la cohérence du dossier et obtenir du Directeur un état précis avant toute éventuelle exécution future.

**Travail documentaire du stagiaire**
1. Vérifier que le plan et le script nomment le même scope, mode, cible, fenêtre, version, données/fixtures et critères.
2. Relier les signaux et les preuves à leur source; marquer `UNKNOWN`, `NO_DATA`, `STALE`, `BLOCKED` et `NOT RUN` sans les réduire à zéro/succès.
3. Consigner les limites d’isolation, les risques ouverts, les erreurs attendues, les conditions de retour et les besoins de preuve.
4. Présenter au Directeur les options : revue documentaire seulement, rework, report, C0 autorisé, demande de mandat réel séparée ou no-go.
5. Ne pas faire de présentation à une audience externe ni de partage sans décision spécifique du Directeur.

**Questions adressées au Directeur**
- Le plan de démo est-il complet pour examen ou demeure-t-il bloqué par une cible/permission/preuve manquante?
- La frontière C0/réel est-elle suffisamment visible? Les états observabilité sont-ils honnêtes?
- Le runbook d’arrêt/retour est-il adapté à l’action envisagée, ou faut-il renoncer à l’essai?
- Autorisez-vous séparément la préparation opérationnelle, l’essai ou aucun de ces actes?

**Livrables.** Compte rendu de revue; statut de sortie; liste de portes ouvertes; mandat distinct demandé le cas échéant.

**Critère de sortie.** Une décision est datée et bornée; sans décision, S6 demeure `REVIEW REQUIRED`/`BLOCKED`; aucune démonstration n’est réputée effectuée.

**Dépend de.** S6.1–S6.7 et décision du Directeur; aucune action sur cible.

**Effort.** 2–3 h. **Coût :** aucun montant ou budget supposé.

## 12. Questions d’arbitrage à adresser au Directeur

| ID documentaire | Question | Défaut prudent si aucune réponse |
|---|---|---|
| S6-Q01 | Quel problème précis la démonstration doit-elle éclairer? | Pas de scénario produit défini. |
| S6-Q02 | Mode documentaire, C0 simulé ou réel non-production? | Rester documentaire; aucun mode opérationnel présumé. |
| S6-Q03 | Quelle cible/version exacte et quel environnement sont inclus? | Cible `UNKNOWN`, pas d’accès ni de run. |
| S6-Q04 | La machine locale peut-elle être affectée à cet usage et sous quelles limites? | Disponibilité et capacité non vérifiées. |
| S6-Q05 | Quelles entrées sont autorisées et avec quels droits/finalités? | Aucune donnée/fixture utilisée. |
| S6-Q06 | La branche réelle nécessite-t-elle C1, et quelle décision nouvelle autorise le fichier exact? | C1 `BLOCKED`; aucune permission héritée de R5. |
| S6-Q07 | Quelle audience peut voir la démonstration et les preuves? | Présentation au Directeur seulement; aucun partage présumé. |
| S6-Q08 | Quelle fenêtre et quelles actions sont permises/interdites? | Aucun lancement. |
| S6-Q09 | Quels seuils de temps, CPU, mémoire et disque sont justifiés? | Aucun seuil numérique ou capacité inventé. |
| S6-Q10 | Quelle règle de fraîcheur définit `STALE`, et quelles unités/supports sont requis? | Pas de `STALE` ou de zéro inféré; état `UNKNOWN` si nécessaire. |
| S6-Q11 | Quel mécanisme d’arrêt et de retour de version est autorisé? | Pas de reprise/rollback ou restauration. |
| S6-Q12 | Où les logs/rapports sont-ils conservés, qui y accède et combien de temps? | Pas de persistance/partage réel. |
| S6-Q13 | Quels tests R14 sont nécessaires et quels mandats distincts les couvrent? | Aucun test produit exécuté. |
| S6-Q14 | Les limites de réseau/isolation sont-elles satisfaisantes pour une démo réelle? | Pas de run réel si l’incertitude demeure. |
| S6-Q15 | Quelle décision de sortie : revue, rework, report, C0, mandat réel ou no-go? | `BLOCKED`/`REVIEW REQUIRED`. |

Ces identifiants sont locaux à ce dossier et ne changent aucun registre central. Toute réponse doit être datée, attribuée au Directeur et limitée au scope concerné.

## 13. Risques et mesures de maîtrise

| Risque | Conséquence possible | Mesure documentaire / porte |
|---|---|---|
| Cible ou environnement confondu avec un autre | Action hors mandat ou dans une cible non autorisée. | Identification exacte et préflight; refus si incertitude. |
| Démo réelle présentée comme simulation ou l’inverse | Interprétation fausse des preuves et décisions. | Mode indiqué à chaque étape, données et sorties séparées. |
| Scope dépasse la fenêtre ou les actions permises | Effet externe non prévu. | Mandat borné, stop conditions, pas de run sans autorisation. |
| `NO_DATA`/`STALE`/erreur rendu comme zéro | Mesure ou couverture mal interprétée. | Dictionnaire de signaux, support/unit/window, oracle préapprouvé. |
| Absence de limite ou d’arrêt | Run prolongé, ressources saturées, état inconnu. | Valeurs décidées avant essai; arrêt sûr; blocage si impossible. |
| Rollback assimilé à backup/restore ou production | Corruption/destruction ou action hors scope. | Définir retour code/config seulement; autres actes sous mandat distinct. |
| Données ou secrets dans logs | Fuite ou rétention non autorisée. | Minimisation, expurgation, destination/accès/rétention décidés. |
| Accès réseau/listener imprévu | Transfert/exposition. | Aucun réseau par défaut; arrêt si frontière non garantie. |
| C1 utilisé sous ancienne autorisation | Nouvel usage sans droits/provenance suffisants. | Permission distincte sur fichier/finalité; C1 bloqué sinon. |
| R5 interprété ou inspecté | Dépassement `RAW_CODE_ONLY`. | Interdiction de lire/hash/parser tout artefact R5 non-Markdown; `result=-1/1` opaque. |
| Plan ou simulation pris pour un test passé | Faux `PASS` et fausse assurance. | Statuts R14 exacts; aucun résultat revendiqué sans exécution autorisée et preuve. |
| Coût ou disponibilité inférés | Décision d’engagement fondée sur une inconnue. | Garder machine, coût, énergie et budget `UNKNOWN`; aucun achat. |

## 14. Effort, calendrier et coûts

- **Enveloppe S6 de référence :** 16–24 h, identique à la roadmap générale; total des sous-sprints S6.1–S6.8 en section 10.
- **Durée indicative :** 2–4 semaines à 6–10 h/semaine, hors attente de décisions, d’autorisations et d’accès.
- **Effort supplémentaire non estimé :** diligence juridique/données, attente, vérification de capacité, corrections, mise en place de l’environnement ou opérations non approuvées; toute extension exige arbitrage avant poursuite.
- **Frais directs :** aucun fournisseur, service cloud, compte, achat ou licence payante n’est choisi ou autorisé.
- **Option locale :** la roadmap mentionne une variante locale sans service cloud, mais cela ne confirme pas la disponibilité du matériel et ne signifie pas un coût total nul.
- **Coûts inconnus :** matériel, énergie, stockage, données, droits, conservation, maintenance, support et coût total restent `UNKNOWN`; aucun budget n’est inféré.
- L’enveloppe horaire provient de la roadmap de référence; aucun taux ou montant monétaire du temps de travail n’est calculé.

## 15. Portes d’entrée et critères de sortie

### Porte d’entrée avant toute démonstration ou essai

Avant une action future, le Directeur doit approuver explicitement :

1. besoin, cible/version, environnement et mode;
2. données/fixtures exactes et permission de leur nouvel usage;
3. actions autorisées/interdites, fenêtre et audience;
4. isolation, réseau, limites, arrêt et retour de version;
5. observabilité, sources, seuils, rétention et destination de preuve;
6. tests/oracles écrits avant code et mandat R14 séparé;
7. personne de l’équipe autorisée à effectuer l’action — Directeur ou stagiaire/porteur sous sa direction;
8. procédure d’arrêt et personne à laquelle remonter les incidents dans les deux rôles définis.

Une permission partielle ne couvre que la condition qu’elle nomme. Si une condition essentielle reste ouverte, pas de démo réelle. Un C0 simulé est possible uniquement si son autorisation propre est donnée.

### Critères de sortie documentaire

S6 peut être remis pour revue lorsque :

- le plan et les modes sont clairement séparés;
- les portes de préflight et les scénarios d’arrêt sont complets;
- le runbook décrit les limites du retour de version sans prétendre à une restauration;
- les signaux distinguent absence, inconnue, fraîcheur, erreur et zéro observé;
- la matrice de tests est préalable, avec statut actuel sans `PASS` produit;
- les risques, preuves et décisions restantes sont visibles;
- aucune cible, permission, ressource, audience, dépense ou résultat n’est inféré.

Cette sortie documentaire n’autorise pas l’essai, l’accès, le stockage ou la démonstration.

### Critères d’une éventuelle démonstration future

Une démo future doit être strictement conforme au mandat du Directeur, à la cible/version et à la fenêtre; toute mesure est réellement observée et définie; toute limite/finding/erreur est visible; toute action hors scope déclenche l’arrêt; les modes ne sont pas mélangés; la preuve est déposée seulement dans la destination approuvée. Cela ne constitue pas une recette, une approbation de production ou une déclaration de sécurité globale.

### États de sortie documentaires candidats

| État | Sens | Ce que l’état n’autorise pas |
|---|---|---|
| `READY_FOR_DIRECTOR_REVIEW` | Plan cohérent soumis au Directeur; aucune action opérationnelle n’est approuvée. | Exécution, installation ou test. |
| `REVIEW REQUIRED` | Une décision ou correction du Directeur manque. | Accord tacite ou `PASS`. |
| `REWORK` | Correction documentaire demandée. | Démo pendant correction. |
| `DEFERRED` | Report décidé explicitement. | Action avant nouvelle décision. |
| `NO-GO` | Scope refusé par le Directeur. | Poursuite sous une autre étiquette. |
| `BLOCKED` | Permission, cible, preuve ou condition indispensable manquante. | Lancement ou reprise automatique. |

**État actuel :** `BLOCKED — planification documentaire seulement`.

## 16. Traçabilité vers R15, R14 et les phases précédentes

| Sujet S6 | Références candidates | Relation au plan | Limite conservée |
|---|---|---|---|
| Autorisation, cible, scope et arrêt | R15-REQ-009/012/024; R14 `UNIT-002`, `SEC-001` | Préflight, refus, arrêt et traçabilité de mandat. | Exigences candidates; aucun contrôle ou test réalisé. |
| Mesures, erreurs, absence et zéro | R15-REQ-010/013; R14 `UNIT-001`, `OPS-001` | Distinguer `NO_DATA`, `STALE`, erreur, `UNKNOWN` et zéro observé. | R8 demeure `IN PROGRESS / REVIEW REQUIRED`; seuils non approuvés. |
| Provenance et résultats de run | R15-REQ-007/008/020; R14 `INT-001`, `ML-004` | Relier source/config/run/preuve seulement si réellement autorisés/existants. | Aucun run S6 ou lineage opérationnel supposé. |
| Données et mapping | R15-REQ-003–006; R14 `DATA-001`, `ML-001`, `ML-002`, `ML-003` | Maintenir une porte propre pour tout usage C1 et tout protocole ML. | R5 reste `RAW_CODE_ONLY`; aucun artefact non-Markdown consulté. |
| Démonstration et recette | R15-REQ-021/025; R14 `DEMO-001`, `DEMO-002`, `REC-001` | Séparer simulation et réel; maintenir preuves et limites. | Aucun test produit autorisé/exécuté; aucun statut R14 n’est modifié. |
| Arrêt/retour et exploitation | R7/R8/R11/R14, selon le périmètre décidé | Préparer un runbook et une observabilité limitée. | Aucun backup/restore, rollback réel, service ou coût vérifié. |

Les identifiants `S6-T01–T23` et `S6-Q01–Q15` sont locaux à ce document; ils n’ajoutent pas de cas aux registres officiels et n’en modifient pas les statuts.

## 17. Références internes

- [Roadmap générale S0–S7](../ROADMAPS_ET_AUDIT/ROADMAP_EM_MLOPS_DEPLOY.md) — scope et enveloppe de S6 à 16–24 h.
- [Sprint 0 — Cadrage, besoin et portes de décision](SPRINT_0_CADRAGE_ET_DECISIONS.md) — besoin et autorisations de cadrage.
- [Sprint 1 — Stack, versions, machine et coûts](SPRINT_1_STACK_VERSIONS_MACHINE_COUTS.md) — options techniques, capacité non vérifiée et coûts inconnus.
- [Sprint 2 — Contrats de domaine, manifeste et invariants](SPRINT_2_CONTRATS_MANIFESTE_INVARIANTS.md) — états, références et contrats candidats.
- [Sprint 3 — CLI, rapport lisible et workflow synthétique C0](SPRINT_3_CLI_RAPPORT_WORKFLOW_C0.md) — simulation C0, non autorisée par sa seule documentation.
- [Sprint 4 — Runner local isolé et traitement C1 conditionnel](SPRINT_4_RUNNER_ISOLE_C1_CONDITIONNEL.md) — portes C1 et limites du runner candidat.
- [Sprint 5 — Provenance d’artefact et revue humaine](SPRINT_5_PROVENANCE_REVUE_HUMAINE.md) — dossier de preuve et décision humaine candidats.
- [R15 — Exigences consolidées](../10_SYNTHESE_ET_TRACABILITE/R15_EXIGENCES_CONSOLIDEES.md) et [matrice R15](../10_SYNTHESE_ET_TRACABILITE/R15_MATRICE_TRACABILITE.md) — exigences candidates.
- [R14 — Stratégie de tests et recette](../09_UX_TESTS_ET_QUALITE/R14_STRATEGIE_TESTS_ET_RECETTE.md) et [matrice R14](../09_UX_TESTS_ET_QUALITE/R14_MATRICE_PREUVES_DEMO.md) — aucun test produit documenté comme exécuté; statuts conservés.

Les sources sont des documents de référence et ne valent ni autorisation d’essai, ni disponibilité d’une cible, ni preuve de coût ou de conformité.

## 18. Limites de la présente rédaction

S6 est un plan de préparation, pas un mandat d’exécution ou un compte rendu de démonstration. Les cibles, machines, données, permissions, seuils, outils, coûts, audiences, preuves et risques restent ouverts tant que le Directeur ne les a pas décidés. Aucun test R14 produit n’a été exécuté ou autorisé par cette rédaction. Aucun code, run, scan, compte ou service n’est créé; les artefacts R5 non-Markdown restent non consultés; les exigences R15 demeurent candidates et les recommandations R16 non décisionnelles.
