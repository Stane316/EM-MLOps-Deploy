# Analyse stratégique et arbitrages — EM MLOps Deploy

**Version :** 1.0 — note complémentaire à `CAHIER_DES_CHARGES_EM_MLOPS_DEPLOY_V2.docx`  
**Date :** 1er novembre 2026  
**Statut :** analyse et recommandations documentaires; aucune option ou donnée adoptée dans l’organisation  
**Portée :** comparer les décisions importantes, donner leurs raisons et expliciter les limites des recherches publiques. Cette note ne remplace pas le cahier des charges autonome et ne constitue pas une demande au Directeur de choisir les outils ou de fournir les datasets.

---

## 1. Résumé stratégique

### Recommandation principale

1. **Construire un noyau applicatif mince, pas une plateforme MLOps complète sur mesure.** Le besoin est une interface de workflow et de revue adaptée au projet; les tâches standard de tracking doivent être confiées à un outil existant lorsque cela devient utile.
2. **Faire du Web local une interface de premier rang**, complétée par une CLI qui utilise la même couche de services. Le choix V2 tient compte de l’instruction plus récente d’étudier et définir un dashboard; il ne reprend pas mécaniquement l’option R16 de CLI/rapport seuls.
3. **Proposition technique : Django 5.2 LTS pour le dashboard local, SQLite pour les métadonnées de l’application, MLflow pour le tracking d’expériences, stockage d’artefacts sur disque local et runner Python/batch.** ONNX CPU est le candidat d’intégration d’inférence; aucune dépendance n’est installée ou testée. Revalider les patches et la compatibilité à la phase d’implémentation.
4. **Démontrer le fonctionnement de la plateforme avant d’entraîner.** La première preuve est une simulation logicielle réelle sur fixtures synthétiques; la seconde est une inférence offline d’un modèle pré-entraîné exact. Ces preuves sont fonctionnelles et ne démontrent pas la qualité opérationnelle du modèle.
5. **Phishing d’abord; anomalies et alertes ensuite.** L’option publique de phishing la plus exploitable au stade documentaire est PhiUSIIL après audit obligatoire, mais une alerte de fuite potentielle en fait un candidat à examiner, pas un benchmark fiable par défaut. RT-IoT2022 a une incohérence arithmétique dans ses comptages publiés à résoudre avant usage. Pour le triage, l’unité « alerte », « incident » et « file » doit rester distincte.
6. **Pas de cloud, de GPU ou de déploiement d’entreprise par anticipation.** Mesurer d’abord sur le poste réellement disponible; toute cible interne, sous-domaine, intégration, transfert ou dépense est un gate distinct.

### Conclusion de gouvernance

Les arbitrages du Directeur portent sur la réalité et la valeur du besoin, la portée métier, la baseline V2, le GO de la prochaine phase, l’accès éventuel à des données/systèmes internes et toute dépense ou cible d’entreprise. La sélection technique détaillée relève du travail d’expertise du porteur dans les limites approuvées. Aucune fourniture de dataset public par le Directeur n’est requise.

---

## 2. Évolution de la proposition par rapport aux documents existants

Les documents R3–R7, R15 et R16 restent les sources de contexte et de traçabilité; la synthèse suivante expose la manière dont V2 les réconcilie.

| Sujet | Orientation antérieure | Arbitrage V2 et raison |
|---|---|---|
| Interface | R16 recommandait CLI locale + rapport comme choix par défaut, une UI seulement si les reviewers la justifiaient. | Le besoin a depuis explicitement demandé une interface Web/dashboard définie et une CLI complémentaire. V2 inclut donc une vraie tranche Web locale; elle ne devient pas un service d’entreprise ni un sous-domaine. |
| Cas ML | R3 retenait phishing comme premier cas documentaire, le jeu UCI 327 comme candidat à auditer et les anomalies/alertes comme cas différés. | Phishing reste le premier vertical. Les recherches publiques de novembre ajoutent un modèle pré-entraîné ONNX candidat, un dataset à labels explicites pour l’évaluation future et des candidats séparés pour les anomalies et le triage. Le CSV R5 n’est ni rouvert ni réinterprété. |
| Simulation | R16 proposait une voie batch/CLI; simulation seule n’équivalait pas à une démo réelle. | V2 définit une simulation logicielle réellement exécutée et contrôlable, d’abord sur données synthétiques. Une inférence réelle d’un modèle pré-entraîné est ensuite un smoke test logiciel distinct, sans revendication de performance. |
| Stack | R4/R6 recommandaient MLflow comme shortlist sous réserve; R16 conservait le manifeste-first pour un workflow étroit. | V2 associe une application de workflow locale (Django) à MLflow pour les runs techniques, tout en gardant les décisions métier dans l’app. Le manifeste/source reste indispensable. DVC et les stores distants sont différés. |
| Portée métier | R3 et R16 ne confirmaient pas l’existence d’un processus, d’un utilisateur ou d’une valeur interne mesurée. | Cette incertitude est conservée; V2 recommande une direction produit sans prétendre qu’un problème opérationnel interne a déjà été démontré. |
| Déploiement | R7 comparait MLflow serving, FastAPI, BentoML et KServe conditionnellement; aucune infrastructure/cible n’était confirmée. | Pas de serving en ligne dans le MVP. Le chemin futur reste conditionnel à un besoin synchrone, à une cible, à des owners et à une autorisation. |

