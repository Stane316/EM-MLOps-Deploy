# État des lieux métier et besoins — EM MLOps Deploy

**Phase :** R1 — Découverte métier, acteurs et inventaire des ressources  
**Date :** 26 octobre 2026  
**Version :** 0.1  
**Statut :** PARTIEL — cadrage documentaire établi ; validation du commanditaire et inventaire interne bloqués  
**Sources principales :** `PROMPT_RECHERCHE_EM_MLOPS_DEPLOY.md`, `BLUEPRINT_EM_MLOPS_DEPLOY.md`, pages publiques listées dans `../01-pilotage/REGISTRE_SOURCES.md`.

---

## 1. Résumé

Les éléments actuellement disponibles établissent un objectif général : étudier une plateforme **EM MLOps Deploy** qui aide EM Consulting Benin à industrialiser le cycle de vie de modèles d’IA appliqués à la cybersécurité. L’intention comprend la traçabilité, la fiabilité, la réduction du délai de mise à disposition de capacités d’IA et la gouvernance.

Le besoin métier concret, le processus actuel, les utilisateurs réels, les outils déjà en place et les critères de succès n’ont pas encore été confirmés par le directeur ou un référent technique. Les problèmes de fragmentation, de traçabilité ou de retour arrière décrits dans le blueprint sont des risques génériques, pas des incidents établis chez EM Consulting.

**Conclusion R1 à ce stade :** le besoin est suffisamment décrit pour guider la recherche, mais insuffisamment validé pour transformer les propositions en exigences. Les inconnues sont consignées dans `INVENTAIRE_RESSOURCES.md` et `QUESTIONS_DIRECTEUR.md`.

---

## 2. Besoin exprimé et distinction des niveaux de preuve

### INFORMATION FOURNIE

- Le projet est un stage réalisé pour EM Consulting Benin.
- La priorité annoncée est d’industrialiser le cycle de vie des modèles.
- Les objectifs secondaires incluent une mise à disposition plus rapide des capacités d’IA et une meilleure prise en compte de la gouvernance IA.
- La plateforme est orientée vers des modèles de cybersécurité ; les cas d’usage envisagés sont anomalies, phishing et classification d’alertes.
- La démonstration à préparer doit comprendre un cycle simulé et un déploiement réel contrôlé.
- Un entraînement de modèle doit être étudié/démontré dans le parcours de compétences et de démonstration.
- Un sous-domaine de l’entreprise est envisagé, mais aucun environnement ni nom n’est communiqué.

### OBSERVATION PUBLIQUE (26-10-2026)

Les pages publiques consultées présentent l’entreprise dans les domaines du conseil, de la formation, de la transformation numérique et de la cybersécurité. La page « Cybersécurité & Recherche » publie notamment des initiatives associées à l’IA, dont EM-CYBERSENTINEL AI et EM-DEVPILOT AI. Ces pages renseignent le contexte public, mais pas les besoins internes, l’état opérationnel des produits ni une intégration technique.

### HYPOTHÈSE / PROPOSITION DU BLUEPRINT

Un plan de contrôle central pourrait relier modèle, version, provenance, évaluations, approbation, déploiement, métriques et opérations humaines. Les profils d’administrateur, d’ingénieur MLOps, d’approbateur sécurité et d’opérateur sont des rôles candidats, non confirmés.

### INCONNU / NON VÉRIFIÉ

Le processus actuel, les frictions constatées, les coûts actuels, les utilisateurs réellement concernés, le propriétaire métier, le niveau d’automatisation, l’audience interne/externe et la valeur mesurable ne sont pas documentés.

---

## 3. Formulation provisoire du besoin

> **Proposition à valider :** disposer d’un moyen sécurisé et traçable pour préparer, évaluer, approuver, promouvoir, observer et retirer des versions de modèles destinés à des tâches de cybersécurité, en montrant clairement ce qui a été exécuté, simulé ou reste à faire.

Cette proposition ne présume pas que l’outil entraînera les modèles, qu’il servira les prédictions, qu’il remplacera un registre existant ou qu’il intégrera d’autres produits de l’entreprise. Ces frontières restent à arbitrer.

### Objectifs provisoires à convertir en résultats mesurables

| Objectif fourni | Mesure possible à discuter — non validée |
|---|---|
| Industrialiser le cycle de vie | Part des étapes documentées, reproductibles et avec propriétaire ; nombre de transferts manuels observés |
| Améliorer la traçabilité | Capacité à relier une version à son artefact, sa provenance, ses évaluations, son approbation et son déploiement |
| Réduire le délai de mise à disposition | Mesure comparative d’un processus de référence et du workflow cible, si une baseline fiable existe |
| Renforcer la gouvernance | Complétude des fiches, approbations, risques, preuves et procédures de retrait |
| Démontrer un déploiement contrôlé | Test fonctionnel post-déploiement, traces d’audit, procédure de rollback et autorisation de la cible |

