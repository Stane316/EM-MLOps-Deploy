# Bilan de phase R4 — Paysage MLOps et comparaison d’approches/outils — EM MLOps Deploy

**Date :** 26 octobre 2026  
**Statut :** R4 documentaire réalisée et clôturée avec réserves de validation interne et de faisabilité.  
**Autorisation :** l’utilisateur a autorisé R4 par instruction explicite. Cette autorisation ne vaut pas choix d’outil, installation, achat, accès interne, usage de données, code ou déploiement.  
**Dépendances :** R1 partielle ; R2 clôturée avec réserves ; R3 documentaire réalisée et validée par l’utilisateur au niveau du cadrage, avec approbation métier/directeur et données toujours en attente.

## 1. Objectif de R4 et portée

R4 devait examiner un paysage MLOps restreint puis comparer build/buy/hybrid selon le cas de R3 : une démo d’un cycle MLOps pour un classificateur tabulaire de phishing candidat, repli synthétique, une tâche et approbation humaine. L’objectif était de déterminer ce qui couvre les exigences sans supposer de cluster, budget, comptes, équipe, backend, fournisseur ou capacité d’exploitation.

Les versions, licences, conditions et docs officielles ont été consultées au 26-10-2026 ; la recherche ne constitue pas un audit de sécurité complet, une mesure de coût, un test de compatibilité ou une validation de conformité.

## 2. Lots R4-A à R4-F

| Lot | Résultat | État / réserve |
|---|---|---|
| **R4-A — besoins/critères** | Traduit R3 en critères éliminatoires (provenance, métriques, artefact/version, statuts, gate humain) et préférences de simplicité/portabilité ; exclusions multi-tenant, Kubernetes/cluster non justifié, endpoint public, cloud et réentraînement auto. | **Livré.** Faits internes et exigences non fonctionnelles restent inconnus. |
| **R4-B — build/buy/hybrid** | Comparé réalisation maison, solution gérée, hybrid léger MLflow + runner simple et KFP+MLflow. | **Livré.** TCO/prix, compétences et infrastructure non connus ; comparaison qualitative seulement. |
| **R4-C — orchestration/tracking/registry** | Séparé les rôles de MLflow, KFP et d’un pipeline simple ; analysé tracking/registry, backend, stockage et permissions. | **Livré.** Aucune installation/test ; RBAC, persistance et intégration ne sont pas validés pour l’entreprise. |
| **R4-D — packaging/serving** | Comparé conceptuellement MLflow local serving, BentoML Services et API FastAPI ; cible et déploiement réel laissés à R7. | **Livré.** Aucun choix de serving, endpoint ou cible. |
| **R4-E — licence/conditions/support/Aginity** | Revalidé snapshot de versions/licences, release notes, Kaggle Terms et transition Aginity/Coginiti/prix public. | **Livré.** Conditions changeantes ; pas de due diligence fournisseur, contrat ou revue complète de dépendances. Aginity/Coginiti non retenu comme MLOps. |
| **R4-F — conclusion/gates** | Produit une shortlist conditionnelle, compare coûts relatifs/risques et désigne les validations requises pour R5/R6/R7. | **Livré — recommandation à faire valider.** Aucun outil adopté ni phase suivante autorisée. |

## 3. Résultat comparatif principal

### Recommandation R4 (non encore validée par l’utilisateur/directeur)

**Approche hybrid légère à étudier : runner Python simple et versionné + MLflow OSS pour tracking et registry, avec une approbation humaine explicite.** C’est le meilleur compromis documentaire identifié pour une tâche unique : MLflow offre run tracking/artefacts et versions de modèle ; un runner simple évite d’ajouter une couche d’orchestration distribuée sans besoin établi. Les backends et contrôles de persistance/sécurité doivent être conçus et validés dans les phases suivantes.

- **KFP** est gardé comme option V2 si le besoin évolue vers plusieurs pipelines, composants distribués, parallélisme ou cluster Kubernetes autorisé et maintenu. Il n’est pas recommandé pour le MVP faute de justification d’infrastructure.
- **BentoML ou FastAPI** restent des candidats de packaging/API pour R7, pas pour l’orchestration/tracking/registry. Aucune cible de serving n’est choisie.
- **Build complet** est écarté pour le premier prototype, sauf exigence manquante documentée ; coût d’implémentation, sécurité et maintenance disproportionné.
- **Plateforme gérée** demeure une catégorie à réexaminer seulement si région, contrat, prix, transfert, support et besoin interne sont définis.
- **Kaggle** n’est pas retenu pour l’usage projet au bénéfice d’un tiers sans permission/conditions adaptées ; **Aginity Workbench** est retiré par son éditeur et Coginiti Data Workbench est un outil data/SQL, pas MLOps.

