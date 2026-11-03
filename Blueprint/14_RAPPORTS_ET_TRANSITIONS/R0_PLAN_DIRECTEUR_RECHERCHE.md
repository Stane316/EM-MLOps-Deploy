# Plan directeur de recherche — EM MLOps Deploy

**Note de chemins (28-10-2026) :** les destinations proposées à R0 sont historiques; les emplacements effectifs sont sous `Blueprint/`. Voir [`INDEX.md`](../INDEX.md), [`MANIFEST.md`](../MANIFEST.md) et le plan R6–R16 actualisé.

**Version :** 0.2  
**Date :** 26 octobre 2026  
**Statut :** VALIDATED_BY_USER — l’utilisateur a approuvé la poursuite du travail documentaire ; non validé par le directeur  
**Document associé :** [R0_AUDIT_CADRAGE.md](../01_CONTEXTE_PROJET/R0_AUDIT_CADRAGE.md)  
**Périmètre de ce livrable :** plan de recherche et de production documentaire uniquement. Aucun produit n’est codé, aucun sprint d’implémentation n’est défini et aucun déploiement n’est exécuté.

---

## 1. Approbation et portée

L’utilisateur a approuvé la poursuite du travail documentaire selon ce plan le 26 octobre 2026. En conséquence, R1 a été engagée. Le travail avance **une phase à la fois** ; le bilan de chaque phase précède toute demande d’autorisation pour la phase suivante.

Cette validation autorise la poursuite du **travail documentaire**. Elle ne vaut pas approbation du directeur, autorisation d’utiliser des données privées, permission de tester les systèmes de l’entreprise ni autorisation de déployer le produit.

---

## 2. Objectifs du programme

1. Valider avec le commanditaire le problème réel, les utilisateurs, le périmètre et les critères de réussite.
2. Inventorier les ressources et contraintes sans supposer l’existence de données, d’infrastructure, de modèles, de comptes ou d’outils.
3. Déterminer un cas d’usage de démonstration et un chemin reproductible incluant entraînement, évaluation, traçabilité, étapes simulées et déploiement réel contrôlé.
4. Comparer un nombre restreint d’options techniques, en tenant compte des capacités, limites, licences, sécurité, coût, compétences et maintenance.
5. Construire progressivement des exigences, des décisions et des critères d’acceptation reliés aux preuves.
6. Produire un dossier de spécification cohérent, pédagogique et défendable devant le directeur.
7. S’arrêter après la revue documentaire et attendre l’approbation explicite du directeur avant toute préparation distincte de l’implémentation.

**Aucun choix de stack, modèle, dataset, fournisseur d’hébergement ou architecture n’est arrêté dans ce plan.**

---

## 3. Pourquoi 16 phases

Le programme propose **16 phases de recherche** après l’audit initial (R0, réalisé dans [R0_AUDIT_CADRAGE.md](../01_CONTEXTE_PROJET/R0_AUDIT_CADRAGE.md)). Ce nombre sépare les décisions qui reposent sur des preuves différentes : besoins et gouvernance avant l’usage de données ; cas d’usage avant le choix du modèle ; entraînement avant le registre ; cycle de vie avant la surveillance ; modèle de menace avant les choix d’architecture ; inventaire des composants avant la vérification des vulnérabilités ; puis conception, tests, synthèse et rédaction.

Seize phases sont justifiées par les exigences du prompt maître (cycle de vie MLOps, entraînement, déploiement réel contrôlé, sécurité, recherche actuelle, GitHub et six documents finaux). La séparation évite de confondre :

- entraînement pour la démonstration et capacité d’entraînement intégrée au produit ;
- simulation et déploiement réel contrôlé ;
- site public et intégrations internes réellement confirmées ;
- vulnérabilités génériques et vulnérabilités applicables à une version candidate ;
- prototype de recherche et produit final.

Les efforts indiqués ci-dessous sont **relatifs** (faible / moyen / élevé), pas des durées calendaires. Le calendrier, le budget et la disponibilité des personnes sont inconnus et ne sont pas inventés.

---

## 4. Vue d’ensemble des phases

| Phase | Titre | Sortie principale | Effort | Dépend de |
|---|---|---|---|---|
| R1 | Découverte métier et inventaire des ressources | Besoin, acteurs et inventaire factuel | Élevé | Approbation du présent plan |
| R2 | Gouvernance, confidentialité, données et périmètre juridique | Règles de données et de démonstration | Élevé | R1 |
| R3 | Cas d’usage, objectifs et indicateurs | Cas principal démontrable et critères de valeur | Moyen | R1–R2 |
| R4 | Paysage MLOps et comparaison d’approches/outils | Options courtes et grille de décision | Élevé | R1–R3 |
| R5 | Données, modèle, entraînement et évaluation | Plan/test reproductible de modèle de démonstration | Élevé | R2–R4 |
| R6 | Tracking, artefacts, registre et provenance | Modèle de traçabilité et options de registre | Élevé | R4–R5 |
| R7 | Déploiement, promotion, rollback et démo réelle contrôlée | Workflow cible et protocole de déploiement autorisé | Élevé | R1, R4–R6 |
| R8 | Observabilité, monitoring et réponse opérateur | Métriques, alertes et limites de surveillance | Moyen/élevé | R3, R5–R7 |
| R9 | Modèle de menace et contrôles de sécurité | Risques priorisés et exigences de sécurité | Élevé | R1–R8 (mise à jour continue) |
| R10 | Supply chain, GitHub et vulnérabilités actuelles | Évaluation datée des composants candidats | Élevé | R4–R9 |
| R11 | Hébergement, infrastructure, coûts et exploitation | Scénarios d’exploitation chiffrables | Élevé | R1, R7, R9–R10 |
| R12 | Architecture candidate, API, données et intégrations | Architecture conceptuelle et décisions ouvertes | Élevé | R1–R11 |
| R13 | UX/UI, rôles et accessibilité | Parcours et besoins d’interface | Moyen | R1, R3, R7–R8, R12 |
| R14 | Tests, acceptation et preuve de démonstration | Matrice de tests et de preuves | Élevé | R2–R13 |
| R15 | Synthèse, exigences et traçabilité | Référentiel cohérent besoins–exigences–risques–tests | Élevé | R1–R14 |
| R16 | Dossier de spécification et contrôle qualité final | Six documents principaux et annexes utiles | Élevé | R15 |

Les dépendances indiquent l’ordre logique, pas une exécution en parallèle. Un risque critique découvert pendant une phase est signalé immédiatement au lieu d’attendre R9 ou R10.

---

## 5. Fiches de phase

### R1 — Découverte métier, acteurs et inventaire des ressources

