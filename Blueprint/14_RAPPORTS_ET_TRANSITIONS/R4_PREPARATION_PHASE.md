# Fiche de préparation R4 — Paysage MLOps et comparaison d’approches/outils — EM MLOps Deploy

**Statut à la préparation :** R4 n’était pas encore autorisée. **Mise à jour : l’utilisateur a ensuite autorisé R4 le 26 octobre 2026 ; la phase documentaire est clôturée, voir addendum ci-dessous. R5 était alors non autorisée ; elle a depuis été lancée par l’utilisateur sous DEC-026, mais demeure bloquée pour toute exécution réelle sans gates séparés.**  
**Préparée après :** clôture documentaire R3 le 26 octobre 2026.  
**Dépendances :** R1–R3 ; R1 demeure partielle pour confirmation interne, R2 comporte des réserves, R3 recommande C1/UCI avec C0 synthétique comme repli.  
**Autorité :** l’utilisateur a autorisé R4 documentairement ; cela ne vaut pas adoption d’une stack, installation d’outils, accès interne ou production de code.

## 1. Intitulé, objectif et raison d’être

- **Titre exact du plan :** R4 — **Paysage MLOps et comparaison d’approches/outils**.
- **Objectif :** comparer une shortlist restreinte d’approches crédibles pour soutenir le cas R3 (pipeline démonstratif C1, repli C0), en tenant compte des besoins, données, rôles, ressources, sécurité, coût total d’exploitation, licences, intégration et maintenance.
- **Raison d’être :** prévenir deux échecs opposés : construire des composants déjà disponibles sans justification, ou choisir une plateforme complexe, un fournisseur ou une architecture avant que les contraintes internes soient connues.
- **Sortie attendue par le plan directeur :** une comparaison de voies de réalisation et d’outils candidats, pas une stack approuvée.

## 2. Résultats R3 à reprendre — sans les transformer en faits internes

| R3 | Conséquence pour R4 | Limite |
|---|---|---|
| Cas candidat C1/UCI, repli C0 synthétique ; approche hybride recommandée | Comparer les outils au besoin de versionner un run, tracer le dataset/code/configuration, enregistrer des métriques, conserver un artefact et présenter une revue/promotion contrôlée. | Le dataset n’est pas téléchargé/audité/autorisé ; R4 ne peut ni l’installer ni l’entraîner. |
| Une organisation, une tâche, humain dans la boucle | Évaluer d’abord une forme monolithique/modulaire ou un workflow local simple avant multi-tenant/Kubernetes/cloud. | « Interne » est le périmètre du démonstrateur recommandé, non preuve d’une audience ou d’une infrastructure interne. |
| KPI modèle et plateforme séparés | Exiger que les options exposent des métadonnées, états et preuves utiles aux KPI R3 sans confondre avec la performance du modèle. | Aucun seuil métier, SLA ou intégration n’est confirmé. |
| Cible réelle contrôlée prévue dans le programme | Comparer les capacités conceptuelles de serving/promotion/rollback, mais marquer la cible en `INCONNU / BLOCKED`. | R4 n’autorise ni endpoint, ni domaine, ni service, ni déploiement. |

## 3. Périmètre de recherche prévu (si R4 est autorisée)

1. **Approches :** construire un petit outil spécifique, intégrer une plateforme MLOps existante, ou adopter un hybride (outil existant + orchestration/UX minimale propre).
2. **Fonctions à comparer :** tracking d’expériences, métadonnées/provenance, registre/états et approbation, packaging/serving, déploiement/rollback, observabilité et gouvernance.
3. **Candidats déjà documentés au niveau public :** MLflow, Kubeflow Pipelines (KFP), BentoML et FastAPI (sources antérieures SRC-028–043). Réévaluer uniquement les fonctions nécessaires au cas R3 ; ne pas refaire un audit de dépendances/vulnérabilités complet, réservé à R10.
4. **Questions héritées :** produit exact « Aginity » et usage local (Q-012) ; restrictions d’usage Kaggle déjà documentées (Q-016) ; ne pas confondre notebooks/datasets avec une plateforme MLOps complète.
5. **Critères d’élimination :** incapacité à couvrir les fonctions minimales, licence/conditions inadéquates, prérequis d’infrastructure disproportionnés, gestion des métadonnées insuffisante ou absence de preuves publiques pertinentes.
6. **Critères de comparaison :** adéquation au workflow R3, effort d’intégration, coût et charge d’exploitation, courbe d’apprentissage, portabilité, licences, maintenance, sécurité documentée, service local, traçabilité et limites connues.

**Exclusions :** choix définitif de stack ou d’architecture, achat, création de compte, installation, exécution de code, benchmark, accès aux dépôts/systèmes privés, adoption d’un fournisseur, utilisation de données et déploiement.

## 4. Axes/questions à traiter en R4

- Quels éléments du workflow R3 sont réellement nécessaires à la démonstration, et lesquels peuvent rester simulés ?
- À quel point un outil de tracking/registry existant couvre-t-il provenance, métriques et états du modèle ?
- Une solution intégrée ou un assemblage de composants limiterait-il la complexité pour un prototype mono-organisation ?
- Quel effort de configuration, maintenance, sauvegarde, contrôle d’accès et mise à jour est documenté pour chaque option ?
- Quelles fonctions nécessitent une infrastructure (par exemple Kubernetes, base de données, stockage, service cloud) disproportionnée au besoin du MVP ?
- Quelles licences/conditions et quelle version publique sont pertinentes au moment de l’étude ?
- « Aginity » désigne-t-il encore un produit utilisé localement, ou la question peut-elle être classée non pertinente ? Aucun renseignement privé ne doit être demandé sans besoin.
- Quels coûts peuvent être vérifiés publiquement, lesquels requièrent un devis, et lesquels demeurent inconnus faute de ressources, durée et région ?