La recommandation est une shortlist à valider, pas une stack choisie. L’utilisateur a autorisé la recherche R4, mais n’a pas encore donné de validation explicite à cette recommandation technique particulière.

## 4. Références et snapshot des versions/licences

- MLflow 3.17.2 publié le 21-10-2026 ; dépôt principal Apache-2.0 (SRC-036, SRC-081–082).
- Kubeflow Pipelines 2.17.3 publié le 22-10-2026 ; projet Apache-2.0. Les notes de qualification d’images sont des affirmations du projet, pas un audit indépendant (SRC-039, SRC-083–084).
- BentoML 1.4.40 publié le 23-10-2026 ; dépôt principal Apache-2.0 ; release mentionne une mise à jour de certifi/uv suite à un incident d’AC (SRC-086).
- FastAPI 0.162.0 publié le 23-10-2026 ; licence MIT déclarée antérieurement (SRC-043, SRC-087–088).
- Kaggle Terms affichées actives au 22-06-2025 ; Aginity Workbench retiré du téléchargement/licence ; Coginiti Data Workbench affiché à 189 USD/user/an individuel et offre entreprise sur devis (SRC-089–091).
- **Support public :** MLflow renvoie vers GitHub/Slack/Stack Overflow ; KFP indique un support communautaire best-effort sans engagement et liste des prestataires commerciaux ; FastAPI renvoie vers GitHub Discussions/Discord. Le site indique que BentoML fait désormais partie de Modular ; il distingue des niveaux de support commercial dans l’aperçu officiel de sa page de prix, mais celle-ci n’a pas rendu son contenu lors de la récupération directe ; ces tiers doivent être revalidés et ne sont ni un devis ni SLA acquis. Aucun supporteur/contrat n’a été identifié pour EM Consulting (SRC-092–095).
- L’état de support/maintien d’une installation héritée d’Aginity Workbench n’est pas établi par les pages consultées ; ne pas le présumer (SRC-090).

Ces éléments sont un instantané au 26-10-2026. Ils ne couvrent pas les dépendances transitives, les CVE applicables, contrats, SLA effectif, coûts de région ou conditions d’usage entreprise. Revalidation R10 avant adoption.

## 5. Coût, faisabilité et risques

- **Coût relatif :** l’open-source réduit les frais de licence principaux, mais pas backend, stockage d’artefacts, cluster, calcul, sauvegarde, administration, support, sécurité ou mise à jour. KFP implique une charge Kubernetes plus lourde que le runner simple. Les plateformes hébergées ont prix/contrats inconnus.
- **Faisabilité :** hybrid MLflow+script est plausible pour un run de démonstration, mais machine, base, stockage, identité, réseau, backup et propriétaire d’exploitation sont inconnus. Aucun benchmark ou test d’installation n’a été exécuté.
- **Risque de couche mal choisie :** confondre API serving (FastAPI/BentoML), tracking/registry (MLflow), orchestration de DAG (KFP), data IDE (Coginiti) et notebooks/competition platform (Kaggle).
- **Risque de sécurité/version :** notes de releases évoluent ; BentoML 1.4.40 inclut une mise à jour de confiance de certificats ; tout choix ultérieur doit être rattaché à versions exactes et revu en R10.
- **Risque contractuel/données :** aucune plateforme hébergée/compte tiers ne peut recevoir données ou artefacts sans gates R2 et autorisation appropriée.
- **Risque économique :** aucun prix total ou délai n’a été inventé ; tarif public Coginiti n’est pas un prix MLOps ni un devis entreprise.

## 6. Livrables R4

1. [R4_ETAT_DE_L_ART_MLOPS.md](../02_RECHERCHE_ET_SOURCES/R4_ETAT_DE_L_ART_MLOPS.md) — paysage, couches fonctionnelles, versions et limites.
2. [R4_MATRICE_OPTIONS_MLOPS.md](../02_RECHERCHE_ET_SOURCES/R4_MATRICE_OPTIONS_MLOPS.md) — critères éliminatoires, matrice build/buy/hybrid et coûts relatifs.
3. [R4_RECHERCHE_KAGGLE_AGINITY.md](../08_INFRASTRUCTURE_ET_COUTS/R4_RECHERCHE_KAGGLE_AGINITY.md) — conditions Kaggle, statut Aginity/Coginiti et prix public limité.
4. [R5_PREPARATION_PHASE.md](R5_PREPARATION_PHASE.md) — fiche de préparation (R5 était alors non autorisée ; l’utilisateur l’a depuis lancée, DEC-026).
5. Registres et index : sources SRC-081–095, décisions DEC-023–025, questions Q-001–027 et risques RSK-033–035 ajoutés ; journal de recherche.

