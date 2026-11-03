# Sprint 1-02 — Baseline technique, versions candidates et environnement local

**Place :** Sprint 1 → deuxième sous-sprint documentaire  
**Mapping :** préparation de la pile nécessaire au socle P2, selon le PDF v3.0 pp. 11–14.  
**État :** `VALIDATED_BY_USER` le 3 novembre 2026 pour cette fiche documentaire; aucune version n’est installée, verrouillée ou testée sur la machine utilisateur.  
**Dépend de :** Sprint 1-01 pour les prérequis et les frontières P1–P6.

## 1. But et règle de décision

Mettre en regard les outils prescrits par le PDF, leurs versions candidates étudiées le 3 novembre 2026 et les informations rapportées du PC Windows. Le résultat est une matrice de compatibilité documentaire et une liste de décisions à prendre avant toute préparation de l’environnement.

**Ne pas confondre :**

- le **choix de famille d’outils** documenté dans le PDF (Django, SQLite, MLflow, ONNX Runtime, scikit-learn, pytest, etc.);
- une **version candidate** issue du mémo technique;
- un **lockfile** ou une compatibilité complète (aucun n’existe ici);
- un **test sur le PC** (aucun n’a été exécuté);
- une **autorisation d’installation** (elle n’est pas accordée par la documentation Sprint 1).

Les snapshots du mémo technique sont datés du 3 novembre 2026 et ses liens/sources y sont consignés. Aucune nouvelle recherche Web/GitHub ni validation dynamique n’est effectuée par cette fiche; les versions devront être revalidées si le dossier est réutilisé plus tard, avant une implémentation ou un verrouillage.

## 2. Source officielle des outils

Le PDF décrit, dans le Tableau 8 (pp. 12–13), le stack retenu en principe; le Tableau 7 (p. 11) définit les composants de l’architecture. Le tableau ci-dessous reprend ces choix sans inventer une stack parallèle.

| Couche | Orientation du PDF | Phase d’usage annoncée / limite |
|---|---|---|
| Interface Web | Django 5.2 LTS; application rendue côté serveur. | Socle P2; local, lié à `127.0.0.1`. |
| CLI | Python, `argparse` (bibliothèque standard), CLI `emmlops`. | Socle P2; mêmes services applicatifs que le Web. |
| Métadonnées de l’application | SQLite. | Socle P2; distincte de la base de suivi MLflow. |
| Tracking d’expériences | MLflow OSS. | Intégration du runner en P3; ne pas créer/installer la base MLflow en P2/Sprint 1. |
| Inférence de référence | ONNX Runtime CPU, format ONNX. | P4; aucune inférence ou vérification d’artefact dans ce cycle. |
| Entraînement/évaluation | scikit-learn; pandas et NumPy pour les données. | P5; aucune donnée/modèle chargée, aucun entraînement. |
| Tests | pytest, tests unitaires/contrat/scénarios sur fixtures synthétiques. | Le plan et les cas futurs sont documentés; rien n’est exécuté. |
| Qualité/versionnement | Git, Ruff et mypy. | L’outil ou fournisseur CI est à identifier selon le PDF; dépôt local non présumé. |
| Rapports | Markdown et JSON versionné. | Génération du socle P2; format exact soumis aux livrables P1. |
| Serving futur | FastAPI, BentoML ou MLflow serving cités comme options d’évolution. | Hors P2; aucun endpoint/API synchrone justifié ici. |

Le PDF garde ses choix fonctionnels et ses phases. Si un candidat récent diverge du choix officiel (p. ex. framework majeur, base ou mode d’exécution), il est exclu de la baseline plutôt que substitué silencieusement.

## 3. Versions candidates documentées (mémo du 3 novembre 2026)