Les valeurs numériques et seuils sont **non définis**. Ils ne seront pas inventés ; ils doivent venir du commanditaire ou être formulés comme cibles proposées à faire approuver.

---

## 4. Périmètre métier provisoire

### À étudier

- Enregistrement d’un modèle et d’une version, avec métadonnées et provenance.
- Association de résultats d’évaluation et de contrôles.
- Règles de promotion et rôle d’approbation.
- Workflow de déploiement réel contrôlé, scénario simulé séparé et retrait/rollback.
- Observabilité technique et qualité prédictive lorsque les labels le permettent.
- Audit, droits d’accès, confidentialité et gouvernance.
- Entraînement d’un modèle de démonstration à faible coût, si les données et ressources sont autorisées.

### Non confirmé / à ne pas présenter comme acquis

- Entraînement intégré dans le produit.
- Serving du modèle au sein de la plateforme.
- Utilisation par des clients ou isolation multi-tenant.
- Intégration à EM-CYBERSENTINEL AI, EM-DEVPILOT AI, un SIEM, un cloud ou un registre existant.
- Surveillance 24/7, auto-remédiation, Kubernetes, multi-cloud ou prise en charge universelle des modèles.
- Utilisation du sous-domaine de production pour la démonstration.

---

## 5. Parties prenantes et utilisateurs

| Acteur | Qualification | Besoin / rôle à confirmer |
|---|---|---|
| Directeur / commanditaire | INFORMATION FOURNIE comme décideur du projet | Valider problème, priorité, périmètre, ressources, critères, risques et cahier des charges |
| Stagiaire | INFORMATION FOURNIE | Réaliser recherche, montée en compétences et démonstration sous supervision |
| Référent IT / infrastructure | HYPOTHÈSE | Décrire hébergement, domaine, identité, réseau, sauvegarde et exploitation |
| Référent données / ML | HYPOTHÈSE | Inventorier données, modèles, labels, scripts et contraintes |
| Ingénieur MLOps / IA | Profil de rôle proposé par le blueprint | Enregistrer, évaluer et suivre les versions ; existence et responsabilité à vérifier |
| Approbateur sécurité | Profil proposé par le blueprint | Examiner preuves et autoriser certaines promotions ; identité à confirmer |
| Opérateur / analyste | Profil proposé par le blueprint | Surveiller les états, traiter alertes, diagnostiquer et demander un rollback |
| Client externe | Possibilité mentionnée dans le prompt, non confirmée | Hors périmètre présumé du MVP tant que le directeur ne l’a pas inclus |

Aucun entretien avec le directeur ou un référent interne n’a été réalisé dans cette phase documentaire. Les rôles ci-dessus ne sont donc pas des utilisateurs validés.

---

## 6. Parcours métier de référence à valider

1. Un utilisateur autorisé crée une fiche de modèle et enregistre une version.
2. Le système relie l’artefact à sa provenance et à son empreinte.
3. Les résultats d’entraînement/évaluation sont consignés avec leurs données et leur configuration.
4. Les vérifications obligatoires et limites sont présentées sans masquer les contrôles non exécutés.
5. Un rôle habilité approuve ou refuse la promotion.
6. Une étape peut être simulée ; le déploiement réel de démonstration se fait uniquement vers une cible contrôlée et explicitement autorisée.
7. Les métriques techniques et signaux de qualité disponibles sont observés.
8. Un opérateur peut consulter une alerte, documenter la réponse, retirer le modèle ou appliquer un rollback prévu.
9. Les actions et décisions restent auditables.

Ce parcours reprend le blueprint et le prompt maître ; il est conceptuel, non validé et n’implique pas que tous les composants appartiendront à un seul produit.

---

## 7. Contraintes et limites constatées en R1

- Aucune donnée interne, aucun secret et aucun dépôt privé n’a été demandé ou consulté.
- Aucun environnement, compte, endpoint, DNS ou système d’EM Consulting n’a été testé.
- Les pages marketing publiques ne constituent pas une preuve technique d’intégration.
- Aucun lien ou compte GitHub officiel d’EM Consulting Benin n’a pu être confirmé par les pages consultées et les recherches ciblées ; cela ne prouve pas qu’un dépôt n’existe pas.
- À la rédaction initiale R1 (26-10-2026), aucun modèle, dataset, stack, budget, calendrier ou critère de recette n’était fourni dans les documents de projet. Depuis, un CSV UCI public a été autorisé séparément pour R5 et un run exploratoire assistant-side `RAW_CODE_ONLY` a réussi (DEC-029/040, SRC-117); cela ne démontre ni actif/modèle interne, ni ressource EM, ni approbation ou besoin métier validé.
- « Aginity » n’est pas identifié ; le plan prévoit de demander le produit exact et de l’examiner en R4.
- Aucun choix d’architecture, de modèle ou de fournisseur n’est fait.