## 7. Critères de sortie R4

| Critère | Résultat |
|---|---|
| Shortlist courte et liée à R3 | **Atteint :** hybrid léger principal à étudier ; KFP V2 ; serving reporté ; managed non retenu. |
| Fonctions couvertes/non couvertes | **Atteint :** tracking, registry, orchestration, serving, Kaggle/Aginity séparés par couche. |
| Version/date/licence/limites des outils candidats | **Atteint au niveau documentaire** pour les pages/releases consultées ; pas de SBOM/audit complet. |
| Coût/effort relatif sans montants inventés | **Atteint qualitativement** ; TCO réel non calculable faute d’inventaire/devis. |
| Aginity identifié ou inconnu | **Recherche publique résolue** : Workbench retiré, successeur Coginiti data/SQL. L’usage local reste inconnu, non bloquant. |
| Aucun outil présenté comme adopté | **Atteint.** Recommandation technique R4 reste à valider. |

## 8. Décisions et point d’arrêt

### Résolus par recherche

- Identité/fonction publique d’Aginity Workbench et de Coginiti Data Workbench ; prix individuel public au moment de la consultation, non assimilable à un coût MLOps.
- Restrictions d’usage Kaggle Services affichées à la date de consultation ; pas de permission d’entreprise obtenue.
- Rôles fonctionnels, versions publiques et licences principales des candidats documentés, dans la portée explicitée par les sources.

### Recommandation du dossier R4 — validation en attente

- Hybrid MLflow OSS + runner simple pour une démo ; approbation humaine explicite ; KFP différé ; serving à choisir seulement en R7 ; aucun fournisseur géré.

### Toujours bloqués/internes

- Machine, base, stockage, budget, délai, opérateur, identité, réseau, dépôt, besoins d’entreprise, SSO, région, contrats, cloud, SLA, conditions d’accès/backup et cible réelle.
- L’approbation du directeur/propriétaire métier de la shortlist, puis l’autorisation de mise en œuvre du cahier des charges.
- Toute donnée C1 : propriétaire/permission/audit en R5 ; toute cible réelle : propriétaire/autorisation distincte en R7.

**Conclusion à la clôture de R4 :** R4 est terminée documentalement avec réserves ; à cette date, R5 n’était pas encore autorisée. L’utilisateur a ensuite autorisé le sprint R5 (DEC-026), comme indiqué dans l’addendum de ce bilan et dans `../04-recherche-ml-et-donnees/BILAN_R5.md`. Cette autorisation n’approuve ni fichier, ni accès, ni code ou exécution ; aucune installation, expérience, achat ou déploiement n’est permis par la clôture R4.


## 9. Contrôle qualité documentaire

- **PASS** — liens Markdown locaux des documents `docs/**/*.md` contrôlés : aucun chemin local cassé détecté. Les liens externes sont des pages citées, pas un test d’accessibilité/permanence.
- **PASS** — structure des tableaux Markdown contrôlée : nombre de colonnes cohérent dans les tableaux examinés.
- **PASS** — séquences des registres contrôlées, sans doublon ni lacune : SRC-001–095, DEC-001–025, Q-001–027, RSK-001–035.
- **PASS à la clôture R4** — étiquettes, recommandations conditionnelles et interdictions vérifiées dans l’index et le bilan ; R5 n’était alors pas autorisée. L’autorisation ultérieure est enregistrée en section 10 / DEC-026.
- **NOT RUN** — build de logiciel, tests, benchmarks, installation, audit de dépendances/SBOM/CVE, validation juridique, vérification d’accessibilité de tous les liens externes et approbation du directeur.

## 10. Addendum post-clôture — autorisation ultérieure de R5

Le point d’arrêt R4 ci-dessus photographie la situation au moment de la remise : R5 n’était alors pas autorisée. L’utilisateur a ensuite explicitement lancé R5 selon les lots R5-A à R5-E (DEC-026). **État rapporté dans l’addendum R4 à sa date de rédaction :** R5-A avançait, R5-B était `BLOCKED`, R5-D/E `NOT RUN`. Cet état est historique et a été actualisé depuis : le CSV exact a été audité, le split seed12000 accepté, puis le run assistant-side raw-code-only autorisé sous DEC-040 et réussi (SRC-117); les métriques attendent la revue utilisateur et le mapping sémantique demeure inconnu. Voir `../04-recherche-ml-et-donnees/BILAN_R5.md`. Aucun run n’a été exécuté par l’assistant sur le PC de l’utilisateur.