Les scores qualitatifs publiés dans R16 sont conservés comme historique, non recalculés ici : la portée a changé, les poids n’ont pas été validés et aucune mesure utilisateur n’existe. Les conclusions V2 ci-dessous sont des recommandations qualitatives, pas des benchmarks ou des décisions approuvées.

---

## 3. Comparaison des approches de construction

| Approche | Avantages | Limites dans le contexte connu | Position V2 |
|---|---|---|---|
| **Construire toute la plateforme** | Contrôle complet des états, écrans, modèles de données et commandes; peut coller au vocabulaire du projet. | Recrée tracking, lineage, artefacts, versions, ACL, journaux, mises à niveau, sauvegardes et maintenance. Risque de dette et de sécurité élevé pour une seule tranche; équipe d’exploitation non confirmée. | **Non recommandé.** Construire seulement le domaine et les écrans différenciants; ne pas réécrire le tracking. |
| **Acheter / adopter une plateforme managée** | Peut réduire l’exploitation de certains composants; fonctions intégrées variables selon le fournisseur. | Fournisseur, région, contrat, prix, transferts, accès support, politique de sortie et données ne sont pas établis. L’avantage managé n’élimine pas la gouvernance. | **Différé.** Réexaminer si une exigence de collaboration, d’échelle ou d’opération le justifie et après diligence. |
| **Intégration hybride locale** | Contrôle des parcours propres au projet, tout en réutilisant un tracker et un runtime existants; réversible au démarrage. | Deux surfaces de métadonnées à relier; la base, le stockage local, les permissions et la maintenance restent à organiser. | **Recommandé.** Dashboard/CLI de domaine + MLflow, runner local, fichiers locaux; pas d’orchestration distribuée. |
| **Orchestration Kubernetes / services distribués** | Parallélisme, isolation de services, gestion de workloads multiples et mécanismes d’exploitation plus évolués. | Cluster, identité, opérateurs, réseau, CI, stockage, mises à jour et observabilité non confirmés. Surcharge sans volume ou plateforme établie. | **Différé.** Réexaminer seulement si un cluster compatible et un besoin d’exécution distribué sont confirmés. |

**Arbitrage :** l’intégration hybride locale est le meilleur compromis disponible au niveau documentaire, sans créer un engagement fournisseur ni mettre au point une plateforme distribuée avant le besoin.

---

## 4. Choix du dashboard Web et de la CLI

### 4.1 Comparaison des formes d’interface

| Option | Fit pour l’objectif V2 | Coût/limite | Disposition |
|---|---|---|---|
| **Django server-rendered** | Dashboard de workflow, vues de catalogue/run/revue, formulaires, stockage relationnel et authentification applicative dans une même base technique. La série 5.2 est LTS; l’éditeur affiche un support étendu jusqu’en avril 2028. | Requiert de maintenir l’application et de revalider la version au démarrage; l’admin intégré ne constitue pas une UX métier finie. L’auth locale n’est pas du SSO d’entreprise. | **Recommandé pour le Web local.** Dernier patch de sécurité de la série au démarrage; pages métier dédiées; listener boucle locale uniquement. |
| **Streamlit / outil de dashboard ML** | Prototypage de visualisations et démonstrations de métriques rapide. | Moins adapté comme socle de workflow durable avec catalogue, états, contrôle de transitions, formulaires et revue versionnée; peut dupliquer les règles hors CLI. | Ne pas choisir comme interface principale V2; acceptable pour un outil d’analyse personnel séparé, non comme système de référence. |
| **React/Vue + API FastAPI** | Grande flexibilité de frontend et contrat API explicite; peut soutenir plusieurs clients ou une interface très interactive. | Deux toolchains, API et frontend à sécuriser/maintenir; pas de besoin de SPA ou d’API distante confirmé; surcoût avant feedback produit. | Différé. Ajouter si les tâches utilisateurs confirment un besoin que Django ne couvre pas. |
| **CLI seule** | Local, scriptable, faible surface réseau; très adaptée à la simulation batch et à l’automatisation. | Ne répond pas à l’instruction d’un dashboard Web; la revue et la lecture comparative peuvent devenir moins accessibles. | Complément obligatoire, mais pas interface unique dans V2. |

### 4.2 Modèle de cohérence

