# Sprint 1 — Stack, versions, machine et coûts

**Projet :** EM MLOps Deploy  
**Version du document :** 0.1 — rédaction préparatoire  
**Date :** 28 octobre 2026  
**Statut actuel :** fiche historique du 28 octobre 2026, conservée sans suppression; son contenu, ses estimations et ses options ne constituent pas la baseline active. La nouvelle documentation de Sprint 1 se trouve dans [`SPRINT_1/`](SPRINT_1/README.md), rédigée après la validation utilisateur de Sprint 0 le 3 novembre 2026.  
**Dépendance historique :** décision de cadrage S0 selon l’ancienne planification; ne pas l’interpréter comme une décision ou une autorisation actuelle.  
**Effort planifié conservé :** 10–16 h, environ 1–3 semaines à 6–10 h/semaine, hors attente du Directeur. Aucun coût monétaire du temps du stagiaire n’est calculé.

> **Portée stricte.** S1 compare des options et rassemble des preuves documentaires. Il ne sélectionne pas à la place du Directeur, et n’autorise ni accès interne ou inspection du poste, installation, téléchargement de modèle, exécution de script, test produit, compte, service, achat, transfert de données, publication ou déploiement. Les tests mentionnés sont des cas à concevoir avant un éventuel code futur; aucun n’est exécuté ici.

## 1. But et résultat de S1

S1 prend les réponses et limites décidées en S0, puis prépare un dossier permettant au Directeur d’arbitrer **quelle pile technique mérite une spécification ultérieure**, avec quelles versions candidates, sur quel environnement possible, pour quelles données, dans quelle région et à quel coût direct indicatif.

S1 doit distinguer trois niveaux :

1. **Faits documentaires et caractéristiques rapportées** : versions/licences/prix publiés et matériel communiqué, avec sources et dates.
2. **Recommandations candidates** : local-first, CLI, manifeste JSON, CPU-only et première baseline tabulaire; elles ne sont pas des choix approuvés.
3. **Décisions du Directeur** : environnement, stack, modèle, stockage, région, budget, transfert et prochain mandat. Une décision est datée, liée à la version exacte du dossier et à son périmètre.

### Sortie attendue

- une matrice d’options et de critères adaptés au périmètre que le Directeur a confirmé en S0;
- un inventaire des versions candidates, licences et dépendances documentées, avec les éléments restant à revalider;
- une fiche de capacité du HP remplie par le Directeur ou maintenue `UNKNOWN`;
- une comparaison séparant CPU local, GPU facultatif, bases, plateformes managées et hébergement;
- des estimations de coûts publics datées, avec devise, hypothèses, taxes/FX, limites et postes exclus;
- un dossier de décision qui expose les options retenues, modifiées, différées ou rejetées par le Directeur — ou qui reste `DECISION_PENDING`.

**S1 ne fait pas de test de compatibilité sur le poste et ne vérifie pas matériellement ses caractéristiques.** Une compatibilité référencée par la documentation n’est pas un test réussi dans l’environnement EM.

## 2. Entrées, préconditions et état de S0

### 2.1 Entrées attendues

| Entrée | Vérification documentaire | Règle si absente |
|---|---|---|
| Décision de S0 sur le besoin, bénéficiaire et périmètre | Référence/version/date de la réponse du Directeur; inclusions, exclusions et critères de valeur. | Pas de choix technique final; comparer uniquement les branches explicitement ouvertes. |
| Formulaire de dispositions R15 | Les 25 IDs restent identifiables; les réponses et réserves du Directeur sont reprises sans réinterprétation. | Toute exigence non tranchée reste `CANDIDATE/OPEN`; ne pas la traiter comme acceptée. |
| Réponses à Q-074/Q-075, si reçues | Distinguer approbation du dossier, recommandation MVP et autorisation d’une activité précise. | Q-074/Q-075 restent `OPEN`; aucune adoption/GO n’est inférée. |
| Contraintes données/modèle | État de C1/C0, finalité/droits/mapping, transferts interdits ou étudiables. | C1 reste bloqué pour un nouvel usage; aucune donnée ne circule. |
| Autorisation relative à la machine | Confirmation écrite du Directeur ou fiche vierge à lui soumettre. | Le poste reste une ressource rapportée, non inspectée et non garantie. |
| Budget ou plafond, s’il existe | Montant, devise, période, traitement HT/TTC, autorité et postes couverts. | Budget/TCO `UNKNOWN`; aucune offre ne peut être retenue au seul vu d’un prix public. |

Le présent dossier peut être préparé sans que ces réponses soient reçues; les sections dépendantes doivent alors porter explicitement `UNKNOWN`, `OPEN` ou `BLOCKED`. Le travail documentaire n’est pas un contournement de la porte S0.

### 2.2 Conventions de statut

- `FACT — SOURCE DATÉE` : information publiée; limitée à la source et à sa date.
- `REPORTED — TO CONFIRM` : caractéristique rapportée par une personne, non vérifiée matériellement.
- `RECOMMENDED / CONDITIONAL` : proposition pour arbitrage, non choisie.
- `OPEN / UNKNOWN` : fait interne ou décision non confirmé.
- `BLOCKED` : précondition obligatoire absente; aucun passage à l’opération.
- `DECIDED BY DIRECTOR` : décision écrite, date, version et périmètre consignés; ne s’étend pas hors de ce périmètre.

## 3. Règles de gouvernance et garde-fous

### 3.1 Rôles du projet

| Personne | Rôle dans S1 | Décisions qui lui appartiennent |
|---|---|---|
| **Directeur d’EM Consulting Bénin** | Bénéficiaire de la solution; référent métier et technique/ML; arbitre la pile et les coûts; fournit ou autorise les informations internes pertinentes. | Besoin, machine, périmètre, données, version, transfert, modèle, stockage, région, budget, fournisseurs, preuves, acceptation et suite. |
| **Stagiaire / porteur** | Recherche les sources, prépare les comparaisons, renseigne les questions, documente les hypothèses et propose les scénarios. | Aucune décision de sélection, autorisation, achat ou accès; il ne réalise que les tâches autorisées par le Directeur. |

Toute question d’arbitrage de S1 est adressée au Directeur. Aucun rôle générique d’owner/propriétaire, d’approbateur tiers, de finance, d’IT ou de sécurité n’est ajouté à l’équipe. Si le Directeur juge une validation externe nécessaire, il la décide séparément et son intervenant n’est pas un troisième rôle du projet.

### 3.2 Règles immuables pour S1

