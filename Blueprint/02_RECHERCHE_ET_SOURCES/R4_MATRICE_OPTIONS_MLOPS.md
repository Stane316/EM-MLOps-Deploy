# Matrice des options MLOps — EM MLOps Deploy

**Phase :** R4 — Paysage MLOps et comparaison d’approches/outils  
**Date :** 26 octobre 2026  
**Statut :** recommandation conditionnelle de phase R4 ; **aucune stack/option n’est adoptée ou installée.**  
**Cas de référence :** R3 recommande C1/UCI pour étude ultérieure, C0 synthétique comme repli, une tâche de classification et une revue humaine. Le dataset reste non autorisé/non audité.

## 1. Critères R4-A tirés des objectifs R3

| Catégorie | Exigence / préférence | Nature |
|---|---|---|
| **Éliminatoire** | Relier un run, les références de données, le code/configuration, métriques et artefact/version ; conserver des états explicites. | Nécessaire à la preuve R3 de traçabilité ; le schéma détaillé reste à préciser en R5/R6. |
| **Éliminatoire** | Ne pas assimiler un alias/tag ou un statut à une approbation humaine réelle ; conserver un gate clair avant promotion. | Contrôle de gouvernance requis ; aucune option ne reçoit automatiquement l’autorité du propriétaire. |
| **Éliminatoire** | Ne pas exiger d’emblée multi-tenant, données/client réelles, endpoint public, réentraînement automatique ou service cloud. | Éléments hors périmètre R3 validé ; à ajouter uniquement après besoin démontré. |
| **Préféré** | Workflow compréhensible, reproductible et raisonnable pour une seule tâche, un modèle et un utilisateur interne hypothétique. | Alignement à la démonstration, sans confirmer l’existence d’un utilisateur interne réel. |
| **Préféré** | Installation/ops limitées, portabilité et possibilité de séparer tracking/registry du serving. | Préférence de conception ; machine et hébergement restent inconnus. |
| **À valider avant choix** | Auth/RBAC, base persistante, stockage d’artefacts, sauvegarde, région, service, coût, support, licences complètes et compétences. | Faits internes/contrats/techniques absents ; pas inférables d’une doc publique. |

## 2. Matrice build / buy / hybrid

Échelle qualitative des coûts : **Faible / Moyen / Élevé / Inconnu**, relativement au cas R3. Ce ne sont ni des mesures ni des devis.

| Approche | Couverture fonctionnelle du cycle | Coût opérationnel relatif | Risque / adéquation au cas R3 | Position R4 |
|---|---|---|---|---|
| **A. Build complet** — plateforme maison | Tracking, orchestration, registry, serving et gate à développer/intégrer explicitement. | **Élevé** en ingénierie, tests, support, sécurité, backup et maintenance ; pas de redevance éditeur ne signifie pas TCO nul. | Liberté, mais recrée des capacités standards et augmente dette/risque qualité sans capacité d’exploitation confirmée. | **Non recommandé pour le MVP**, sauf exigence documentée non couverte. |
| **B. Buy/managed** — service MLOps hébergé | Tracking/registry/orchestration/serving peuvent être intégrés, mais varient selon fournisseur/édition ; approbation métier reste à définir. | Infra parfois réduite ; abonnement, usage, support, intégration et sortie **inconnus**. | Transfert, région, DPA, sous-traitants, SSO, verrouillage, export et autorisation non examinés. | **Aucun fournisseur retenu** ; reprendre seulement après due diligence et confirmation du besoin. |
| **C. Hybrid léger (recommandé à l’étude)** — runner Python simple + MLflow OSS | MLflow pour tracking et registry ; script simple pour un workflow ; approbation humaine explicite ; serving laissé à R7. | **Faible à moyen** pour une démo locale ; backend SQL obligatoire pour registry, artefacts, sauvegarde, identité et opérations ajoutent du coût. | Couvre le besoin minimal sans orchestrateur distribué ; persistance, contrôle d’accès et propriétaire restent à confirmer. | **Option recommandée pour shortlist R5/R6, non adoptée.** |
| **D. Hybrid orchestré** — KFP + MLflow | KFP pour DAG conteneurisé/orchestration ; MLflow séparé pour tracking/registry ; serving et approbation à traiter séparément. | **Élevé** si aucun cluster disponible : Kubernetes, backend, stockage, mise à jour et administration. | Pertinent pour plusieurs workflows, parallélisme et composants distribués ; disproportionné pour une tâche/une démo en l’état. | **Option V2 conditionnelle**, pas shortlist MVP. |

### Lecture de couverture

- L’option C n’est pas « plateforme sans opérations » : un registre persistant nécessite un backend SQL, artefacts et sauvegardes (SRC-032–033). L’authentification HTTP/RBAC OSS est documentée, mais son adéquation, configuration et intégration à l’identité entreprise restent à démontrer (SRC-035).
- Un alias/tag (`candidate`, `approved`, etc.) est un attribut de registre, pas une approbation du directeur ; le gate humain est une règle de processus et de preuve.
- L’option B peut fournir plus d’intégrations, mais aucun fournisseur précis, niveau de service ou droit n’a été évalué. « Managé » ne résout pas la due diligence.
- Les options A à D ne changent pas le gate données : aucune n’autorise C1, un compte, un accès interne ou un transfert externe.

