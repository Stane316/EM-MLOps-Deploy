# Roadmap technique et opérationnelle — EM MLOps Deploy

**Version de planification :** 0.1 · **Date :** 28 octobre 2026  
**Statut :** recommandation conditionnelle, non approuvée; planification uniquement.  
**Autorité :** aucune approbation du directeur ni autorisation de développement/test n’est enregistrée.  
**Source de cadrage :** R1–R16, surtout les 25 exigences candidates R15 et les recommandations R16 v1.1.  
**Cahier des charges existant :** conservé inchangé; cette roadmap est un document séparé.

> Cette roadmap ne lance aucun sprint. Les sprints décrivent du travail futur, soumis à une approbation du périmètre, aux droits et autorisations adéquats, à la désignation des responsables et à un mandat distinct avant tout développement ou test produit. Les tests ci-dessous sont des plans à écrire avant le code futur — aucun code/test produit n’est écrit ou exécuté ici.

## 1. Résumé décisionnel

### Recommandation actuelle — à accepter, modifier ou refuser par les autorités compétentes

Construire **une seule tranche verticale locale, hors production**, couvrant un scope, une tâche et un candidat modèle à la fois, avec :

- un **noyau modulaire simple** et un seul runner de calcul isolé;
- un **manifeste de run versionné** pour relier références de données, code, configuration, environnement, exécution, évaluation, artefact et décision;
- une **revue humaine explicite**, par CLI locale et rapport lisible;
- une exécution **batch/CLI locale**, sans listener réseau, endpoint public, cloud, promotion automatique ni multi-tenant dans le MVP;
- **C1/UCI comme candidat technique conditionnel** uniquement après une nouvelle validation de finalité/droits et une autorisation spécifique au nouvel usage; `result=-1/1` reste opaque;
- **C0 synthétique** pour des fixtures et un repli de workflow si le run réel est bloqué. C0 ne prouve ni entraînement réel, ni performance de modèle, ni détection de phishing.

Ces orientations reprennent les recommandations documentaires R16 (topologie A1 89/100, manifeste-first T1 82/100, batch local E1 79/100, CLI + rapport 84/100). Ce sont des scores analytiques, pas des benchmarks, des décisions d’architecture ou des validations d’utilisateurs. Les exigences R15 restent candidates; aucun outil, runtime, base, stockage, fournisseur, compte, région, budget, cible, owner ou utilisateur n’est confirmé.

### État des preuves à garder distinct

| Catégorie | Ce qui est disponible | Ce qui n’en découle pas |
|---|---|---|
| Faits documentaires | Le brief demande d’étudier le cycle de vie de modèles orientés cybersécurité; R3 recommande C1 avec C0 en repli; R16 propose un MVP local-first. | Aucun processus métier observé, utilisateur nommé, matériel vérifié, dataset réautorisé, modèle prêt à servir ou target confirmé. |
| Décisions utilisateur antérieures | C1/C0/hybride sont acceptés comme cadrage documentaire; la contrainte `RAW_CODE_ONLY` et l’opacité de `result=-1/1` restent actives. | Pas d’approbation du directeur, de nouveau droit d’usage de données, de stack adoptée ou de GO d’implémentation. |
| Recommandations de cette roadmap | Séquencer les gates avant la construction; planifier les tests de chaque tranche avant son code futur. | Aucune recommandation ne vaut approbation de la baseline R15 ou autorisation d’exécution. |
| Inconnues bloquantes | Besoin/valeur, propriétaires, autorité d’acceptation, disponibilité d’une machine, identité, stockage, droits/finalité, budget, cible, opérateur, calendrier. | Ne pas remplacer ces inconnues par des suppositions; le coût et l’effort d’attente des approbations ne sont pas estimés. |

## 2. Portée proposée et critères de réussite candidats

### Inclus dans la tranche locale recommandée

1. Préparer un dossier de run avec des références exactes et une autorisation vérifiable.
2. Bloquer par défaut toute demande dont les droits, le scope, le mode, l’owner, la configuration ou la cible requise ne sont pas confirmés.
3. Exécuter une seule tâche batch dans un runner à privilèges réduits, seulement après autorisation.
4. Enregistrer un manifeste versionné avec références, configuration, statut, méthode, mesures réellement obtenues et référence d’artefact.
5. Présenter les éléments de preuve, limites, statuts, erreurs et décisions humaines dans une CLI et un rapport lisible.
6. Séparer strictement documentation, simulation synthétique, run réel non-production et toute éventuelle production ultérieure.

### Hors MVP par défaut

