# Audit initial de cadrage — EM MLOps Deploy

**Version du document :** 0.1  
**Date de l’audit :** 26 octobre 2026  
**Statut :** DRAFT — pour revue de l’utilisateur ; non validé par le directeur  
**Sources de cadrage :** `01_CONTEXTE_PROJET/PHASE_A_CONFIRMER_BLUEPRINT_SOURCE_EM_MLOPS_DEPLOY_V0_1.md` et `00_GOUVERNANCE/PHASE_A_CONFIRMER_PROMPT_RECHERCHE_EM_MLOPS_DEPLOY_V1_0.md`  
**Portée :** audit documentaire et vérification limitée des pages publiques citées. Aucune recherche technique approfondie ni implémentation n’a été lancée.

---

## 1. Synthèse exécutive

Le projet est cadré comme une plateforme MLOps destinée à aider EM Consulting Benin à industrialiser le cycle de vie de modèles utilisés en cybersécurité. Le but n’est pas de créer un détecteur de menaces unique, mais d’étudier un plan de contrôle pour organiser la provenance, l’évaluation, la validation, la promotion, le déploiement, l’observation et le retrait de modèles.

Le **nom correct est EM MLOps Deploy**. Le blueprint est préliminaire et non validé. Il contient plusieurs formes erronées du nom (« EM-MNOPs Deploy », « MNOPs ») dans son titre et son corps ; elles ne sont pas reprises dans les nouveaux livrables. Le fichier d’origine n’a pas été modifié.

Le prompt maître précise deux attentes qui doivent guider le programme : la démonstration doit couvrir un cycle de vie simulé **et** un déploiement réel dans un environnement contrôlé ; l’entraînement d’un modèle doit être étudié et démontré à une échelle adaptée. Cela ne signifie pas encore que la plateforme finale devra intégrer un service complet d’entraînement, ni qu’un déploiement sur l’infrastructure de production de l’entreprise est autorisé.

Les principaux éléments encore inconnus sont les besoins et utilisateurs réels, les données et modèles disponibles, le sens exact de « cycle de vie complet », les ressources et outils accessibles, le sous-domaine et l’environnement autorisés, les contraintes juridiques, le budget, le calendrier, les critères de recette et les intégrations internes éventuelles.

**Conclusion de cadrage :** assez d’information pour proposer un programme de recherche ; pas assez pour fixer le MVP, la stack, l’architecture, les coûts ou les exigences de production. Le travail suivant doit rester documentaire et progressif, avec approbation de l’utilisateur avant la phase 1 et approbation distincte du directeur avant toute implémentation.

---

## 2. Règles de qualification utilisées

- **INFORMATION FOURNIE** : énoncée dans le prompt maître ou le blueprint transmis ; non considérée comme vérifiée indépendamment.
- **OBSERVATION PUBLIQUE** : constat direct dans une page publique consultée le 26 octobre 2026 ; ne prouve que ce que la page publie.
- **INFÉRENCE** : conclusion tirée des informations disponibles, avec limites indiquées.
- **HYPOTHÈSE / PROPOSITION** : piste à étudier, non approuvée.
- **INCONNU / NON VÉRIFIÉ** : aucune preuve suffisante disponible dans l’audit.
- **À VALIDER PAR LE DIRECTEUR** : arbitrage métier, opérationnel, budgétaire, juridique ou d’infrastructure.

Une information commerciale publiée sur un site n’est pas une preuve d’existence opérationnelle, de maturité technique, de disponibilité d’une API ni d’un contrat d’intégration. Une recommandation de l’agent ne constitue pas une décision approuvée.

---

## 3. Contexte reconstitué

### 3.1 Informations fournies dans le prompt maître