- `R5` reste `RAW_CODE_ONLY`; `result=-1/1` reste opaque. Ne pas ouvrir, lire, hasher ou parser d’artefact R5 non-Markdown.
- Le script d’évaluation amont d’un modèle ouvert signalé par l’utilisateur n’a pas de chemin, version, provenance, licence ou résultat vérifiés dans ce travail. **Ne pas l’exécuter.** S1 peut seulement inscrire les informations à demander avant un éventuel réemploi.
- Aucune performance ML réelle n’est démontrée par une simulation, une fixture ou une comparaison documentaire.
- Aucun test produit R14 n’est documenté comme exécuté; les cas de tests futurs doivent être écrits avant le code et n’ont besoin d’être exécutés qu’avec une autorisation distincte.
- Aucun transfert ou accès n’est implicite. Toute externalisation exige la permission du Directeur pour le fichier exact, l’usage, la destination/région, les conditions, la durée, les accès, le backup et la sortie.
- Aucun GPU NVIDIA n’est présumé. CPU local est la piste candidate par défaut uniquement pour une baseline tabulaire; ce n’est pas une approbation de traitement.
- Prix, versions, régions et licences sont des snapshots documentaires datés du 28 octobre 2026 (ou date indiquée). Les revalider avant un choix, un devis, un verrouillage ou une action.

## 4. Carte S1 et découpage en sous-sprints

Les sept sous-sprints forment une séquence documentaire. Ils totalisent **10–16 h** :

| Sous-sprint | Sujet | Effort indicatif | Résultat principal |
|---|---|---:|---|
| **S1.1** | Revue des entrées S0 et gel du périmètre de comparaison | 1–2 h | Cahier des critères de comparaison et questions à transmettre au Directeur. |
| **S1.2** | Fiche de capacité et permission du poste local | 1,5–2,5 h | Fiche machine remplie ou `UNKNOWN/BLOCKED`; aucun accès machine. |
| **S1.3** | Stack logicielle, versions, licences et dépendances | 2–3 h | Matrice runtime/CLI/ML/tests/frameworks et dépendances candidates. |
| **S1.4** | Données, persistance, bases, tracking et interface | 1,5–2,5 h | Comparaison JSON/SQLite/PostgreSQL/Supabase/Render, MLflow/DVC/KFP et UI conditionnelle. |
| **S1.5** | Hébergement, région, sécurité et coût direct | 2–3 h | Scénarios local/régional/managé, coûts datés, frais exclus, taxes/FX et portes de transfert. |
| **S1.6** | Choix et récupération d’un modèle | 1–2 h | Procédure de provenance/licence/format/accès/coût; script amont maintenu non exécuté. |
| **S1.7** | Dossier de décision, critères/tests à écrire et porte de sortie | 1–2 h | Synthèse à arbitrer par le Directeur; statut de sortie, sans installation ni GO produit. |
| **Total** |  | **10–16 h** | **1–3 semaines** à 6–10 h/semaine, hors attente du Directeur. |

Charge basse : 1 + 1,5 + 2 + 1,5 + 2 + 1 + 1 = **10 h**. Charge haute : 2 + 2,5 + 3 + 2,5 + 3 + 2 + 1 = **16 h**. La durée ne comprend pas les délais de réponse ou d’arbitrage. Aucun taux monétaire n’est appliqué aux heures du stagiaire.

## 5. Sous-sprints détaillés

### S1.1 — Revue des entrées S0 et critères de comparaison

**But.** Vérifier que la comparaison technique répond au besoin et aux limites définis par le Directeur, et non à une architecture choisie d’avance.

**Travail documentaire du stagiaire**
1. Relever la décision/version S0, les réponses et ce qui reste ouvert.
2. Définir les critères de comparaison adaptés au périmètre : adéquation au besoin, ressources réellement confirmées, licences, complexité, localisation, données, coût direct, réversibilité, sécurité, sauvegarde et support.
3. Séparer critères éliminatoires (permission, transfert interdit, budget plafond, localisation non acceptable) des préférences (CLI vs Web, SQL vs JSON).
4. Enregistrer les propositions de R4/R6/R16 comme options et non comme critères déjà approuvés.

**Questions adressées au Directeur**
- Quelle réponse S0 autorise cette comparaison documentaire et quelle version fait foi?
- Quels critères sont obligatoires : localité des données, usage hors ligne, langue, interface, persistance, plafond, sauvegarde, support?
- Quel plafond ou quelle devise pouvons-nous employer pour une simple comparaison indicative? Si inconnu, le laisser tel quel.

**Livrables.** Fiche `critère / priorité du Directeur / justification / preuve nécessaire / effet si absent`; journal des inconnues et exclusions; lien avec S0-DEC-06.

**Critère de sortie.** La matrice compare seulement des scénarios pertinents au besoin confirmé. Si S0 est encore `DECISION_PENDING`, S1 reste une comparaison exploratoire marquée `PROPOSITION — NON APPROUVÉE`.

**Effort.** 1–2 h. **Coût direct :** aucun service/achat.

### S1.2 — Fiche machine, capacité et permission d’usage

**But.** Établir si le poste local est une option de planification, sans inspecter ni accéder à la machine.

**Faits rapportés, non vérifiés**
- HP ProBook 450 G5.
- Intel Core i5-8250U communiqué, exactitude à confirmer par le Directeur.
- Environ 24 Go de RAM communiqués, configuration à confirmer.
- Aucun GPU NVIDIA dédié n’est établi; ne pas en présumer.

**Travail documentaire du stagiaire**
1. Préparer une fiche à remplir par le Directeur; ne pas ouvrir de session, parcourir un disque ou collecter d’identifiants.
2. Consigner le CPU exact, système d’exploitation/architecture, RAM réellement disponible, espace libre sur le disque projet, disponibilité/horaires, alimentation, politique de sauvegarde et usage autorisé.
3. Expliquer que l’espace libre, le système et l’affectation sont requis pour un sizing; sans preuve, maintenir `UNKNOWN`.
4. Comparer uniquement un profil CPU indicatif, sans promettre temps d’exécution ou performance. Le jeu décrit dans les sources comme 11 055 lignes × 30 variables ne constitue pas un benchmark sur ce poste.

**Questions au Directeur / fiche à compléter**