| Composant/version candidate | Rôle et preuve documentaire disponible | Limite ou décision restant ouverte |
|---|---|---|
| CPython standard 3.14.10 | Recommandation candidate de `Documentation/05-RECHERCHE-TECHNIQUE-ET-RECOMMANDATIONS.md`; le mémo relève les versions Windows et la compatibilité avec les candidats récents. | Non confirmé sur le PC; pas de décision d’installation, version complète de stack non résolue. |
| Django 5.2.18 LTS | Dernier correctif 5.2 relevé dans le mémo; branche 5.2 LTS conforme à la famille prescrite par le PDF. | Version exacte à confirmer avant le futur lockfile; ne pas remplacer par Django 6.1 sans décision tracée. |
| SQLite (standard/Python et paquet système selon choix futur) | PDF prescrit SQLite pour métadonnées applicatives; l’usage Python peut recourir au module standard `sqlite3`. | Version SQLite embarquée/environnement non inventoriée; schéma/ORM/migrations dépendants de P1. |
| MLflow OSS complet 3.17.2 | Version candidate/documentation de tracking; le mémo distingue `mlflow` complet de `mlflow-skinny`. | P3, pas P2; version et backend à revalider lorsqu’une tâche P3 sera autorisée. |
| ONNX Runtime CPU 1.31.1 | Wheel Windows x64/CPython 3.11 et 3.14 signalée dans le mémo; fournisseur CPU, non GPU. | P4; artefact ONNX exact et entrée/sortie non vérifiés; ne pas télécharger/charger. |
| NumPy 2.5.4 + pandas 3.1.0 + SciPy 1.18.1 | Ensemble candidat documenté pour Python 3.14; wheels Windows associées et métadonnées examinées dans le mémo. | Incompatible en partie avec Python 3.11 : NumPy 2.5.4 et SciPy 1.18.1 exigent Python ≥3.12; résolution complète non testée. Usage principalement P5. |
| scikit-learn 1.9.1 | Candidat documenté; le mémo relève Python ≥3.11 et wheels Windows x64 pour les séries vérifiées. | Usage P5; toutes les dépendances transitives doivent être résolues et relues avant installation. |
| Candidats Python 3.11 : NumPy 2.4.6 + SciPy 1.17.0 | Le mémo identifie des versions de ces bibliothèques avec exigence Python ≥3.11 et wheels Windows CPython 3.11. | Ce n’est pas un lockfile pour l’ensemble, pas une décision de conserver Python 3.11. |
| pytest 9.1.1, Ruff 0.17.3, mypy 2.4.1 | Versions de développement candidates citées dans le mémo pour le scénario Python 3.14. | Aucune installation ni validation; CI provider à identifier plus tard comme le demande le PDF. |
| Python 3.11.18 | La source Python consultée par le mémo l’indique comme publication de sécurité du 25 octobre 2026. | Le mémo précise l’absence d’installateur Windows officiel pour cette version; ce n’est pas la version rapportée sur le poste et pas une recommandation d’installation. |

**État global des versions :** candidates, non adoptées et non verrouillées. Il n’existe pas de manifeste de dépendances, `requirements.txt`, `pyproject.toml`, lockfile, conteneur ou environnement virtuel créé par ce sous-sprint.

## 4. Comparaison CPython 3.14 / Python 3.11 rapporté

| Point | Option 3.14 | Option 3.11 rapportée | Constat documentaire et effet |
|---|---|---|---|
| Présence sur le PC | Non rapportée; il n’est pas établi qu’elle soit installée. | Le rapport liste une entrée Python 3.11 et CPython 3.11.15 fourni par uv. | Les sondes standards sont limitées; archi/versions exactes à confirmer si et quand le porteur autorise une vérification. |
| Django 5.2 LTS | Le mémo relève la prise en charge Python 3.14 depuis la série 5.2.8. | Prise en charge documentée de Python 3.11 par la série 5.2. | Les correctifs exacts sont à revalider au moment d’un choix. |
| NumPy/SciPy | NumPy 2.5.4 et SciPy 1.18.1 sont les candidats récents du mémo. | Ces deux versions candidates ne conviennent pas à Python 3.11; les alternatives identifiées sont NumPy 2.4.6/SciPy 1.17.0. | Éviter de mélanger un Python choisi à des versions d’autres branches; résoudre le couple complet plus tard. |
| pandas/scikit-learn | Candidats 3.1.0/1.9.1; roues documentées dans le mémo. | pandas 3.1.0 et scikit-learn 1.9.1 ont des wheels CPython 3.11 Windows x64 relevées. | Leur présence n’établit pas que la résolution complète avec toutes les dépendances fonctionne. |
| ONNX Runtime | Candidat CPU 1.31.1 et wheel cp314 signalés. | Candidat CPU 1.31.1 et wheel cp311 Windows x64 signalés. | P4; aucune vérification locale ou hors-ligne dans Sprint 1. |
| Ressources et usage | Installation future potentielle si autorisée; demande de capacité à confirmer. | Option potentiellement présente via le rapport, mais état/compatibilité non vérifiés. | Pas de benchmark, pas de mesure ou garantie de performance. |