1. **Objectif précis :** remplacer les inconnues du blueprint par un état des lieux sourcé, obtenu auprès du directeur et des référents accessibles.
2. **Raison d’être :** empêcher une architecture et un MVP construits sur des hypothèses ; l’absence d’informations est traitée comme une contrainte à inventorier.
3. **Expertises utiles :** analyse métier/produit, MLOps, ingénierie logicielle et exploitation.
4. **Périmètre :** entretiens ou questionnaire, processus actuel, utilisateurs, dépôts, modèles, données, outils, comptes, environnements, sous-domaine, responsabilités, budget et échéance si communicables.
5. **Exclusions :** choix de stack, audit technique privé, test de systèmes, engagement financier, accès ou collecte non autorisés.
6. **Questions :** quel processus veut-on industrialiser ? Quelles étapes sont réellement manuelles ? Qui apporte, valide et exploite un modèle ? Quels systèmes existent ? Qui possède l’infrastructure ? Quels critères définissent la réussite ?
7. **Concepts à apprendre :** cycle de vie MLOps, distinction DevOps/DataOps/ML Engineering, parties prenantes, RACI, exigences et contraintes.
8. **Sources et méthode :** entretiens, documents internes autorisés, blueprint et prompt maître ; chaque élément est étiqueté INFORMATION FOURNIE, OBSERVATION, HYPOTHÈSE ou INCONNU.
9. **Recherche Web actuelle :** recontrôler les pages officielles citées seulement pour le contexte public ; chercher des informations techniques publiques uniquement si elles sont explicitement pertinentes, sans les déduire des pages marketing.
10. **Recherche GitHub :** examiner uniquement les URLs de dépôts communiquées ou une organisation officielle confirmée ; ne pas supposer qu’un dépôt d’entreprise existe ou est public.
11. **Comparaison/expérience :** inventaire structuré des actifs et processus ; aucun benchmark ni test d’infrastructure.
12. **Risques/hypothèses :** disponibilité limitée du directeur ; réponses orales non documentées ; rôles multiples ; données ou systèmes confidentiels.
13. **Livrables :** `02-recherche-metier/ETAT_DES_LIEUX_BESOINS.md`, `02-recherche-metier/INVENTAIRE_RESSOURCES.md`, `02-recherche-metier/QUESTIONS_DIRECTEUR.md`.
14. **Critères d’acceptation :** chaque ressource est marquée disponible / absent / inconnu / accès refusé ; besoins, rôles et contraintes sont sourcés ; aucune réponse inconnue n’est transformée en fait.
15. **Dépendances :** approbation utilisateur du plan ; invitations, documents et accès autorisés.
16. **Décisions possibles :** parties prenantes à consulter, processus de référence, périmètre de recherche prioritaire.
17. **Décisions réservées :** MVP, budget, données, environnement et intégrations nécessitent la validation du directeur/propriétaire compétent.
18. **Compétences d’apprentissage :** entretien de cadrage, analyse des exigences, inventaire technique et distinction fait/hypothèse.
19. **Effort estimé :** élevé.
20. **Condition de passage :** besoins et inventaire disponibles ou explicitement marqués BLOQUÉS avec une méthode de repli acceptée.

### R2 — Gouvernance, confidentialité, données et périmètre juridique

1. **Objectif précis :** établir les limites applicables à la collecte, à l’utilisation, au stockage, aux journaux et à la suppression des données.
2. **Raison d’être :** le projet touche à la cybersécurité et peut manipuler des événements, courriels, URLs, alertes ou informations de clients.
3. **Expertises utiles :** protection des données, gouvernance IA, cybersécurité ; revue juridique humaine si nécessaire.
4. **Périmètre :** juridictions concernées, type de données, autorisations, finalité, minimisation, rétention, partage, anonymisation/pseudonymisation, contrats et usages interdits.
5. **Exclusions :** avis juridique formel, certification, promesse de conformité ou traitement de données personnelles non autorisé.
6. **Questions :** quelles données peuvent être utilisées ? Où peuvent-elles être hébergées ? Quelle durée de conservation ? Quelles obligations résultent des pays, clients ou contrats concernés ?
7. **Concepts :** données personnelles, finalité, minimisation, provenance, rétention, anonymisation, gouvernance et risque IA.
8. **Sources et méthode :** textes et autorités officielles des juridictions confirmées, contrats/politiques communiqués, référentiels officiels à jour ; séparer information réglementaire et interprétation.
9. **Recherche Web actuelle :** identifier l’autorité nationale compétente et les textes officiels du Bénin, puis les règles des autres territoires effectivement concernés ; vérifier date, statut, portée et sources officielles.
10. **Recherche GitHub :** examiner uniquement les référentiels publics officiels utiles à la gouvernance ou aux contrôles ; aucune bibliothèque de conformité n’est adoptée par simple présence sur GitHub.
11. **Comparaison/expérience :** comparer des scénarios de démonstration (données autorisées, publiques sous licence, synthétiques) selon utilité, risque et reproductibilité.
12. **Risques/hypothèses :** licences ambiguës, données client, présence d’identifiants, contraintes transfrontalières, fausse assurance juridique.
13. **Livrables :** `03-recherche-gouvernance/REGLES_DONNEES_ET_CONFIDENTIALITE.md`, `03-recherche-gouvernance/REGISTRE_EXIGENCES_JURIDIQUES.md`.
14. **Critères d’acceptation :** catégories de données et usages autorisés/interdits définis ou marqués BLOQUÉS ; chaque conclusion réglementaire reliée à une source officielle et à une date.
15. **Dépendances :** R1 ; accès aux règles internes et clarification des marchés/utilisateurs.
16. **Décisions possibles :** principe de données publiques/synthétiques pour la démo ; durée et minimisation à proposer.
17. **Décisions réservées :** traitement de données clients, transfert, rétention et interprétation juridique nécessitent les responsables compétents.
18. **Compétences :** recherche réglementaire, protection des données, gouvernance et analyse de risque.
19. **Effort estimé :** élevé.
20. **Condition de passage :** une frontière de données utilisable pour choisir le cas d’usage et la démonstration est documentée ; sinon, poursuivre sous l’hypothèse restrictive « données publiques autorisées ou synthétiques uniquement ».

### R3 — Priorisation du cas d’usage, objectifs et indicateurs

1. **Objectif précis :** sélectionner, avec le commanditaire, un cas d’usage principal de démonstration et définir des résultats vérifiables.
2. **Raison d’être :** phishing, anomalies et classification d’alertes n’ont pas les mêmes données, risques, métriques ni complexité.
3. **Expertises utiles :** produit, data science/cybersécurité et validation métier.
4. **Périmètre :** comparer les trois cas cités ; définir tâche, utilisateur, décision assistée, conséquences d’erreur, baseline et indicateurs.
5. **Exclusions :** conclure qu’un modèle est apte à un usage de production sur la seule base d’un prototype académique.
6. **Questions :** quel cas est prioritaire ? Quelle erreur coûte le plus ? Qui agit sur une prédiction ? Quel résultat démontrerait une amélioration utile ?
7. **Concepts :** précision, rappel, taux de faux positifs, calibration, métriques classées par coût d’erreur, baseline et KPI produit.
8. **Sources et méthode :** besoins du commanditaire, littérature et guides de référence ; chaque métrique est justifiée par la tâche et le contexte.
9. **Recherche Web actuelle :** sources scientifiques et institutionnelles sur les tâches et métriques ; données de benchmark seulement si méthodes et limites sont documentées.
10. **Recherche GitHub :** dépôts de baselines ou d’évaluation officiels/maintenus pour les tâches qui restent candidates ; ne pas choisir un cas seulement parce qu’un dépôt est populaire.
11. **Comparaison/expérience :** matrice qualitative avec critères explicites (données, label, risque, coût, mesurabilité, valeur MLOps) ; pas de score numérique artificiel.
12. **Risques/hypothèses :** dataset populaire mais non pertinent ; fuite de données ; métriques trompeuses ; succès technique sans valeur opérationnelle.
13. **Livrables :** `02-recherche-metier/CHOIX_CAS_USAGE_DEMO.md`, `02-recherche-metier/OBJECTIFS_ET_KPI.md`.
14. **Critères d’acceptation :** un cas principal recommandé ou décision bloquée ; population/tâche/labels/erreurs/métriques définis ; objectifs de plateforme séparés des métriques du modèle.
15. **Dépendances :** R1–R2.
16. **Décisions possibles :** cas principal de démonstration et KPI candidats.
17. **Décisions réservées :** objectifs officiels et seuils d’acceptation à approuver par le directeur.
18. **Compétences :** formulation d’un problème ML, choix de métriques et définition de critères mesurables.
19. **Effort estimé :** moyen.
20. **Condition de passage :** cas principal, ou voie de repli documentée, approuvé pour l’étude de données et du modèle.