- service d’inférence permanent, API HTTP, listener réseau, URL publique ou production;
- entraînement en tant que service générique, GPU, orchestration distribuée, queue ou microservices;
- données clients/internes, logs/alertes réelles, collecte d’URL en direct ou transfert de dataset;
- multi-tenant, intégrations EM-AUTH/EM-CYBERSENTINEL/EM-DEVPILOT, retraining automatique ou décision cyber autonome;
- UI web; une UI locale ne serait étudiée qu’après validation des tâches/reviewers;
- MLflow, DVC, FastAPI, BentoML, KServe, Kubernetes, cloud, base de données, domaine, DNS, sauvegarde ou service managé dans le MVP par défaut.

### Oracles de recette candidats — à approuver avant les tests

- **R15-REQ-003–006 :** aucune exécution ni métrique métier si provenance/droits/finalité, mapping, protocole ou oracle nécessaire ne sont pas autorisés.
- **R15-REQ-007/008/020 :** chaque run accepté référence les versions exactes nécessaires; un champ manquant empêche de déclarer le dossier complet.
- **R15-REQ-009/012/024 :** aucune transition sensible sans acteur, rôle, version, portée et autorité vérifiés.
- **R15-REQ-010/013 :** simulation, `NOT RUN`, `BLOCKED`, zéro mesuré, `NO_DATA`, erreur et résultat réel restent distincts.
- **R15-REQ-016/022 :** owner, opérateur, cible, arrêt, coût/ressources et procédure de retour sont documentés avant la démo.
- **R15-REQ-021/025 :** recette signée par l’autorité habilitée; aucune simulation, absence de résultat ou action hors scope n’est présentée comme succès.

Les invariants candidats « 100 % des runs acceptés ont leurs références » et « 0 transition non autorisée » ne sont pas des résultats déjà mesurés; ils doivent être ratifiés par le directeur et les owners.

## 3. Architecture recommandée, conditionnelle et non sélectionnée

```text
Utilisateur habilité (à confirmer)
      │
      ├── CLI locale + rapport lisible (modalité proposée)
      │
Noyau modulaire : validation de portée, état, policy, preuve et décision humaine
      │
      ├── manifeste JSON versionné ── emplacement local autorisé à choisir
      │
      └── runner batch unique, isolé, à privilèges réduits
                 ├── entrée autorisée ou fixture C0 autorisée
                 ├── évaluation candidate avec méthode/support/limites
                 └── référence d’artefact + résultat observé

Pas de listener réseau, endpoint public, cloud ou promotion automatique dans le MVP.
Toute action réelle exige owner, cible, données, opérateur et autorisation distincte.
```

### Stack candidate pour la décision de Sprint 1

| Couche | Recommandation de départ | Dépendance / limite |
|---|---|---|
| Langage/runtime | Python, en cohérence avec les outils documentés; Python 3.11 peut servir de **point de départ à vérifier**, pas de runtime produit confirmé. Épingler l’interpréteur exact seulement après inventaire autorisé et revue de compatibilité. | Le Python 3.11.9 reporté pour un poste antérieur n’est pas vérifié et ne prouve pas qu’un environnement est disponible. |
| Architecture | Monolithe modulaire local; séparation claire entre logique de domaine, politique/autorisation, manifeste, runner et rapport. | Pattern recommandé R16; aucun framework ni ADR réel approuvé. |
| Interface | CLI locale et rapport lisible (Markdown/JSON, format final à décider). | Recommandation par défaut, sans utilisateur ni parcours confirmé; aucun frontend. |
| Provenance | Manifeste JSON versionné basé sur les conceptions R6; références plutôt que copies de payload par défaut. | La structure R6 est documentaire; emplacement, versionnement, accès, chiffrement, sauvegarde et rétention restent à approuver. |
| Stockage | Aucun service de registre/base dans le MVP par défaut; envisager un répertoire local contrôlé uniquement si son propriétaire, ses permissions et sa conservation sont validés. | Le filesystem et le dépôt de preuves ne sont pas sélectionnés; ne pas y déposer de donnée produit sans autorisation. |
| Calcul | Un processus batch local séparé, sous identité/privilèges minimaux, sans réseau sortant par défaut si l’environnement le permet. | La technologie d’isolation (sandbox OS, conteneur ou autre) reste à choisir après revue de la machine et des risques; un simple processus ne prouve pas une isolation de sécurité. |
| ML | Un modèle tabulaire de référence, CPU d’abord; modèle/algorithme choisi uniquement après autorisation et audit de la donnée et du mapping. `scikit-learn` est un candidat à revalider, pas une dépendance adoptée. | Pas de LLM, deep learning ou GPU justifié par les preuves actuelles. Une baseline simple ne prouve pas une performance opérationnelle. |
| Données | C1/UCI reste conditionnel au nouvel usage; C0 pour fixtures de workflow si la simulation est autorisée. | Ne pas ouvrir de nouvel artefact R5 non-Markdown. `result=-1/1` reste `RAW_CODE_ONLY`. |
| Tests | Stratégie R14, complétée par un choix de runner après validation de version/licence/sécurité; `pytest` peut être étudié comme candidat, sans adoption ici. | Définir et relire les cas, fixtures et oracles **avant** d’écrire le code futur; aucun test produit n’est actuellement exécuté/autorisé. |
| API/serving | Aucun endpoint d’inférence dans le MVP. FastAPI n’est qu’une piste de repli si un besoin synchrone est confirmé et si identité, dépendances, réseau, santé et rollback sont décidés. | Les comparateurs R10 ne sont pas des choix; le statut Starlette/CVE et les versions doivent être revus si FastAPI devient pertinent. |
| Observabilité | Journal local minimal et statuts explicites; pas de télémétrie centrale dans la première tranche. | R8 reste `IN PROGRESS / REVIEW REQUIRED`; données, owners, canaux, seuils et rétention inconnus. |
| Déploiement | Batch/CLI local non-production; arrêt et retour documentés avant l’essai. | Aucun target/owner/mandat de démo réel confirmé; pas de service externe choisi. |