| Élément | Information à confirmer par le Directeur | État actuel |
|---|---|---|
| Affectation et autorisation | Le poste peut-il être affecté au projet; quel usage précis est permis? | `UNKNOWN` |
| Modèle | HP ProBook 450 G5, rapporté; confirmation écrite. | `REPORTED — TO CONFIRM` |
| CPU | Intel Core i5-8250U rapporté; CPU exact à confirmer. | `REPORTED — TO CONFIRM` |
| RAM | Environ 24 Go rapportés; RAM installée/disponible à confirmer. | `REPORTED — TO CONFIRM` |
| OS / architecture | Version, édition, architecture et restrictions d’installation. | `UNKNOWN` |
| Espace libre | Volume disponible pour environnement, données autorisées et artefacts. | `UNKNOWN` |
| Disponibilité | Fenêtres d’usage, durée, priorité du poste et disponibilité de l’alimentation. | `UNKNOWN` |
| GPU | Aucun NVIDIA présumé; préciser si un matériel dédié existe et est autorisé. | `UNKNOWN / NON PRÉSUMÉ` |
| Réseau | Restrictions d’accès/sortie, sans inspection réseau en S1. | `UNKNOWN` |
| Sauvegarde | Destination, accès et rétention du poste/projet. | `UNKNOWN` |

**Livrables.** Fiche machine avec source de chaque donnée; décision du Directeur `LOCAL CPU ACCEPTABLE FOR DESIGN / NOT AVAILABLE / UNKNOWN`; contraintes d’accès et de réseau en attente.

**Critère de sortie.** Une capacité n’est appelée « confirmée » qu’après réponse explicite du Directeur. Sans cette réponse, la comparaison se poursuit avec une branche `poste indisponible/unknown`; aucun inventaire ou accès matériel n’est lancé.

**Effort.** 1,5–2,5 h. **Coût direct :** aucun achat; électricité, amortissement, disque et support restent `UNKNOWN`.

### S1.3 — Stack logicielle, versions, licences et dépendances

**But.** Comparer une stack locale minimale à ses alternatives, en documentant versions, licences, dépendances et inconnues sans rien installer.

#### Matrice de stack candidate

| Couche / option | Proposition ou version documentaire au 28-10-2026 | Licence et dépendances | Avantages / limites / décision réservée |
|---|---|---|---|
| **Runtime Python** | Python 3.14.10, publié le 25-10-2026; environnement virtuel à proposer si cette version est retenue. | PSF License v2; pas de frais de licence logicielle. Bibliothèques standard `argparse`, `pathlib`, `csv`, `json`, `sqlite3` évitent des paquets additionnels pour les fonctions de base. | Version candidate; système réel et compatibilité à confirmer avant verrouillage. Aucun runtime installé. |
| **CLI** | Python `argparse` + rapport local (Markdown/JSON), baseline d’étude. | Bibliothèque standard Python; Typer est une alternative de confort non nécessaire. | Faible surface et pas de listener Web; tâches réelles à confirmer par le Directeur. |
| **ML tabulaire** | scikit-learn 1.9.1; LogisticRegression comme baseline candidate CPU; RandomForest seulement si le Directeur souhaite une comparaison. | BSD 3-Clause. Dépendances minimales publiées : NumPy ≥1.24.1, SciPy ≥1.10.0, Narwhals ≥2.0.1, joblib ≥1.4.0, threadpoolctl ≥3.5.0. Wheels Windows x64 / Python 3.14 référencées sur PyPI. | Compatibilité documentaire, non installée/non testée ici. Verrouillage et revue de toutes les licences transitives requis après choix. Aucune performance démontrée. |
| **Entrées/sorties** | CSV local autorisé + manifeste JSON versionné + rapport. | Modules standards, sans frais de licence; Pandas non requis à ce stade. | Références plutôt que copie de données par défaut; format et emplacement à arbitrer. |
| **Tests** | `unittest` de la bibliothèque Python comme candidat minimal; `pytest` alternative à étudier. | Versions et licences transitives à revalider avant adoption. | S1 ne crée ni code ni test produit; les cas et oracles devront être définis/écrits avant le code futur. |
| **SQLite** | Fichier DB local uniquement si le besoin d’index/requêtes l’exige. | `sqlite3` est inclus dans la bibliothèque standard Python; SQLite est sans frais de licence. | Très simple pour un usage local; sauvegarde cohérente, rétention et accès restent à définir. |
| **PostgreSQL** | 18.6, version mineure stable courante observée; 19 est RC1 et n’est pas candidat production à ce snapshot. | Licence PostgreSQL permissive, sans frais de licence moteur; extensions et dépendances à examiner selon usage. | Moteur relationnel local ou hébergé. Administration, patching, backup, identité, durcissement et support ne sont pas gratuits. |
| **Django Web — conditionnel** | Django 5.2.18 LTS, support étendu annoncé jusqu’en avril 2028; 6.1.2 était la version la plus récente observée. | BSD; pas de frais de licence pour le framework. Dépendances d’application à verrouiller et auditer. | À étudier seulement si le Directeur confirme un parcours Web; implique serveur, identité, sessions, sécurité et coût d’hébergement. |
| **MLflow OSS — option conditionnelle** | 3.17.2 observé dans la comparaison R4/R6; tracking et Model Registry. | Apache-2.0 pour le dépôt OSS; pas de frais de licence pour le code OSS. Dépendances exactes et support à revalider. | Pour collaboration/multi-runs/registry confirmés; backend SQL et artifact store distincts, permissions, backup et exploitation à prévoir. Pas une DB ni un hébergeur. |
| **DVC OSS — option conditionnelle** | 3.67.1 observé dans R6 pour versionnement Git-natif data/pipelines. | Apache-2.0 pour le dépôt DVC OSS; remote, cache, DVC Studio/GTO et leurs conditions sont distincts à vérifier. | À étudier si le versionnement de fichiers/pipelines répond à un besoin démontré; destination, credentials et transferts sont des décisions séparées. |
| **Kubeflow Pipelines — V2** | 2.17.3 observé dans R4. | Apache-2.0 pour KFP OSS; Kubernetes, images, cluster, stockage, réseau et exploitation sont des charges distinctes. | Requiert un contexte orchestration distribué; disproportionné pour un workflow local sans cluster/capacité confirmés. |
| **API/serving** | Aucun framework retenu; FastAPI/BentoML restent comparateurs conditionnels. | Licences et dépendances des versions exactes à revalider au choix. | Un endpoint crée une surface réseau et des besoins d’identité, monitoring, support, santé et rollback; aucun besoin synchrone n’est présumé. |
| **LLM / deep learning** | Hors baseline connue; aucune nécessité documentée. | Dépendances, poids, licences, GPU et termes fournisseur seraient à revoir. | Ne pas introduire de modèle volumineux ou service externe sans besoin, benchmark autorisé et validation du Directeur. |

**Aucune installation ni résolution de dépendances n’est effectuée.** La version minimale publiée d’une dépendance n’est pas un lockfile pour le projet; la licence principale d’un dépôt ne couvre pas automatiquement les poids, les données, les images ou toutes les dépendances transitives.