### R4 — Paysage MLOps et comparaison d’approches/outils

1. **Objectif précis :** comparer le besoin de construire, intégrer un outil existant ou adopter une solution hybride.
2. **Raison d’être :** éviter à la fois la réinvention d’un registre mature et l’ajout de services disproportionnés.
3. **Expertises utiles :** MLOps, architecture, exploitation, sécurité et analyse de licences/coûts.
4. **Périmètre :** cycle de vie, tracking, registry, packaging, déploiement, monitoring, autohébergement/managé, compatibilité et charge opérationnelle.
5. **Exclusions :** choix final d’une stack avant inventaire des contraintes ; catalogue exhaustif de dizaines d’outils.
6. **Questions :** quelles fonctions sont indispensables ? Quelles alternatives répondent réellement aux contraintes internes ? Que signifie le produit « Aginity » mentionné ?
7. **Concepts :** build/buy/hybrid, registre, tracking d’expérience, modèle de serving, coût total d’exploitation, verrouillage fournisseur.
8. **Sources et méthode :** documentation officielle, releases, support, licence, sécurité, coûts et limites ; shortlist de taille limitée après R1.
9. **Recherche Web actuelle :** documentation/versions/conditions d’accès et prix des options retenues ; identifier Kaggle et « Aginity » sans supposer leur rôle.
10. **Recherche GitHub :** dépôts officiels des candidats ; maintenance, releases, licence, tests, issues, CI et advisories selon le protocole du §7.
11. **Comparaison/expérience :** matrice de critères éliminatoires et compromis ; pas de benchmark lourd avant que les besoins soient connus.
12. **Risques/hypothèses :** surdimensionnement, coût caché, dépendance à un service, compatibilité supposée, confusion entre Kaggle/Aginity et une plateforme MLOps complète.
13. **Livrables :** `05-recherche-mlops/ETAT_DE_L_ART_MLOPS.md`, `05-recherche-mlops/MATRICE_OPTIONS_MLOPS.md`, `05-recherche-mlops/OUTILS_KAGGLE_AGINITY.md`.
14. **Critères d’acceptation :** shortlist justifiée par critères, limites et preuves ; identité d’Aginity confirmée ou marquée inconnue ; aucune option présentée comme approuvée.
15. **Dépendances :** R1–R3.
16. **Décisions possibles :** catégories d’outils à étudier et options éliminées avec raison.
17. **Décisions réservées :** adoption/licence/achat/stack restent à valider après phases de faisabilité et de sécurité.
18. **Compétences :** comparaison de plateformes, lecture de documentation et évaluation des coûts d’exploitation.
19. **Effort estimé :** élevé.
20. **Condition de passage :** shortlist courte permettant de tester un workflow de démonstration, sans présumer d’une technologie définitive.

### R5 — Données, modèle de démonstration, entraînement et évaluation

1. **Objectif précis :** établir une voie légitime, légère et reproductible pour entraîner et évaluer un modèle de référence.
2. **Raison d’être :** le prompt demande que l’entraînement soit préparé/démontré ; une métrique crédible dépend du dataset, de ses labels et de sa licence.
3. **Expertises utiles :** data science, ML engineering, protection des données et sécurité.
4. **Périmètre :** données ouvertes ou synthétiques, licence, provenance, qualité, biais, préparation, splits, fuite de données, modèle baseline, ressources, graines, environnement et métriques.
5. **Exclusions :** données de clients ou d’e-mails réels sans autorisation ; modèle présenté comme production-ready sans preuve ; entraînement coûteux non justifié.
6. **Questions :** dataset utilisable ? Quelle tâche et labels ? Entraîner depuis zéro, ajuster ou utiliser une baseline simple ? Quelles ressources et limites ?
7. **Concepts :** split train/validation/test, déséquilibre, leakage, baseline, reproductibilité, calibration, biais et limites de généralisation.
8. **Sources et méthode :** documentation des datasets et travaux d’origine, licences et conditions officielles ; expérience bornée et reproductible uniquement après autorisation de phase.
9. **Recherche Web actuelle :** vérifier la provenance, licence, versions, dates, conditions de Kaggle si envisagé, et alternatives documentées.
10. **Recherche GitHub :** dépôt officiel du dataset ou baseline seulement ; examiner licence et code avant exécution ; ne jamais installer aveuglément un dépôt tiers.
11. **Comparaison/expérience :** comparer quelques datasets/modèles selon critères de R3 ; si approuvé, entraîner une baseline petite dans un environnement isolé, avec preuve des versions et résultats.
12. **Risques/hypothèses :** données périmées, biais, labels faibles, fuite, droits ambigus, besoins GPU ou résultat non reproductible.
13. **Livrables :** `04-recherche-ml-et-donnees/STRATEGIE_DATASET_MODELE_DEMO.md`, `04-recherche-ml-et-donnees/PLAN_ENTRAINEMENT_EVALUATION.md`, et si expérience autorisée `04-recherche-ml-et-donnees/PREUVES_EXPERIENCE_MODELE.md`.
14. **Critères d’acceptation :** licence/provenance documentées ; séparation et métriques justifiées ; coût/ressources établis ou bornés ; résultats reproductibles ou statut BLOQUÉ/NOT RUN explicite.
15. **Dépendances :** R2–R4 et autorisation d’utiliser le dataset/ressources.
16. **Décisions possibles :** jeu de données et modèle de démonstration candidats ; exigences de reproductibilité.
17. **Décisions réservées :** usage de données internes, choix final du cas et seuils métier à valider.
18. **Compétences :** préparation de données, entraînement, validation, mesure et reproductibilité.
19. **Effort estimé :** élevé.
20. **Condition de passage :** une voie de modèle autorisée et mesurable est documentée ; si elle est bloquée, une alternative synthétique/publique est proposée sans prétendre à la performance réelle.

### R6 — Tracking, packaging, registre et provenance des modèles

1. **Objectif précis :** déterminer les métadonnées, preuves et transitions nécessaires pour identifier sans ambiguïté une version de modèle.
2. **Raison d’être :** le déploiement contrôlé dépend de la provenance, de l’intégrité et de l’évaluation de l’artefact.
3. **Expertises utiles :** ML engineering, sécurité de la supply chain et architecture des données.
4. **Périmètre :** tracking d’expérience, paramètres, code/données/environnement, model card, identifiants, états, format, empreinte, signature si justifiée, rétention, export et suppression.
5. **Exclusions :** choix final d’un registre ou ingestion d’artefacts non fiables dans le processus principal.
6. **Questions :** quel niveau de provenance est nécessaire ? Quels formats sûrs ? Quels états et invariants ? Où résident poids et métadonnées ?
7. **Concepts :** artefact, hash, signature, provenance, registry, sérialisation, model card et immutabilité.
8. **Sources et méthode :** documentation officielle des formats/outils candidats, bonnes pratiques de sécurité et flux de données.
9. **Recherche Web actuelle :** documents sur formats, stockage et risques de chargement/sérialisation ; version et support des outils candidats.
10. **Recherche GitHub :** dépôts officiels d’outils de tracking/registry/packaging ; vérifier releases, licence, sécurité, tests et intégrations.
11. **Comparaison/expérience :** comparer jusqu’à quelques options compatibles avec R4–R5 ; test de métadonnées ou d’empreinte seulement sur artefact de démonstration autorisé.
12. **Risques/hypothèses :** modèle exécutable malveillant, métadonnées falsifiables, artefact remplacé, dépendance de format ou stockage trop coûteux.
13. **Livrables :** `05-recherche-mlops/REGISTRE_ET_PROVENANCE.md`, `05-recherche-mlops/MODELE_METADATA_ET_ETATS.md`.
14. **Critères d’acceptation :** chaque version est distinguable et reliée à une évaluation, une provenance et un statut ; limites de sécurité et de rétention explicites.
15. **Dépendances :** R4–R5.
16. **Décisions possibles :** schéma conceptuel des métadonnées et invariants minimaux.
17. **Décisions réservées :** outil, stockage, rétention et politique de signature à valider.
18. **Compétences :** tracking, gestion d’artefacts, provenance et sécurité des formats.
19. **Effort estimé :** élevé.
20. **Condition de passage :** une version test peut être suivie de l’expérience à l’artefact sans rupture de preuve.