**Règle de choix :** ne pas sélectionner uniquement parce qu’un interpréteur est déjà rapporté. Comparer support, wheels, dépendances, architecture Windows, maintenance et politique d’installation; enregistrer le responsable de la décision. Si une incompatibilité ou une inconnue empêche la décision, statut `BLOCKED` ou `À DÉCIDER`.

## 5. État machine rapporté et limites

Source : `Documentation/04-ETAT-INITIAL-ENVIRONNEMENT.md`, résumé du diagnostic remis par l’utilisateur le 3 novembre 2026. Valeurs déclarées, non vérifiées indépendamment :

| Élément rapporté | Valeur | Limite de l’information |
|---|---|---|
| OS | Windows 11 Professionnel; libellé 26H2; build de base 26300; 64 bits. | Canal exact et build complet inconnus. |
| Machine | HP ProBook 450 G5; Intel Core i5-8250U; 4 cœurs/8 processeurs logiques. | Rapport utilisateur, pas de vérification sur le matériel. |
| RAM | 23,86 GiB installés; 3,11 GiB disponibles lors du relevé. | Valeur disponible instantanée, pas une mesure de capacité pour un run. |
| Graphique | Intel UHD Graphics 620. | Aucun NVIDIA dédié n’est présumé; le PDF prévoit la voie CPU. |
| Disque C: | NTFS fixe/local; 237,62 GiB total; 17,5 GiB libres à la collecte. | Mesure datée; aucun volume externe établi. |
| Python | Lanceur `py`; entrées 3.11 et CPython 3.11.15 via uv rapportées. | Sondes standards indisponibles/limitées; architecture et packages non vérifiés. |
| Outils | PowerShell 5.1 x64; Git for Windows 2.53.0; VS Code 1.143.1 x64. | Présence rapportée; ne prouve pas dépôt/configuration/autorisation. |

Le texte du rapport comporte des caractères mal encodés; l’inventaire des interpréteurs est incomplet. Le JSON source n’est pas recopié dans ce dossier. L’ancienne version du script de collecte Windows ne doit pas être relancée. Aucun nouveau diagnostic n’est demandé, aucun accès/commande machine n’est effectué, et la présence de Git ne prouve pas qu’un dépôt existe.

### Ressources et coûts — portée limitée

Le PDF décrit un développement local et un chemin de référence CPU. Sprint 1-02 n’ajoute donc pas de comparaison d’hébergeurs, d’offre cloud, de GPU, de coûts d’API ou de service managé. Les coûts du poste existant (amortissement, énergie, entretien, sauvegarde) et le coût éventuel d’une installation future restent `UNKNOWN`; le rapport ne donne ni tarif électrique applicable au compteur ni preuve d’autorisation d’usage. Aucun budget, seuil, achat ou dépense n’est proposé. Les prix d’hébergement de l’ancienne fiche S1 restent historiques et ne sont pas reconduits comme options P2.

## 6. Tâches documentaires, entrées et sorties

### Travail à accomplir lors du sous-sprint

1. Relire le Tableau 8 du PDF et associer chaque famille d’outils à sa phase officielle.
2. Vérifier que la matrice du mémo sépare versions exactes, patchs, wheels, dépendances, licences et date de consultation.
3. Comparer les candidats 3.14/3.11 sans produire de lockfile ni trancher pour l’utilisateur.
4. Consigner les préconditions d’installation futures : version/architecture, chemin, volume, droits, isolement, validation, rollback; les laisser en `À DÉCIDER` si non documentées.
5. N’inscrire aucune offre cloud, plateforme externe, coût de service, modèle ou dataset dans le backlog actif P2 sans instruction nouvelle et source du PDF.