**Questions au Directeur**
- Python 3.14.10 est-il admissible comme version candidate à vérifier, ou une contrainte d’environnement impose-t-elle une autre version?
- La première tranche doit-elle rester CLI/rapport ou un besoin concret justifie-t-il Django/API?
- Un besoin de collaboration/multi-runs justifie-t-il MLflow, ou un manifeste local suffit-il?
- Un besoin de versionnement Git-native de jeux/pipelines justifie-t-il DVC?
- Les versions et licences candidates sont-elles acceptables comme base de comparaison, ou faut-il d’autres contraintes?

**Livrables.** Matrice stack, liste des composants retenus pour la comparaison, licences principales, dépendances directes, questions de compatibilité et de support; aucune ADR finale sans décision écrite.

**Effort.** 2–3 h. **Coût direct :** aucun paquet installé/acheté; une revue complète de la supply chain ne fait pas partie de S1 sans mandat supplémentaire.

### S1.4 — Données, persistance, base, tracking et interface

**But.** Distinguer les couches et choisir quels scénarios le Directeur souhaite faire comparer ou garder hors scope.

| Option | Ce que c’est | Avantages | Limites/portes avant choix |
|---|---|---|---|
| **Manifeste JSON local** | Fichier de métadonnées versionné, stockage choisi séparément. | Lisible, portable, simple pour un seul workflow. | Ne donne pas IAM, verrouillage concurrent, sauvegarde, rétention ou emplacement autorisé. |
| **SQLite local** | Moteur relationnel embarqué, fichier local via Python `sqlite3`. | Pas de serveur ou service; légère persistance et requêtes locales. | Gestion du fichier, copies/restauration, concurrence et accès à confirmer. |
| **PostgreSQL 18.6** | Moteur de base de données relationnelle; peut être local ou hébergé. | SQL standard, sans coût de licence moteur; gérable selon environnement. | Ne fournit pas seul l’hébergement managé; administration, sécurité, backup et support à fournir/chiffrer. |
| **Supabase** | Plateforme managée construite autour de PostgreSQL, avec services associés. | Réduit une partie des tâches d’administration de base; options Free/Pro. | Fournisseur externe; aucune région Afrique dans la liste consultée; conditions, backup, région, accès, egress, contrat et transfert à vérifier. Ce n’est pas le moteur PostgreSQL seul. |
| **Render** | Plateforme d’hébergement proposant Web Services et PostgreSQL managé séparément. | Déploiement Web et DB disponibles dans la même plateforme, sous réserve de région. | Web et DB sont facturés séparément; aucune région Afrique listée; limitations Free/persistance/migration à considérer. Render est hébergeur, pas un moteur de DB équivalent à PostgreSQL. |
| **MLflow** | Outil de tracking/registry, éventuellement avec backend SQL et artifact store. | Recherche de runs, métriques, artifacts/versions; option de collaboration. | Pas nécessaire par défaut; accès, backend, artifact store, backup, coût et responsabilités à décider. |
| **DVC** | Versionnement de fichiers/pipelines et liens Git-native; remotes possibles. | Utile si jeux/artifacts volumineux ou pipelines versionnés répondent au besoin. | Remote/cache/identifiants/permissions/région et éventuelles fonctions Studio restent séparés. |
| **KFP** | Orchestration de pipelines basée sur Kubernetes. | Utile pour plusieurs workflows distribués si l’environnement existe. | Cluster et exploitation non confirmés; pas une option par défaut du MVP. |

**Arbitrage proposé au Directeur, non pris par S1.** La piste la moins engageante à comparer est manifeste JSON local, avec SQLite seulement si un index structuré est nécessaire; PostgreSQL, Supabase et Render sont des branches conditionnelles si un besoin de partage/Web est confirmé. Le choix d’une DB ne choisit pas automatiquement un hébergeur; un hébergeur ne donne pas automatiquement une autorisation de stockage/transfert.

**Accès, conservation et sauvegarde à déterminer**
- emplacement physique du stockage primaire et des backups; région et sous-traitants;
- rôles d’accès du Directeur et du stagiaire, secrets, chiffrement et accès de support;
- champs du manifeste, minimisation des données, logs et informations de chemin;
- durée de conservation, export, annulation, suppression et preuve de sortie;
- backup, restauration, fréquence et RPO/RTO seulement si le Directeur les exige;
- aucun payload ou fichier brut externe sans autorisation distincte couvrant fichier, usage, région, finalité et durée.

**Effort.** 1,5–2,5 h. **Coût direct :** aucune DB ou plateforme activée; aucune sauvegarde/restore n’est testée.

### S1.5 — Hébergement, région, sécurité et coûts

**But.** Comparer les scénarios local, régional et managé sans choisir de fournisseur et sans traiter une région annoncée commercialement comme preuve de localisation physique.

#### Prix et limites des offres — snapshots publics

