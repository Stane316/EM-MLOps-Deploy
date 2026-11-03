# État de l’art MLOps — shortlist orientée EM MLOps Deploy

**Phase :** R4 — Paysage MLOps et comparaison d’approches/outils  
**Date de coupure :** 26 octobre 2026  
**Statut :** recherche documentaire R4 ; aucune adoption, installation, exécution ou commande n’a eu lieu.  
**Contexte de besoin :** R3 recommande une démonstration de cycle MLOps pour un unique classificateur tabulaire de phishing C1, C0 synthétique en repli, approche hybride conditionnelle ; utilisateur et environnement internes restent à confirmer. Voir `../02-recherche-metier/CHOIX_CAS_USAGE_DEMO.md` et `OBJECTIFS_ET_KPI.md`.

## 1. Résumé exécutif

Le cas R3 ne justifie pas, à ce stade, une plateforme MLOps complète construite sur une infrastructure Kubernetes ni une suite commerciale. Il requiert surtout une trace fiable d’un run, des métriques et d’un artefact/version, un statut/revue humaine, et une voie vers un packaging/serving contrôlé ultérieur.

**Recommandation R4, à faire valider :** garder une approche **hybride minimale** en shortlist : runner Python simple et versionné pour l’unique workflow de démonstration, avec **MLflow OSS** candidat pour le tracking et le registre ; étapes d’approbation maintenues comme gate explicite (ne pas confondre tags/aliases avec contrôle d’accès ou approbation métier). Réévaluer serving et cible en R7. Maintenir C0 synthétique comme repli data. Cette option n’est pas une stack approuvée, et aucune implémentation n’est autorisée par cette analyse.

**À différer/écarter pour le MVP, faute de besoin établi :**

- KFP comme orchestrateur primaire : utile pour des workflows distribués et reproductibles, mais les backends KFP sont orientés Kubernetes/containers ; ce prérequis représente une charge et un coût d’exploitation non justifiés pour une seule démo.
- Développement complet du tracking/registry : effort, maintenance, gestion des états, audit et sécurisation à recréer sans avantage prouvé.
- FastAPI et BentoML comme solutions MLOps complètes : ce sont des options de service/packaging/API, pas un substitut direct à l’orchestration, au tracking et au registre.
- Plateformes hébergées/commerciales : elles peuvent réduire l’administration de l’infrastructure, mais les prix, localisation, contrats, transferts et intégration entreprise sont inconnus ; aucune n’est retenue.
- Kaggle Services et Aginity Workbench : voir `OUTILS_KAGGLE_AGINITY.md` ; ni l’un ni l’autre n’est un choix de plateforme MLOps pour ce projet.

## 2. Besoins R3 traduits en critères R4-A

### Fonctions minimales à couvrir par une option candidate

1. Relier un run à des références de code, paramètres, configuration, environnement et dataset/version (sans conserver une copie non autorisée de données).
2. Enregistrer métriques et artefacts, puis permettre de retrouver la version évaluée.
3. Fournir un historique exploitable d’un run/version et distinguer `SIMULÉ`, `EXÉCUTÉ`, `BLOQUÉ`, `NOT RUN` et `FAIL`.
4. Permettre une promotion contrôlée et une trace d’approbation humaine — ou s’intégrer à un mécanisme explicite qui l’assure.
5. Rester compatible avec un workflow de démonstration unique, un candidat de données tabulaire et des ressources encore inconnues.
6. Permettre de séparer conceptuellement packaging/serving de la phase d’entraînement/tracking ; aucun endpoint ni environnement réel n’est requis dans R4.

### Critères éliminatoires

- Exiger d’emblée Kubernetes, multi-tenant, cloud ou service externe sans besoin/Ressource/permission confirmés.
- Ne pas permettre de relier un artefact à ses données, son run et ses métriques.
- Présenter une simple API, un notebook ou un store de fichiers comme un cycle MLOps complet.
- Ne pas pouvoir distinguer simulation et exécution réelle, ou ne pas conserver une trace de l’approbation.
- Licence/conditions non vérifiées ou dépendance à un service sans permission d’usage entreprise.
- Coût, transfert, disponibilité ou support supposés sans prix, contrat ou personne responsable.

### Hors périmètre R4

Téléchargement/audit de dataset, code, installation, tests/benchmarks, accès dépôt ou système, achat/compte, sélection d’un cloud, traitement de données, cible de déploiement, validation de conformité et choix définitif de stack.

## 3. Couches de la chaîne MLOps — ne pas confondre leurs rôles