## 3. Couverture par composant (ne pas comparer les couches comme équivalentes)

| Composant | Tracking des expériences | Pipeline/orchestration | Registry / lineage | Packaging / API | Ce qu’il apporte au cas R3 | Ce qu’il ne résout pas seul |
|---|---|---|---|---|---|---|
| **MLflow OSS** | Oui, cœur du Tracking. | Peut enregistrer runs ; pas équivalent à un orchestrateur distribué de production. | Oui, registry OSS/versioning/lineage/aliases/tags ; backend SQL requis (SRC-033), authentification HTTP/RBAC OSS configurable (SRC-035), intégration SSO/gouvernance entreprise à vérifier. | Model serving/local deployment documenté. | Candidat le plus direct pour présenter un modèle/run et ses preuves. | Approbation réelle, SSO/RBAC selon déploiement, opérations, coûts, sécurité, autorisation data. |
| **Kubeflow Pipelines** | Suit les runs et artefacts de pipeline via backend; ne remplace pas nécessairement un model registry/experiment tracker. | Oui, DAG de composants conteneurisés sur backend KFP/Kubernetes. | Ne pas le traiter seul comme registre gouverné des versions métier ; comparaison à compléter selon integration. | Pas son rôle de serving général. | Valeur si workflows réutilisables, distribués, parallélisés et plateforme K8s disponibles. | Nécessité du cluster, exploitation, identité, contrat du serving, données autorisées. |
| **BentoML** | Pas son rôle principal. | Pas orchestrateur de training lifecycle. | Gestion/packaging de modèles Bento, mais pas substitut au tracking/registry d’expériences. | Oui, services et endpoints HTTP, packaging et options de déploiement. | Option de service si R7 exige une API de modèle empaquetée. | Provenance/training registry, approbation, IAM global, exposition autorisée et exploitation. |
| **FastAPI** | Non. | Non. | Non. | Oui, API personnalisable, validation de schéma et packaging en conteneur. | Option minimale pour un contrat d’API custom après besoin R7 confirmé. | Packaging de modèle, registre, versionnage, monitoring, contrôles d’accès et workflow MLOps. |
| **Aginity/Coginiti Data Workbench** | Non pour l’entraînement MLOps. | Orchestration d’analytique/data annoncée, pas preuve d’orchestration de modèles du cas. | Catalogues/lineage d’analytics annoncés, pas model registry ML vérifié. | IDE/data development, pas modèle serving du cas. | Répond à des usages SQL/data development si une utilisation locale est confirmée. | Plateforme MLOps de cycle de modèle ; Aginity Workbench n’est plus disponible à la vente/téléchargement. |
| **Kaggle** | Notebooks/compétitions peuvent enregistrer un travail de data science ; conditions de Service distinctes. | Non substitut à une plateforme MLOps d’entreprise. | Pas un model registry de gouvernance projet approuvé. | Notebooks cloud, pas une cible de serving contrôlé approuvée. | Environnement d’apprentissage personnel sous ses conditions. | Usage au bénéfice d’un tiers interdit par les Terms consultées sans permission applicable ; confidentialité/transferts restent à examiner. |

## 4. Coût et faisabilité (sans chiffres fabriqués)

| Poste de coût | Build | MLflow OSS + script | KFP + MLflow | Managed platform | État EM MLOps |
|---|---|---|---|---|---|
| Licence outil | Peut être faible si OSS/maison, mais composants à auditer. | Faible/nulle pour les dépôts principaux Apache-2.0. | Faible/nulle pour les dépôts principaux Apache-2.0. | Prix par siège/usage/compute probable, mais offre non sélectionnée. | Budget et conditions inconnus. |
| Calcul/stockage | Dépend du design. | Besoin d’un stockage de runs/artefacts, puis d’un backend persistant si requis. | Cluster, images, volumes, stockage d’artefacts et services de contrôle. | Fourni/facturé par le fournisseur et par usage. | Machine, stockage, fréquence et durée inconnus. |
| Travail d’installation/ops | **Élevé** — construire, corriger et maintenir. | **Modéré** — configurer backend, persistance, secrets, sauvegarde et mises à jour. | **Élevé** — Kubernetes/backend, réseau, monitoring, versions. | **Faible à modéré** côté infrastructure, mais contrat, intégration, gouvernance et sortie restent. | Compétences/temps/opérateur inconnus. |
| Sécurité et conformité | Toute la surface à concevoir. | Il faut revoir réseau, base, objets, identités, logs et backups. | Surface plus large : cluster, composants, images, secrets et accès. | Due diligence, région, accès support, DPA, sous-traitants et transferts. | Aucune architecture ou région communiquée. |
| Support | À fournir par l’équipe ou prestataire. | Communauté/édition commerciale selon le besoin ; pas de SLA confirmé. | Communauté/distribution/support d’opérateur; pas de SLA confirmé. | Contrat peut inclure support, coût non connu. | Aucun propriétaire/support désigné. |