| Option | Prix public observé | Région/limites à intégrer à la décision | Statut dans S1 |
|---|---|---|---|
| **Local — poste communiqué** | Pas de nouveau loyer d’hébergement si un poste existant est autorisé; coût d’énergie et coût total inconnus. Repère SBEE professionnel publié : 125 XOF/kWh + 500 XOF/kVA souscrit; catégorie du compteur à confirmer. | CPU/espace libre/disponibilité/autorisation non confirmés; backup, énergie, amortissement et sécurité à préciser. Aucun GPU NVIDIA présumé. | Option de référence à comparer, non autorisée par cette seule mention. |
| **VPS Melbicom — Lagos** | 1 vCore/2 Go RAM/20 Go disque : 5,70 EUR/mois; 2 vCore/4 Go/40 Go : 11,40 EUR/mois. | Offre annoncée à Lagos; exiger confirmation de région physique, conditions, backup, SLA/support, protection, facture, fiscalité, accès, renouvellement et sortie. Auto-administration à chiffrer. | Option régionale; non sélectionnée, pas de devis EM. |
| **Benin Hosting — plan Standard** | 2 CPU/2 Go/30 Go/1 To affichés à 25 000 XOF/mois. | Page mentionne « Cotonou, Bénin » et « New York, USA » sans établir le lieu physique du VPS; demande écrite nécessaire. Services, backup, facture, taxes, contrat et renouvellement à vérifier. | Option à clarifier; ne pas en déduire résidence au Bénin. |
| **Supabase Free** | 0 USD affiché; 500 MB DB, 500 MB RAM partagée, 5 GB egress; pause possible après 7 jours de faible activité. Backups Free non téléchargeables selon la page consultée. | Pas une offre à traiter comme base de production persistante; aucune région Afrique publiée. Limites, disponibilité, transfert et rétention à vérifier. | Non retenu; snapshot comparatif seulement. |
| **Supabase Pro** | Dès 25 USD/mois; 8 GB disque, crédits compute inclus, backups quotidiens 7 jours au snapshot. | Pas de région Afrique listée; compute/stockage/egress supplémentaires, service externe, conditions/contrat, taxes et change à vérifier. | Option managée à faire arbitrer; non sélectionnée. |
| **Render Free** | 0 USD affiché; web service s’endort après 15 min d’inactivité et système de fichiers local éphémère; Postgres Free expire après 30 jours. | Free non destiné à la persistance de production; régions publiées sans Afrique. | Non recommandé pour données persistantes; snapshot comparatif. |
| **Render Paid — petit profil** | Web dès 7 USD/mois + Postgres dès 6 USD/mois ≈ 13 USD/mois. | Services séparés et région non africaine; egress, stockage, backups, logs, taxes/FX, migration et support à vérifier. | Prix de base uniquement, aucun achat. |
| **Render Paid — profil plus confortable** | Web 1 CPU/2 GB à 25 USD/mois + Postgres 1 GB à 19 USD/mois ≈ 44 USD/mois. | Mêmes limites de région/contrat; prix catalogue ≠ facture complète. | Comparaison indicative; non sélectionnée. |
| **Azure Container Apps — Afrique du Sud Nord** | Calcul illustratif 1 vCPU + 2 GiB : 4,32 USD pour 40 h actives, 78,84 USD pour 730 h, avant autres postes; calcul selon prix publics R11/R16. | Johannesburg n’est pas l’Afrique de l’Ouest; requêtes, stockage, réseau, logs, backup, support, taxes/change et exploitation exclus. | Sensibilité régionale uniquement; aucun provider retenu. |
| **GPU cloud RunPod L4 — facultatif** | Page officielle consultée : 0,59 USD/h; stockage annoncé à partir de 0,05 USD/GB/mois. Un résultat de recherche antérieur indiquait Community 0,44 USD/h et Secure 0,59 USD/h. | Divergence de SKU/type à revalider avant tout calcul; région/disponibilité, stockage, transfert, taxes et conditions à confirmer. | Pas de GPU présumé ni budgété par défaut. |

**Conversions BCEAO du 27-10-2026, indicatives uniquement :** 1 USD = 588,3000 XOF; 1 EUR = 655,9570 XOF. Ainsi, 11,40 EUR ≈ 7 478 XOF; 25 USD ≈ 14 708 XOF; 13 USD ≈ 7 648 XOF; 44 USD ≈ 25 885 XOF. Hors frais bancaires, change effectif, taxes et facturation. Réutiliser ces conversions uniquement si date/cours indiqués.

**Fiscalité.** Une page explicative officielle DGI consultée présente 18 % comme taux standard de TVA; ce taux n’est ici qu’une sensibilité. Son applicabilité à une transaction numérique transfrontalière, les retenues, la déductibilité et les obligations doivent être examinées à partir du CGI 2026, selon l’offre et la situation du Directeur. Ce dossier n’est pas un avis fiscal.

#### Comparaison des scénarios de travail

| Scénario | Coût direct public identifiable | Avantages | Risques/postes non inclus | Décision réservée |
|---|---|---|---|---|
| **A — Local CPU-first, sans service externe** | Cloud/DB/GPU : 0 USD selon l’architecture illustrative locale; aucune nouvelle licence payante prévue pour la stack ouverte candidate. | Pas de service/transfer cloud dans le chemin par défaut; contrôle local si poste disponible. | Énergie, matériel, espace, backup, support, disponibilité, droits, maintenance et coûts totaux `UNKNOWN`; ne prouve pas que la machine est utilisable. | Le Directeur confirme affectation, autorisation, capacité, données et stockage. |
| **B — VPS Lagos** | 5,70 ou 11,40 EUR/mois selon l’offre Melbicom publiée; support/backup non inclus dans ce calcul. | Région ouest-africaine annoncée; prix de liste relativement lisible. | Résidence physique et contrat à confirmer; auto-administration, hardening, mise à jour, backup, base, réseau, taxes/FX, support/sortie non chiffrés. | Le Directeur décide si l’hébergement externe est requis, si Lagos est acceptable et quel devis/contrat est recevable. |
| **C — VPS annoncé au Bénin** | 25 000 XOF/mois affichés pour Standard. | Potentiellement proche de l’organisation si la localisation physique est prouvée. | Page ambiguë sur « Cotonou / New York »; aucun argument de résidence sans confirmation écrite. | Le Directeur demande et examine une preuve de région physique, contrat, backup, accès et facture avant d’envisager. |
| **D — Supabase / Render managés** | Supabase Pro dès 25 USD/mois; Render Web+PG ~13 USD/mois minimum ou ~44 USD/mois profil plus confortable. | Moins d’administration de certaines couches; démarrage rapide si région et contrat conviennent. | Les régions listées n’incluent pas l’Afrique; externalisation, sous-traitants, DPA/conditions, egress, backup, taxes/FX, sortie et dépendance fournisseur. Free a limites de persistance/backup. | Le Directeur décide si ces régions et transferts sont acceptables; aucune offre gratuite/payante n’est activée. |
| **E — GPU L4 ponctuel** | 0,59 USD/h affiché (donnée contradictoire avec Community 0,44 USD/h); stockage à partir de 0,05 USD/GB/mois. | Peut traiter certains modèles plus lourds si un besoin mesuré existe. | Aucune charge GPU démontrée; transfert, modèle, région, stockage, démarrage/arrêt, coûts et contrat restent à vérifier. | Seulement si un benchmark autorisé démontre une limitation CPU et si le Directeur autorise région/données/budget. |

**TCO à compléter si une option est retenue :** matériel/amortissement + énergie mesurée + logiciel/licences + calcul + base/stockage + egress/transfert + logs + sauvegardes/restauration + DNS/TLS si nécessaire + support + taxes/change + coûts d’exploitation. Aucun prix du temps du stagiaire n’est ajouté. `0 USD` de facture cloud locale ne signifie pas `0` de coût total.

#### Vérifications préalables à toute externalisation future

Le Directeur devrait obtenir et examiner, avant tout transfert ou service : région physique réelle et emplacements des backups; conditions d’utilisation et de traitement; accès de support et sous-traitants; droits/finalité du fichier exact; transfert et chiffrement; accès/logs/rétention; backup/restauration; effacement/export/annulation; disponibilité/SLA; prix complet, devise, taxes, change, renouvellement et plafond. Aucun service, compte ou essai n’est créé par S1.