| Couche | Fonction typique | Candidat/repère étudié | Ce que la couche ne fournit pas à elle seule |
|---|---|---|---|
| **Exécution/orchestration** | Définir étapes, dépendances, reprises, cache et exécuter un pipeline. | Script Python simple pour un flux unique ; Kubeflow Pipelines pour des DAGs conteneurisés sur Kubernetes (SRC-083–084). | Un orchestrateur ne définit pas automatiquement la bonne métrique, l’approbation métier, les droits de données ou la sécurité d’un serving. |
| **Tracking d’expériences** | Conserver runs, paramètres, code, métriques et artefacts. | MLflow Tracking (SRC-081–082). | Tracking seul ne garantit pas que la donnée a été autorisée, qu’elle n’a pas fui ou qu’un modèle est approuvé. |
| **Registry/provenance** | Identifier une version de modèle, son lineage, ses états/aliases et commentaires. | Model Registry MLflow OSS comme candidat (SRC-031–033, SRC-081). | Tags/aliases ne valent pas approbation métier ; MLflow documente un mécanisme d’authentification HTTP/RBAC OSS à configurer, tandis que SSO, gouvernance et contrôles d’entreprise doivent être vérifiés selon déploiement/édition (SRC-035). Aucune fonction ne remplace l’approbation du directeur. |
| **Packaging et serving** | Construire un artefact/service, définir contrat d’entrée/sortie, endpoint et healthcheck. | MLflow local serving (SRC-037), BentoML Services (SRC-085–086), FastAPI + conteneur (SRC-087–088). | Ne fournit pas à lui seul registre de modèle, traçabilité entraînement, autorisation de déploiement ou exploitation. |
| **Plateforme managée** | Opérer une partie des composants/hébergement au nom du client. | Exemples de services cloud mentionnés dans la documentation KFP/MLflow, non évalués pour EM MLOps. | Les obligations de région, contrat, sous-traitants, prix, sécurité, export et dépendance restent spécifiques au fournisseur. Aucun n’est présumé autorisé. |

## 4. Options observées et snapshot de versions au 26 octobre 2026

| Option / version publique observée | Fonctions pertinentes au besoin R3 | Prérequis et charge relative | Licence / coûts | Limites et statut dans la shortlist |
|---|---|---|---|---|
| **MLflow OSS 3.17.2** (release du 21-10-2026) | Tracking API/UI, runs, paramètres, métriques, code, artefacts ; registry OSS avec versions, lineage, tags/aliases et API/UI. Les runs sans configuration utilisent un répertoire local ; selon la documentation, le Model Registry nécessite un backend SQL : le store fichier local par défaut ne suffit pas pour une registry persistante (SRC-033). | Faible à modérée pour une démo isolée ; modérée pour un service persistant : backend SQL, artefacts, sauvegarde, identité/secrets, mise à jour et administration à prévoir. MLflow documente également une authentification HTTP et un RBAC OSS (SRC-035), à configurer et à vérifier selon la version ; cela ne vaut pas automatiquement intégration SSO, gouvernance/permissions d’entreprise ou approbation du directeur. Les capacités liées à Unity Catalog/Databricks relèvent d’une offre/intégration spécifique. | Dépôt Apache-2.0. Licence logicielle principale sans frais de licence ; infrastructure, stockage, exploitation, sauvegarde et support restent à payer/assurer. Aucun prix total vérifiable. | **Shortlist principale (tracking/registry)**, sous réserve de vérifier backend, permissions, formats et besoins réels. Ni installation ni test effectués. (SRC-031–037, SRC-081–082) |
| **Kubeflow Pipelines 2.17.3** (release du 22-10-2026) | Pipelines/DAG en composants conteneurisés ; SDK Python compile en IR/YAML ; suivi des runs et artefacts côté backend. Peut être une couche d’orchestration pour workflow plus complexe. | **Élevée** pour un petit projet si aucun cluster n’est disponible : KFP documente l’exécution sur Kubernetes ; backend, stockage, cluster, contrôle d’accès, mises à jour et opérateurs créent une charge. | Projet Apache-2.0 ; pas de frais de licence OSS établis ici. Le cluster, stockage, calcul, réseau, support et travail d’exploitation sont des coûts distincts et inconnus. | **Pas dans le MVP**, conserver comme option V2 si plusieurs workflows, composants distribués, parallélisme ou exigence de plateforme le justifient. Notes de qualification de release = déclarations du projet, pas audit indépendant. (SRC-038–039, SRC-083–084) |
| **BentoML 1.4.40** (release du 23-10-2026) | Services d’inférence, endpoints API, ressources/traffic configurables, exécution locale et packaging en Bento/containers. | Faible/modérée pour un service autonome ; les dépendances de modèle/runtime, images, registre d’images, supervision et opération de la cible restent à traiter. | Dépôt Apache-2.0 ; le coût du framework n’élimine pas coût de compute, packaging, stockage, exploitation et support. | **Option de serving à réexaminer en R7**, pas tracking/orchestrateur/registry. La release observée contient une mise à jour certifi/uv à la suite d’un avis de compromission d’AC : vérifier la release et reconstruire des images uniquement si usage autorisé, puis audit R10. (SRC-040–041, SRC-085–086) |
| **FastAPI 0.162.0** (release du 23-10-2026) | Framework général d’API ; schéma/validation de requêtes et conteneurisation documentés ; adapté à un endpoint custom si besoin confirmé. | Faible pour créer une API simple ; sécurité, identité, autorisation, versioning modèle, rate limits, observabilité, packaging et intégration restent à construire/exploiter. | Dépôt MIT ; pas de prix de licence framework retenu. Dépendances, conteneurs et travail d’exploitation non gratuits. | **Option API conditionnelle pour R7**, pas une plateforme MLOps complète. (SRC-042–043, SRC-087–088) |
| **Build from scratch** | Liberté d’adapter UI/états, intégration et contrats au besoin. | Effort initial et maintenance les plus élevés pour réimplémenter tracking, lineage, registry, transitions, audit, accès et sauvegarde ; compétences internes inconnues. | Pas de redevance éditeur, mais coûts ingénierie, correction, support et dette technique élevés/non chiffrables. | **Non recommandé** sauf exigence vérifiée non couverte par les outils et capacité d’exploitation confirmée. |
| **Plateforme MLOps gérée/commerciale** | Peut réunir tracking, registry, orchestration, serving et permissions ; couverture varie selon produit/édition. | Moindre administration d’infrastructure en échange de configuration/contrat et dépendance fournisseur. | Prix, région, facturation et conditions contractuelles inconnus ; demande d’achat/devis nécessaire. | À réexaminer seulement si propriétaire, budget, région, donnée et exigences d’entreprise sont établis ; aucun fournisseur n’est sélectionné. |