Le Web et la CLI ne doivent pas implémenter deux pipelines. Ils appellent les mêmes services d’application, et les mêmes objets `DatasetVersion`, `ModelVersion`, `Run`, `Evaluation`, `ReviewDecision` et `Report` sont lus par les deux. En local, la CLI peut appeler les services directement; si un futur pipeline s’exécute sur un runner distant, un adaptateur API versionné pourra être ajouté après autorisation.

Les commandes candidates sont intentionnellement limitées aux opérations non destructives : catalogue, validation de manifeste, simulation, inspection de run, rapport. `train` reste absent/désactivé au premier MVP; `deploy` ne déclenche aucune opération réelle. Les noms exacts sont à finaliser lors de la spécification d’implémentation, pas à arbitrer par le Directeur.

### 4.3 Pourquoi le Web est local au MVP

Un dashboard nécessite un serveur local, mais cette décision n’implique pas d’exposition sur le réseau de l’entreprise. La recommandation est une liaison sur l’adresse de bouclage uniquement, sans DNS, sous-domaine, accès public ou tunnel. L’authentification et l’autorisation d’entreprise sont à revoir si plusieurs utilisateurs ou une machine partagée sont introduits.

---

## 5. Tracking, stockage et couche d’exécution

| Option | Fonctions | Limites | Décision recommandée |
|---|---|---|---|
| **Manifeste versionné seul** | Références, provenance, configuration, mode, statut et décision lisibles; peu de services. | Recherche comparative, historisation et vues multiples deviennent manuelles; un fichier seul ne fournit pas d’ACL, backup ou journal opérationnel. | Garder le manifeste comme fiche de provenance; ne pas en faire un registry maison complet. |
| **MLflow OSS** | Tracking des runs, paramètres, mesures, artefacts, UI/API et versions/lineage de modèles. La doc actuelle prend en charge SQLite comme backend; Model Registry nécessite un backend base de données. | Backend/store, accès, authentification, migration, backup et exploitation à configurer. Tags/aliases sont des métadonnées et ne valent pas approbation métier ou rollback du trafic. | **Tracker recommandé**; démarrer localement, une base MLflow distincte de celle de l’app, artefacts locaux; Model Registry seulement lorsque le besoin de versionner des modèles le justifie. |
| **DVC / Git-natif** | Peut versionner des références de fichiers, pipelines et métadonnées; grandes données séparées dans un cache/remote. | Cache, remote, credentials, espace et politiques de transfert à gouverner; introduit un autre flux de données. | Différer tant que le besoin de versionnage Git-natif de grands fichiers n’est pas établi. |
| **Tracking/registry entièrement sur mesure** | Schéma sans compromis, UX fortement adaptée. | Développer les mêmes fonctions que des outils existants; charge de tests et maintenance complète. | Non recommandé. |

**Sources de vérité recommandées :** l’application conserve les objets métier (mode, portée, état d’autorisation, revue et intention); MLflow conserve les métadonnées techniques des expériences/artefacts. L’application référence le `run_id` MLflow au lieu de recopier tous les champs. La décision d’approbation reste une trace distincte. Les bases SQLite sont locales et mono-utilisateur; une évolution vers PostgreSQL/stockage objet nécessite une nouvelle conception et un owner.

---

## 6. Serving et déploiement : ce qui est différé

| Candidat futur | Fonction spécifique | Pourquoi ne pas le mettre dans le MVP |
|---|---|---|
| **Inférence ONNX en batch local** | Charge un modèle vérifié et calcule sur des chaînes locales sans service continu. | C’est une preuve d’intégration, pas un déploiement réseau. C’est le mode recommandé après la simulation synthétique. |
| **MLflow local serving** | Peut servir un modèle qui est empaqueté dans un format MLflow pris en charge et exposer un contrat de prédiction simple. | L’artefact exact et le besoin synchrone ne sont pas confirmés; serving et registry sont des capacités différentes. |
| **FastAPI** | Couche de contrat HTTP personnalisable. | Ne fournit pas à lui seul registry, promotion, identité, observabilité, canary ou rollback; ne pas ajouter juste pour le principe d’une API. |
| **BentoML** | Packaging et services de modèles; certains workflows de révision/canary/rollback sont propres à BentoCloud. | L’hébergement et les contrôles dépendent du mode choisi; aucun compte, provider ou budget. |
| **KServe/Kubernetes** | Serving sur une plateforme Kubernetes avec options de rollout, selon version, Gateway API et configuration. | R7 indique que cluster/Gateway API et owners ne sont pas établis; disproportionné pour la démonstration locale. |

**Trigger de réévaluation :** besoin métier explicite d’inférence synchrone ou de partage par plusieurs consommateurs, cible connue, owner, charge, identité, réseau, exigences de santé et procédure de rollback définis. Le choix du mécanisme reste technique une fois ces contraintes connues; il ne constitue pas une question de préférence à renvoyer au Directeur sans nécessité.