**Effort.** 2–3 h. **Coût direct de S1 :** aucun engagement ni achat; les nombres sont des prix de liste uniquement.

### S1.6 — Choix et récupération d’un modèle

**But.** Définir une procédure contrôlable de comparaison, d’obtention et d’évaluation future d’un modèle, sans en télécharger, charger ou exécuter un.

#### Options à soumettre au Directeur

| Voie | Avantage principal | Limites et coûts à examiner |
|---|---|---|
| **Baseline tabulaire locale scikit-learn** | Modèle classique CPU, versionnable avec le code; convient comme point de départ documentaire pour données tabulaires si le cas est confirmé. | Dépend de l’autorisation et du mapping du dataset; dépendances, versions, entraînement, validation et format d’artefact restent à décider. Aucun résultat n’est démontré. |
| **Modèle ouvert à poids téléchargés** | Peut s’exécuter sans envoyer chaque entrée à un service API une fois le modèle localement disponible. | Taille/format, licence du code/poids/dataset, provenance, GPU, dépendances, version, sécurité, transfert et stockage. Un poids « ouvert » n’est pas automatiquement libre pour tout usage. |
| **API/modèle hébergé** | Capacité opérée par un fournisseur; peut éviter la maintenance locale d’un modèle volumineux. | Coût par appel/token/heure, contrat, région, sous-traitants, données transmises, logs/rétention, egress, confidentialité et sortie. Aucun transfert ou compte sans permission. |
| **Script d’évaluation amont signalé** | Peut être un élément d’historique à examiner si son réemploi est demandé. | Chemin/version/provenance/licence/résultats non vérifiés ici; ne pas l’exécuter. Il n’autorise pas le modèle, les données ou un claim. |

#### Checklist documentaire de provenance et de récupération

Avant toute récupération future, réunir séparément pour le code, les poids et les données :

1. source canonique, éditeur/auteur et identifiant exact;
2. version publiée, commit/tag, date, format et dépendances/runtime;
3. licence applicable à chaque élément (code, poids, données), usages autorisés, restrictions commerciales/redistribution et attribution;
4. provenance et intégrité fournies par la source (signature/hash s’il existe; un hash seul ne prouve ni droit ni innocuité);
5. sécurité du format : ne pas charger un modèle sérialisé non fiable. Les formats `pickle`/`joblib` peuvent exécuter du code à la désérialisation; n’utiliser qu’une source explicitement approuvée, dans un environnement isolé et après revue. Les alternatives « pickle-free » et leur maturité se vérifient pour la version exacte;
6. coût de téléchargement, stockage, compute/CPU/GPU, appels, egress, devise, taxes, support et renouvellement;
7. permissions de fichier/finalité/transfert/destination/région/durée; accès et suppression;
8. protocole d’évaluation et tests futurs écrits avant code, avec split, mapping, métriques, seuils et critères approuvés par le Directeur.

**Règle d’arrêt.** Source, licence, format, permission, version ou coût non confirmés = modèle non récupéré/non chargé/non exécuté; statut `BLOCKED/OPEN`. `result=-1/1` reste opaque en tout état.

**Effort.** 1–2 h. **Coût direct :** aucun téléchargement, GPU, API ou stockage activé.

### S1.7 — Dossier final, tests à préparer et porte de sortie

**But.** Remettre au Directeur une comparaison complète, traçable et arbitrable, puis proposer le statut de sortie.

**Travail documentaire du stagiaire**
1. Consolider les fiches S1.1–S1.6 avec sources, dates, devise, hypothèses et inconnues.
2. Séparer ce qui est candidat, ce que le Directeur a décidé, ce qui demeure inconnu et ce qui est exclu.
3. Préparer un récapitulatif d’options et une recommandation conditionnelle, sans marquer de fournisseur ou stack « choisi » si aucune décision datée ne l’atteste.
4. Préparer les cas de vérification à écrire avant code futur, avec résultats attendus uniquement après définition de l’environnement et des critères par le Directeur.
5. Consigner les réserves, les informations nécessaires au futur S2 et les questions que S1 ne clôt pas.

#### Cas de vérification à concevoir avant tout code futur

Ces cas sont des **spécifications de tests futurs**, pas des tests exécutés et pas un plan d’installation.

| ID de conception | Cas à décrire avant code | Oracle/porte à confirmer par le Directeur | État en S1 |
|---|---|---|---|
| S1-TD-01 | Version de runtime différente de la version approuvée. | Refus/avertissement exact et preuve de version; cas d’environnement à définir. | `SPEC À ÉCRIRE; NOT RUN` |
| S1-TD-02 | Dépendance non approuvée ou licence non qualifiée. | Bloquer l’adoption ou marquer `REVIEW REQUIRED`; périmètre de revue à définir. | `SPEC À ÉCRIRE; NOT RUN` |
| S1-TD-03 | Poste absent, espace disque insuffisant ou autorisation manquante. | Aucun run/install; statut explicite `BLOCKED`. | `SPEC À ÉCRIRE; NOT RUN` |
| S1-TD-04 | Option cloud/région sans autorisation de transfert pour le fichier exact. | Aucun upload/connexion; rester local/documentaire. | `SPEC À ÉCRIRE; NOT RUN` |
| S1-TD-05 | Prix indiqué sans taxes/egress/backup/renouvellement. | Le coût reste partiel/`UNKNOWN`, pas zéro ni TCO. | `SPEC À ÉCRIRE; NOT RUN` |
| S1-TD-06 | Format de modèle sérialisé non fiable ou licence non vérifiée. | Aucun chargement; source/format à faire approuver. | `SPEC À ÉCRIRE; NOT RUN` |
| S1-TD-07 | Run simulé présenté comme résultat réel. | Étiquetage explicite `SIMULATED`; aucune performance ML revendiquée. | `SPEC À ÉCRIRE; NOT RUN` |

Les oracles, valeurs et cas doivent être approuvés par le Directeur. Ils ne remplacent pas un mandat séparé de test produit, une autorisation de données ou une revue de sécurité.

**Livrable final.** `S1_COMPARAISON_ET_DECISIONS` comprenant :
- fiche d’entrée S0 et statut;
- réponse confirmée ou `UNKNOWN` pour le HP;
- matrice de stack/versions/licences/dépendances;
- distinction claire DB engine / plateforme managée / hébergeur;
- comparaison CPU/GPU et local/régional/managé;
- scénarios de prix et limites par devise, date, taxes, région, stockage/egress/backup;
- procédure de provenance/récupération de modèle;
- questionnaire et décision du Directeur;
- cas de tests futurs à rédiger avant code;
- registre des risques, décisions, réserves et questions résiduelles.