| Sujet | Information fournie | Qualification / réserve |
|---|---|---|
| Projet | Stage chez EM Consulting Benin ; nom correct : **EM MLOps Deploy** | Information fournie, à faire confirmer par le commanditaire si nécessaire |
| Mission générale | Plateforme MLOps pour le cycle de vie de modèles d’IA en cybersécurité | Cadrage général ; frontière fonctionnelle à préciser |
| Priorité | Industrialiser l’ensemble du cycle de vie ; réduire le délai de mise à disposition ; soutenir la gouvernance de l’IA | Résultats recherchés, pas encore des KPI mesurés |
| Démonstration | Montrer un cycle simulé **et** un déploiement réel contrôlé | Attente fournie ; environnement et autorisations à préciser |
| Entraînement | À inclure dans les compétences et la démonstration à préparer | Ne prouve pas qu’un moteur d’entraînement intégré au produit est requis |
| Cas d’usage possibles | Détection d’anomalies, phishing, classification d’alertes | Priorités, données, tâche exacte et critères à déterminer |
| Utilisateurs | L’équipe d’EM Consulting semble prioritaire ; usage client futur possible | Hypothèse de périmètre, multi-client non confirmé |
| Hébergement | Sous-domaine de l’entreprise envisagé | Nom, propriétaire DNS, environnement, exposition et accès inconnus |
| Outils mentionnés | Kaggle et « Aginity » | Produits, comptes, conditions d’accès et pertinence à vérifier ; « Aginity » est ambigu |
| Ressources | Modèles, données, infrastructure, comptes, logiciels et budget inconnus du stagiaire | À inventorier en premier ; ne pas supposer qu’ils existent |
| Méthode | Recherche progressive, documentée, avec sources actuelles et GitHub | Respecter conditions d’accès, licences et sécurité des dépôts |

### 3.2 Informations et propositions du blueprint

Le blueprint propose d’étudier un catalogue de modèles et de versions, les artefacts, les évaluations, les approbations, le déploiement, le retour arrière, la surveillance, les alertes, l’audit, la gouvernance et les accès. Il propose aussi des profils utilisateurs provisoires (administrateur, ingénieur IA/MLOps, approbateur sécurité, opérateur) et un MVP restreint.

Ces éléments constituent des **propositions de recherche**, et non des fonctionnalités ou rôles approuvés. Le blueprint indique lui-même que le périmètre est préliminaire et que les données, modèles, utilisateurs, stack, hébergement et critères d’acceptation restent à confirmer.

### 3.3 Observations publiques vérifiées le 26 octobre 2026