### R7 — Déploiement, promotion, rollback et démo réelle contrôlée

1. **Objectif précis :** spécifier le workflow d’approbation et la démonstration qui combine simulation et déploiement réel, isolé et autorisé.
2. **Raison d’être :** cette attente est explicite dans le prompt maître, alors que l’environnement et le niveau d’automatisation restent inconnus.
3. **Expertises utiles :** MLOps, infrastructure, sécurité applicative et exploitation.
4. **Périmètre :** environnements, batch/API, préparation, approbation, promotion, vérifications post-déploiement, rollback, retrait, arrêt d’urgence, séparation simulation/réel.
5. **Exclusions :** déploiement en production, publication d’un endpoint, accès DNS/Cloud ou action sur des systèmes d’entreprise sans autorisation écrite.
6. **Questions :** qu’est-ce qui doit être réel ? Quelle cible isolée ? Quel approbateur ? Quel test de santé ? Quel plan de rollback ?
7. **Concepts :** CI/CD, promotion, readiness/health check, canary/shadow si pertinents, rollback et idempotence.
8. **Sources et méthode :** documentation des candidats, procédures internes autorisées et architecture de sécurité ; distinguer test conceptuel de test exécuté.
9. **Recherche Web actuelle :** docs officielles de serving/déploiement et guides de séparation des environnements ; prix/exigences si candidat.
10. **Recherche GitHub :** exemples officiels de pipelines, APIs de serving et scénarios de déploiement/rollback ; licence et sécurité vérifiées.
11. **Comparaison/expérience :** simuler le workflow complet et concevoir un déploiement réel de démonstration sur cible approuvée ; exécution uniquement après autorisations distinctes.
12. **Risques/hypothèses :** confusion entre staging et production, permissions trop larges, secret exposé, rollback non testé, démo simulée présentée comme réelle.
13. **Livrables :** `05-recherche-mlops/WORKFLOW_DEPLOIEMENT_ROLLBACK.md`, `05-recherche-mlops/PLAN_DEMO_REELLE_CONTROLEE.md`.
14. **Critères d’acceptation :** chaque étape étiquetée réelle/simulée/proposée/bloquée ; cible, autorisation, compte, données, test post-déploiement et rollback définis.
15. **Dépendances :** R1, R4–R6 ; autorisation de l’environnement avant exécution réelle.
16. **Décisions possibles :** séquence de promotion, points d’approbation et exigences de rollback.
17. **Décisions réservées :** cible réelle, exposition, domaine, identité et opérationnalité à valider par propriétaire/directeur.
18. **Compétences :** déploiement contrôlé, isolation, gestion de versions et réponse opérationnelle.
19. **Effort estimé :** élevé.
20. **Condition de passage :** scénario simulé et scénario de déploiement réel contrôlé définis séparément ; aucune action réelle sans permis explicite.

### R8 — Observabilité, monitoring et réponse opérateur

1. **Objectif précis :** définir comment distinguer la santé du service, le comportement du modèle et la qualité réelle des prédictions.
2. **Raison d’être :** les métriques techniques ne prouvent pas la qualité prédictive ; une dérive n’est pas automatiquement une panne ou une attaque.
3. **Expertises utiles :** observabilité, MLOps, data science et opérations de sécurité.
4. **Périmètre :** disponibilité, latence, débit, erreurs, ressources, volume, distributions, dérive, labels différés, alertes, seuils, réponse, rétention et confidentialité.
5. **Exclusions :** promesse de surveillance 24/7 sans capacité opérationnelle ; collecte excessive de données personnelles.
6. **Questions :** quelles métriques existent ? Quelles labels sont disponibles ? Qui reçoit une alerte et quelle action suit ? Quel coût et durée de rétention ?
7. **Concepts :** logs/métriques/traces, dérive de données/concept, qualité différée, faux positifs et signal d’alerte.
8. **Sources et méthode :** docs officielles, études de monitoring, procédures opératoires et limites statistiques.
9. **Recherche Web actuelle :** docs de monitoring candidats, pratiques de rétention et d’alerte ; vérifier version, limites et coût.
10. **Recherche GitHub :** repos officiels de monitoring/drift ; tests, activité, licence, sécurité et limites.
11. **Comparaison/expérience :** simuler quelques signaux synthétiques clairement étiquetés ; ne pas les présenter comme métriques réelles.
12. **Risques/hypothèses :** faux positifs, absence de labels, logging d’entrées sensibles, métrique zéro confondue avec métrique indisponible.
13. **Livrables :** `09-recherche-ux-et-qualite/STRATEGIE_OBSERVABILITE.md`, `09-recherche-ux-et-qualite/ALERTES_ET_REPONSE.md`.
14. **Critères d’acceptation :** métriques liées à un acteur et à une réponse ; absence de données distinguée d’une valeur nulle ; rétention et confidentialité identifiées.
15. **Dépendances :** R3, R5–R7.
16. **Décisions possibles :** signaux minimaux de démonstration et catégories d’alerte.
17. **Décisions réservées :** seuils, outils, canaux, permanence et rétention à valider.
18. **Compétences :** observabilité, interprétation des métriques ML et analyse des alertes.
19. **Effort estimé :** moyen/élevé.
20. **Condition de passage :** chaque signal de démo est typé (technique, qualité ou synthétique) et son action opérationnelle est expliquée.

### R9 — Modèle de menace et contrôles de sécurité