**Critère de sortie.** Le dossier répond aux questions comparatives, ou garde chaque absence `UNKNOWN/BLOCKED`; le Directeur signe une disposition datée sur la version exacte ou demande `REWORK/DEFERRED/NO-GO`. Une sélection de stack n’autorise pas son installation. Une décision sur un fournisseur n’autorise pas un achat/transfert sans mandat séparé.

**Effort.** 1–2 h. **Coût direct :** aucun service/achat; aucun coût du stagiaire monétisé.

## 6. Questionnaire de décision S1 — réponse du Directeur

Le Directeur peut cocher, modifier ou laisser `UNKNOWN`. Les cases sont vides; aucune préférence n’est présumée.

| ID | Question adressée au Directeur | Choix / réponse à compléter | Motif / preuve / date |
|---|---|---|---|
| S1-Q01 | S0 est-il autorisé à alimenter une comparaison documentaire S1? | ☐ Oui, limites : ___ ☐ Corrections ☐ Différé ☐ Non |  |
| S1-Q02 | Le HP rapporté peut-il être affecté et utilisé, sous quelles autorisations? | ☐ Oui ☐ Non ☐ À confirmer; CPU exact, OS, RAM, disque libre : ___ |  |
| S1-Q03 | Quels OS/runtime sont admissibles à comparer? | ☐ Python 3.14.10 candidat ☐ Version à préciser : ___ ☐ Inconnu |  |
| S1-Q04 | Interface pour le premier périmètre? | ☐ CLI/rapport ☐ UI locale ☐ Django/Web ☐ API privée ☐ Indécis |  |
| S1-Q05 | Quel niveau de persistance est nécessaire? | ☐ JSON ☐ SQLite local ☐ PostgreSQL ☐ Managed DB (nom/service à évaluer) ☐ Aucun choix |  |
| S1-Q06 | MLflow, DVC ou KFP répondent-ils à un besoin confirmé? | ☐ Manifeste seul ☐ MLflow ☐ DVC ☐ KFP/Kubernetes ☐ Aucune option ☐ À étudier |  |
| S1-Q07 | Données et transferts permis? | ☐ C0 synthétique si autorisé ☐ C1 local après nouvelle permission ☐ Aucun transfert ☐ Destination spécifique à préciser |  |
| S1-Q08 | Région requise/acceptable? | ☐ Local ☐ Bénin sous preuve du datacenter ☐ Lagos ☐ Europe sous accord transfert ☐ Inconnu |  |
| S1-Q09 | CPU ou GPU? | ☐ CPU-first ☐ GPU seulement après benchmark ☐ GPU requis, justification/preuve : ___ ☐ Inconnu |  |
| S1-Q10 | Source de modèle à comparer? | ☐ scikit-learn tabulaire ☐ poids ouverts ☐ API hébergée ☐ script amont à inventorier, non exécuté ☐ Aucun |  |
| S1-Q11 | Besoin de backup/recovery? | ☐ Local ☐ Fournisseur ☐ RPO/RTO à définir ☐ Aucun service ☐ Inconnu |  |
| S1-Q12 | Budget plafond et devise? | Mensuel : ___ XOF/USD/EUR; ponctuel : ___; ☐ HT ☐ TTC ☐ à vérifier |  |
| S1-Q13 | Quels documents sont exigés avant décision? | ☐ Devis ☐ Localisation physique ☐ Contrat/conditions ☐ Backup/restore ☐ Licence/provenance modèle ☐ Autre : ___ |  |
| S1-Q14 | Quel niveau d’externalisation et de conservation est acceptable? | Fichier/finalité : ___; région/destination : ___; durée : ___; accès/backup : ___ |  |
| S1-Q15 | Décision sur la comparaison S1? | ☐ À poursuivre comme étude ☐ Réviser ☐ Différer ☐ Clore | Version exacte, motif, date : ___ |

## 7. Conditions de coût, change et fiscalité

1. **Devise et date.** Toute ligne de prix indique l’unité, le service, la région, la date de consultation et le montant d’origine. Les conversions XOF sont indicatives et datées BCEAO.
2. **Taxe.** 18 % TVA est une sensibilité basée sur une page explicative officielle; l’application actuelle à un service transfrontalier doit être examinée selon le CGI 2026 et la transaction du Directeur.
3. **Frais qui peuvent manquer.** Stockage/artefacts, egress, transfert, requêtes, GPU idle, backup/restore, logs, support/SLA, IP/DNS/TLS, taxes, carte/change, renouvellement, annulation et temps d’exploitation.
4. **Valeurs inconnues.** Aucun prix de liste ne devient un devis, un engagement, un budget plafond ou un TCO. `UNKNOWN` ne signifie pas zéro.
5. **Temps stagiaire.** Les heures de S1 sont conservées comme charge; aucun montant, salaire ou taux horaire n’est calculé.
6. **Énergie locale.** Pour un poste, calculer seulement après confirmation de la puissance mesurée et du tarif réel du compteur; le repère SBEE professionnel ne prouve pas la catégorie applicable.

## 8. Risques S1 et contrôle proposé

| Risque | Conséquence | Contrôle documentaire / porte |
|---|---|---|
| Version “la plus récente” prise pour une compatibilité vérifiée | Installation non compatible ou unsupported. | Snapshots datés; vérifier support/version exacte avant usage autorisé; aucun test implicite. |
| Licence du framework confondue avec celle des dépendances, poids ou données | Usage non autorisé ou obligation non respectée. | Inventorier séparément code, dépendances, modèle/poids, dataset et service; garder non vérifié ce qui manque. |
| Poste HP rapporté traité comme inventaire validé | Sizing, calendrier ou permissions erronés. | Fiche à confirmer par le Directeur; aucune inspection technique. |
| Prix public traité comme TCO ou devis | Dépassement, taxes/renouvellement cachés. | Hypothèses, ligne de facture, taxes/FX, services inclus/exclus et devis à obtenir avant décision. |
| Localisation « Bénin/Lagos » déduite d’un nom commercial | Résidence de données fausse ou non démontrée. | Confirmation écrite du datacenter et chemin des backups/supports avant tout transfert. |
| Offre Free utilisée pour une donnée persistante/production | Perte/pause/expiration ou reprise impossible. | Signaler limites Render/Supabase et tester/rétention uniquement sous mandat futur. |
| GPU/cloud ajouté sans preuve de besoin | Transfert, coût et complexité inutiles. | CPU-first comme scénario de comparaison; GPU uniquement après benchmark autorisé et décision du Directeur. |
| Modèle/format téléchargé ou chargé sans provenance | Exécution de code non fiable ou violation de licence. | Source canonique, version, licence, format, sécurité, permission et coût vérifiés avant toute récupération. |
| Script d’évaluation amont pris pour résultat validé | Claim non étayé ou exécution non autorisée. | Chemin/version/provenance/résultats restent non vérifiés; ne pas exécuter. |
| S1 pris pour GO d’installation | Passage aux opérations sans mandat. | État de sortie limité à décision documentaire; mandat séparé obligatoire pour chaque activité. |