### Support public et maintenance

| Candidat | Support communautaire publié | Support commercial / SLA | Limite pour le projet |
|---|---|---|---|
| **MLflow OSS** | GitHub Issues/Discussions, Slack et Stack Overflow ; documentation de dépannage pour installations self-hosted (SRC-092). | Des services managés existent chez des fournisseurs tiers ; leurs SLA/contrats ne sont pas ceux de MLflow OSS. | Aucun engagement de réponse ou SLA du projet OSS identifié ; support propriétaire interne non confirmé. |
| **Kubeflow Pipelines** | Le projet précise que le support communautaire est **best effort**, sans accord ni engagement formel ; Slack, discussions/issues et réunions (SRC-093). | La documentation Kubeflow liste des sociétés/freelances offrant un support commercial. Conditions à obtenir directement. | Aucun distributeur, opérateur de cluster ni contrat n’est choisi ; une panne réseau/infra peut être hors périmètre communautaire. |
| **BentoML OSS / Bento Inference Platform** | Forum communautaire, GitHub et Discord ; le site indique que BentoML fait désormais partie de Modular ; formulaire officiel pour demandes relatives à la plateforme (SRC-094). | L’aperçu de la page officielle de prix affiche Starter avec email + Slack communautaire, Scale avec canal Slack dédié et réponse plus rapide, Enterprise avec 24/7, SLA prioritaires et ingénieurs dédiés. | La page de prix n’a pas rendu son contenu en consultation directe ; ces tiers sont un indice fournisseur à revalider, non un devis/contrat. Le support commercial concerne l’offre plateforme, pas la licence OSS elle-même. |
| **FastAPI OSS** | Questions via GitHub Discussions ; Discord destiné aux échanges généraux ; releases à surveiller (SRC-095). | FastAPI Cloud est un service distinct et finance/sponsorise le projet ; pas de SLA d’assistance OSS établi par la page d’aide. | Ni FastAPI Cloud ni une offre payante n’est sélectionnée ; pour le framework seul, soutien communautaire sans engagement professionnel identifié. |

Aucune garantie de compatibilité à long terme ou période d’assistance (LTS/EOL) n’a été établie pour l’instantané de versions. **Aginity Workbench** n’est plus disponible au téléchargement/licence ; les pages consultées ne fixent pas de maintien/SLA d’une installation legacy. **Ne pas présumer de support sur une version locale** : demander la version et une confirmation officielle seulement si son usage devient pertinent (SRC-090).

Les licences ci-dessus sont celles des dépôts principaux consultés ; elles ne couvrent pas nécessairement toutes les dépendances, images, modèles ou données. La veille de licences et vulnérabilités complètes est réservée à R10.

## 5. Comparaison des approches build / buy / hybrid

