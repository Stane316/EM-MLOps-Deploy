# Sprint 2-03 — Erreurs, blocages, MLflow et tests de scénarios

**Place :** Sprint 2 → troisième sous-sprint documentaire  
**Mapping :** activités P3 du Tableau 9 : scénarios d’erreur et de blocage, intégration MLflow, tests de scénarios.  
**État :** `VALIDATED_BY_USER` comme fiche documentaire Sprint 2 le 3 novembre 2026; tous les tests produit sont `NOT RUN`; aucune intégration MLflow n’est faite.  
**Dépendances :** Sprint 2-01/02; P2 réel et accepté, environnement/versions, autorisations distinctes avant toute réalisation future.  
**Porte courante :** Sprint 0–6 sont validés comme documentation; Sprint 7 complémentaire est autorisé en documentation seulement et `READY_FOR_USER_REVIEW`, hors P1–P6, sans P7. P1–P6 produit ne sont pas attestées; P5/P6 restent bloquées par P4/P5. Après revue Sprint 7, attendre les corrections ou instructions avant tout sprint documentaire ultérieur. Aucun travail produit n’est autorisé.

## 1. But et référence officielle

Préparer la matrice documentaire des erreurs/blocages et des tests nécessaires à une simulation P3 de bout en bout, ainsi que la frontière de l’intégration MLflow. Les prescriptions sont fondées sur le PDF officiel v3.0 : Tableau 9 p. 14 (tâches/livrables P3), pp. 11–13 (services, états, runner, SQLite applicative et tracking MLflow distinct) et Tableau 10 pp. 15–16 (cibles prévisionnelles).

**Aucun test, simulation ou run MLflow n’est exécuté.** La validation porte seulement sur le contenu documentaire. Les cases et taux du Tableau 10 sont des objectifs à vérifier lors d’une future réalisation autorisée, pas des résultats de Sprint 2.

## 2. Principes de gestion des erreurs et blocages

1. Préserver l’état réellement observé : précondition manquante, erreur de validation, échec du runner et problème de tracking ne peuvent pas être enregistrés comme succès.
2. Rendre la cause et l’étape bloquante visibles au moyen des mécanismes de rapport/état P2 effectivement livrés; n’inventer aucun nom de statut ou champ.
3. Ne pas lancer ou continuer un scénario si une référence obligatoire ou une entrée synthétique manque.
4. Distinguer l’échec de la simulation de l’échec de suivi MLflow; définir le comportement final avec les contrats P2 et une décision approuvée avant implémentation.
5. Ne pas produire de métrique de modèle. Une simulation synthétique n’est pas une inférence ONNX ou une preuve de performance.
6. Garder SQLite applicative et tracking MLflow comme responsabilités distinctes conformément au PDF; leurs configurations et versions concrètes restent à décider.
7. Ne pas réessayer automatiquement une opération, écrire un run ou utiliser un service tant que ces comportements n’ont pas été spécifiés et autorisés.

## 3. Frontière documentaire de MLflow

### Ce que le PDF établit

- P3 comporte une activité d’intégration MLflow (Tableau 9, p. 14).
- Le tracking MLflow est distinct de la base applicative SQLite dans l’architecture (pp. 11–13).
- Les exécutions/résultats doivent être traçables selon les objets et rapports décrits dans le cahier officiel.

### Ce qui reste inconnu ou non autorisé

- version concrète de MLflow, mode d’installation, backend, emplacement d’artefacts, rétention et règles d’accès;
- champs exacts et relation entre un run MLflow, le scénario, la fixture, le rapport et les références P2;
- comportement si simulation terminée mais tracking échoué, ou l’inverse;
- tout compte, service partagé, accès réseau, secret, export ou action externe;
- configuration/installation, création de base ou artefact, vérification dynamique.

Un mémo technique existant liste des versions candidates, non verrouillées et à revalider. Aucun numéro de version n’est promu dans cette fiche. L’agent n’a pas installé, configuré, contacté ou lancé MLflow.

## 4. Matrice documentaire des scénarios

| ID documentaire | Scénario candidat futur | Précondition/entrée future | Résultat/oracle à confirmer | État |
|---|---|---|---|---|
| SIM-NOM | Parcours synthétique nominal de bout en bout. | Contrats P2, fixture approuvée, runner disponible et mandat d’essai. | Étapes réelles, états et références complets; résultat rapporté comme simulation. | `NOT RUN` |
| SIM-REF-ABS | Référence obligatoire ou entrée requise absente. | Variante synthétique de cas négatif sous autorisation future. | Blocage avant état/run complet; raison identifiable; aucun succès. | `NOT RUN` |
| SIM-INV | Fixture malformée ou non conforme au contrat P2. | Contrat P2 et fixture synthétique invalide approuvés. | Erreur contrôlée et visible; pas de sortie trompeuse. | `NOT RUN` |
| SIM-RUN-ERR | Échec du runner au cours d’une simulation. | Mécanisme d’échec contrôlé et environnement futur autorisé. | Échec préservé; étapes achevées et non achevées distinguées. | `NOT RUN` |
| SIM-MLFLOW-ERR | Tracking/référence MLflow indisponible ou invalide. | Version/backend/contrat et cas d’injection d’échec décidés. | État du workflow explicite; pas de run/référence supposé; politique de reprise à confirmer. | `NOT RUN` |
| SIM-DET-10 | Répéter le même scénario déterministe. | Même version, paramètres et fixture; procédure approuvée. | Cible officielle : dix exécutions identiques sur états/structure (10/10). | `NOT RUN` |
| SIM-JSON | Vérifier une sortie de rapport quand le mécanisme P2 existe. | Format/version du rapport P2 réel et scénario synthétique. | JSON valide si format JSON retenu; références et statut cohérents. | `NOT RUN` |
| SIM-BLOCK | Vérifier que les scénarios incomplets sont bloqués. | Cas sans référence/prérequis obligatoire. | Cible du PDF : blocages correctement signalés et aucun run complet sans référence obligatoire. | `NOT RUN` |
| SIM-ACCEPT | Ensemble des scénarios d’acceptation locaux pertinents pour P3. | Liste P2/P3 approuvée, fixtures autorisées, environnement de test. | Cible prévisionnelle : 100 % des scénarios automatisés ciblés réussissent; rapport de dénominateur requis. | `NOT RUN` |