---

## 7. Examen détaillé des datasets publics

### 7.1 Phishing d’URL

| Source/candidat | Faits documentés | Aptitude et recommandation | Garde-fous |
|---|---|---|---|
| **UCI PhiUSIIL, ID 967** — [UCI](https://archive.ics.uci.edu/dataset/967/phiusiil+phishing+url+dataset) | 235 795 exemples; fiche : 134 850 URLs légitimes et 100 945 phishing; 54 caractéristiques, instances « URLs et pages correspondantes », absence de valeurs manquantes annoncée; CC BY 4.0; label `1` légitime, `0` phishing; ZIP annoncé 14,7 MB et CSV 54,2 MB. | Candidat prioritaire **à auditer**, car récent, licence annoncée et labels documentés. Peut alimenter une évaluation de modèle URL sur le champ URL seulement si les conditions et overlaps sont vérifiés. | La fiche inclut des caractéristiques calculées sur la page; elles peuvent être absentes au moment de décider. Ne pas laisser ces champs ou un split par ligne favoriser une fuite. La page classe `URLSimilarityIndex` comme caractéristique. |
| **Audit communautaire de PhiUSIIL** — [Yoyagm/phishing-url-detector](https://github.com/Yoyagm/phishing-url-detector) | Le dépôt tiers, mis à jour à partir d’août 2026 et à nouveau en octobre, affirme que `URLSimilarityIndex` seul peut presque séparer le label et que les URLs légitimes ont un patron de collecte distinct. Il rapporte ensuite un autre protocole par domaine/temps. | **Signal de risque important** qui justifie un audit avant d’utiliser PhiUSIIL comme benchmark ou de reprendre un score publié. | Ce n’est ni une source UCI, ni une reproduction menée pour V2, ni une validation indépendante ou une publication évaluée par les pairs. Les chiffres du dépôt ne sont pas des résultats du projet. |
| **Modèle `pirocheto/phishing-url-detection`** — [Hugging Face](https://huggingface.co/pirocheto/phishing-url-detection) | La fiche annonce LinearSVM, licence MIT et conseille le format ONNX en citant le risque de `pickle`; l’exemple reçoit des URL comme chaînes. Les mesures affichées appartiennent au propriétaire du modèle. | Candidat pour **un test d’intégration d’inférence** sur CPU, après versionnement de l’artefact, vérification de la signature et examen des dépendances. | Les scores publiés ne sont pas repris comme preuve; mapping de sortie et prétraitement doivent être inspectés. Aucun URL ne doit être résolu ou visité. |
| **Dataset associé `pirocheto/phishing-url`** — [Hugging Face](https://huggingface.co/datasets/pirocheto/phishing-url) | 11 430 URLs, 87 caractéristiques; fiche indique 56 variables structure URL, 24 contenu de page, 7 services externes, split aléatoire 2/3–1/3 et CC BY 4.0. Attribution donnée à Hannousse & Yahiouche (2021). | Aide à comprendre la famille d’entrée du modèle et le dataset de recherche publié; pas le choix d’un test indépendant du modèle associé. | Split aléatoire et mélange de variables URL/page/services ne démontrent pas la généralisation d’un modèle URL disponible au moment de l’inférence. Audit de la provenance et de la répartition avant tout usage. |
| **UCI Phishing Websites, ID 327** — [UCI](https://archive.ics.uci.edu/dataset/327/phishing+websites) | Dataset historique de 11 055 lignes / 30 attributs sur la fiche UCI. | Pas un candidat V2 pour la sémantique d’étiquette; aucune nouvelle utilisation proposée. | Dans R5, `result=-1/1` reste opaque et `RAW_CODE_ONLY`; ne pas rouvrir ou réinterpréter les artefacts R5. |

**Séquence conseillée :** (a) simulation sur fixtures; (b) modèle ONNX pour vérifier la chaîne logicielle; (c) audit de PhiUSIIL; (d) évaluation de l’inférence sur une population/split indépendant sans exploiter les colonnes non disponibles en production; (e) entraînement léger seulement si besoin pédagogique/produit et critères validés. Chaque métrique doit être associée à la version exacte du modèle et au protocole.

### 7.2 Anomalies et détection réseau

| Source/candidat | Faits consultés | Position recommandée |
|---|---|---|
| **UCI RT-IoT2022, ID 942** — [UCI](https://archive.ics.uci.edu/dataset/942/rt-iot2022) | 123 117 instances, 83 caractéristiques; infrastructure IoT; comportements normaux et attaques; CC BY 4.0; ZIP 3,3 MB et fichier CSV annoncé 52,2 MB. La page énumère plusieurs types d’attaque et de normalité. | Candidat secondaire de taille locale modérée, mais spécifique IoT et soumis à audit. **Incohérence documentaire :** la page annonce 123 117 instances, tandis que les nombres de classes qu’elle affiche totalisent 209 959 (110 610 attaques + 99 349 « normal »). Aucune donnée n’a été téléchargée pour confirmer s’il s’agit d’une erreur de page, d’une autre version ou d’un décompte différent. Résoudre avant toute évaluation. |
| **UNSW-NB15** — [UNSW Research](https://research.unsw.edu.au/projects/unsw-nb15-dataset) | 2 540 044 lignes brutes déclarées, 49 caractéristiques, 9 catégories d’attaque; les partitions officielles mentionnent 175 341 lignes de train et 82 332 de test. La page précise que l’usage commercial doit être convenu avec les auteurs. | Comparateur de recherche après accord pour usage commercial; pas un dataset MVP ouvert par défaut. |
| **CIC-IDS2017** — [Canadian Institute for Cybersecurity](https://www.unb.ca/cic/datasets/ids-2017.html) | Capture de cinq jours; trafic bénin et attaques; flux étiquetés, plus de 80 caractéristiques; l’index décrit des fichiers de plusieurs GB. | Candidat de recherche reconnu mais volumineux; clarifier droit commercial, citation, versions de flow et limites temporelles avant usage. Pas de téléchargement dans V2. |

**Métriques et split :** si RT-IoT est retenu, rapporter les performances par classe, macro-F1/PR-AUC, supports et faux positifs au volume opérationnel défini. L’accuracy globale serait particulièrement fragile si la distribution reste déséquilibrée. Garder les périodes/scénarios ou les appareils séparés lorsque la structure le permet; ne pas transformer un label de type d’attaque en vérité universelle d’anomalie.

### 7.3 Alertes et triage SOC

| Source/candidat | Faits consultés | Usage pertinent | Ce qu’elle ne démontre pas |
|---|---|---|---|
| **Microsoft GUIDE** — [article arXiv](https://arxiv.org/html/2407.09017v2), [fiche Kaggle](https://www.kaggle.com/datasets/Microsoft/microsoft-security-incident-prediction) | Environ 13 M éléments/evidences, 1,6 M alertes et 1 M incidents avec labels de triage fournis par clients; labels incident `true positive`, `benign positive`, `false positive`. L’extension 2026 ajoute des priorités expertes pour 9 980 incidents dans 499 files organisationnelles. Contenu publié sous CDLA-Permissive-2.0 selon la fiche. | Le candidat le plus proche d’un label de triage lié à des décisions d’analystes et d’une priorité de file. Utile si l’objectif V2 devient incident-triage et si l’unité est exactement l’incident ou la file. | Pas automatiquement un label par alerte. Les alertes et incidents ont des relations distinctes; le train/test doit conserver les groupes liés. |
| **Kaggle Terms of Use** — [Kaggle](https://www.kaggle.com/terms) | Version active affichée au 22 juin 2025 : usage des Services pour usage interne/personnel/non commercial, pas au nom ou au bénéfice d’un tiers, sauf accord écrit différent. | La licence CDLA du contenu et le droit d’utiliser la plateforme sont deux niveaux à examiner. Pour le projet d’entreprise, ne pas utiliser les Services Kaggle en présumant que la licence de données résout les Terms. Chercher une voie de distribution officielle autorisée ou une clarification écrite avant accès. | Cette note n’interprète pas contractuellement les Terms et ne conclut pas qu’une exception existe. Aucune connexion/téléchargement Kaggle n’a eu lieu. |
| **SALAD-SOC** — [Zenodo DOI 10.5281/zenodo.18912306](https://zenodo.org/records/18912306) | 2 778 424 enregistrements décrits comme alertes SOC dérivées de CIC-IDS2017 et UNSW-NB15; `triage_decision`, priorité, ATT&CK et textes; CC BY 4.0. Les fichiers CSV publiés totalisent environ 921 MB. | Candidat pour format de prototype et recherche de classification/triage si la génération des labels est expliquée et auditée. | Dérivé de benchmarks réseau, donc pas automatiquement des décisions d’analystes d’entreprise. Schéma, règles de génération des labels, contamination/fuites et accords des jeux parents à vérifier. |
| **AIT-ADS** — [Zenodo record 8263181](https://zenodo.org/records/8263181) | 2 655 821 alertes synthétiques de Suricata, Wazuh et AMiner; 8 scénarios; labels de phases d’attaque; CC BY 4.0; archive ZIP annoncée 96,2 MB (les fichiers décompressés sont plus volumineux). | Ingestion d’alertes hétérogènes, agrégation, corrélation et reconstruction d’une chaîne multi-étapes. Commencer par un scénario et confirmer l’espace local. | Labels de phases, non dispositions d’analystes; ne prouve pas triage ou diminution réelle de charge SOC. |
| **Splunk Attack Data** — [GitHub](https://github.com/splunk/attack_data) | Dépôt public annoncé sous Apache-2.0, logs d’attaque et métadonnées techniques. | Fixtures d’ingestion ou association à des techniques, après vérification de chaque fichier. | N’est pas une vérité terrain de triage; la licence du dépôt ne remplace pas la revue des fichiers/source/attribution individuels. |

**Choix de phase :** AIT-ADS est le plus adapté au premier test d’ingestion/corrélation d’alertes synthétiques; SALAD-SOC est un candidat expérimental de triage dérivé; GUIDE est le plus proche de labels d’incident en entreprise mais ne doit pas être accédé via Kaggle pour un travail d’entreprise sans clarification des Terms. Aucun de ces choix ne remplace ultérieurement un jeu d’étiquettes produit, si une autorisation et une collecte contrôlée sont obtenues.

---

## 8. Métriques et protocoles : principes qui restent constants

1. **Accuracy n’est pas la seule métrique.** Publier au minimum confusion matrix, précision/rappel/F1 par classe et supports; compléter selon la tâche par macro-F1, balanced accuracy, average precision/PR-AUC et mesures de classement.
2. **Unité de label = unité de prédiction.** Une décision d’incident n’est pas une décision d’alerte; un label de phase d’attaque n’est pas une disposition analyste; un label de flux n’est pas automatiquement une anomalie générique.
3. **Split avant métrique.** Dédoublonner selon le sens des observations, grouper par domaine/incident/scénario/organisation selon le dataset, éviter contamination entre train/validation/test et n’ajuster aucun prétraitement sur le test.
4. **Seuil de décision à justifier.** Courbe PR et compromis seuil/FPR/FNR peuvent être explorés. Le seuil d’utilisation ne peut pas être inventé avant que les coûts métier et l’action aval soient définis.
5. **Incertitude et écart de domaine.** Rapporter les supports et, lorsque faisable, intervalles de confiance groupés; les scores d’un dataset public ne se transfèrent pas à une population d’entreprise par défaut.
6. **Plateforme ≠ modèle.** Complétude de provenance, reproduction du workflow, temps de run, erreur logicielle et latence n’établissent pas la qualité d’un modèle.
7. **Simulation ≠ performance.** Les fixtures et doubles déterministes valident les transitions et rapports; elles ne constituent pas un test de détection réel.

---

## 9. CI/CD et déploiement : arbitrage technologique réservé à l’équipe

### 9.1 Pipeline futur recommandé

- CI sur changements de code : tests unitaires/contrats, scénarios Web/CLI et fixtures synthétiques; aucune donnée confidentielle ou dataset public n’est embarqué dans le dépôt sans raison.
- Validation reproductible des manifests, modèles/versions, schémas et rapports.
- Évaluation ML uniquement sur un dataset dont l’usage est autorisé; le test final n’est jamais utilisé pour choisir le seuil.
- Promotion/référence à une version exacte après revue humaine; l’alias de registry n’est pas la porte d’approbation.
- Déploiement en staging manuel, soumis à un mandat de cible et à des tests de health/arrêt/retour; toute publication de production est une décision séparée.
- Aucun téléchargement automatique à chaque run CI; les artefacts sont épinglés et mis à disposition par une voie approuvée.

### 9.2 Stack de serving différée

R7 a déjà comparé les catégories MLflow, FastAPI, BentoML et KServe; aucune cible, technologie ou infrastructure n’est sélectionnée. Raisonner dans cet ordre : besoin de batch ou synchrone; contrat entrée/sortie; format du modèle; environnement et équipe; authentification/exposition; santé/observabilité; rollout/rollback. FastAPI est une couche API et non un registre; BentoML traite le packaging/serving; KServe dépend d’un cluster et de la Gateway API; MLflow serving est cohérent seulement si le modèle est empaqueté et le chemin de rollback défini.

### 9.3 Surveiller et améliorer sans automatiser la décision

Séparer santé système, fraîcheur/dérive de données, qualité ML observée avec labels, charge analyste et conformité du workflow. Aucun signal n’est affiché comme sain lorsque sa source est absente ou périmée. Une dérive déclenche une revue, pas un réentraînement automatique. Les données de feedback d’analystes nécessiteraient finalité, minimisation, accès et cycle de conservation définis.

---

## 10. Arbitrages Directeur vs travail technique

### À demander au Directeur

1. Le besoin MLOps et la valeur recherchée sont-ils prioritaires pour l’organisation? Le phishing est-il un bon premier vertical, avec anomalies et alertes différées?
2. La baseline V2 (Web local + CLI, simulation d’abord, inférence de référence, entraînement ultérieur) est-elle approuvée, corrigée ou refusée?
3. Le porteur est-il autorisé à passer à la spécification technique, puis au code et aux tests locaux sur fixtures synthétiques? Il faut une autorisation de phase écrite et bornée.
4. Qui doit être contacté/autoriser une donnée, une intégration, une machine, une identité ou une cible d’entreprise si une phase le requiert? Le Directeur n’a pas à fournir les datasets publics.
5. Si des mesures montrent un besoin de ressources externes ou d’un déploiement interne, quel budget, quelles fonctions et quelle cible peuvent être examinés? Aucun fournisseur ou domaine n’est proposé comme acquis.

### À décider par l’équipe technique après autorisation

- Version effective de Django, MLflow, ONNX Runtime et dépendances; architecture de données SQLite; format manifest; stratégie de migrations/backups.
- Audit et shortlist finale du dataset public, de sa version/licence, du mapping, de la structure et de la fuite.
- Modèle pré-entraîné exact, empreinte/signature, protocole de smoke test et contrôles de supply chain.
- Commandes CLI, schéma de rapport, états, tests unitaires/contrats et organisation du dépôt lorsque son usage est autorisé.
- Métriques descriptives et méthode de split selon l’unité d’observation, sans seuil métier imposé.
- Outil CI/CD/serving après confirmation du dépôt, runner, infrastructure, contrat et besoin réel.

**Règle :** si une exigence nécessite une compétence ou autorité qui n’est pas établie, la proposer au Directeur pour désignation du bon owner; ne pas convertir l’inconnu en décision technique.

---

## 11. Limites et risques résiduels de cette analyse

| Risque / inconnu | Conséquence | Traitement recommandé |
|---|---|---|
| Processus et valeur métier non confirmés | Le produit pourrait résoudre un problème générique sans utilisateur. | Porte D-01 avant développement; arrêter ou recadrer si aucune valeur n’est confirmée. |
| PhiUSIIL potentiellement fuyant | Scores élevés peuvent refléter un artefact de collecte plutôt qu’une capacité utile. | Audit préalable, entrée URL seulement, split groupé/temps et test externe distinct. |
| Modèle pré-entraîné de tierce partie | Versions, prétraitement, classe positive, contamination et dépendances inconnus. | Pinning et inspection avant chargement; utiliser uniquement pour l’intégration. |
| RT-IoT2022 metadata counts inconsistency | Impossible de connaître la distribution réelle à partir de la page seule. | Refaire un contrôle sur une copie exacte seulement après phase autorisée; sinon abandonner le candidat. |
| Labels d’alertes hétérogènes | Mauvaise correspondance entre alert, incident, phase et triage. | Définir l’unité avant la modélisation; documenter la construction des labels SALAD. |
| Kaggle Terms pour GUIDE | Contenu sous CDLA ne supprime pas nécessairement les restrictions d’accès aux Services. | Pas d’usage via Kaggle sans interprétation écrite ou voie officielle alternative compatible. |
| Machine locale non vérifiée | Latence/charge/mémoire inconnues. | Profil technique mesuré avant promesse; externaliser seulement après preuve de besoin. |
| Web local | Risque d’exposition involontaire si bind/config change. | Loopback seul; configuration de sécurité revue et tests d’exposition sous mandat. |
| Informations de stockage, IAM, backup | Le dashboard peut devenir fragile ou exposer des références. | Garder MVP mono-utilisateur; décider owner, accès, conservation et restauration avant élargissement. |
| Sources dynamiques | Releases, versions, termes et pages peuvent changer après la consultation. | Revalidation ciblée à la date d’implémentation et citation/versionnée dans les manifests. |

### Limite normative

La rédaction s’appuie sur les analyses R15/R16 et des principes de traçabilité, d’acceptation et de preuves. Elle ne déclare aucune conformité à ISO/IEC/IEEE 29148, à WCAG, à une loi locale ou à une politique interne; ces applicabilités nécessitent une revue de portée distincte.

---

## 12. Journal des recherches publiques et bibliographie

La date de coupure des recherches mentionnées ici est le **1er novembre 2026**. Les fiches publiques ont été lues en ligne; certaines pages n’ont pas été étudiées intégralement. Aucun dataset, modèle, binaire ou dépôt n’a été téléchargé, cloné, installé ou exécuté. Les constats d’un dépôt tiers sont cités comme allégations/documentation de tiers, non comme résultats V2.

### Sources primaires et pages de projet

- **[E01] UCI PhiUSIIL Phishing URL (Website), ID 967.** Fiche, métadonnées, mapping des labels et CC BY 4.0 : <https://archive.ics.uci.edu/dataset/967/phiusiil+phishing+url+dataset> — consultée le 01-11-2026.
- **[E02] UCI RT-IoT2022, ID 942.** Fiche, taille annoncée, caractéristiques et liste de classes : <https://archive.ics.uci.edu/dataset/942/rt-iot2022> — consultée le 01-11-2026.
- **[E03] `pirocheto/phishing-url-detection`, modèle Hugging Face.** Fiche modèle, LinearSVM, licence affichée, exemple ONNX : <https://huggingface.co/pirocheto/phishing-url-detection> — consultée le 01-11-2026.
- **[E04] `pirocheto/phishing-url`, dataset Hugging Face.** Carte déclarant 11 430 URLs, 87 caractéristiques, partition et CC BY 4.0 : <https://huggingface.co/datasets/pirocheto/phishing-url> — consultée le 01-11-2026.
- **[E05] Audit communautaire PhiUSIIL, GitHub `Yoyagm/phishing-url-detector`.** Dépôt et description d’un audit tiers; non reproduit par V2 : <https://github.com/Yoyagm/phishing-url-detector> — consulté le 01-11-2026.
- **[E06] UCI Phishing Websites, ID 327.** Fiche historique, utilisée seulement pour contrôler la portée du dataset précédent : <https://archive.ics.uci.edu/dataset/327/phishing+websites> — consultée le 01-11-2026.
- **[E07] UNSW-NB15, page officielle UNSW Research.** Taille/classes et clause d’usage commercial : <https://research.unsw.edu.au/projects/unsw-nb15-dataset> — consultée le 01-11-2026.
- **[E08] CIC-IDS2017, Canadian Institute for Cybersecurity.** Capture, flow labels et feature set : <https://www.unb.ca/cic/datasets/ids-2017.html> — consultée le 01-11-2026.
- **[E09] AIT Alert Data Set, Zenodo record 8263181.** Description, scénarios, labels de phases, archive et licence : <https://zenodo.org/records/8263181> — consulté le 01-11-2026.
- **[E10] SALAD, Zenodo record 18912306.** Description, taille/fichiers, dérivation et CC BY 4.0 : <https://zenodo.org/records/18912306> — consulté le 01-11-2026.
- **[E11] Microsoft GUIDE, article arXiv.** Description d’incidents, labels et protocole publié : <https://arxiv.org/html/2407.09017v2> — consulté le 01-11-2026.
- **[E12] Microsoft Security Incident Prediction / GUIDE, Kaggle.** Dimensions, catégories, extensions et CDLA-Permissive-2.0 déclaré : <https://www.kaggle.com/datasets/Microsoft/microsoft-security-incident-prediction> — consulté le 01-11-2026.
- **[E13] Kaggle Terms of Use.** Version affichée « June 22, 2025 (active) » : <https://www.kaggle.com/terms> — consultée le 01-11-2026.
- **[E14] Splunk Attack Data.** Dépôt de logs de test et techniques : <https://github.com/splunk/attack_data> — référence exploratoire; droits des fichiers à contrôler avant usage.

### Sources techniques primaires

- **[E15] Django — Download / supported versions.** <https://www.djangoproject.com/download/> — consultée le 01-11-2026; série 5.2 LTS et dates de support telles qu’affichées au jour de consultation.
- **[E16] MLflow — Backend Stores.** <https://mlflow.org/docs/latest/self-hosting/architecture/backend-store/> — consultée le 01-11-2026; SQLite, bases prises en charge et exigence du registry.
- **[E17] scikit-learn — Metrics and scoring.** <https://scikit-learn.org/stable/modules/model_evaluation.html> — consultée le 01-11-2026; métriques et choix selon objectif de prédiction/décision.

### Documents internes repris

R3 choix de cas/KPI; R4 état de l’art et matrice d’options; R5 stratégie/provenance/audit en Markdown seulement; R6 comparaison de tracking; R7 recherche de candidats; R14 stratégie et matrice de tests; R15 exigences consolidées et traçabilité; R16 PRD, décisions, architecture backend et UX; cahier V0.1 et rapport d’audit comparatif. Leurs chemins sont indiqués dans la section 17 du cahier V2.

---

## Conclusion

La proposition V2 répond au besoin formulé par une direction techniquement choisie plutôt qu’un questionnaire d’outils : **dashboard Web local + CLI, noyau applicatif partagé, tracking réutilisé, simulation logicielle réelle avant entraînement, modèle pré-entraîné pour l’intégration, puis évaluation et entraînement contrôlés**. Elle réserve les anomalies et le triage à des phases où l’unité de label et la provenance sont mieux établies.

Les recherches publiques ajoutent des choix possibles, mais également des signaux à traiter avant toute utilisation : l’audit tiers de PhiUSIIL, l’incohérence de comptage de RT-IoT2022, le caractère dérivé ou synthétique de plusieurs jeux d’alertes et les conditions Kaggle de GUIDE. Aucun de ces points n’a été résolu en téléchargeant ou en traitant des données.

**À la décision :** besoin/valeur, portée Web + CLI, acceptation de la baseline V2 et autorisation séparée de la prochaine phase. **À l’équipe technique après autorisation :** versions, modèle exact, audit des sources publiques, commandes, schémas, tests, CI/CD et mécanismes de serving.