## 5. Méthode et sources

- Commencer par les sources existantes et les besoins R3 ; éviter de répéter une recherche récente sans nouvelle question.
- Pour chaque candidat, consulter documentation officielle, licence, releases/prérequis, modèle de déploiement, limites, support et prix si publiés ; dater chaque résultat.
- Maintenir la distinction entre documentation du fournisseur, expérience indépendante, déclaration communautaire et fait interne.
- Chercher des exemples GitHub uniquement dans les dépôts officiels/maintenus pertinents ; lire et décrire les fichiers réellement consultés. Pas de clone ou d’exécution sans autorisation distincte.
- Comparer avec une grille explicite et une justification qualitative ; ne pas fabriquer de score numérique ou de coût total sans données fiables.
- Ne pas utiliser les pages marketing de l’entreprise comme preuve d’intégrations ou de capacités internes.

## 6. Lots de travail suggérés

1. **R4-A — besoin et critères éliminatoires :** tirer des exigences de R3 sans ajouter de fonctionnalités non validées.
2. **R4-B — shortlist build/buy/hybrid :** comparer les approches de réalisation, y compris le coût opérationnel relatif.
3. **R4-C — fonctions d’orchestration, tracking et registre :** vérifier la couverture des exigences de provenance, d’évaluation et de promotion.
4. **R4-D — packaging/serving et étape contrôlée :** comparer les options conceptuelles, en gardant toute cible réelle bloquée.
5. **R4-E — licence, conditions, support et Aginity :** établir les faits documentaires, versions et limites pertinentes.
6. **R4-F — conclusion :** shortlist ou recommandation conditionnelle, décisions réservées et gates pour R5/R6/R7.

## 7. Livrables prévus par le Plan directeur

1. `docs/05-recherche-mlops/ETAT_DE_L_ART_MLOPS.md`
2. `docs/05-recherche-mlops/MATRICE_OPTIONS_MLOPS.md`
3. `docs/05-recherche-mlops/OUTILS_KAGGLE_AGINITY.md`

Ils ne sont pas créés dans cette fiche.

## 8. Décisions autorisées par une éventuelle R4

R4 pourrait recommander une shortlist, éliminer certaines options avec motif, identifier des fonctions indispensables ou proposer une catégorie d’architecture à étudier. Elle ne peut pas autoriser ou conclure à l’adoption d’une stack, d’un service cloud, d’un budget, d’un compte, d’un dataset, d’une licence entreprise ou d’une intégration interne.

## 9. Critères de sortie vérifiables

- Shortlist courte et reliée aux objectifs/KPI de R3, avec alternatives et compromis.
- Pour chaque candidat : fonctions couvertes/non couvertes, sources/versions, licences/conditions consultées, prérequis, limites et incertitudes.
- « Aginity » identifié sur source publique, ou usage local conservé `INCONNU / NON BLOQUANT` si aucune information n’est autorisée/disponible.
- Coûts chiffrés seulement quand tarifs/quantités/durée/région sont vérifiables ; sinon estimation qualitative ou `INCONNU`.
- Aucun outil présenté comme choisi ou compatible avec l’interne sans validation.
- Rapport de phase et fiche R5 remis, puis arrêt en attendant nouvelle autorisation.

## 10. Risques et gates

| Risque/dépendance | Traitement prévu |
|---|---|
| Outil populaire pris pour un besoin | Relier chaque fonction à une exigence de R3 et justifier les exclusions. |
| Surdimensionnement (Kubernetes/KFP, multi-tenant, cloud managé) | Comparer les prérequis/charges face à une démo mono-organisation ; ne pas supposer de ressources. |
| Coût ou licence supposés | Dater les prix/clauses, distinguer prix catalogue/devis et conditions développeur/entreprise ; laisser les inconnues ouvertes. |
| Dépôt non officiel ou code non audité | Sources mainteneur et consultation documentaire seulement ; R10 pour la revue complète. |
| Ressources, architecture ou besoins internes inconnus | Étiqueter les hypothèses et demander confirmation seulement si cela bloque un arbitrage réel. |
| Données ou système réel | Non nécessaires à la comparaison documentaire ; aucun accès/dataset/compte/déploiement sans permission distincte. |

### État d’autorisation

**Photographie à la préparation :** R4 n’était alors pas autorisée. L’utilisateur a ensuite donné un feu vert explicite ; R4 est maintenant clôturée dans `../05-recherche-mlops/BILAN_R4.md`.

## 11. Addendum — résultat et point d’arrêt R4

R4-A à R4-F sont terminés au niveau documentaire. La recommandation de shortlist est un runner simple + MLflow OSS, avec approbation humaine, serving différé à R7 et KFP non retenu pour le MVP sauf besoin ultérieur. **Cette recommandation n’est pas encore validée/adoptée par l’utilisateur ou le directeur.**

Les livrables de phase sont `../05-recherche-mlops/ETAT_DE_L_ART_MLOPS.md`, `MATRICE_OPTIONS_MLOPS.md` et `OUTILS_KAGGLE_AGINITY.md`. **À la clôture R4, R5 n’était pas autorisée ; l’utilisateur l’a depuis autorisée (DEC-026)**. Son état et les gates persistants sont consignés dans `FICHE_PREPARATION_R5.md` et `../04-recherche-ml-et-donnees/BILAN_R5.md`. Aucune installation, compte, achat, donnée, code, expérience ou déploiement n’a eu lieu dans le cadre de R4.