1. **Objectif précis :** modéliser actifs, acteurs, frontières de confiance, scénarios de menace et contrôles prioritaires.
2. **Raison d’être :** la sécurité doit orienter le registre, l’exécution des modèles, les permissions et le déploiement avant que l’architecture ne soit figée.
3. **Expertises utiles :** sécurité applicative, sécurité IA/ML, architecture et exploitation.
4. **Périmètre :** identité/RBAC, API, données, artefacts, training/inference jobs, secrets, CI/CD, endpoints, journaux, sauvegardes et réponse à incident.
5. **Exclusions :** tests intrusifs, pentest, scans de cibles réelles ou exercice adversarial sans mandat explicite et périmètre signé.
6. **Questions :** qui menace quoi, par quel accès et avec quelles conséquences ? Quels contrôles préviennent/détectent/récupèrent ?
7. **Concepts :** frontières de confiance, moindre privilège, menaces IA/ML, isolation, défense en profondeur, risque résiduel.
8. **Sources et méthode :** NIST AI RMF/SSDF, OWASP ASVS/API et ressources AI/ML, MITRE ATLAS ; vérifier éditions et applicabilité ; atelier de threat modeling.
9. **Recherche Web actuelle :** versions et statut des référentiels officiels ; guides des composants réellement candidats ; pas de conformité revendiquée automatiquement.
10. **Recherche GitHub :** référentiels officiels de menaces, exemples de contrôles et modèles de menace ; citer les fichiers réellement examinés.
11. **Comparaison/expérience :** hiérarchiser les scénarios selon exposition et impact ; relier chaque risque à un contrôle et à une preuve possible.
12. **Risques/hypothèses :** modèle de menace trop générique, attaques théoriques traitées comme certaines, contrôle sans propriétaire ni preuve.
13. **Livrables :** `07-recherche-cybersecurite/MODELE_DE_MENACE.md`, `07-recherche-cybersecurite/CONTROLES_SECURITE_CANDIDATS.md`.
14. **Critères d’acceptation :** actifs/acteurs/frontières décrits ; menaces priorisées avec justification ; contrôles reliés aux exigences et tests ; limites explicites.
15. **Dépendances :** risques alimentés dès R1 ; consolider après R3–R8.
16. **Décisions possibles :** contrôles minimaux obligatoires proposés, exigences de séparation et d’approbation.
17. **Décisions réservées :** tolérance au risque, MFA, opérations permises et niveau d’assurance à valider.
18. **Compétences :** threat modeling, sécurité applicative et risques propres aux modèles.
19. **Effort estimé :** élevé.
20. **Condition de passage :** menaces principales traçables à des contrôles ou à une question d’arbitrage ; aucun test non autorisé.

### R10 — Sécurité des composants, supply chain, GitHub et vulnérabilités actuelles

1. **Objectif précis :** examiner les composants réellement candidats et la posture observable de leurs dépôts, versions et dépendances.
2. **Raison d’être :** une vulnérabilité ou une licence n’a de portée utile que par rapport à une version et une configuration plausibles.
3. **Expertises utiles :** sécurité de la supply chain, ingénierie logicielle, MLOps et gestion de dépendances.
4. **Périmètre :** releases, support, licences, dépendances transitives, SBOM, avis, versions affectées/corrigées, CI, signatures/provenance lorsque pertinentes.
5. **Exclusions :** déclarer un outil « sans vulnérabilité », scanner ou installer aveuglément des dépôts, interpréter un CVE sans connaître version/exposition.
6. **Questions :** quelle version est supportée ? Existe-t-il un avis pertinent ? Comment est-il exploitable dans l’architecture envisagée ? Quelle mitigation ?
7. **Concepts :** CVE/CVSS, exploitabilité, advisories, SBOM, pinning, provenance, lockfiles et correctif.
8. **Sources et méthode :** mainteneur/fournisseur, GitHub Security Advisories, OSV, CVE.org/NVD, CISA KEV lorsque pertinent, CERT/CSIRT et changelogs ; dates et limites documentées.
9. **Recherche Web actuelle :** recherche d’avis à la date de phase pour chaque version candidate ; noter affecté/corrigé, conditions, impact plausible et mitigation.
10. **Recherche GitHub :** audit ciblé des dépôts officiels : releases, licence, CI, tests, politique sécurité, advisories, issues, dépendances et fichiers de verrouillage.
11. **Comparaison/expérience :** comparer seulement les candidats retenus en R4/R6–R11 ; test statique ou SBOM uniquement dans un environnement autorisé et documenté.
12. **Risques/hypothèses :** avis incomplet ou retardé, dépendance transitive, faux positif, versions non connues, impression erronée de sécurité par absence de résultat.
13. **Livrables :** `07-recherche-cybersecurite/REGISTRE_COMPOSANTS_ET_VULNERABILITES.md`, `07-recherche-cybersecurite/REVUE_DEPOTS_GITHUB.md`.
14. **Critères d’acceptation :** pour chaque candidat, licence, version, source, date de vérification et limites consignées ; aucune affirmation absolue « aucun CVE ».
15. **Dépendances :** shortlist de R4 et composants précisés en R6–R11.
16. **Décisions possibles :** composants à écarter/maintenir en shortlist et conditions minimales de mise à jour.
17. **Décisions réservées :** adoption finale, politique de patching et exception de risque à valider.
18. **Compétences :** revue GitHub, interprétation des avis, licences et chaîne d’approvisionnement.
19. **Effort estimé :** élevé.
20. **Condition de passage :** composants candidats évalués avec preuves ; les statuts inconnus sont conservés comme inconnus et le contrôle est à revalider avant implémentation.

### R11 — Infrastructure, sous-domaine, coûts et exploitation

1. **Objectif précis :** comparer des scénarios d’hébergement et d’exploitation réalistes pour la démo et pour l’usage cible envisagé.
2. **Raison d’être :** un « sous-domaine de l’entreprise » n’identifie ni le fournisseur, ni l’environnement, ni les permissions ou responsabilités.
3. **Expertises utiles :** infrastructure, réseau, sécurité, finance/achats et exploitation.
4. **Périmètre :** DNS/TLS/reverse proxy, exposition, environnements, CPU/GPU/RAM/disque, stockage, CI/CD, sauvegardes, restauration, monitoring, support, coût et responsabilité.
5. **Exclusions :** création de compte, achat, modification DNS, ouverture réseau ou déploiement sans autorisation.
6. **Questions :** quelles ressources sont disponibles ? Quelle cible est autorisée ? Qui maintient, sauvegarde et corrige ? Quels coûts récurrents et limites ?
7. **Concepts :** environnement de dev/test/staging/prod, disponibilité, reprise, coût total, capacité et responsabilités opérationnelles.
8. **Sources et méthode :** inventaire R1, documentation officielle, prix publiés avec date/zone/conditions, devis si autorisés ; comparer scénario minimal contrôlé et scénario cible.
9. **Recherche Web actuelle :** conditions et prix des seuls fournisseurs candidats ; exigences DNS/TLS/hébergement ; vérifier restrictions de données et localisation.
10. **Recherche GitHub :** examiner exemples d’IaC/containers/deploiement officiels seulement si utiles ; ne pas exécuter de templates tiers.
11. **Comparaison/expérience :** scénarios local/on-premise/cloud/managé ou hybride suivant contraintes ; estimation transparente, sans coûts supposés.
12. **Risques/hypothèses :** prix variables, GPU absent, dette d’exploitation, exposition publique, sauvegarde non restaurable.
13. **Livrables :** `08-recherche-infrastructure/SCENARIOS_HEBERGEMENT.md`, `08-recherche-infrastructure/RESSOURCES_COUTS_EXPLOITATION.md`.
14. **Critères d’acceptation :** chaque scénario inclut prérequis, coût vérifié ou inconnue, risques, opérations et propriétaire ; démo distinguée de production.
15. **Dépendances :** R1, R7, R9–R10.
16. **Décisions possibles :** scénario recommandé pour test contrôlé et prérequis du sous-domaine.
17. **Décisions réservées :** fournisseur, budget, DNS, exposition, SLA et responsabilités à valider par l’entreprise.
18. **Compétences :** dimensionnement, hébergement, coût et exploitation.
19. **Effort estimé :** élevé.
20. **Condition de passage :** au moins un scénario de démonstration sûr et un scénario d’exploitation cible conditionnel sont comparés.

### R12 — Architecture candidate, API, modèle de domaine et intégrations