## 9. Sorties et état de S1

| Statut de sortie | Définition | Ce que cela autorise |
|---|---|---|
| `S1_DRAFT_READY_FOR_DIRECTOR` | Comparaison documentaire structurée; réponse du Directeur attendue. | Présentation/revue du dossier uniquement. |
| `S1_DECISION_PENDING` | Une décision de stack, machine, région, budget, données ou modèle manque. | Aucun choix considéré approuvé; aucune action opérationnelle. |
| `S1_REWORK` | Le Directeur demande correction/comparaison supplémentaire. | Révision documentaire dans le périmètre de la demande. |
| `S1_DEFERRED` | Arbitrage reporté. | Maintenir les options et montants avec leurs dates; revalidation à la reprise. |
| `S1_NO_GO` | Le Directeur refuse la suite ou le scénario. | Clôturer/documenter la décision; pas de S2 automatique. |
| `S1_DECIDED_FOR_SPECIFICATION` | Le Directeur choisit une ou plusieurs options de façon datée pour poursuivre la spécification. | Permet de préparer une spécification technique ultérieure seulement; n’autorise pas installation, achat, transfert ou test. |

**S1 n’a pas d’état `IMPLEMENTATION_AUTHORIZED`.** Toute activité de réalisation requiert un mandat ultérieur qui spécifie l’objet, la version, l’environnement, les données, les actions, l’opérateur, la limite, la preuve et l’arrêt.

## 10. Porte S1 → S2

S2 peut être proposée uniquement après les conditions suivantes :

- besoin/périmètre versionnés et disposition R15 suffisamment claire pour le modèle de données concerné;
- arbitrage du Directeur sur les objets/champs, états, mode, provenance, permissions et références;
- réponse sur l’emplacement prévu, l’accès, la rétention et la sauvegarde, ou maintien explicite de ces points `UNKNOWN` avec S2 limité à une spécification conceptuelle;
- versions/stack retenues pour **spécification**, sans supposer installation;
- plan des cas de tests et critères à rédiger avant tout code futur;
- décision explicite du Directeur autorisant la rédaction de S2.

Sans ces portes, S2 reste une proposition de schéma, ou est `BLOCKED`. Aucune DB, modèle, fichier, API ou runner n’est créé/activé par S1.

## 11. Références documentaires

### Sources internes

- [Roadmap générale S0–S7](../ROADMAPS_ET_AUDIT/ROADMAP_EM_MLOPS_DEPLOY.md)
- [R4 — matrice des options MLOps](../02_RECHERCHE_ET_SOURCES/R4_MATRICE_OPTIONS_MLOPS.md)
- [R4 — état de l’art MLOps](../02_RECHERCHE_ET_SOURCES/R4_ETAT_DE_L_ART_MLOPS.md)
- [R6 — comparaison tracking/registry](../05_ML_TRACKING_ET_ARTEFACTS/R6_COMPARAISON_OUTILS_TRACKING.md)
- [R11 — registre prix et responsabilités](../08_INFRASTRUCTURE_ET_COUTS/R11_REGISTRE_PRIX_ET_RESPONSABILITES.md)
- [R15 — exigences consolidées](../10_SYNTHESE_ET_TRACABILITE/R15_EXIGENCES_CONSOLIDEES.md) et [matrice R15](../10_SYNTHESE_ET_TRACABILITE/R15_MATRICE_TRACABILITE.md)
- [R16 — décisions et portes](../11_CAHIER_DES_CHARGES/R16_DECISIONS_ET_PORTES.md) et [architecture backend candidate](../11_CAHIER_DES_CHARGES/R16_ARCHITECTURE_BACKEND.md)
- [Cahier des charges version 1.1](../CAHIER_DES_CHARGES_EM_MLOPS_DEPLOY.docx)

### Pages officielles consultées dans le dossier de travail — snapshots à revalider

- [Python 3.14.10](https://www.python.org/downloads/release/python-31410/) et [licence Python](https://docs.python.org/3/license.html)
- [scikit-learn 1.9.1 — PyPI](https://pypi.org/project/scikit-learn/1.9.1/)
- [Django — versions](https://www.djangoproject.com/download/)
- [PostgreSQL — versionnement](https://www.postgresql.org/support/versioning/) et [licence](https://www.postgresql.org/about/licence/)
- [MLflow documentation](https://mlflow.org/docs/latest/) et [DVC documentation](https://dvc.org/doc)
- [Supabase pricing](https://supabase.com/pricing), [régions](https://supabase.com/docs/guides/platform/regions), [pause des projets Free](https://supabase.com/docs/guides/platform/free-project-pausing)
- [Render pricing](https://render.com/pricing), [régions](https://docs.render.com/regions) et [limitations Free](https://docs.render.com/free)
- [Melbicom VPS Afrique/Lagos](https://www.melbicom.net/virtualserver/africa/) et [Benin Hosting VPS](https://www.beninhosting.com/hebergement-vps-benin/)
- [RunPod pricing](https://www.runpod.io/pricing)
- [Cours BCEAO des devises](https://www.bceao.int/fr/cours/cours-de-reference-des-principales-devises-contre-Franc-CFA)
- [DGI — CGI 2026](https://www.impots.bj/actualites/le-code-general-des-impots-2026-est-disponible), [PDF CGI 2026](https://api.impots.bj/media/6984ebbbb7bc0_B%C3%A9nin-Code%20G%C3%A9n%C3%A9ral%20des%20Imp%C3%B4ts%202026.pdf) et [page explicative TVA](https://www.impots.finances.gouv.bj/taxe-sur-la-valeur-ajoutee-tva/)
- [SBEE — tarifs professionnels](https://sbee.bj/professionnels/tarifications/)

Les pages dynamiques et prix sont datés dans le registre de sources; ils ne sont pas une garantie de disponibilité, de support, de prix final ou d’applicabilité fiscale. S1 ne constitue ni avis juridique/fiscal ni devis.