Les IDs ci-dessus sont des identifiants documentaires locaux, pas des noms de cas produit, options CLI ou statuts officiels. Les cas de doublon, reprise automatique, timeout, stockage et suppression sont à définir seulement si requis; ils ne sont pas silencieusement ajoutés à la couverture.

## 5. Cibles officielles et preuves futures

Les valeurs du Tableau 10, p. 16, sont transcrites comme **cibles prévisionnelles** et non comme constats :

| Cible du cahier | Preuve future à préparer | État présent |
|---|---|---|
| 100 % des scénarios d’acceptation automatisés réussis | Liste approuvée, dénominateur explicite, rapport d’exécution reproductible; distinguer cas bloqués et exécutés. | `NOT RUN`; les scénarios ne sont pas exécutés. |
| Simulation déterministe stable sur dix exécutions (10/10 identiques) | Identité des versions/paramètres/fixtures et comparaison convenue des états/structure. | `NOT RUN`; aucun run ni fixture. |
| Rapports JSON valides | Rapport P2 réellement produit, validateur/version et exemples synthétiques autorisés. | `NOT RUN`; aucun rapport ni schéma choisi ici. |
| Blocages correctement signalés | Cas négatifs, état/cause de blocage, preuve de non-achèvement. | `NOT RUN`; aucun test. |
| Aucun run complet sans références obligatoires | Contrat des références P2, cas manquant et extraction de l’état final. | `NOT RUN`; références P2 non attestées. |

## 6. Tâches documentaires

1. Lier chaque scénario candidat aux activités P3 du Tableau 9 et au prérequis P2 concerné.
2. Définir les états attendus au niveau sémantique (succès, blocage, erreur, tracking incomplet) sans inventer de valeurs de statut.
3. Distinguer preuve de simulation, preuve de rapport et preuve de tracking.
4. Indiquer les critères du Tableau 10 et les éléments nécessaires pour calculer les dénominateurs et comparer les répétitions.
5. Maintenir les statuts `NOT RUN` et les questions de version/backend/stockage.
6. Faire vérifier la frontière P2/P3/P4 et les liens aux anciennes fiches historiques.

## 7. Livrables documentaires et critères de sortie

### Livrables

- matrice des cas de scénario et erreurs/blocages;
- table de séparation entre succès de simulation, état applicatif et trace MLflow;
- liste de preuves et oracles nécessaires à une future campagne;
- critères du PDF attribués comme cibles, avec état actuel `NOT RUN`;
- liste des décisions et autorisations à obtenir avant toute réalisation.

### Critères vérifiables

- [x] Les erreurs et blocages de P3 sont couverts au niveau documentaire.
- [x] La distinction SQLite applicative / tracking MLflow est respectée.
- [x] Les critères du Tableau 10 sont étiquetés cibles futures et non résultats.
- [x] Chaque cas dépendant de P2 est marqué comme conditionnel à sa preuve réelle.
- [x] La couverture inclut simulation, références, entrée invalide, runner, MLflow, rapport, blocage et déterminisme sans promouvoir les cas en code.
- [x] Aucun run, rapport, artefact, test, installation, base, service, transfert ou compte n’a été créé/utilisé.
- [x] Les validations documentaires Sprint 2/3 et l’autorisation de documentation Sprint 4 sont tracées; le paquet Sprint 4 est prêt pour revue et la porte d’arrêt demeure avant Sprint 5.

## 8. Responsabilités, risques et porte d’arrêt

| Point | Risque | Contrôle/owner |
|---|---|---|
| Contrat de statut et références P2 non disponible | Les cas ne disposent pas d’oracle fiable. | P2 doit fournir le contrat; porteur/Directeur à désigner pour approbation. |
| Échec de tracking MLflow après simulation | Résultat ambigu entre produit et observabilité. | Comportement à décider avant implémentation; ne pas masquer ni inventer une règle. |
| Version/backend MLflow inconnus | Cible non reproductible ou service non autorisé. | Version candidate seulement; décision/revalidation et autorisation distinctes requises. |
| Cibles interprétées comme résultats | Conformité annoncée à tort. | Chaque valeur reste cible, chaque cas `NOT RUN`. |
| Données/artefacts hors portée ou R5 | Exposition de données ou violation RAW_CODE_ONLY. | Fixtures synthétiques autorisées seulement à l’avenir; aucun accès aux artefacts R5 non-Markdown. |
| Nouvelle portée ajoutée au nom de la robustesse | Reprises, timeouts, alertes ou CI non prescrits. | Ajouter uniquement sur décision explicite et traçable; P6 reste hors scope. |

**Porte d’arrêt :** livrer cette matrice avec les inconnues explicites. Toute exécution exige le livrable P2, un environnement/jeu synthétique approuvé, des versions et un mandat de test distincts. L’utilisateur a depuis validé Sprint 6 comme documentation et autorisé Sprint 7 documentaire seulement; après revue de Sprint 7, attendre une instruction avant tout sprint ultérieur ou toute action produit.