1. **Objectif précis :** transformer les besoins et les preuves en architecture conceptuelle, contrats et frontières compréhensibles.
2. **Raison d’être :** distinguer responsabilités logiques et déploiement physique ; éviter microservices ou dépendances sans motif.
3. **Expertises utiles :** architecture logicielle, API, données, MLOps, sécurité et UX.
4. **Périmètre :** modules, flux, identité, rôles, DB conceptuelle, stockage artefacts, tâches asynchrones, erreurs, idempotence, API, intégrations possibles.
5. **Exclusions :** code, schéma physique final, endpoints présentés comme implémentés, architecture approuvée sans arbitrage.
6. **Questions :** quelles frontières sont nécessaires ? Quelles données et états ? Quelle interaction avec un registre/serving ? Quel contrat d’interface serait fiable ?
7. **Concepts :** architecture modulaire, contexte système, flux de données, machine à états, API contract, confiance et cohérence.
8. **Sources et méthode :** exigences/Risques précédents, documentation officielle des composants retenus ; ADR pour les décisions majeures.
9. **Recherche Web actuelle :** spécifications officielles des protocoles/frameworks présélectionnés ; ne faire une comparaison détaillée que si besoin.
10. **Recherche GitHub :** SDK, implémentations OpenAPI et exemples officiels des composants retenus ; vérifier compatibilité/version/licence.
11. **Comparaison/expérience :** monolithe modulaire vs services séparés, synchrone vs asynchrone et registre intégré vs externe uniquement si les contraintes rendent ces alternatives crédibles.
12. **Risques/hypothèses :** surconception, intégration non confirmée, incohérence d’états, endpoints sensibles exposés.
13. **Livrables :** `06-recherche-architecture/ARCHITECTURE_CANDIDATE.md`, `06-recherche-architecture/API_CONCEPTUELLE.md`, `06-recherche-architecture/MODELE_DOMAINE.md`, `06-recherche-architecture/ADR/` (au besoin).
14. **Critères d’acceptation :** diagrammes expliqués ; flux, acteurs, permissions et limites explicites ; exigences reliées aux composants ; décisions ouvertes visibles.
15. **Dépendances :** R1–R11.
16. **Décisions possibles :** architecture candidate et contrats conceptuels, avec alternatives et confiance.
17. **Décisions réservées :** architecture technique définitive, base, framework, système d’identité et intégrations à valider.
18. **Compétences :** modélisation, API et architecture sécurisée.
19. **Effort estimé :** élevé.
20. **Condition de passage :** une architecture compréhensible soutient les cas critiques sans masquer les décisions en attente.

### R13 — UX/UI, rôles, accessibilité et parcours opérateurs

1. **Objectif précis :** définir les tâches, états, informations et garde-fous nécessaires à une interface de contrôle compréhensible.
2. **Raison d’être :** une interface MLOps doit rendre visibles l’état, l’incertitude, les erreurs, les approbations et les actions dangereuses.
3. **Expertises utiles :** UX produit, accessibilité, opérations et sécurité.
4. **Périmètre :** rôles, architecture de l’information, parcours, dashboard, versions, évaluations, déploiements, alertes, états vides, erreurs et confirmations.
5. **Exclusions :** design système définitif, frontend codé ou écran de production non testé.
6. **Questions :** quelles décisions l’utilisateur prend-il ? Quelles informations sont nécessaires ? Comment éviter confusion entre simulé/réel ou indisponible/zéro ?
7. **Concepts :** affordance, prévention d’erreur, accessibilité, feedback, états et visibilité du système.
8. **Sources et méthode :** entretiens R1, critères d’acceptation, standards d’accessibilité vérifiés et revue de tâches ; wireframes comme propositions.
9. **Recherche Web actuelle :** guides officiels d’accessibilité et documentation utile à la date de phase ; ne pas confondre conformité déclarée et évaluation réelle.
10. **Recherche GitHub :** dépôts de design systems ou outils d’accessibilité seulement s’ils deviennent pertinents ; contrôler licences et maintenance.
11. **Comparaison/expérience :** scénarios de tâches et revue d’utilisabilité ; tester avec utilisateurs si disponibilité/autorisation, sinon marquer revue requise.
12. **Risques/hypothèses :** rôles inventés, dashboard surchargé, statut simulé ambigu, actions sensibles trop faciles.
13. **Livrables :** `09-recherche-ux-et-qualite/SPECIFICATION_UX_PRELIMINAIRE.md`, parcours et wireframes conceptuels si utiles.
14. **Critères d’acceptation :** tâche/acteur/état/action décrits ; erreurs et confirmations couvertes ; critères d’accessibilité testables ou revue humaine planifiée.
15. **Dépendances :** R1, R3, R7–R8, R12.
16. **Décisions possibles :** parcours prioritaires et informations indispensables.
17. **Décisions réservées :** interface finale, identité visuelle et arbitrages d’accessibilité à valider avec utilisateurs/commanditaire.
18. **Compétences :** conception d’interfaces opérateur et accessibilité.
19. **Effort estimé :** moyen.
20. **Condition de passage :** les parcours critiques peuvent être revus par les rôles ciblés ou portent explicitement le statut REVIEW REQUIRED.

### R14 — Tests, critères d’acceptation et preuve de démonstration

1. **Objectif précis :** définir comment vérifier exigences, modèle, sécurité, exploitation et démonstration sans confondre leurs preuves.
2. **Raison d’être :** l’agent ne peut déclarer un contrôle exécuté qu’avec une preuve réelle.
3. **Expertises utiles :** QA, ML validation, sécurité, exploitation et produit.
4. **Périmètre :** tests fonctionnels, unitaires/intégration/API/e2e, données/modèle, performance proportionnée, sécurité autorisée, sauvegarde/restauration, recette et scénario démo.
5. **Exclusions :** pentest réel non autorisé ; disponibilité/latence chiffrée inventée ; test considéré réussi sans journal ou artefact.
6. **Questions :** quels critères sont observables ? Quelles limites nécessitent revue humaine ? Quelle preuve et qui exécute chaque contrôle ?
7. **Concepts :** couverture, oracle de test, reproductibilité, preuve, tests modèle vs plateforme vs sécurité.
8. **Sources et méthode :** critères du directeur, référentiels actuels, documentation officielle de test et exigences des phases précédentes.
9. **Recherche Web actuelle :** guides et versions stables des outils de test/validation retenus ; vérifier les critères de sécurité applicables.
10. **Recherche GitHub :** dépôts officiels d’exemples de tests et de CI ; ne reprendre aucun test non adapté au système.
11. **Comparaison/expérience :** construire la matrice exigences–tests ; exécuter des essais documentaires ou modèles uniquement si la phase et l’environnement sont autorisés.
12. **Risques/hypothèses :** couverture de test confondue avec sécurité, données d’essai non représentatives, test bloqué ignoré.
13. **Livrables :** `09-recherche-ux-et-qualite/STRATEGIE_TESTS_ET_RECETTE.md`, `09-recherche-ux-et-qualite/MATRICE_PREUVES_DEMO.md`.
14. **Critères d’acceptation :** chaque exigence critique possède un critère observable ou un blocage déclaré ; statuts PASS/FAIL/BLOCKED/NOT RUN/NOT APPLICABLE/REVIEW REQUIRED employés correctement.
15. **Dépendances :** R2–R13.
16. **Décisions possibles :** niveau de preuve, tests de recette et responsabilité d’exécution proposés.
17. **Décisions réservées :** seuils chiffrés, tests externes et approbations nécessitent le propriétaire compétent.
18. **Compétences :** conception de tests, gestion de preuves, validation ML et recette.
19. **Effort estimé :** élevé.
20. **Condition de passage :** tests indépendants par domaine ; simulation et déploiement réel contrôlé distingués ; limites consignées.

### R15 — Synthèse, exigences, décisions et traçabilité