**Conclusion coût :** hybrid léger est le moins disproportionné pour une démo unique, mais n’est pas “gratuit” au sens TCO. Aucun prix mensuel, coût matériel ou estimation en FCFA/USD n’est justifiable sans durée, région, ressources, devis et exigences d’exploitation.

## 5. Versions, licences, support et maintenance — snapshot du 26-10-2026

| Candidat | Release/licence principale | Support public observé | Maintenance / réserve |
|---|---|---|---|
| **MLflow OSS** | 3.17.2 (21-10-2026), Apache-2.0 (SRC-036, 082) | GitHub Issues/Discussions, Slack, Stack Overflow ; dépannage self-host via docs (SRC-092). Aucun SLA OSS établi. | Release « latest » à revalider ; backend client/serveur, dépendances et sauvegardes à suivre ; audit SBOM/CVE réservé à R10. |
| **Kubeflow Pipelines** | 2.17.3 (22-10-2026), Apache-2.0 (SRC-039, 084) | Communauté Kubeflow best effort, sans engagement formel ; issues, Slack, discussions/réunions. La page liste des fournisseurs de support commercial (SRC-093). | Qualification d’images rapportée par le projet, non audit indépendant ; soutien cluster/réseau dépend du distributeur/opérateur ; aucun supporteur sélectionné. |
| **BentoML OSS / plateforme** | 1.4.40 (23-10-2026), dépôt Apache-2.0 (SRC-086) | OSS : forum/GitHub/Discord ; le site indique que BentoML fait désormais partie de Modular. Page de prix officielle, consultée via aperçu moteur de recherche, affiche Starter email+Slack, Scale Slack dédié/réponse plus rapide, Enterprise 24/7/SLAs prioritaires/ingénierie dédiée (SRC-094). | La page de prix a renvoyé une erreur client en récupération directe ; tiers non vérifiés comme contrat et à revalider. Release signale mise à jour certifi/uv ; audit des dépendances en R10. |
| **FastAPI** | 0.162.0 (23-10-2026), MIT (SRC-043, 088) | GitHub Discussions pour questions, Discord pour chat général, avis de releases (SRC-095). Aucun SLA OSS relevé ; FastAPI Cloud est un service distinct. | Notes de release modifient les champs booléens de formulaire omis ; tester les contrats en R7 si API choisie. |
| **Aginity/Coginiti** | Aginity Workbench retiré du téléchargement/licence ; tarif Coginiti Workbench individuel affiché 189 USD/user/an (SRC-090–091). | Aucun SLA/maintien d’une version legacy d’Aginity établi par les pages consultées ; aucun supporteur/contrat vérifié. | Produit Coginiti orienté IDE/SQL/data, pas MLOps ; demander une confirmation fournisseur seulement si un usage local pertinent est identifié. |

Les licences principales n’établissent pas la licence de l’ensemble des dépendances, modèles, images ou données. Aucun support SLA ou contrat n’a été négocié pour EM Consulting. Les versions et états de support sont des instantanés datés ; **aucune politique LTS/EOL complète n’a été auditée**.

## 6. Recommandation de shortlist et portes décisionnelles R4-F

### Shortlist provisoire

1. **MLflow OSS + runner Python simple + approbation manuelle**, comme option hybride à étudier en R5/R6.
2. **C0 synthétique et simulation locale** comme repli de workflow si la donnée C1 est bloquée.
3. **Serving en R7 uniquement**, avec MLflow local serving/BentoML/FastAPI laissés en comparaison, sans choix maintenant.
4. **KFP conservé pour V2** uniquement si des workflows multiples/distribués, un cluster K8s et les personnes d’exploitation sont confirmés.
5. **Plateforme gérée, achat et Aginity/Coginiti exclus de la sélection MLOps actuelle**, à reconsidérer seulement sur preuve de besoin et revue commerciale/juridique.

### Gates avant que cette recommandation puisse devenir un choix

- Disponibilité d’un backend/stockage persistant, machine et propriétaire de l’exploitation confirmés.
- Revue identité, réseau, secrets, sauvegardes, journalisation, exposition, gestion d’artefacts et accès.
- Vérification des licences transitive, version exacte, advisory/supply-chain en R10.
- Pour tout service géré : devis, région, données envoyées, support, sous-traitants, sécurité, DPA/conditions et approbation écrite.
- Pour serving réel : contrat d’entrée/sortie, cible, secrets, healthcheck, rollback et autorisation distincte en R7.
- Validation de la shortlist par le commanditaire/directeur avant exigences techniques finales.

**Décision réservée :** aucun outil n’est adopté ou autorisé par R4. Les versions sont un instantané daté, non une validation de compatibilité ou de sécurité.

## 7. Références

Documentation/versions : SRC-031–043, SRC-081–088. Support : SRC-092–095. Coût/Aginity/Kaggle : SRC-021–024, SRC-089–091. Besoins : R3 (`CHOIX_CAS_USAGE_DEMO.md`, `OBJECTIFS_ET_KPI.md`).