---

## 8. Résultat des critères d’acceptation R1

| Critère de sortie R1 | Statut | Motif / preuve |
|---|---|---|
| Besoin initial résumé sans le présenter comme un problème interne vérifié | SATISFAIT | Besoin relié au prompt maître ; problèmes génériques séparés |
| Utilisateurs et rôles classés comme confirmés ou hypothétiques | SATISFAIT | Tableau de la section 5 |
| Ressources inventoriées avec statut explicite | SATISFAIT PARTIELLEMENT | Inventaire créé ; la plupart des entrées restent INCONNU / NON COMMUNIQUÉ |
| Pages publiques vérifiées comme contexte seulement | SATISFAIT | Quatre pages déjà consultées le 26-10-2026 ; limites consignées au registre sources |
| Dépôt GitHub officiel identifié ou absence de résultat explicitement nuancée | SATISFAIT PARTIELLEMENT | Recherche de découverte exécutée, aucun lien d’affiliation vérifiable ; aucun dépôt audité |
| Processus et exigences métier validés par le directeur/référent | BLOQUÉ | Aucun entretien ni document interne reçu |
| Questions de découverte préparées pour le commanditaire | SATISFAIT | Voir `QUESTIONS_DIRECTEUR.md` |
| Aucune technologie/ressource supposée disponible | SATISFAIT | Les inconnues restent marquées comme telles |

**Statut global R1 : PARTIEL — BLOQUÉ POUR VALIDATION DU COMMANDITAIRE.** Les inconnues peuvent servir de contraintes explicites pour les phases documentaires suivantes, mais elles empêchent de valider les exigences et la cible de déploiement.

---

## 9. Étapes suivantes liées à R1

La validation interne de R1 nécessite toujours les faits ou décisions du directeur/référent sur les questions de catégorie C ; ils peuvent rester `BLOCKED` pour la recherche documentaire conditionnelle. La consolidation pré-R2 est préservée dans `../99_ARCHIVE/PHASE_A_CONFIRMER_CONSOLIDATION_PRE_R2.md`; la fiche de phase R2 courante est dans `../14_RAPPORTS_ET_TRANSITIONS/R2_PREPARATION_PHASE.md`. À la date du présent addendum, R2 n’était pas commencée et attendait une autorisation explicite de l’utilisateur. R2 n’est pas commencée et attend une autorisation explicite de l’utilisateur.

---

## 10. Addendum — résultats de la consolidation pré-R2 (26 octobre 2026)

La recherche publique apporte du contexte et des recommandations, mais ne change pas le statut des faits internes : le cas d’usage, l’utilisateur prioritaire, le périmètre de l’entraînement, les données internes, les outils réellement utilisés, les rôles, le budget, l’échéance, les critères de recette et la cible de déploiement restent non confirmés.

**Recommandation de cadrage, non validée :** partir d’un MVP interne mono-organisation qui démontre un entraînement simple et reproductible, le suivi/registre d’une version de modèle, une approbation humaine et un serving séparé dans une cible locale ou de staging explicitement autorisée. Ne pas intégrer de multi-tenant, Kubernetes/Kubeflow, réentraînement automatique ou données client sans besoin démontré. UCI Phishing Websites (2015) est un candidat à considérer pour un workflow sur caractéristiques pré-calculées ; PhiUSIIL (2024) demanderait une vérification indépendante des variables et d’un signal communautaire de fuite. Aucun outil, dataset ou environnement n’est sélectionné.

Les informations publiques de formation, contact et catalogue matériel ne démontrent aucune ressource interne. La page publique de contact expose des champs personnels, mais aucune soumission ni vérification du traitement backend n’a été faite. Les documents légaux béninois/APDP ont été repérés à titre préliminaire ; l’analyse juridique complète et l’applicabilité restent pour R2.

Le dossier détaillé et les sources `SRC-011` à `SRC-045` sont référencés dans `../03-recherche-gouvernance/CONSOLIDATION_PRE_R2.md` et `../01-pilotage/REGISTRE_SOURCES.md`. Le statut R1 demeure **PARTIEL — validation interne non reçue** ; **R2 n’est pas commencée** et attend l’autorisation explicite de l’utilisateur.