| Page publique consultée | Observation directe | Ce que cela ne prouve pas |
|---|---|---|
| [Accueil EM Consulting](https://emconsultingbenin.com/) | Présentation publique de l’entreprise comme active dans le conseil, la formation professionnelle et la transformation numérique ; liens vers des services de cybersécurité. | Ni l’organisation interne, ni les ressources disponibles pour le projet, ni les systèmes réellement déployés. |
| [Cybersécurité & Recherche](https://www.emconsultingbenin.com/cybersecurite) | La page décrit des services/recherches en cybersécurité, mentionne la détection assistée par l’IA avec humain dans la boucle et publie des noms tels que **EM-CYBERSENTINEL AI** et **EM-DEVPILOT AI**. | Leur état opérationnel, leurs interfaces, leur architecture, leurs utilisateurs, leurs données, leur disponibilité ou une intégration avec EM MLOps Deploy. |
| [À propos](https://www.emconsultingbenin.com/about) | La page présente l’entreprise et contient un message du directeur général ainsi qu’un positionnement lié à la cybersécurité et à la recherche. | Les besoins spécifiques du stage, l’approbation du blueprint ou une capacité technique précise. |
| [Prestations](https://www.emconsultingbenin.com/prestations) | La page présente des prestations de transformation numérique, de sécurité informatique et de conseil. | Les processus internes, les contraintes d’hébergement ou les choix d’architecture. |

Les pages récupérées ne fournissent pas toutes une date de publication ou de mise à jour exploitable. La date de consultation ci-dessus n’est donc **pas** la date de publication. Le contenu public est un contexte utile, pas une documentation technique. Les références OWASP et NIST citées par le blueprint n’ont pas été revalidées dans cet audit ; leurs versions et leur applicabilité seront vérifiées pendant les phases concernées.

---

## 4. Incohérences, tensions et corrections de cadrage

| ID | Point | Constat | Traitement proposé dans le plan |
|---|---|---|---|
| C-01 | Nom du projet | Le prompt maître corrige explicitement le nom en **EM MLOps Deploy**. Le blueprint emploie « EM-MNOPs Deploy » / « MNOPs » dans son titre et son texte. Le nom du fichier téléversé, lui, est `BLUEPRINT_EM_MLOPS_DEPLOY.md`. | Utiliser exclusivement **EM MLOps Deploy** dans les nouveaux documents. Laisser le fichier source intact et consigner l’incohérence. |
| C-02 | Étendue du cycle de vie et entraînement | Le prompt maître demande d’étudier/démontrer un entraînement. Le blueprint place l’entraînement intégré parmi les extensions possibles et privilégie la gestion, la validation, le déploiement et la surveillance. | Distinguer **entraînement réalisé pour la démonstration** de **fonctionnalité d’entraînement intégrée à la plateforme**. La première est une attente de recherche ; la seconde demeure à arbitrer. |
| C-03 | Déploiement de démonstration | Le prompt maître exige cycle simulé **et** déploiement réel contrôlé. Le blueprint laisse encore le choix entre déploiement simulé ou réel et propose un MVP simulé ou sur cible de test. | Le plan étudiera les deux voies. La démonstration réelle visera uniquement un environnement isolé, approuvé et non productif tant que le directeur et le propriétaire de l’environnement n’ont pas autorisé un périmètre plus large. Aucun déploiement n’est exécuté à ce stade. |
| C-04 | « Aginity » | Le prompt maître demande d’identifier le produit exact ; le blueprint ne le traite pas. | Ne pas présumer de son identité ou de sa pertinence. Consacrer une recherche à l’identification, aux conditions d’accès, à la licence et à l’adéquation. |
| C-05 | Produits publics de l’entreprise | Les pages publiques mentionnent plusieurs initiatives, mais aucune documentation technique ni interface n’a été fournie. | Toute intégration reste une hypothèse jusqu’à confirmation écrite et documentation accessible. |
| C-06 | Actualité des sources | Le blueprint porte la date du 24 octobre 2026 ; l’audit est daté du 26 octobre 2026. Le prompt maître ne précise pas sa date de rédaction. | Actualiser les versions, avis de sécurité, licences, prix et pages de référence pendant chaque phase, puis avant implémentation. |
| C-07 | Portée du produit | « Industrialiser tout le cycle de vie » peut signifier une plateforme de gouvernance/orchestration, des pipelines intégrés d’entraînement, du serving, ou une combinaison. | Faire expliciter la frontière produit–modèle–pipeline et la priorité métier avant de transformer les propositions du blueprint en exigences. |

---

## 5. Problème, objectifs et frontière provisoires

### Problème à instruire

Le problème proposé est le manque potentiel de traçabilité et de contrôle entre une version de modèle, ses données et évaluations, son approbation, son déploiement, sa surveillance et son retrait. Le blueprint précise que ces risques sont génériques et **ne sont pas confirmés comme problèmes internes d’EM Consulting**.

### Résultats visés à confirmer

1. Décrire et, si possible, mesurer un processus de cycle de vie reproductible.
2. Relier modèle, version, provenance, évaluation, approbation et déploiement.
3. Démontrer des validations avant promotion, des traces d’audit et un retour arrière ou retrait contrôlé.
4. Montrer un modèle entraîné/évalué à petite échelle sur des données autorisées, ainsi qu’un déploiement réel en environnement contrôlé et des étapes simulées clairement étiquetées.
5. Documenter la sécurité, les risques, les limites et les décisions qui relèvent du directeur.

### Frontière à préserver

La plateforme de cycle de vie ne doit pas être confondue avec le modèle de cybersécurité lui-même. Entraînement, gestion de données, serving, registre, CI/CD et surveillance peuvent appartenir à des outils différents. Leur intégration ne sera recommandée qu’après comparaison des besoins, preuves, ressources, coûts, sécurité et capacité de maintenance.

---

## 6. Parties prenantes et profils provisoires

| Partie prenante / profil | Statut actuel | Besoin de validation |
|---|---|---|
| Directeur / commanditaire | Acteur décisionnaire attendu selon le prompt | Priorité, périmètre, budget, acceptation, autorisations et décisions finales |
| Stagiaire | Information fournie | Compétences, accès, calendrier et responsabilités |
| Référent technique / IT | Hypothèse | Inventaire de l’infrastructure, des dépôts, accès, hébergement et exploitation |
| Ingénieur IA / MLOps | Profil proposé par le blueprint | Existe-t-il réellement ? Tâches et permissions ? |
| Responsable sécurité / approbateur | Profil proposé | Qui autorise les changements sensibles et le test de déploiement ? |
| Opérateur / analyste | Profil proposé | Qui surveillera, traitera les alertes et fera un rollback ? |
| Utilisateurs clients | Possibilité non confirmée | Exclure du MVP jusqu’à décision explicite ; multi-location et obligations associées à réexaminer si confirmé. |

Les rôles peuvent être portés par une même personne dans une petite équipe ; les permissions et responsabilités doivent néanmoins être distinguées dans la conception.

---

## 7. Contraintes connues et inconnues prioritaires

### Contraintes / garde-fous connus

- Aucun développement du produit avant approbation explicite du cahier des charges par le directeur.
- Aucune donnée d’entreprise, donnée client, adresse courriel réelle ou secret sans autorisation explicite et règles de confidentialité.
- Aucun test intrusif, scan ou déploiement sur un système de l’entreprise sans autorisation et périmètre définis.
- Les étapes simulées, les résultats synthétiques et les tests non exécutés doivent être étiquetés comme tels.
- Aucun choix de stack ne doit être présenté comme décidé.

### Inconnues à inventorier

- code/dépôts, logiciels, processus ou plateformes existants ;
- modèles, formats, données, droits, labels et contraintes de partage ;
- matériel, comptes cloud, hébergement, réseau, DNS/TLS, sous-domaine ;
- identité, rôles, sauvegardes, monitoring et responsable d’exploitation ;
- calendrier, budget, coûts acceptables, ressources humaines ;
- métriques et critères de recette ;
- besoin d’usage interne ou client ;
- niveau d’automatisation et frontière entre entraînement, gestion et inference ;
- exigences juridiques et contractuelles selon les données et marchés visés.

---

## 8. Questions ouvertes classées

### Critiques — à résoudre avant de figer les exigences ou d’exécuter une action à risque

1. **Démonstration réelle :** quel environnement est autorisé (local isolé, staging de l’entreprise, autre) et qui en est le propriétaire/approbateur ? Le sous-domaine de l’entreprise est-il nécessaire pour la démo, ou seulement envisagé pour une éventuelle mise en service ultérieure ?
2. **Entraînement :** l’attente porte-t-elle sur un modèle entraîné pour la démonstration, sur l’orchestration d’entraînement dans la plateforme, ou sur les deux ? Le prompt garantit la première attente, mais ne tranche pas la seconde.
3. **Accès aux décideurs et actifs :** le directeur et un référent technique/données pourront-ils participer à la découverte et fournir un inventaire ou des réponses écrites ? À défaut, la recherche continuera avec un questionnaire et signalera les décisions bloquées.
4. **Données autorisées :** existe-t-il une politique interne ou un contact capable d’autoriser les jeux de données et l’environnement de démonstration ? À défaut, le plan reste limité à des jeux de données publics dont les droits auront été vérifiés ou à des données synthétiques.

### Importantes — nécessaires avant les spécifications finales

- Priorité entre anomalies, phishing et classification d’alertes ; forme exacte de l’entrée/sortie et métriques pertinentes.
- Utilisateurs et responsabilités réels ; approbation simple ou séparation de rôles ; actions nécessitant double contrôle.
- Existence d’un registre, d’un pipeline, d’un endpoint, d’un modèle, d’un SIEM ou d’autres intégrations ; interface et propriétaire de chaque système.
- Type de déploiement (batch/API), cible, exigences de disponibilité, latence, volume et rétention.
- Budget, date d’échéance, ressources matérielles, comptes et restrictions d’outils.
- Sensibilité des données, juridictions, contrats clients, droits de conservation et règles de suppression.
- Critères mesurables de succès et de recette.

### Secondaires — peuvent être différées jusqu’à la comparaison d’options

- Préférence de langage, framework ou base de données, si aucune contrainte d’entreprise ne l’impose.
- Préférences UI, thème visuel et détails de présentation.
- Notifications, automatisations avancées, multi-cloud, auto-remédiation ou multi-client.

**Réponse immédiate requise :** aucune clarification supplémentaire n’est nécessaire pour valider le plan de recherche. Les questions critiques ci-dessus sont intégrées aux phases et ne constituent pas des suppositions.

---

## 9. Domaines de recherche nécessaires

1. Besoin métier, utilisateurs, processus existant et mesure de valeur.
2. Gouvernance, confidentialité, droits sur les données et cadre juridique pertinent.
3. Choix d’un cas d’usage cybersécurité démontrable.
4. État de l’art MLOps, alternatives « adopter / intégrer / construire » et outils connus du stagiaire.
5. Données, modèle, entraînement, évaluation et reproductibilité.
6. Artefacts, registre, provenance et risques de sérialisation.
7. Déploiement contrôlé, approbation, rollback et retrait.
8. Monitoring, observabilité, dérive, alertes et réponse opérateur.
9. Modélisation de menace et sécurité applicative/ML.
10. Supply chain, vulnérabilités actuelles, dépôts GitHub et licences.
11. Hébergement, ressources, coûts, sauvegarde et exploitation.
12. Architecture, API, modèle de données et intégrations.
13. UX/UI, accessibilité et tâches opérateur.
14. Tests, critères d’acceptation, preuve et démonstration reproductible.
15. Consolidation en exigences traçables et documents destinés au directeur.

---

## 10. Travail réellement effectué et non effectué

### Effectué dans cet audit

- Lecture des deux fichiers fournis, dont le blueprint complet.
- Confrontation des terminologies, attentes, limites et inconnues.
- Consultation des quatre pages publiques indiquées ci-dessus, le 26 octobre 2026.
- Préparation de la proposition de plan directeur et de l’arborescence documentaire.

### Non effectué

- Aucune recherche GitHub, comparaison d’outils, analyse de licence, vérification de version ou de vulnérabilité.
- Aucun audit de l’infrastructure ou des systèmes privés d’EM Consulting.
- Aucune validation juridique ou vérification de conformité.
- Aucun test de code, de modèle, de sécurité, de performance ou de déploiement.
- Aucun choix d’architecture, de stack, de modèle ou de dataset.
- Aucun code produit, sprint, déploiement ou action externe irréversible.

**Statut de contrôle :** lecture documentaire — PASS ; consultation des pages publiques — PASS (périmètre limité) ; recherche GitHub — NOT RUN ; tests techniques — NOT RUN ; validation directeur — NOT RUN.

---

## 11. Conclusion et condition de passage

Le cadrage est suffisamment cohérent pour commencer une recherche structurée, à condition de préserver la distinction entre :

- attentes communiquées et faits vérifiés ;
- entraînement du modèle de démonstration et fonctionnalité produit d’entraînement ;
- simulation et déploiement réel contrôlé ;
- site public et systèmes internes opérationnels ;
- recommandation de recherche et décision approuvée.

Au moment de la rédaction initiale de cet audit, la prochaine étape proposée était l’approbation du document [R0_PLAN_DIRECTEUR_RECHERCHE.md](../14_RAPPORTS_ET_TRANSITIONS/R0_PLAN_DIRECTEUR_RECHERCHE.md). Cette approbation a depuis été reçue de l’utilisateur pour poursuivre le travail documentaire ; elle ne remplace pas la validation du directeur.

## Addendum de progression — 26 octobre 2026

Après l’approbation du plan, la phase R1 a été menée au niveau documentaire. Le besoin de haut niveau, les profils hypothétiques et les ressources non communiquées sont consignés dans `../02-recherche-metier/ETAT_DES_LIEUX_BESOINS.md` et `../02-recherche-metier/INVENTAIRE_RESSOURCES.md`. Un questionnaire au directeur est disponible dans `../02-recherche-metier/QUESTIONS_DIRECTEUR.md`.

**État actualisé : R1 partielle / bloquée pour validation du commanditaire.** Aucun entretien ni inventaire interne n’a été fourni, et aucun dépôt GitHub officiel n’a été confirmé. R2 n’est pas commencée. Le journal, l’index et les registres de pilotage indiquent les recherches exécutées et les points bloqués.