1. **Objectif précis :** consolider les conclusions vérifiées et transformer les besoins approuvables en exigences testables.
2. **Raison d’être :** la spécification ne doit pas être une juxtaposition d’études ni présenter des recommandations comme des décisions.
3. **Expertises utiles :** product management, architecture, QA, gouvernance, sécurité et rédaction technique.
4. **Périmètre :** objectifs, priorités, exigences fonctionnelles/non fonctionnelles/sécurité/données/opérations, risques, décisions, dépendances, KPI et matrice de traçabilité.
5. **Exclusions :** sprints définitifs, tâches d’implémentation, décisions budgétaires ou de production non validées.
6. **Questions :** les conclusions sont-elles cohérentes entre phases ? Chaque exigence est-elle sourcée, priorisée et testable ? Quelles décisions bloquent la suite ?
7. **Concepts :** exigence stable, priorité, acceptation, traçabilité, ADR, risque résiduel et validation.
8. **Sources et méthode :** synthèse des registres et livrables ; résoudre les contradictions avec justification, pas par suppression silencieuse.
9. **Recherche Web actuelle :** vérifier les faits externes susceptibles d’être périmés ; aucun nouveau panorama technique si les preuves sont suffisantes.
10. **Recherche GitHub :** recontrôler seulement les repos cités dans les recommandations et les métadonnées de source ; nouvelle recherche si un trou critique apparaît.
11. **Comparaison/expérience :** analyse de cohérence et traçabilité de bout en bout, sans prototype produit.
12. **Risques/hypothèses :** exigences non confirmées, sources décoratives, doublons, contraintes manquantes, priorité artificielle.
13. **Livrables :** `10-synthese/EXIGENCES_CONSOLIDEES.md`, `10-synthese/MATRICE_TRACABILITE.md`, registre actualisé de décisions/risques/questions.
14. **Critères d’acceptation :** exigences reliées à besoin, source, priorité, critère d’acceptation, risques et tests ; contradictions et inconnues restantes visibles.
15. **Dépendances :** R1–R14.
16. **Décisions possibles :** recommandations conditionnelles, priorités proposées et liste d’arbitrages.
17. **Décisions réservées :** approbation formelle des exigences, du périmètre, budget, environnement et risques par le directeur.
18. **Compétences :** synthèse, rédaction d’exigences et gestion de décision.
19. **Effort estimé :** élevé.
20. **Condition de passage :** revue croisée terminée et les points bloquants sont identifiés avant rédaction finale.

### R16 — Cahier des charges, documents associés et contrôle qualité final

1. **Objectif précis :** produire le dossier final destiné au directeur et vérifier sa cohérence, sa traçabilité et sa lisibilité.
2. **Raison d’être :** le cahier des charges est le résultat attendu du programme ; il doit permettre une décision informée, pas démarrer le code.
3. **Expertises utiles :** rédaction de spécifications, métier, architecture, sécurité, QA et UX.
4. **Périmètre :** cahier des charges, PRD, API conceptuelle, UX/UI, architecture backend, modélisation et annexes indispensables.
5. **Exclusions :** implémentation, sprints définitifs, soumission au directeur sans l’accord de l’utilisateur, ou déclaration que le directeur a approuvé.
6. **Questions :** le dossier répond-il aux besoins ? Les diagrammes sont-ils expliqués ? Les inconnues et validations attendues sont-elles explicites ?
7. **Concepts :** spécification testable, cohérence inter-documents, historique de version et contrôle qualité éditorial.
8. **Sources et méthode :** livrables R1–R15, registre de sources, index et critères de qualité du prompt maître.
9. **Recherche Web actuelle :** revérifier les références critiques, dates, versions, prix, licences et vulnérabilités ; marquer tout élément qui devra être revérifié avant l’implémentation.
10. **Recherche GitHub :** valider une dernière fois URL, propriétaire, licence et date des repos cités ; ne pas ajouter de dépôt non analysé.
11. **Comparaison/expérience :** contrôle qualité, liens, terminologie et matrice de traçabilité ; pas d’essai produit.
12. **Risques/hypothèses :** incohérence entre documents, références périmées, hypothèse transformée en exigence ou statut d’approbation faux.
13. **Livrables :** `11-cahier-des-charges/CAHIER_DES_CHARGES_EM_MLOPS_DEPLOY.md`, `PRD_EM_MLOPS_DEPLOY.md`, `SPECIFICATION_API_EM_MLOPS_DEPLOY.md`, `SPECIFICATION_UX_UI_EM_MLOPS_DEPLOY.md`, `ARCHITECTURE_BACKEND_EM_MLOPS_DEPLOY.md`, `MODELISATION_EM_MLOPS_DEPLOY.md` ; annexes utiles sans duplication.
14. **Critères d’acceptation :** critères de qualité du prompt maître passés ; exigences traçables ; citations soutiennent leurs affirmations ; documents identifient propositions et décisions ; liens internes vérifiés.
15. **Dépendances :** R15 et revue des risques/questions.
16. **Décisions possibles :** statut PRÊT À SOUMETTRE / PRÊT SOUS RÉSERVE / NON PRÊT, justifié.
17. **Décisions réservées :** approbation du dossier et autorisation d’implémenter appartiennent au directeur ; la revue utilisateur ne s’y substitue pas.
18. **Compétences :** rédaction professionnelle, contrôle documentaire et préparation d’une décision.
19. **Effort estimé :** élevé.
20. **Condition de clôture :** présenter le dossier, son statut, les limites et les décisions à prendre ; ensuite arrêter et attendre la décision du directeur.

---

## 6. Protocole commun de recherche, de sources et de preuves

### 6.1 Qualification de l’information

Chaque livrable distingue : **FAIT CONFIRMÉ**, **INFORMATION FOURNIE**, **OBSERVATION**, **HYPOTHÈSE**, **INFÉRENCE**, **PROPOSITION**, **DÉCISION PROVISOIRE**, **DÉCISION VALIDÉE**, **INCONNU / NON VÉRIFIÉ** et **À VALIDER PAR LE DIRECTEUR**. La validation de l’utilisateur et celle du directeur sont des statuts différents.

### 6.2 Citations et fraîcheur

Pour toute affirmation qui influence une décision : URL directe, auteur/organisme, publication ou mise à jour si disponible, date de consultation, ce que la source établit réellement, limites et confiance. Les versions, prix, licences, statuts de support, réglementations et vulnérabilités sont vérifiés pendant la phase pertinente et revérifiés avant implémentation. Une source inaccessible est marquée comme telle.

Sources prioritaires : documentation et avis officiels ; textes et normes de référence ; dépôts officiels ; articles scientifiques/reproductibles ; avis CERT/CSIRT et mainteneurs ; analyses reconnues ; retours communautaires en dernier recours.

### 6.3 Protocole GitHub

Pour chaque dépôt retenu : URL et propriétaire exacts, finalité, dernière release/activité observée, licence, langages/dépendances, documentation, tests/CI, issues/advisories, sécurité apparente, éléments effectivement consultés, possibilités et limites de réutilisation. Ne pas utiliser les étoiles comme preuve de qualité. Ne pas cloner, installer ou exécuter aveuglément du code ; toute exécution doit être justifiée, isolée, autorisée et reproductible.

### 6.4 Statut des tests

- **PASS** : exécuté et réussi, preuve disponible.
- **FAIL** : exécuté et échoué, preuve conservée.
- **BLOCKED** : impossible à exécuter, cause documentée.
- **NOT RUN** : prévu mais non lancé.
- **NOT APPLICABLE** : non pertinent, justification fournie.
- **REVIEW REQUIRED** : revue ou autorisation humaine nécessaire.