**Évolution conditionnelle, pas backlog immédiat :** MLflow si un besoin de collaboration/multi-run est prouvé et qu’un backend/store/owner est approuvé; DVC si un workflow Git-natif de données est démontré; API locale si une tâche synchrone est confirmée; architecture distribuée ou KServe seulement si un cluster et une équipe opérante existent et sont autorisés; cloud uniquement après due diligence R11 et décision budgétaire.

## 4. Ressources matérielles et capacité

### Profil de planification, à vérifier — non requis/confirmé

Pour une petite baseline tabulaire et un parcours batch pédagogique, le plan peut commencer par un **profil d’essai indicatif** : CPU 2–4 cœurs, mémoire vive 8–16 Go, espace libre de planification 10–20 Go, sans GPU dédié. Ces chiffres sont un point de départ conservateur à valider; ils ne constituent ni un sizing mesuré, ni une exigence système approuvée, ni un inventaire disponible.

- Le dataset C1 est décrit dans R3 comme petit jeu tabulaire de 11 055 observations et 30 caractéristiques. Cette description documentaire n’est pas une mesure de performance sur un poste utilisateur.
- Une baseline tabulaire simple ne justifie pas d’acheter un GPU. Si l’usage évolue vers images, modèles profonds, charges concurrentes ou volumes supérieurs, il faudra requalifier la portée, les ressources et les coûts.
- Un poste Windows 11 Pro / i5-8250U / 24 Go / Intel UHD 620 / environ 25,5 Go libres a été **rapporté** dans des documents antérieurs, mais n’a pas été vérifié par accès au PC. Il n’est ni présumé disponible ni utilisé pour estimer les sprints.
- Avant le Sprint 4, l’utilisateur doit confirmer l’existence d’un environnement autorisé, ses ressources, l’espace libre, les permissions, le mode réseau et la capacité à isoler le runner. À défaut : rester en simulation C0 ou bloquer le run réel.

## 5. Modèle/IA et stratégie de données

| Option | Usage de roadmap | Conditions et limites |
|---|---|---|
| C0 — fixtures synthétiques indépendantes | Exercices futurs des états, erreurs, autorisations, rapports et workflow. | Autorisation du protocole de fixtures; ne doit pas être dérivé de données réelles. Ne prouve ni qualité prédictive ni représentativité. |
| C1 — UCI Phishing Websites | Candidat d’entraînement/évaluation d’une baseline tabulaire uniquement après réexamen du nouvel usage. | Le feu vert R5 précédent ne se transfère pas. Revalider provenance/droits/finalité/permission, le fichier exact, le mapping primaire, le split, les métriques et les coûts d’erreur. Jusqu’alors, aucun nouveau traitement. |
| Logs, alertes ou données internes | Hors MVP et bloqués. | Aucun propriétaire, droit, classification, finalité ou autorisation confirmé; ne pas importer. |
| Autres jeux/URL/pages Web | Hors MVP. | Ils augmentent les risques et l’effort de diligence sans besoin démontré; nouvelle décision et autorisation nécessaires. |