| Approche | Coût opérationnel relatif pour le cas R3 | Faisabilité / risques | Position R4 |
|---|---|---|---|
| **Build** — créer tracking, registre et promotion soi-même | Licence faible/nulle, mais coût d’ingénierie, tests, documentation, sécurité, sauvegarde et maintenance **élevé**. | Flexible, mais recrée des fonctions standards ; qualité et gouvernance difficiles à démontrer en temps de stage ; risque d’architecture non maintenue. | À écarter pour la première démo sauf besoin distinct documenté. |
| **Buy/managed** — adopter une plateforme commerciale hébergée | Administration infra parfois réduite ; coût d’abonnement/usage, support, intégration et sortie potentiellement **moyen/élevé et inconnu**. | Peut réduire le temps d’installation ; mais transfert, localisation, contrat, SSO, dépendance, export et prix sont inconnus. | Ne pas shortlister un fournisseur avant clarification interne/contractuelle. |
| **Hybrid léger** — runner Python simple + MLflow OSS ; serving ajouté seulement si R7 l’exige | Licence outil faible/nulle ; charge d’exploitation **faible à modérée** pour démonstration locale, puis dépend du choix backend/stockage/cible. | Couverture des métriques/provenance et registre sans construire toute la plateforme ; oblige néanmoins à configurer/persister/sécuriser MLflow et à expliciter les gates manuelles. | **Recommandé comme architecture candidate** ; à valider et affiner en R5/R6/R7. Aucun outil choisi. |
| **Hybrid Kubernetes** — KFP + tracking/registry + serving | Licence OSS, mais cluster/containers/observabilité/administration : charge **élevée** pour une seule démonstration. | Pertinent pour workflows nombreux, distribués, équipes/infra capables ; coûts fixes et disponibilité de compétence inconnus. | À différer à V2 si la complexité opérationnelle devient démontrée. |

Aucun coût en dollars, franc CFA, durée ou dimensionnement n’est estimé : budget, région, durée de service, fréquence des runs, matériel et opérateurs sont inconnus. « Open source/gratuit » ne signifie pas coût total nul.

## 6. Recommandation R4-F (conditionnelle, non encore approuvée)

1. **Shortlist principale pour le prototype documentaire :** runner de workflow simple et versionné + MLflow OSS pour tracking/registry, avec promotion humaine explicite et statut de run ; stockage local contrôlé au départ seulement si les contraintes de R5/R11 le permettent.
2. **Fallback le plus léger :** simulation locale sur fixtures/artefacts synthétiques, sans prétendre fournir un service MLOps durable ; C0 reste le repli de données R3.
3. **KFP :** ne pas l’introduire au MVP ; le réexaminer uniquement si le besoin s’étend à plusieurs pipelines, à l’orchestration distribuée ou à un cluster réellement disponible et autorisé.
4. **Serving :** ne pas choisir en R4. En R7, comparer MLflow local serving, BentoML et FastAPI selon contrat d’API, modèle, cible, sécurité et rollback réellement autorisés.
5. **Managed/cloud :** pas de fournisseur en shortlist de décision tant que région, politique interne, budget, contrats et transferts ne sont pas confirmés.
6. **Aginity/Kaggle :** exclure de la shortlist MLOps, selon `OUTILS_KAGGLE_AGINITY.md`.

Cette recommandation décrit une **shortlist à faire valider**, pas une architecture approuvée, une décision d’achat ou une mise en œuvre. Le directeur peut imposer une contrainte technique documentée ; elle n’est pas connue aujourd’hui.

## 7. Limites et gates

- Les releases et pages « latest » sont des instantanés du 26-10-2026 ; revalider versions, licences, advisory et support avant usage (R10).
- Aucun dépôt complet, SBOM, CVE, dépendance transitive, image, benchmark ou configuration n’a été audité.
- Aucune machine, identité, réseau, stockage, cluster, dépôt ou compte interne n’a été vérifié.
- Aucun prix fournisseur/cluster, devis, DPA ou SLA pour EM Consulting n’a été obtenu.
- R4 ne sélectionne ni n’autorise C1, un endpoint, un stockage cloud, un registre ou une stack ; les gates R5/R6/R7 restent distincts.

## 8. Sources R4 principales

`SRC-028`–`SRC-043` (recherches précédentes, releases/licences/architecture) ; `SRC-081`–`SRC-088` (reconsultation R4) ; `SRC-089`–`SRC-091` (Kaggle/Aginity/Coginiti) ; `SRC-092`–`SRC-095` (canaux de support publiés) ; exigences R3 dans `CHOIX_CAS_USAGE_DEMO.md` et `OBJECTIFS_ET_KPI.md`.