### Entrées

- PDF v3.0 pp. 11–14;
- mémo technique versionné et daté;
- état initial et rapport PC déjà reçu;
- statut des documents P1 tels qu’attestés par Sprint 1-01.

### Livrables futurs

- matrice composant → choix officiel → phase → version candidate → environnement ciblé → preuve source → inconnue;
- note de compatibilité CPython 3.14/3.11 et décision requise;
- fiche de préparation locale avec valeur rapportée vs valeur à confirmer;
- liste de conditions préalables à tout futur lock/install, sans fournir de commandes d’installation ni les exécuter.

## 7. Rôles et garde-fous

- **Agent :** analyse documentaire et traçabilité seulement; aucun package, fichier de configuration produit ou commande créée.
- **Utilisateur/porteur :** revue du document et corrections de vocabulaire/périmètre.
- **Directeur :** décisions sur l’environnement ou toute exception à la baseline officielle, si requis; aucune décision n’est imputée sans réponse explicite.
- **Aucune action sur Windows :** ne pas lancer PowerShell, `py`, `pip`, `uv`, `git`, VS Code ou tout autre outil sur le poste.
- **Aucun dépôt/CI :** le PDF nomme Git et une pipeline CI à identifier; le fournisseur CI n’est pas sélectionné, et l’absence de dépôt local reste un fait limité au workspace agent.
- **Aucun téléchargement ou service :** toutes les versions, packages, modèles et datasets ne sont que des références documentaires.
- **R5 :** ne pas ouvrir/lire/hash/parse d’artefact R5 non-Markdown; les métriques `RAW_CODE_ONLY` n’entrent pas dans l’évaluation du socle P2.

## 8. Questions, risques et critères de sortie

### Questions ouvertes

- Quelle version Python et quelle architecture Windows sont acceptables pour le futur environnement autorisé?
- La pile de dépendances complète est-elle résolue pour le couple choisi? À ce stade, non.
- Le poste actuel est-il disponible/autorisé, et ses capacités actuelles correspondent-elles au rapport? Inconnu.
- Quels outils P5 (pandas/NumPy/scikit-learn) doivent être installés seulement à leur phase, plutôt que dans le socle P2?
- Quelle décision de Directeur est requise avant toute installation locale ou tout changement à la famille d’outils du PDF?

### Risques et mesures

| Risque | Mesure |
|---|---|
| Employer des versions candidates incompatibles entre elles | Tracer les exigences Python/wheels; garder la pile non résolue jusqu’à une validation complète future. |
| Croire que le rapport PC prouve l’installation ou la capacité | Étiqueter chaque valeur `FAIT RAPPORTÉ`; aucun test ou benchmark. |
| Confondre base SQLite d’application et base MLflow | Documenter deux responsabilités et deux phases; P2 reste application/catalogue, MLflow arrive en P3. |
| Installer un paquet hors de la phase ou sans permission | Aucun paquet installé; les installations exigent instruction séparée. |
| Introduire une technologie simplement parce qu’elle est récente/populaire | S’en tenir au Tableau 8, conserver ses étapes prévues et marquer toute divergence. |

### Critères de sortie

- [x] Chaque choix de famille d’outils P2 est tracé au PDF.
- [x] Les candidats de versions sont liés au mémo daté et étiquetés non adoptés/non testés.
- [x] Les scénarios Python 3.14 et 3.11 et leurs incompatibilités connues sont distingués.
- [x] Le rapport machine est résumé avec date et limites; aucune collecte n’est refaite.
- [x] Les phases P3–P6 et options hors PDF sont exclues du périmètre P2.
- [x] Les inconnues et autorisations futures sont visibles.
- [x] Aucune installation, commande, test, téléchargement, service ou opération système n’a été réalisé.

**Porte de sortie :** livrer la matrice et les inconnues à Sprint 1-03. Les éléments dépendant de P1 ou d’une autorisation restent `BLOCKED`; ne pas transformer une proposition en décision et ne pas préparer de commande d’installation.