**Modèle proposé si les gates C1 passent :** une seule baseline classique pour données tabulaires, CPU, version et paramètres consignés; algorithme exact choisi par le propriétaire ML après inspection autorisée de la source et établissement du mapping. La réutilisation de résultats R5 ne doit pas être assimilée à un modèle sérialisé/serving-ready. Aucun claim « phishing/légitime », seuil métier ou résultat de production n’est formulé.

## 6. Hébergement et coûts — scénarios, pas budget/TCO

### Prix publics revalidés le 28-10-2026

Le plan principal est local-first et **ne choisit aucun fournisseur**. Pour une sensibilité de coût seulement, la tarification publique Azure Container Apps en région `southafricanorth` a été revalidée dans le registre R16 : 0,000024 USD/vCPU-seconde, 0,000003 USD/GiB-seconde et 0,40 USD par million de requêtes standard. Pour 1 vCPU + 2 GiB actifs, le calcul d’infrastructure actif est de **4,32 USD pour 40 h** et **78,84 USD pour 730 h**, avant requêtes et postes omis. Cela ne représente pas une charge mesurée, un devis, un coût EM ou un TCO.

- **Azure ACA pricing/API (source officielle)** : [Retail Prices API filtrée `southafricanorth`](https://prices.azure.com/api/retail/prices?currencyCode=USD&%24filter=serviceName%20eq%20%27Azure%20Container%20Apps%27%20and%20armRegionName%20eq%20%27southafricanorth%27) · [documentation de facturation](https://learn.microsoft.com/en-us/azure/container-apps/billing).
- **Google Cloud Run** : les pages officielles consultées ne s’accordent toujours pas sur le tier Johannesburg; aucun tarif local n’est retenu : [pricing](https://cloud.google.com/run/pricing?region=africa-south1) · [locations](https://docs.cloud.google.com/run/docs/locations).
- **AWS EC2 Cape Town** : la page tarifaire consultée sous `af-south-1` ne permettait pas d’établir le tarif attendu de Cape Town; aucun taux AWS régional n’est intégré : [EC2 On-Demand](https://aws.amazon.com/ec2/pricing/on-demand/?region=af-south-1).
- **Électricité SBEE** : la page tarifaire professionnelle consultée cite 125 FCFA/kWh + 500 FCFA/kVA souscrit; catégorie, contrat et facture EM inconnus. Ce n’est pas un tarif cloud ni un coût projet confirmé : [tarifications professionnels SBEE](https://sbee.bj/professionnels/tarifications/).
- **Postes non chiffrés** : stockage, egress, DNS, certificats, sauvegardes/restores, logs, support, taxes/FX, énergie réelle, matériel, temps étudiant/opérateur, due diligence et maintenance. `$-`, cellule vide et `UNKNOWN` ne signifient pas gratuit.

### Trois scénarios budgétaires illustratifs

| Scénario | Hypothèses | Coûts publics identifiables | Coûts exclus / résultat honnête |
|---|---|---:|---|
| **1. Local C0 — préparation et workflow synthétique** (référence privilégiée si les gates réels ne passent pas) | Aucun service distant, aucune licence payante ajoutée; fixtures approuvées; machine déjà disponible — disponibilité à confirmer. | Cloud : **0 USD par hypothèse d’architecture**, puisqu’aucun service cloud n’est prévu. Candidats open source : pas de frais de licence affichés prévus, sous réserve de revue des versions/licences/dépendances. | Total de projet : **UNKNOWN** (matériel/électricité/temps/stockage/conformité). Ce scénario ne satisfait pas l’objectif d’une démonstration ML réelle. |
| **2. Local C1 — run réel conditionnel** | Même topologie locale; uniquement après autorisation distincte de fichier/nouvel usage, mapping, machine, opérateur, protocole et critères. | Cloud : **0 USD par hypothèse locale**; aucun coût de compute cloud ajouté. | Total : **UNKNOWN**. Audit/droits, temps, matériel, énergie, rétention et éventuelles consultations ne sont pas chiffrés. Si une porte échoue, retour au scénario 1, sans présenter la simulation comme un run réel. |
| **3. Sensibilité cloud — ACA illustratif non sélectionné** | Exemple public seulement : 1 vCPU / 2 GiB actifs 40 h ou 730 h en `southafricanorth`; aucun compte/service n’est créé. | **4,32 USD / 40 h**; **78,84 USD / 730 h**; plus **0,40 USD / million** de requêtes standard selon la page/API consultée. | Total/TCO : **UNKNOWN**; stockage, réseau, logs, environment, DNS/TLS, backup, support, taxes/FX et travail non inclus. Ce scénario n’est ni une recommandation de provider/région, ni une autorisation d’achat. |

### Catégories de coûts

- **Gratuit / sans frais d’usage planifiés :** développement local et outils open source candidats, uniquement si l’équipement existe, les licences conviennent et aucune nouvelle offre payante n’est activée. `0` de facture cloud dans le scénario local ne signifie pas `0` de coût global.
- **Payant :** matériel à acheter/louer si indisponible; services de calcul/stockage/sauvegarde/DNS/support si décidés; expertise juridique/sécurité si requise; maintenance/opérations.
- **Variable :** secondes CPU/RAM, requêtes, stockage/durée, bande passante/egress, journaux, sauvegardes/restores, taux FX/taxes, énergie, durée du travail et volume de support.

## 7. Cadence étudiant et estimation globale

Aucune disponibilité hebdomadaire de l’étudiant n’est confirmée. Pour rendre le plan réaliste sans inventer un calendrier, les estimations utilisent une **hypothèse ajustable de 6–10 heures de travail focalisé par semaine**, réparties en 2–3 créneaux; une journée de planification vaut 6 heures effectives. Les attentes de revue/autorisation, examens, congés et délais de réponse ne sont pas inclus.

| Charge totale future planifiée | Jours de 6 h | À 6 h/semaine | À 8 h/semaine | À 10 h/semaine |
|---:|---:|---:|---:|---:|
| **102–156 h** | **17–26 jours** | **17–26 semaines** | **13–20 semaines** | **11–16 semaines** |

Ces intervalles ne sont pas des dates de livraison ou un engagement. Chaque sprint attend une décision/autorisation d’entrée; l’attente humaine peut ajouter un délai indéterminé. Recalculer dès que l’étudiant confirme sa disponibilité réelle. Les montants de travail salarié ne sont pas estimés faute de taux horaire et de contrat.

## 8. Roadmap par sprints — conditionnelle; aucune exécution dans ce document

**Règle commune :** au début de chaque sprint, définir les cas de test et leurs oracles à partir des exigences que le directeur a approuvées; faire relire ces cas; **écrire/valider le plan et les tests avant le code futur**. Un test ne peut être exécuté qu’avec l’autorisation R14 appropriée, l’environnement, les données et l’opérateur précisés. Aucun cas R14 ne devient `PASS` par le seul fait d’être planifié.

### Sprint 0 — Décision de besoin, autorité et périmètre

- **Objectif/tâches :** confirmer problème, bénéficiaires, processus actuel, usage interne/client, valeur attendue, objectif du MVP, C1/C0, exclusions, critères de recette, autorités et propriétaires; statuer explicitement sur les 25 R15-REQ-001–025; nommer l’autorité de baseline, le signataire et la personne qui peut autoriser les futures phases.
- **Tests à définir avant tout code :** scénarios documentaires d’entrée/sortie pour `BLOCKED` si autorisation, owner, cible, mapping ou critère manque; aucune exécution produit.
- **Livrables :** décision datée versionnée sur R16/Q-074/Q-075, disposition R15 par ID, périmètre approuvé, registre des rôles/owners à confirmer, questions résiduelles.
- **Critères de sortie :** décision non ambiguë (approbation sous réserves, corrections, refus ou report); problem/valeur/usagers explicites ou projet recadré/arrêté; aucun gate présenté comme autorisation tacite.
- **Effort :** 8–12 h de travail documentaire étudiant (1–2 semaines au rythme prévu); attente de décideurs inconnue.  
  **Actions utilisateur :** faire examiner le dossier par le directeur/owners; fournir les rôles et décisions via le canal adéquat, sans secret.  
  **Coût :** aucun frais logiciel/service prévu; coût du temps de revue et de l’étudiant `UNKNOWN`.

### Sprint 1 — Inventaire autorisé, décision d’architecture et plan de test

- **Objectif/tâches :** avec permission explicite, confirmer seulement l’environnement/machine réellement disponible, CPU/RAM/disque, OS, capacité de travail, outils déjà autorisés et restrictions de données; choisir ou refuser le pattern local; documenter stack/versions candidates, emplacement de preuve, isolation, sauvegarde et rétention. Ne pas accéder au PC, comptes ou systèmes internes sans mandat spécifique.
- **Tests à définir avant tout code :** critères documentaires de configuration supportée, préflight et défauts d’autorisation; stratégie des tests unitaires/intégration/ML/E2E/accessibilité, owners, environnement, preuve, arrêt et statut attendu. Réviser les dépendances/version/licence des seules technologies retenues avant installation future.
- **Livrables :** architecture/ADR seulement si la décision est réellement prise; matrice de capacité autorisée; stratégie de test versionnée; liste des dépendances et prix à revalider; critères de support/repli.
- **Critères de sortie :** stack minimale décidée par autorité; machine/stockage/runner réellement disponible ou décision de rester en C0; aucun fournisseur non évalué; test plan relu avant développement.
- **Effort :** 10–16 h (1–3 semaines).  
  **Actions utilisateur :** confirmer disponibilité et périmètre de vérification; nommer reviewer architecture/IT/sécurité.  
  **Coût :** local `0` de facture cloud prévu; inventaire matériel/électricité/temps `UNKNOWN`; aucun achat/service autorisé.

### Sprint 2 — Contrats de domaine, manifeste et tests d’invariants

- **Objectif/tâches :** implémenter après autorisation seulement les objets minimaux de la tranche (demande/run/référence/évaluation/artefact/décision), les statuts et les validations de manifeste versionné; séparer état d’exécution, mode, autorisation et décision humaine.
- **Tests à définir/écrire avant le code :** champs requis/manquants; transitions invalides; version modifiée/conflit; référence exacte; import interdit sans autorisation; `UNKNOWN`, `NO_DATA`, `NOT RUN`, `BLOCKED`, zéro réellement mesuré et `SIMULATED` ne se confondent pas; aucune approbation automatique. Les tests utilisent des fixtures autorisées et ne lisent aucun artefact R5 non-Markdown.
- **Livrables :** contrat de données minimal approuvé, implémentation locale du manifeste, rapport d’invariants, journal des décisions de schéma et preuve de tests autorisés.
- **Critères de sortie :** aucun champ métier inventé; chaque transition sensible bloque sans preuve d’autorité; références manquantes empêchent la complétude; test plan et code sont traçables à des exigences approuvées.
- **Effort :** 12–18 h (2–3 semaines).  
  **Actions utilisateur :** approuver objets/états/stockage/retention; valider source et portée des fixtures.  
  **Coût :** aucun cloud prévu; stockage/localité et coût de travail `UNKNOWN`.

### Sprint 3 — CLI, rapport lisible et workflow synthétique C0

- **Objectif/tâches :** créer, si les fixtures synthétiques sont explicitement autorisées, un parcours documentaire/simulé pour consulter références, exécuter un workflow C0 borné, afficher statut/mode/preuve et produire un rapport lisible; séparer nettement simulation et run réel.
- **Tests à définir/écrire avant le code :** commande d’aide/erreur; fixture inconnue; accès/manifeste manquant; rapport indique `SIMULATION — PAS UN RÉSULTAT RÉEL`; aucun score de performance ML présenté; l’état `NOT RUN` n’a pas de résultat; zéro mesuré porte unité/support/fenêtre; message d’erreur n’expose ni chemin sensible ni donnée.
- **Livrables :** CLI locale minimale, exemple de rapport purement synthétique autorisé, guide d’usage et matrice de cas/statuts.
- **Critères de sortie :** un lecteur distingue sans ambiguïté documentaire/simulation/réel; aucune action réelle ni route réseau; fixtures indépendantes des données réelles; rapport ne revendique pas de précision ou de valeur métier.
- **Effort :** 14–22 h (2–4 semaines).  
  **Actions utilisateur :** approuver protocole/fixtures C0, langage des états et besoin de CLI; reviewer valide la compréhension sans séance utilisateur non autorisée.  
  **Coût :** cloud `0` prévu; temps et matériel locaux `UNKNOWN`.

### Sprint 4 — Runner local isolé et traitement C1 conditionnel

- **Objectif/tâches :** implémenter un runner de tâche unique après validation technique de l’isolation; ajouter preflight, limite d’entrée/temps/ressource, arrêt et référencement du résultat. C1 n’est branché qu’après l’autorisation spécifique au nouvel usage, revue des droits/provenance/finalité et mapping primaire; sinon rester en simulation C0 sans entraînement réel.
- **Tests à définir/écrire avant le code :** runner non lancé si une gate manque; refus de référence non autorisée; absence d’accès réseau non permis; arrêt/timeout/issue inconnue; absence de promotion; mapping absent conserve les codes bruts et interdit les noms de classe/métriques métier; comparaison d’évaluation respecte le protocole approuvé. Tests ML réels uniquement sous permission R14 séparée.
- **Livrables :** runner isolé dans le mode approuvé, préflight, documentation des limites d’isolation, dossier de provenance d’entrée et, si autorisé, rapport d’un run réel borné; sinon preuve marquée `NOT RUN/BLOCKED` ou `SIMULATED` selon le cas exact.
- **Critères de sortie :** la méthode d’isolation est justifiée sur la machine vérifiée; aucun run réel sans droits/owner/mandat; pas de sémantique inventée pour `result=-1/1`; les résultats sont reproductibles selon la tolérance approuvée ou limites documentées.
- **Effort :** 16–24 h (2–4 semaines); tout temps supplémentaire d’audit juridique/données ou d’attente est non estimé.  
  **Actions utilisateur :** data owner autorise ou refuse le fichier et le nouvel usage; valide mapping via source primaire, cible, opérateur, protocole, seuils; confirme capacité CPU/disque.  
  **Coût :** local sans cloud en base; facture d’électricité, stockage, diligence, temps et coûts de données `UNKNOWN`.

### Sprint 5 — Provenance d’artefact et revue humaine

- **Objectif/tâches :** relier version d’entrée/code/configuration/environnement/run/évaluation/artefact/décision; produire un rapport de preuve immuable/versionné; réaliser revue par le rôle confirmé; rendre explicites `PROPOSED`, `REVIEW REQUIRED`, `APPROVED` seulement dans le scope et avec l’autorité validés.
- **Tests à définir/écrire avant le code :** run incomplet non accepté; référence modifiée invalide la revue précédente; utilisateur non habilité refusé; approbation liée à la version exacte et au scope; une approbation ne permet pas la production; absence de preuve reste bloquée; hash établit une identité d’octets seulement, pas droits/qualité/sûreté.
- **Livrables :** dossier de provenance et rapport; interface locale de revue éventuelle uniquement si reviewer/task confirmés; preuve de séparation des tâches ou décision motivée d’absence de séparation pour le MVP.
- **Critères de sortie :** les runs acceptés possèdent les références exigées et une décision humaine datée; aucune transition automatique par score, tag ou test; dépôt de preuve, accès et rétention approuvés.
- **Effort :** 16–24 h (2–4 semaines).  
  **Actions utilisateur :** nommer reviewer/approver, autorité et séparation; approuver destination, classification, accès et rétention des preuves.  
  **Coût :** aucun service payant prévu dans la baseline; coût de revue/stockage/rétention `UNKNOWN`.

### Sprint 6 — Démo batch non-production, arrêt, observabilité minimale et sécurité

- **Objectif/tâches :** préparer une démonstration réelle batch locale seulement si target, owner, opérateur, entrées, fenêtre, limites réseau, procédures d’arrêt/retour et mandat sont approuvés; documenter la réponse aux erreurs, les statuts, les preuves et les ressources; distinguer indicateurs réellement mesurés de données absentes.
- **Tests à définir/écrire avant le code et l’essai :** prévol autorisation; panne/timeout; `NO_DATA`/`STALE`/erreur versus zéro observé; arrêt contrôlé; preuve post-run; audit de scope; rollback/retour de version autorisé, avec oracle approuvé. Aucun pentest, charge, backup/restore ou essai de production sans mandat distinct.
- **Livrables :** plan/script de démonstration versionné, rapport de prévol, preuve des résultats observés ou statut exact `BLOCKED/NOT RUN`, runbook d’arrêt/retour et dossier de risques ouverts.
- **Critères de sortie :** démonstration conforme à sa cible et à son mandat; une simulation n’est jamais présentée comme réelle; aucun listener/exposition; chaque finding et chaque état manquant est visible.
- **Effort :** 16–24 h de préparation/validation autorisée (2–4 semaines), hors attente et opérations non approuvées.  
  **Actions utilisateur :** obtenir mandat distinct; confirmer target/owner/opérateur/observateur, fenêtres, actions autorisées/interdites, preuve et procédure d’arrêt.  
  **Coût :** cloud `0` dans la variante locale; matériel/énergie/temps `UNKNOWN`; toute cible cloud ferait l’objet d’un nouveau devis/mandat.

### Sprint 7 — Recette signée, rétrospective et décision d’évolution

- **Objectif/tâches :** comparer les critères approuvés aux preuves; documenter limites, incidents, dettes, écarts, coûts mesurés et dispositions; séparer recette métier, sécurité, ML et documentation; proposer la décision d’arrêter, corriger ou planifier une V2.
- **Tests à définir avant toute correction de code :** test de régression lié à chaque défaut; critères critiques/non-régression; vérifier que simulation, `BLOCKED`, `NOT RUN` ou `REVIEW REQUIRED` ne sont pas convertis en `PASS`; tests de sécurité/accessibilité/restore seulement avec leurs mandats et oracles propres.
- **Livrables :** matrice de recette signée ou statut explicitement incomplet, dossier de preuve avec emplacement/retention approuvés, décision de clôture et triggers de V2.
- **Critères de sortie :** disposition par exigence et par cas; autorité de recette nommée; écarts/risques résiduels acceptés uniquement par l’autorité compétente; plan de maintenance attribué ou produit non remis en exploitation.
- **Effort :** 10–16 h (1–3 semaines).  
  **Actions utilisateur :** signataire effectue la recette; directeur décide clôture/abandon/V2; owners acceptent ou refusent le risque.  
  **Coût :** dépense d’hébergement local `0` prévue; temps de recette, support/maintenance et coûts résiduels `UNKNOWN`.

### Synthèse des efforts

| Sprint | Effort étudiant estimatif | Jours de 6 h | Durée indicative à 6–10 h/semaine |
|---|---:|---:|---:|
| S0 | 8–12 h | 1,3–2 | 1–2 semaines |
| S1 | 10–16 h | 1,7–2,7 | 1–3 semaines |
| S2 | 12–18 h | 2–3 | 2–3 semaines |
| S3 | 14–22 h | 2,3–3,7 | 2–4 semaines |
| S4 | 16–24 h | 2,7–4 | 2–4 semaines |
| S5 | 16–24 h | 2,7–4 | 2–4 semaines |
| S6 | 16–24 h | 2,7–4 | 2–4 semaines |
| S7 | 10–16 h | 1,7–2,7 | 1–3 semaines |
| **Total indicatif** | **102–156 h** | **17–26 jours** | **11–26 semaines**, selon capacité; attente non incluse |

## 9. Porte d’entrée avant un éventuel Sprint 1

Aucun code ne devrait être autorisé avant une décision écrite couvrant au minimum :

1. problème, bénéficiaires, valeur et cas d’usage confirmés;
2. disposition explicite des 25 exigences R15 et de la recommandation R16/Q-075;
3. propriétaires, approbateur de baseline, signataire de recette et responsables par fonction;
4. choix documenté du scénario C0/C1, finalité, droits, provenance et mapping; pas de traitement si une porte manque;
5. environnement et machine effectivement disponibles, capacité/couts et cible locale/non-production;
6. stack/runtime/store/runner, version/licence et plan de sécurité approuvés;
7. exigences et critères de test relus **avant** l’implémentation, avec owner, opérateur, preuves et statut gouverné;
8. mandat distinct pour chaque test, entraînement, accès cible ou démonstration réelle.

Si un point obligatoire est manquant, le plan s’arrête à `BLOCKED`, ou se limite à une simulation C0 explicitement marquée et autorisée. Une simulation ne valide pas le chemin réel.

## 10. Références utilisées

- [R16 — cahier des charges](../11_CAHIER_DES_CHARGES/R16_CAHIER_DES_CHARGES_EM_MLOPS_DEPLOY.md), [R16 — comparaisons et portes](../11_CAHIER_DES_CHARGES/R16_DECISIONS_ET_PORTES.md), [R16 — revalidation des sources](../11_CAHIER_DES_CHARGES/R16_REGISTRE_REVALIDATION_SOURCES.md).
- [R15 — exigences candidates](../10_SYNTHESE_ET_TRACABILITE/R15_MATRICE_TRACABILITE.md); [R14 — stratégie de tests](../09_UX_TESTS_ET_QUALITE/R14_STRATEGIE_TESTS_ET_RECETTE.md) et [matrice de preuves](../09_UX_TESTS_ET_QUALITE/R14_MATRICE_PREUVES_DEMO.md).
- [R3 — cas d’usage](../04_PRODUIT_ET_SPECIFICATIONS/R3_CHOIX_CAS_USAGE_DEMO.md) et [objectifs/KPI](../04_PRODUIT_ET_SPECIFICATIONS/R3_OBJECTIFS_ET_KPI.md); [R11 — coûts et responsabilités](../08_INFRASTRUCTURE_ET_COUTS/R11_REGISTRE_PRIX_ET_RESPONSABILITES.md).
- Registre central des sources : [SRC-213](../02_RECHERCHE_ET_SOURCES/REGISTRE_SOURCES.md) (Azure), [SRC-214](../02_RECHERCHE_ET_SOURCES/REGISTRE_SOURCES.md) (Google Cloud), [SRC-215](../02_RECHERCHE_ET_SOURCES/REGISTRE_SOURCES.md) (AWS), [SRC-216](../02_RECHERCHE_ET_SOURCES/REGISTRE_SOURCES.md) (SBEE). Snapshots consultés le 28-10-2026; revalider les sources avant toute décision d’achat/hébergement.

**Statut final :** roadmap de planification seulement. Elle ne constitue ni un cahier des charges approuvé, ni une décision d’architecture, ni un budget, ni un GO d’implémentation/test/déploiement.