Chaque contrôle important garde méthode/commande, environnement, versions, date, résultat, preuve, limites, acteur exécutant et action suivante. Une recherche documentaire ou l’écriture d’une commande ne vaut pas exécution de test.

### 6.5 Boucle d’une phase

1. Préparer : relire les livrables et dépendances.
2. Rechercher : sources Web actuelles, dépôts GitHub et documents autorisés.
3. Vérifier : dates, versions, licences, contradictions, advisories et preuves.
4. Analyser : comparer des options pertinentes et distinguer faits, inférences et propositions.
5. Documenter : livrables, index, sources, décisions, questions, risques et preuves.
6. Contrôler : liens, critères, cohérence et limites.
7. Rapporter : résultats, critères satisfaits/partiels/bloqués, tests exécutés/non exécutés et questions.
8. Attendre l’autorisation avant la phase suivante.

Une phase n’est pas déclarée terminée si un critère critique est insatisfait ; elle est marquée partielle ou bloquée avec son impact.

---

## 7. Arborescence documentaire proposée

Les chemins de livrables indiqués dans les fiches de phase sont relatifs à `docs/`. Les dossiers de recherche seront créés seulement lorsqu’ils contiendront un livrable ; pas de répertoires ou fichiers vides pour respecter artificiellement un modèle.

```text
docs/
├── 00-cadrage/
│   ├── AUDIT_CADRAGE.md
│   └── PLAN_DIRECTEUR_RECHERCHE.md
├── 01-pilotage/
│   ├── INDEX.md
│   ├── REGISTRE_DECISIONS.md
│   ├── REGISTRE_QUESTIONS_OUVERTES.md
│   ├── REGISTRE_SOURCES.md
│   ├── REGISTRE_RISQUES.md
│   └── JOURNAL_RECHERCHE.md
├── 02-recherche-metier/
├── 03-recherche-gouvernance/
├── 04-recherche-ml-et-donnees/
├── 05-recherche-mlops/
├── 06-recherche-architecture/
├── 07-recherche-cybersecurite/
├── 08-recherche-infrastructure/
├── 09-recherche-ux-et-qualite/
├── 10-synthese/
└── 11-cahier-des-charges/
```

**Rôle des documents de pilotage :**

- `INDEX.md` : statut, version, responsable, phase, chemin et liens de chaque livrable.
- `REGISTRE_DECISIONS.md` : décision, options, preuve, décideur, statut provisoire/validé et date.
- `REGISTRE_QUESTIONS_OUVERTES.md` : priorité, question, impact, répondant attendu, phase de résolution et statut.
- `REGISTRE_SOURCES.md` : URL, organisme, date de publication/mise à jour, date de consultation, affirmation soutenue et limites.
- `REGISTRE_RISQUES.md` : risque, actif/exposition, impact, vraisemblance si évaluable, traitement, propriétaire et preuve.
- `JOURNAL_RECHERCHE.md` : actions réellement réalisées, recherches échouées, fichiers modifiés et prochains contrôles.

Les six documents de spécification finaux seront produits en R16. Ils auront des rôles distincts et utiliseront des références croisées afin d’éviter les duplications. La matrice de traçabilité sera créée/complétée en R15.

---

## 8. Actualisations obligatoires avant toute implémentation

Même après validation du cahier des charges, les éléments suivants devront être revérifiés juste avant la préparation de l’implémentation :

- versions stables, support et avis de sécurité des composants réellement retenus ;
- licences et conditions des données, modèles, outils et services ;
- disponibilité, prix, limites de ressources et conditions d’hébergement ;
- règles et politiques de confidentialité/contrats effectivement applicables ;
- DNS, TLS, identité, réseau, sauvegardes et propriétaire d’exploitation ;
- API, formats et systèmes internes qui auraient changé ;
- autorisation écrite et périmètre du déploiement de démonstration ;
- données, critères de succès et configuration du modèle de référence.

Aucun résultat de recherche d’octobre 2026 ne doit être considéré comme une garantie de sécurité ou de compatibilité au moment d’une implémentation ultérieure.

---

## 9. Critères d’acceptation du Plan directeur

- Le nom **EM MLOps Deploy** est utilisé de façon cohérente.
- Le plan couvre besoins, gouvernance, cas d’usage, entraînement, données, registre, déploiement, monitoring, sécurité, vulnérabilités, infrastructure, architecture, UX et qualité.
- La simulation est séparée explicitement du déploiement réel contrôlé.
- L’entraînement de démonstration n’est pas confondu avec une fonctionnalité intégrée au produit.
- Les étapes d’actualité et de recherche GitHub sont prévues sans prétendre qu’elles ont déjà été exécutées.
- Chaque phase a un objectif, des questions, des sources, des recherches Web/GitHub, des livrables, critères, dépendances, décisions, effort et condition de passage.
- Aucune stack, donnée, architecture ou intégration n’est présentée comme validée.
- Le contrôle par phase, les preuves de test et l’approbation distincte du directeur sont prévus.
- L’arborescence distingue pilotage, recherche, synthèse et documents finaux.

**État de ces critères :** satisfait pour la proposition de plan ; l’utilisateur a approuvé la poursuite du travail documentaire le 26 octobre 2026. Cette approbation ne vaut pas approbation du directeur. Les critères propres aux phases de recherche ne sont évalués qu’après exécution de chaque phase.

---

## 10. Questions qui peuvent réellement influencer l’exécution

Ces questions n’empêchent pas de valider le plan et seront traitées dans les phases indiquées :

1. **R1 :** le directeur et un référent technique/données peuvent-ils participer à un entretien ? Sinon, le plan bascule vers un questionnaire et marque les éléments sans réponse comme BLOQUÉS.
2. **R1/R7/R11 :** la démonstration réelle doit-elle utiliser un environnement détenu par l’entreprise, ou un environnement isolé explicitement autorisé est-il acceptable ? La portée de l’autorisation changera le scénario de déploiement.
3. **R1/R3/R5 :** « entraînement » signifie-t-il entraînement pour la démo, orchestration intégrée à la plateforme, ou les deux ? La portée produit en dépend.
4. **R2/R5 :** quel propriétaire est habilité à autoriser un dataset ou des données internes ? Sans réponse, seules des données publiques sous droits vérifiés ou synthétiques seront considérées.

Si ces questions restent ouvertes, le programme peut documenter les solutions conditionnelles mais ne peut pas transformer les points concernés en décisions approuvées.

---

## 11. Point de contrôle

**Phase R0 — audit initial et proposition de plan : réalisée le 26 octobre 2026.**  
**Phase R1 : exécutée partiellement le 26 octobre 2026 ; validation du commanditaire et inventaire interne bloqués.**  
**Statut du plan :** VALIDATED_BY_USER pour la poursuite du travail documentaire.  
**Directeur :** aucune approbation reçue ou présumée.

Le point de contrôle actuel est la revue de la consolidation pré-R2. La validation interne de R1 reste partielle (voir `02-recherche-metier/BILAN_R1.md`, `ETAT_DES_LIEUX_BESOINS.md`, `INVENTAIRE_RESSOURCES.md` et `QUESTIONS_DIRECTEUR.md`). Par directive utilisateur du 26 octobre 2026, les questions résolubles par recherche sont traitées avant de solliciter le directeur ; les inconnues internes de catégorie C sont conservées comme `BLOCKED` plutôt que transformées en faits. La consolidation et la fiche de préparation sont remises dans `03-recherche-gouvernance/`. **R2 n’est pas commencée** : attendre une autorisation explicite de l’utilisateur après revue du dossier. Cette autorisation ne vaut ni approbation du directeur, ni accès à des données internes, ni permission de déployer.
