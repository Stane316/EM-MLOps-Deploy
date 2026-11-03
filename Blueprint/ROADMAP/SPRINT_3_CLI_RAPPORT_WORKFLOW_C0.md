# Sprint 3 — CLI, rapport lisible et workflow synthétique C0

**Projet :** EM MLOps Deploy  
**Version du document :** 0.1 — rédaction préparatoire  
**Date :** 28 octobre 2026  
**Statut :** proposition documentaire à présenter au Directeur; S3 n’est pas lancé et aucune réalisation produit n’est autorisée par ce document.  
**Référence de séquencement :** roadmap générale S0–S7, Sprint 3 « CLI, rapport lisible et workflow synthétique C0 ».  
**Charge planifiée conservée :** 14–22 h, environ 2–4 semaines à 6–10 h/semaine, hors délais de décision. Cette enveloppe n’est ni un engagement ni un coût monétaire.

> **Portée stricte.** Ce dossier planifie S3 et ses sous-sprints S3.1–S3.7. Il ne crée aucune CLI, fixture, rapport de produit, interface, donnée, code ou test produit. Il n’autorise aucune installation, inspection machine/interne, accès à un fichier, lecture ou traitement de données, compte, service, achat, téléchargement/exécution de modèle ou script, transfert, scan, publication, démonstration ou déploiement. Les tests décrits sont des cas futurs à spécifier et à faire approuver avant le code; aucun n’est exécuté ici.

## 1. But et résultat attendu de S3

S3 prépare une **tranche documentaire/simulée bornée** pour faire comprendre un parcours MLOps sans prétendre exécuter un entraînement, évaluer un modèle ou démontrer une performance. Si le Directeur l’autorise dans un mandat distinct, le futur produit candidat pourrait offrir une petite CLI locale qui sélectionne des scénarios synthétiques contrôlés, affiche le mode et les états du workflow, puis produit un rapport lisible. La CLI, les commandes, les fixtures et le format de rapport ne sont pas encore approuvés.

La frontière essentielle de S3 est la suivante : la démonstration porte sur **les états et la traçabilité d’un workflow simulé**, et non sur un modèle, des données réelles, des alertes, du phishing, une qualité ML ou une valeur métier. Toute sortie issue de C0 doit afficher clairement :

> **SIMULATION — PAS UN RÉSULTAT RÉEL**

Cette mention n’est pas suffisante seule : le rapport doit aussi indiquer la fixture synthétique, les limites, les états observés dans la simulation et l’absence de run ML réel.

### Livrables prévus si le Directeur autorise un S3 de réalisation

1. Une spécification de parcours et de commandes candidates, limitée à des scénarios synthétiques approuvés.
2. Un protocole de fixtures C0 indépendant de toute donnée réelle, avec inventaire des scénarios et exclusions.
3. Une spécification de rapport lisible, avec les modes, statuts, références et limites distincts.
4. Une matrice de cas et d’oracles préparée et relue **avant tout code**.
5. Si le Directeur donne ensuite une autorisation précise de développement : une CLI locale minimale et un workflow synthétique borné, sans listener réseau ni action réelle.
6. Si une autorisation R14 distincte couvre les tests : des preuves de tests réalisées dans le périmètre autorisé; sinon les tests restent `BLOCKED` ou `NOT RUN` selon leur statut exact.
7. Une fiche de sortie qui démontre seulement la compréhension du workflow simulé et qui n’énonce aucune conclusion ML ou métier.

### Ce que S3 ne doit pas produire

- Aucun entraînement, inférence, score, prédiction, classe, seuil, baseline ou résultat de performance.
- Aucun usage de C1/UCI, donnée client/interne, URL réelle, log, alerte ou artefact R5.
- Aucune interprétation de `result=-1/1`; `R5` demeure `RAW_CODE_ONLY`.
- Aucune capacité de mode réel, de transmission de données, d’API, de listener, d’accès réseau, d’écriture vers un service externe ou de promotion.
- Aucune approbation, recette, preuve de sécurité ou affirmation d’accessibilité découlant d’un affichage ou d’une simulation.

## 2. Statut des préconditions et dépendances

### 2.1 Entrées attendues

| Entrée | Preuve attendue avant la partie concernée | Règle si absente |
|---|---|---|
| Décision S0 sur le problème, le bénéficiaire et le périmètre | Décision datée du Directeur, version et portée. | Pas de parcours CLI final; garder une proposition de conception ou marquer `BLOCKED`. |
| Décision S1 sur CLI, environnement, versions et formats | Réponse datée du Directeur sur les options retenues, modifiées, refusées ou différées. | La CLI, le format de sortie, la stack et l’environnement ne sont pas adoptés. |
| Décision S2 sur domaine, manifeste et états | Contrat et vocabulaire approuvés par le Directeur, ou liste explicite des points ouverts. | Pas d’implémentation consommant le schéma candidat; maintenir la conception documentaire. |
| Autorisation des fixtures C0 | Décision écrite du Directeur sur le protocole, l’origine, le contenu, le périmètre et l’usage de fixtures synthétiques. | Aucune fixture n’est générée, copiée ou exécutée; tout workflow C0 reste `BLOCKED`. |
| Besoin de CLI | Décision explicite du Directeur qu’une CLI locale répond au besoin et que le parcours proposé est utile. | Ne pas construire une CLI par défaut; garder les options d’interface ouvertes. |
| Destination des sorties et règles de conservation | Décision du Directeur sur la sortie écran/fichier, emplacement, accès et rétention si un fichier doit être écrit. | Aucun fichier de rapport produit n’est créé ni stocké. La sortie écran reste une option à décider. |
| Mandat de code et outils | Autorisation séparée qui nomme le périmètre de code, la localisation, les fichiers et outils permis. | Aucun code, installation, résolution de dépendances ou modification de système. |
| Mandat de tests R14 | Autorisation distincte précisant cas, fixtures, environnement, actions autorisées/interdites, critères d’arrêt et preuve. | Aucun test produit; les cas restent des plans et les résultats `NOT RUN` / `BLOCKED`. |

### 2.2 État actuel

Les documents S0, S1 et S2 disponibles sont préparatoires et ne consignent pas d’approbation formelle de réalisation S3. Aucune autorisation spécifique de fixtures C0, de CLI, d’écriture de rapport ou de tests produit n’est établie ici. En conséquence, le statut de départ de S3 est **`BLOCKED — planification documentaire seulement`**. Toute décision future du Directeur est limitée à sa date, sa version et sa portée; elle ne vaut pas permission de lire des données, installer un outil ou exécuter un autre mode.

### 2.3 Dépendances à ne pas confondre

- Une décision de conception sur une CLI n’autorise pas sa réalisation.
- L’autorisation de créer des fixtures synthétiques ne donne pas de droit sur C1, R5, des données internes ou des URL réelles.
- Une autorisation de développement ne vaut pas autorisation de tester le produit.
- Une démonstration C0 autorisée ne constitue ni un run ML réel ni une validation du cas métier.
- La préparation d’un rapport n’autorise pas sa publication ou sa transmission à un tiers.

## 3. Gouvernance et garde-fous

### 3.1 Les deux seuls rôles du projet

| Rôle | Mandat proposé pour S3 | Décisions réservées |
|---|---|---|
| **Directeur d’EM Consulting Bénin** | Bénéficiaire de la solution, référent métier et technique/ML; décide du besoin, des fixtures, du mode, du vocabulaire, de la destination et des autorisations. | Approuve ou refuse la CLI, le protocole C0, les critères, les tests, les sorties, le partage et la suite. |
| **Stagiaire / porteur** | Prépare la spécification, les exemples textuels, les cas de tests et le guide; n’exécute que les tâches explicitement autorisées par le Directeur. | Ne décide pas des droits, ne s’auto-autorise pas, ne valide pas seul un résultat produit et ne transforme pas une simulation en preuve réelle. |

Aucun rôle de propriétaire générique, d’opérateur externe, d’IT, de sécurité, de testeur indépendant, de reviewer ou d’approbateur tiers n’est ajouté à l’équipe. Le Directeur examine les livrables et arbitre les décisions. Si une intervention extérieure devient nécessaire, le Directeur la décide séparément; elle ne crée pas un troisième rôle projet.

### 3.2 Contraintes immuables

- **R5 :** `RAW_CODE_ONLY`; `result=-1/1` reste opaque. Ne pas ouvrir, lire, hasher ou parser les artefacts R5 non-Markdown. S3 n’utilise ni les données ni les sorties R5.
- **R15 :** les exigences restent candidates jusqu’à décision datée du Directeur. Les cas de ce plan n’en font pas des critères approuvés.
- **R16 :** les recommandations de CLI, rapport, architecture et scénarios demeurent des propositions; aucun score d’analyse ne vaut choix.
- **R14 :** aucun test produit n’est documenté comme exécuté. Tous les tests S3 sont des scénarios futurs à définir avant code et à exécuter seulement sous mandat distinct.
- **C0 :** des fixtures uniquement synthétiques et indépendantes des données réelles, uniquement après autorisation explicite du Directeur. Aucune fixture n’est créée pour ce document.
- **Séparation des modes :** documentaire, simulation synthétique et réel non-production ne sont pas interchangeables. S3 peut traiter documentaire et, plus tard, simulation synthétique autorisée; le réel non-production est hors de son périmètre fonctionnel.
- **Pas de réseau :** la conception candidate est locale et hors ligne. Aucun appel distant, listener, endpoint, collecte, télémétrie ou transfert n’est prévu. Toute demande de réseau exige une décision et un mandat nouveaux.
- **Pas d’accès implicite :** aucun chemin local, fichier ou dossier n’est lu sans permission. Une entrée choisie hors de l’allowlist future ne doit pas être traitée.
- **Pas de résultat ML :** pas de score ou de métrique de performance, prédiction, label, seuil ou claim de détection dans un rapport C0.
- **Pas de zéro par défaut :** `UNKNOWN`, `NO_DATA`, `NOT RUN`, `BLOCKED`, erreur et mesure réellement égale à zéro doivent rester séparés.
- **Pas d’approbation automatique :** une CLI, un rapport, un statut complet, un score ou une absence d’erreur ne prend aucune décision à la place du Directeur.

## 4. Périmètre et concept du workflow C0

### 4.1 Parcours candidat

Le parcours à discuter est limité au cycle suivant, sans traitement ML :

1. Démarrer la CLI et consulter son aide; afficher la portée et les limites.
2. Sélectionner un scénario synthétique explicitement approuvé dans un catalogue fermé.
3. Valider que le scénario et les références prévues correspondent au contrat S2 approuvé; si une entrée manque, s’arrêter sans la remplacer.
4. Afficher en permanence le mode **simulation synthétique**; ne jamais proposer un basculement vers réel.
5. Parcourir les états simulés du workflow et les références fictives/synthétiques prévues.
6. Produire un rapport lisible qui montre ce qui a été simulé, ce qui n’a pas été exécuté et ce qui reste inconnu.
7. Terminer sans appel réseau, accès à une donnée réelle, écriture vers un service externe, entraînement, inférence ou promotion.

Ce parcours est une option de conception seulement. Le Directeur peut réduire le scope à un rapport documentaire statique, refuser la CLI, ou demander une reformulation. La simplicité d’une commande ne constitue pas une permission d’exécution.

### 4.2 Scénarios C0 candidats — sans fixture créée

| ID conceptuel | État illustré | Exemple de comportement attendu | Limite à montrer |
|---|---|---|---|
| C0-DOC | Documentation | Afficher le plan et les champs attendus sans prétendre à un workflow exécuté. | Document de conception uniquement; aucune preuve produit. |
| C0-BLOCKED | Porte manquante | Le flux s’arrête lorsqu’une décision ou référence requise est absente. | `BLOCKED` ne signifie pas échec d’un modèle ni refus métier. |
| C0-NOTRUN | Aucun run | Montrer un dossier non exécuté et sans résultat. | `NOT RUN` ne contient aucun score ou métrique. |
| C0-NODATA | Absence d’entrée | Montrer `NO_DATA`/`UNKNOWN` selon la cause prévue. | Absence n’équivaut pas à zéro ou succès. |
| C0-ERROR | Erreur synthétique | Afficher un message contrôlé pour une erreur fictive. | Aucune donnée, chemin personnel ou trace sensible révélée. |
| C0-SIM-OK | Parcours simulé complet | Montrer les étapes de workflow sur fixture entièrement synthétique. | Terminé dans la simulation ne signifie pas run ML réel, réussite de modèle ou acceptation. |
| C0-ZERO | Exemple numérique synthétique | Illustrer la différence entre une valeur numérique zéro et une absence de mesure, avec unité/support/fenêtre fictifs. | La valeur est un exemple de fixture, pas une mesure produit ou une métrique ML observée. |

Ces scénarios n’existent actuellement que comme propositions. Aucune valeur, fichier, fixture, répertoire, commande ou rapport n’est généré dans cette tâche. Les scénarios ne doivent pas être dérivés, échantillonnés, transformés ou inspirés de données R5, C1, internes ou client.

### 4.3 Modes à afficher explicitement

| Mode | Usage dans S3 | Mention attendue | Autorisation / limite |
|---|---|---|---|
| **Documentaire** | Lire une spécification ou un exemple d’interface textuel. | `DOCUMENTAIRE — AUCUNE EXÉCUTION PRODUIT` | Seul mode actif pour le présent travail documentaire. |
| **Simulation synthétique C0** | Parcours futur sur fixtures autorisées, indépendantes et identifiées comme synthétiques. | `SIMULATION — PAS UN RÉSULTAT RÉEL` | `NOT RUN` actuellement; exige protocole et autorisation séparée du Directeur et un mandat de test si la CLI est exécutée. |
| **Réel non-production** | Un futur run réel, hors S3. | À définir dans un mandat ultérieur, sans réutiliser l’étiquette simulation. | `BLOCKED` et hors scope S3; aucune voie d’activation prévue dans la CLI candidate. |
| **Production** | Hors du programme S3. | Aucune mention de disponibilité ou de support de production. | Hors portée; ne pas l’exposer comme option de menu ou commande. |

La barre de statut d’un rapport doit présenter le **mode** séparément de l’état d’exécution et du résultat. Une couleur, un pictogramme ou un nom de commande ne suffit pas à identifier le mode; le texte complet doit rester visible.

## 5. Interface CLI candidate

Cette section spécifie une interface de travail à examiner, pas une CLI codée ni une syntaxe adoptée. Les noms de commandes sont des exemples qui pourront être modifiés ou retirés par le Directeur.

### 5.1 Principes de conception

- Interface texte locale, simple, non interactive par défaut et accessible sans compte ni service.
- Aide et erreurs compréhensibles; aucune action destructive ni commande système arbitraire.
- Catalogue fermé de scénarios synthétiques; pas de chemin arbitraire vers un fichier, URL, dataset ou script.
- Mode affiché dès le début et rappelé dans toute sortie persistante ou exportée.
- Aucune connexion réseau, mise à jour automatique, télémétrie, téléchargement ou accès distant.
- N’écrire un rapport que dans une destination explicitement approuvée; si elle ne l’est pas, ne pas créer de fichier et afficher le statut correspondant.
- Aucune option `--real`, `--deploy`, `--train`, `--predict` ou équivalent dans S3.
- Une erreur interrompt le parcours; elle ne déclenche pas de mode de repli silencieux ni ne génère un rapport indiquant un succès.

### 5.2 Carte de commandes illustrative

| Commande/concept candidat | Fonction future limitée | Refus ou comportement sûr |
|---|---|---|
| `--help` / aide | Décrire les commandes, modes, entrées permises et limites. | Ne lit ni fixture ni source de données; ne réalise aucune action. |
| `--version` | Afficher la version de la CLI si une version existe. | Pas de requête réseau pour vérifier une version plus récente. |
| `scenarios` | Lister uniquement les IDs de fixtures C0 approuvées. | Catalogue absent ou non approuvé : ne pas inventer de scénario et afficher `BLOCKED`. |
| `show <scenario-id>` | Afficher le déroulé prévu et le statut sans exécuter le workflow, si la distinction est approuvée. | ID inconnu/refusé : erreur claire, aucune recherche de fichier hors catalogue. |
| `simulate <scenario-id>` | Exécuter un workflow synthétique borné après autorisation, dans le seul périmètre C0 approuvé. | Pas de fixture, mandat, schéma ou destination autorisés : arrêter en `BLOCKED`; aucun recours à des données réelles. |
| `report <scenario-id>` | Rendre le compte-rendu de la simulation identifiée, si elle a effectivement été autorisée/exécutée. | Pas de run simulé observé : rapport `NOT RUN` sans métriques; ne pas présenter un exemple comme un résultat exécuté. |

Ces étiquettes ne constituent pas des noms de commandes adoptés. Le Directeur peut choisir une CLI plus réduite ou la refuser. Il n’est pas prévu d’option d’ouverture d’un fichier arbitraire ou d’import de manifeste réel en S3.

### 5.3 Préconditions et sorties de commande

Chaque future commande doit être décrite avec : l’action exacte, les entrées permises, le mode, les conditions de lancement, les sorties, les erreurs, l’effet sur les fichiers, la permission nécessaire et l’évidence attendue. Par défaut :

- commande sans paramètres ou argument invalide : aide/erreur non destructive;
- scénario inconnu ou non autorisé : refus avant tout effet;
- précondition manquante : `BLOCKED`, sans remplacer par une valeur par défaut;
- workflow non démarré : `NOT RUN`, sans sortie ni métrique de run;
- panne pendant le parcours : état d’erreur fidèle, sans rapport déclarant une réussite;
- export/fichier de rapport sans destination approuvée : aucune écriture, avertissement clair;
- aucune interaction réseau ou de shell, sauf nouvelle décision et nouveau scope hors S3.

## 6. Rapport lisible — structure et sémantique candidates

### 6.1 Plan de contenu

Le rapport est un artefact textuel candidat, jamais une preuve de performance ML. Le format final (texte, Markdown, JSON ou combinaison) dépend des décisions S1/S2 et du Directeur.

| Section proposée | Contenu permis | Contenu à exclure |
|---|---|---|
| En-tête | Titre, version du format si approuvée, date/heure réellement créée, mode. | Présenter l’heure du document comme date d’exécution ou annoncer une approbation. |
| Avertissement visible | `SIMULATION — PAS UN RÉSULTAT RÉEL` pour C0, ou mention documentaire si aucun workflow n’a été exécuté. | Mention générique discrète, code couleur seul ou note en bas de page. |
| Objet du scénario | ID de fixture autorisé et but de démonstration approuvé. | Référence à un dataset réel, à un exemple de phishing ou à un système interne. |
| Résumé d’état | Mode, état d’exécution, autorisation dans le scope simulé, statut des entrées et de l’évaluation, chacun distinct. | Fusionner `NO_DATA`, `UNKNOWN`, `BLOCKED`, `NOT RUN`, erreur et zéro. |
| Étapes du workflow | Événements synthétiques et références fictives, dans l’ordre défini. | Inventer des étapes effectuées réellement, un utilisateur ou un système connecté. |
| Mesures d’exemple | Uniquement valeur de fixture clairement indiquée comme illustrative avec unité/support/fenêtre fictifs, si la fixture est autorisée. | Score, précision, rappel, F1, AUC, prédiction ou mesure de performance d’un modèle. |
| Résultats/artefacts | Références de fixture ou sortie de simulation, identifiées comme telles. | Artefact de modèle réel, modèle prêt à servir, score ML, fichier C1/R5 ou lien privé. |
| Limites | Aucun entraînement/inférence; aucune donnée réelle; simulation de workflow uniquement; inconnues restantes. | Claims de qualité, sécurité, conformité, valeur métier ou aptitude de production. |
| Erreurs | Message contrôlé, code d’erreur stable seulement si approuvé, prochaine action documentaire. | Chemin personnel, payload, secret, variable d’environnement ou trace sensible. |

### 6.2 Règles de libellé et de statut

- Le mode se nomme `DOCUMENTAIRE` ou `SIMULATION SYNTHÉTIQUE`; il n’est pas transformé en statut de test.
- Un parcours C0 terminé peut porter un état d’exécution distinct, mais son rapport conserve l’avertissement de simulation à l’écran, dans le titre et dans tout export.
- `NOT RUN` indique qu’aucune exécution n’a eu lieu; pas de valeur, score, métrique ou résultat réel ne lui est associé.
- `NO_DATA` indique une absence d’entrée connue selon le scénario; `UNKNOWN` indique que l’état n’est pas établi; `BLOCKED` indique une porte non satisfaite; erreur signifie une défaillance observée dans le parcours. Les définitions finales dépendent de S2 approuvé.
- Une valeur numérique `0` n’apparaît que dans un scénario synthétique explicitement présenté comme exemple, avec unité, support et fenêtre fictifs. Elle ne prouve aucune observation produit.
- Les statuts de test R14 ne changent pas. Aucun rapport C0 ne reçoit automatiquement `PASS` ou `FAIL` au titre du produit.
- Le rapport n’emploie pas `APPROVED`, `READY FOR PRODUCTION`, `SUCCESSFUL MODEL` ou toute formulation susceptible de laisser croire à une décision/validation réelle.

### 6.3 Exemple de mise en page — texte de spécification seulement

Le bloc suivant illustre le contenu à produire plus tard; **il n’est pas un rapport d’exécution réel et aucune fixture correspondante n’a été créée** :

```text
SIMULATION — PAS UN RÉSULTAT RÉEL
Mode : SIMULATION SYNTHÉTIQUE C0
Scénario : [ID DE FIXTURE APPROUVÉE — EXEMPLE DOCUMENTAIRE]
État d’exécution : [NON EXÉCUTÉ / ÉTAT OBSERVÉ DANS LA SIMULATION]
Entrées : fixtures synthétiques uniquement
Entraînement ou inférence : NON EFFECTUÉ
Métrique de modèle : AUCUNE
Données réelles / C1 / R5 : NON UTILISÉES
Limites : ce rapport illustre le workflow, pas une performance ni une décision métier.
```

Les valeurs entre crochets sont des placeholders de rédaction, pas des IDs, résultats ou preuves. Ne pas utiliser ce bloc comme preuve d’une exécution.

## 7. Sécurité, confidentialité et limites fonctionnelles

### 7.1 Limites de la CLI candidate

- La CLI fonctionne hors ligne et n’écoute sur aucun port; aucune route HTTP ou interface réseau n’est construite pour S3.
- Les seules entrées futures sont les fixtures nommées et explicitement approuvées. Aucun chemin fourni par un utilisateur n’est ouvert librement.
- La commande `simulate` n’accède pas à Internet et n’exécute pas un script de modèle, un binaire ou une commande shell arbitraire.
- Pas de collecte de logs, données personnelles, secrets, environnements, variables, identifiants machine, chemins personnels ou journaux internes.
- Le rapport reste sur écran par défaut si cette sortie est décidée; la persistance n’existe qu’après choix de destination, accès et rétention par le Directeur.
- Aucun contrôle de sécurité n’est réputé effectué par le fait qu’une CLI soit locale. L’isolation du runner est hors S3 et ne doit pas être revendiquée.

### 7.2 Messages d’erreur et sortie sûre

La spécification future des erreurs doit couvrir les catégories suivantes :

| Catégorie | Message utilisable | Détail interne à ne pas divulguer |
|---|---|---|
| Argument/commande invalide | Usage attendu et action non réalisée. | Trace complète ou environnement interne. |
| Scénario non reconnu | « Scénario inconnu ou non disponible dans le catalogue autorisé. » | Répertoire parcouru, chemin privé ou liste de fichiers non autorisés. |
| Précondition absente | « Parcours bloqué : une décision/entrée requise manque. » | Identifiant, contenu ou métadonnée non autorisé. |
| Manifeste manquant/invalide | « Référence indisponible ou format non pris en charge. » | Chemin local, extrait de fichier ou contenu sensible. |
| Erreur de génération du rapport | « Rapport non généré; vérifier le statut et l’autorisation de destination. » | Stacktrace, variable secrète, payload ou chemin personnel. |
| Tentative de mode réel | « Mode non pris en charge par S3; aucune action réelle effectuée. » | Aucun basculement implicite ou invocation sous-jacente. |

La rédaction de messages neutres ne prouve pas qu’un contrôle de sécurité a été testé. Tout essai futur d’erreur, de confidentialité ou de réseau est un test produit soumis à autorisation R14.

## 8. Cas de test futurs et oracles avant code

Les lignes ci-dessous sont des **cas candidats**, pas des tests écrits ou exécutés. Leur statut produit actuel est `BLOCKED` tant qu’il n’existe pas de contrat S2 approuvé, de critères décidés, de fixtures autorisées, d’environnement et de mandat de test R14. La revue documentaire du plan n’est pas une exécution produit.

| ID candidat S3 | Type futur | Précondition / entrée de test | Oracle à faire approuver avant code | Statut actuel du test produit |
|---|---|---|---|---|
| S3-T01 | Aide CLI | Appel de l’aide sans donnée ni fixture. | Aide exacte, limites et modes affichés; aucun accès ou effet. | `BLOCKED` |
| S3-T02 | Argument invalide | Commande ou option inconnue. | Erreur non destructive, code de sortie défini par décision; aucune action de repli. | `BLOCKED` |
| S3-T03 | Catalogue de scénarios | Catalogue C0 approuvé, scénario connu puis inconnu. | Seuls les scénarios explicitement autorisés sont listés; inconnue refusée. | `BLOCKED` |
| S3-T04 | Fixture non autorisée | Référence de scénario absente de l’allowlist approuvée. | Refus avant lecture/effet; aucun accès à une autre source. | `BLOCKED` |
| S3-T05 | Manifeste absent | Référence requise manquante dans une fixture synthétique permise. | État `BLOCKED` ou `NOT RUN` défini; aucun résultat inventé. | `BLOCKED` |
| S3-T06 | Manifeste mal formé | Fixture synthétique invalide ou version inconnue. | Erreur explicite, sans correction silencieuse ni fabrication de champ. | `BLOCKED` |
| S3-T07 | Autorisation absente | Tentative de parcours non couvert par une décision du Directeur. | Refus/`BLOCKED`; aucune action réelle ou lecture de données. | `BLOCKED` |
| S3-T08 | Affichage du mode | Parcours documentaire et simulation autorisée. | Mode visible dans l’aide, le terminal et le rapport; jamais implicite. | `BLOCKED` |
| S3-T09 | Bandeau du rapport | Production future d’un rapport de simulation. | Texte exact `SIMULATION — PAS UN RÉSULTAT RÉEL` présent en haut et dans l’export. | `BLOCKED` |
| S3-T10 | Frontière réel/simulé | Tentative de sélectionner un mode réel ou de le déclencher par une valeur. | Mode non supporté; pas de transfert, réseau, entraînement ou exécution réelle. | `BLOCKED` |
| S3-T11 | `NOT RUN` | Rapport d’un scénario non lancé. | Aucun score, résultat, mesure, artefact ou claim réel. | `BLOCKED` |
| S3-T12 | `NO_DATA` et `UNKNOWN` | Fixtures synthétiques représentant absence connue et état non établi. | États et explications restent distincts; aucune conversion en zéro. | `BLOCKED` |
| S3-T13 | Zéro dans une fixture | Exemple synthétique d’une valeur nulle avec unité/support/fenêtre fictifs. | Afficher la valeur comme exemple de fixture uniquement; distinguer de `NO_DATA` et de mesure produit. | `BLOCKED` |
| S3-T14 | Erreur de workflow | Erreur synthétique prévue par le protocole C0. | État d’erreur visible; aucun rapport ou statut de succès après l’erreur. | `BLOCKED` |
| S3-T15 | Absence de métriques ML | Tous scénarios C0. | Aucun score, prédiction, précision, rappel, F1, AUC, label ou seuil métier dans CLI/rapport. | `BLOCKED` |
| S3-T16 | Sémantique R5 | Vérification par fixture sentinelle synthétique sans accès aux artefacts. | `RAW_CODE_ONLY` et `result=-1/1` restent opaques; aucune classe ou sens métier. | `BLOCKED` |
| S3-T17 | Entrée de chemin arbitraire | Valeur qui ressemble à un chemin local ou une URL, utilisée comme scénario. | Rejetée; aucune ouverture de fichier, récupération réseau ou divulgation de chemin. | `BLOCKED` |
| S3-T18 | Confidentialité des erreurs | Fixture contenant uniquement des sentinelles fictives de chemin/secret, si autorisée. | Aucune sentinelle n’apparaît dans le message ou rapport; donnée réelle jamais utilisée. | `BLOCKED` |
| S3-T19 | Destination de rapport | Destination absente, non décidée ou refusée. | Aucun fichier écrit; état et message de sortie explicites. | `BLOCKED` |
| S3-T20 | Rapport interrompu | Échec simulé au cours du rendu. | Aucun faux rapport complet ni statut de réussite; sortie partielle clairement signalée ou supprimée selon règle approuvée. | `BLOCKED` |
| S3-T21 | Répétition du même scénario | Même fixture approuvée exécutée deux fois sous le même protocole. | Le contenu est cohérent pour le workflow; aucun résultat ML ou effet externe ne varie/est créé. | `BLOCKED` |
| S3-T22 | Absence de réseau | Exécution autorisée en environnement qui doit rester hors ligne. | Aucune requête ou listener; tout besoin réseau échoue fermé et reste hors S3. | `BLOCKED` |
| S3-T23 | Compréhension du rapport | Lecture du texte par le Directeur dans une revue documentaire. | Le Directeur peut identifier mode, absence de run réel, limites et prochaine étape; aucune séance de test utilisateur externe n’est présumée. | `REVIEW REQUIRED` |

**Statut des cas.** S3-T01–T22 sont des tests produit proposés, non autorisés et non exécutés; leur statut demeure `BLOCKED`. S3-T23 est une revue documentaire proposée; elle demeure `REVIEW REQUIRED` jusqu’à décision du Directeur. Aucun `PASS` produit n’est associé à ces lignes.

### Règle d’écriture future des tests

1. Obtenir les critères approuvés et le modèle d’état S2 décidé par le Directeur.
2. Écrire chaque cas, l’oracle, l’entrée synthétique permise, le mode, les limites, l’arrêt et la preuve avant le code.
3. Faire examiner le plan par le Directeur; corriger ou laisser `REVIEW REQUIRED` selon sa réponse.
4. Obtenir une autorisation de développement et une autorisation de test séparées, chacune exacte dans sa portée.
5. N’exécuter que les tests explicitement permis et sous les conditions fixées; ne pas ouvrir de fichiers R5 non-Markdown.
6. Enregistrer les états exacts; `NOT RUN`, `BLOCKED`, erreur, absence et simulation ne sont jamais changés en `PASS` par complétude ou absence de finding.

## 9. Découpage en sous-sprints

Les sept sous-sprints suivent une séquence qui met la définition des tests **avant** l’implémentation future. Ils conservent l’enveloppe de la roadmap générale : **14–22 h**; délais de réponse et d’autorisation exclus.

| Sous-sprint | Sujet | Effort indicatif | Résultat principal |
|---|---|---:|---|
| **S3.1** | Porte d’entrée et définition du parcours | 1,5–2 h | Besoin de CLI et périmètre C0 à faire décider; blocages listés. |
| **S3.2** | Protocole et catalogue de fixtures synthétiques | 2–3 h | Spécification C0 et exclusions; aucune fixture générée sans autorisation. |
| **S3.3** | Flux et commandes CLI candidates | 2–3 h | Carte de commandes, entrées permises, erreurs et effets à faire arbitrer. |
| **S3.4** | Structure du rapport et vocabulaire des états | 2–3 h | Gabarit de rapport et règles de visibilité de mode, statut et limites. |
| **S3.5** | Cas de tests, oracles et critères d’arrêt pré-code | 2,5–4 h | Matrice S3-T01–T23 relue avant toute implémentation. |
| **S3.6** | Réalisation future conditionnelle de la CLI et du workflow C0 | 2,5–4 h | Si autorisé : CLI minimale et parcours synthétique borné; sinon `BLOCKED`, aucun code. |
| **S3.7** | Revue documentaire, guide et porte de sortie | 1,5–3 h | Dossier de décision, guide et état de sortie, sans GO implicite. |
| **Total** |  | **14–22 h** | **2–4 semaines indicatives à 6–10 h/semaine; attente exclue.** |

Charge basse : 1,5 + 2 + 2 + 2 + 2,5 + 2,5 + 1,5 = **14 h**. Charge haute : 2 + 3 + 3 + 3 + 4 + 4 + 3 = **22 h**. Ces valeurs sont conservées par rapport à la roadmap de référence; elles ne constituent ni des dates garanties ni un coût monétaire du temps de travail.

## 10. Sous-sprints détaillés

### S3.1 — Porte d’entrée et définition du parcours

**But.** Confirmer que le Directeur souhaite une CLI et un parcours synthétique, et que la démonstration répond à un besoin de compréhension du workflow plutôt qu’à une attente de validation ML.

**Travail documentaire du stagiaire**
1. Relever les décisions S0, S1 et S2 disponibles et la portée qui reste ouverte.
2. Décrire le parcours candidat de la section 4 sans le présenter comme décidé.
3. Distinguer l’objectif d’une CLI (aide, sélection contrôlée, visualisation d’états, rapport) d’une UI, d’un endpoint ou d’un outil d’exploitation.
4. Lister les frontières obligatoires : C0 uniquement, pas de données réelles, pas de modèle, pas de réseau, pas d’export non approuvé.
5. Préparer les critères permettant au Directeur de refuser la CLI ou d’en réduire la portée.

**Questions adressées au Directeur**
- Une CLI locale est-elle réellement utile pour le besoin défini, ou un exemple documentaire suffit-il?
- Quel parcours précis souhaite-t-il comprendre : statut bloqué, run non exécuté, erreur, simulation complète, rapport?
- Le but est-il exclusivement de démontrer le workflow, sans entraînement, inférence ni métrique ML?
- Quelles exigences R15 approuvées doivent être visibles dans ce parcours? Si aucune n’est approuvée, lesquelles restent de simples références candidates?

**Livrables.** Fiche besoin/parcours; décisions et exclusions; registre des dépendances S0/S1/S2.

**Critère de sortie.** Le besoin de CLI et le type de sortie sont décidés ou laissés `REVIEW REQUIRED`; sans décision, aucune commande n’est considérée comme requise.

**Dépend de.** S0, S1 et S2; aucune vérification de machine ou de dossier.

**Effort.** 1,5–2 h. **Coût :** aucun achat/service estimé; le budget reste `UNKNOWN`.

### S3.2 — Protocole et catalogue de fixtures synthétiques

**But.** Établir une règle de conception garantissant que les fixtures de démonstration sont artificielles, minimales, identifiables et indépendantes des données réelles.

**Travail documentaire du stagiaire**
1. Définir pour chaque scénario C0 son objectif pédagogique, champs utilisés, état attendu, message, preuve et limite.
2. Préciser une méthode de construction synthétique indépendante : valeurs inventées pour illustrer états et transitions; aucun échantillon, transformateur, paramètre, structure de ligne ou valeur copiée depuis C1/R5.
3. Définir une allowlist de scénarios et une règle d’évolution/versionnement; ne pas résoudre des chemins ou ressources libres.
4. Séparer les états `BLOCKED`, `NOT RUN`, `NO_DATA`, `UNKNOWN`, erreur, parcours simulé terminé et exemple numérique zéro.
5. Documenter que l’exemple zéro est une valeur illustrative de fixture, non une mesure de données ou de modèle; unité, support et fenêtre servent seulement à rendre le scénario intelligible.
6. Recueillir une autorisation expresse du Directeur avant toute création de fixture future.

**Questions adressées au Directeur**
- Autorise-t-il un protocole de fixtures 100 % synthétiques, et quels types de valeurs ou exemples sont exclus?
- Les fixtures doivent-elles être textuelles/documentaires seulement ou pourront-elles être générées après autorisation distincte?
- Quels états sont nécessaires à la démonstration; certains sont-ils inutiles ou confus?
- Quel nom, version, référence et durée de conservation seraient permis si un fichier de fixture devait un jour exister?

**Livrables.** Spécification du protocole et du catalogue C0; matrice `scenario / objectif / champs / mode / état / sortie / limites / autorisation`; mention explicite qu’aucun artefact n’existe pour l’instant.

**Critère de sortie.** L’indépendance des fixtures est vérifiable au niveau de la conception et validée par le Directeur; sans autorisation, la sortie reste une proposition et aucun fichier n’est créé.

**Dépend de.** S3.1 et décisions S2 sur états/manifeste; aucune consultation ou transformation des données R5.

**Effort.** 2–3 h. **Coût :** aucun service externe; coût du stockage futur `UNKNOWN`.

### S3.3 — Flux et commandes CLI candidates

**But.** Définir le parcours et les commandes nécessaires sans se lier à une stack ou une syntaxe non décidée.

**Travail documentaire du stagiaire**
1. Décrire le début, l’entrée, la prévalidation, le choix de scénario, l’affichage des états, le rendu du rapport et la fermeture.
2. Pour chaque commande conceptuelle, écrire arguments permis, préconditions, comportement, sorties, erreurs, statut et effets sur fichiers.
3. Prévoir une aide et une erreur d’usage qui ne déclenchent aucune lecture ou action implicite.
4. Définir le traitement d’un scénario inconnu/non permis et d’une destination de rapport non approuvée.
5. Exclure les chemins arbitraires, scripts externes, URLs, options de réseau, mode réel, entraînement, prédiction et déploiement.
6. Si S1 n’a pas choisi une forme de sortie ou de commande, présenter des options au Directeur sans les figer.

**Questions adressées au Directeur**
- Le catalogue de scénarios, une commande `simulate` et une sortie `report` répondent-ils au besoin minimal?
- Le rapport doit-il sortir sur écran, en fichier local autorisé, ou les deux? Quelle destination et durée seraient approuvées?
- La CLI doit-elle être non interactive? Quel comportement doit-elle avoir sans argument, avec un argument inconnu ou une erreur?
- Quels éléments d’aide doivent expliquer que le mode réel n’est pas pris en charge?

**Livrables.** Diagramme textuel du flux; table des commandes; matrice des arguments, erreurs et effets; liste des choix non décidés.

**Critère de sortie.** Chaque commande a un périmètre précis et un refus sûr; aucune action ne dépend d’une ressource non approuvée; le Directeur accepte, modifie ou refuse le parcours.

**Dépend de.** S3.1–S3.2 et décisions de format S1/S2; aucun code ou test.

**Effort.** 2–3 h. **Coût :** aucune licence ou stack retenue; éventuels frais futurs inconnus.

### S3.4 — Structure du rapport et vocabulaire des états

**But.** Rendre immédiatement visible ce qui a été simulé, ce qui n’a pas été exécuté et ce qui n’est ni connu ni mesuré.

**Travail documentaire du stagiaire**
1. Proposer les sections du rapport en 6.1 et un ordre de lecture clair.
2. Réutiliser seulement les états S2 que le Directeur a approuvés; si le vocabulaire S2 reste ouvert, marquer la dépendance et ne pas créer d’enum concurrent.
3. Rendre l’avertissement de simulation visible dans le titre, le résumé et l’export éventuel.
4. Écrire des exemples de libellés neutres pour `NOT RUN`, `BLOCKED`, `NO_DATA`, `UNKNOWN` et erreur.
5. Définir les règles pour une valeur numérique illustrative, avec unité/support/fenêtre fictifs, sans métrique de performance.
6. Interdire les termes `accuracy`, `precision`, `recall`, `F1`, `AUC`, classe, prédiction ou « détection correcte » dans un rapport C0, sauf pour les citer comme éléments non produits.
7. Décrire comment le rapport reste compréhensible sans couleur, afin de ne pas faire dépendre le sens d’un seul signal visuel.

**Questions adressées au Directeur**
- Le message exact `SIMULATION — PAS UN RÉSULTAT RÉEL` est-il suffisamment clair et doit-il apparaître à chaque page/section exportée?
- Quel format est accepté (texte, Markdown, JSON) et quels champs sont indispensables?
- Le scénario `C0-ZERO` est-il utile ou risquerait-il d’être interprété comme une mesure réelle? Le Directeur peut le refuser.
- Quelles formulations évitent d’assimiler « workflow complété » à « modèle réussi »?

**Livrables.** Gabarit textuel et dictionnaire de libellés; exemples purement fictifs identifiés comme tels; table des statuts et modes.

**Critère de sortie.** Un lecteur, et en premier lieu le Directeur, peut identifier le mode, l’absence de résultat ML réel, la provenance synthétique et les inconnues à partir du texte seul; aucune conclusion métier n’est revendiquée.

**Dépend de.** S2 approuvé pour les états et références; aucune sortie de produit n’est générée.

**Effort.** 2–3 h. **Coût :** aucun stockage ou service choisi; coût total `UNKNOWN`.

### S3.5 — Cas de tests, oracles et critères d’arrêt avant le code

**But.** Définir les comportements vérifiables et les risques d’ambiguïté avant toute implémentation future.

**Travail documentaire du stagiaire**
1. Convertir les intentions S3-T01–T23 en fiches de tests avec préconditions, mode, données synthétiques, étape, oracle, résultat attendu, preuve et condition d’arrêt.
2. Inclure les cas positifs et négatifs : aide, argument inconnu, fixture inconnue, manifeste manquant, absence d’autorisation, erreur, rapport interrompu et refus d’écriture.
3. Couvrir la distinction documentaire/simulation/réel, l’avertissement visible, l’absence de métriques et la sémantique des états.
4. Définir les assertions de confidentialité : messages sans chemins personnels, sans secrets, sans contenu de donnée et sans variable d’environnement.
5. Inclure un cas de non-réseau et non-listener dans le plan seulement; aucune inspection réseau ou scan n’est fait dans ce travail.
6. Séparer les contrôles documentaires de ce plan des futurs tests unitaires/CLI et de toute revue utilisateur.
7. Faire examiner les oracles au Directeur; si le critère dépend d’une exigence R15 non approuvée, garder le test `REVIEW REQUIRED` ou `BLOCKED`.

**Questions adressées au Directeur**
- Quels cas sont des conditions de sortie obligatoires et lesquels sont des options de conception?
- Le Directeur confirme-t-il l’oracle de distinction entre `NO_DATA`, `UNKNOWN`, `NOT RUN`, erreur, blocage et zéro fictif?
- Quelles données de fixture, commandes et preuves sont autorisées pour les futurs tests?
- Quel format de preuve est acceptable et où pourrait-il être conservé, si un test était autorisé?
- Quelles conditions imposent l’arrêt immédiat (donnée réelle détectée, tentative réseau, fixture hors allowlist, fuite de chemin/secret)?

**Livrables.** Matrice S3-T01–T23 et fiches d’oracle; critères d’arrêt; liste des cas non autorisés; traçabilité aux R14 existantes.

**Critère de sortie.** Les tests sont écrits et relus avant le code; les prérequis et preuves sont définis; aucune ligne n’est décrite comme exécutée. Si l’autorisation manque, test produit `BLOCKED`.

**Dépend de.** S3.1–S3.4, état de S2 et décision sur fixtures; aucune exécution de test dans la rédaction actuelle.

**Effort.** 2,5–4 h. **Coût :** aucun runner ni outil sélectionné; aucune dépense autorisée.

### S3.6 — Réalisation future conditionnelle de la CLI et du workflow C0

**But.** Décrire la réalisation future minimale qui pourrait suivre si, et seulement si, le Directeur autorise le code, les fixtures et l’environnement.

**Travail futur, non effectué ici**
1. Implémenter l’aide, le catalogue fermé, les commandes et validations que le Directeur a approuvés.
2. Utiliser exclusivement les fixtures synthétiques autorisées, dans le mode C0; ne pas brancher C1, R5 ou une source réelle.
3. Faire afficher le mode et les états avant tout rendu; arrêter lorsque le contrat, la référence, la fixture ou l’autorisation est manquant.
4. Produire le rapport selon le gabarit approuvé et la destination choisie; ne pas persister de résultat si la destination n’est pas autorisée.
5. Garder la fonction de simulation séparée d’un éventuel futur runner réel; aucune branche ou commande réelle n’est disponible dans S3.
6. Exécuter seulement les tests autorisés par un mandat R14 distinct après que les cas et oracles sont rédigés et relus.
7. Documenter les limites techniques; une CLI locale n’est pas en soi une sandbox, un système sécurisé ou une garantie hors réseau sans preuve autorisée.

**Questions adressées au Directeur**
- Autorisez-vous séparément le code de la CLI, sur quel dépôt/emplacement et avec quels outils déjà approuvés?
- Le seul stockage permis est-il la sortie écran ou une destination locale précise a-t-elle été décidée?
- Les fixtures C0 approuvées peuvent-elles être exécutées, et quelles sorties sont permises?
- Autorisez-vous les tests de cette CLI; pour quels cas, environnement et preuve?

**Livrables si autorisé.** Code de CLI local minimal, fixtures C0 approuvées, rapport de workflow synthétique, guide, résultats de tests autorisés ou statuts exacts `BLOCKED`/`NOT RUN`.

**Critère de sortie.** Le produit, si autorisé, ne peut parcourir que le scénario synthétique choisi, affiche clairement qu’il s’agit d’une simulation, n’effectue aucune action réelle ou réseau et ne produit aucune métrique ML. Sans mandat explicite, ce sous-sprint n’est pas exécuté et reste `BLOCKED`.

**Dépend de.** S3.1–S3.5, approbation S2, décisions de S1, mandat de code, protocole C0 et autorisation de test séparée.

**Effort.** 2,5–4 h dans l’enveloppe planifiée si les dépendances sont satisfaites; tout travail supplémentaire nécessite un arbitrage documenté du Directeur. **Coût :** pas de fournisseur ou achat prévu; ressources matérielles disponibles et coût local `UNKNOWN`.

### S3.7 — Revue documentaire, guide et porte de sortie

**But.** Vérifier que le plan, l’interface, le rapport et toute réalisation autorisée restent cohérents avec les décisions du Directeur, et transmettre les limites sans effet d’annonce.

**Travail documentaire du stagiaire**
1. Relier chaque comportement, message et scénario à un critère approuvé ou à une proposition explicitement ouverte.
2. Vérifier les références, statuts, modes, messages d’erreur et avertissements; conserver les refus et blocages visibles.
3. Préparer un guide d’utilisation qui sépare commandes de documentation et simulation, et dit explicitement que le mode réel n’est pas pris en charge par S3.
4. Faire examiner la compréhension et les limites par le Directeur, sans organiser de session avec un tiers ou utilisateur externe sans sa décision distincte.
5. Présenter les résultats de toute validation future sous forme exacte; ne pas transformer des cas non exécutés en résultats.
6. Préparer un état de sortie et une demande séparée pour toute suite.

**Questions adressées au Directeur**
- Le livrable est-il compréhensible et borné, ou faut-il le corriger, réduire ou refuser?
- Les mots « simulé », « non exécuté », « bloqué », « inconnu » et « zéro fictif » sont-ils distingués comme attendu?
- La sortie est-elle destinée uniquement au Directeur? Toute autre audience ou publication demanderait une décision nouvelle.
- La suite doit-elle s’arrêter au guide, corriger S3 ou préparer une demande de mandat séparée?

**Livrables.** Guide candidat; matrice de traçabilité; compte rendu de décision; liste d’éléments ouverts; porte de sortie.

**Critère de sortie.** Un lecteur peut reconnaître le mode et les limites sans confusion; le Directeur décide `READY_FOR_REVIEW`, `REWORK`, `DEFERRED`, `NO-GO` ou `BLOCKED`; aucune décision ne vaut autorisation de déploiement ou de production.

**Dépend de.** S3.1–S3.6 et revue du Directeur; aucune séance utilisateur non autorisée.

**Effort.** 1,5–3 h. **Coût :** aucune dépense prévue; coût global non établi.

## 11. Questions de décision à adresser au Directeur

| ID documentaire | Question | Défaut prudent si aucune décision n’est fournie |
|---|---|---|
| S3-Q01 | La CLI locale est-elle nécessaire, ou un document statique suffit-il? | Pas de CLI finale ni d’implémentation. |
| S3-Q02 | Quel parcours C0 doit être montré et quelles étapes sont exclues? | Aucun scénario n’est sélectionné. |
| S3-Q03 | Le protocole de fixtures synthétiques proposé est-il autorisé? | Aucune fixture générée ou exécutée. |
| S3-Q04 | Quels scénarios parmi C0-DOC/BLOCKED/NOTRUN/NODATA/ERROR/SIM-OK/ZERO sont utiles? | Les IDs restent des concepts; pas d’artefact ni de données d’exemple. |
| S3-Q05 | Quel vocabulaire d’états S2 est approuvé pour la CLI et le rapport? | Réutiliser seulement les noms documentaires, sans les traiter comme schéma produit. |
| S3-Q06 | Quelle commande ou action minimale est attendue? | Les noms de commande restent des exemples. |
| S3-Q07 | Quel format et quelle destination sont permis pour le rapport? | Aucun fichier de rapport écrit. |
| S3-Q08 | Le message exact de simulation est-il accepté? | Maintenir le bandeau proposé, sans rapport de produit. |
| S3-Q09 | Un exemple numérique zéro est-il souhaité ou doit-il être retiré? | Retirer le scénario C0-ZERO des propositions exécutables. |
| S3-Q10 | Les tests et leurs oracles sont-ils acceptés, avec quelle fixture et quel arrêt? | Tous les tests produit demeurent `BLOCKED`. |
| S3-Q11 | Le Directeur autorise-t-il séparément le développement de la CLI? | Aucun code, installation ou modification. |
| S3-Q12 | Le Directeur autorise-t-il séparément les tests de la CLI? | Aucun test produit exécuté. |
| S3-Q13 | Le rapport est-il réservé au Directeur ou une autre audience est-elle demandée? | Pas de partage, publication ou diffusion. |
| S3-Q14 | S3 est-il accepté pour revue, à retravailler, différé ou refusé? | Statut `BLOCKED`/`REVIEW REQUIRED` conservé. |

Ces questions sont des repères de ce document et ne modifient pas les registres centraux. Toute réponse doit être datée et limitée à l’objet, au document et à la version correspondants.

## 12. Critères d’acceptation candidats et porte de sortie

### Critères fonctionnels candidats

1. L’aide décrit les actions permises et les limites sans lancer de scénario.
2. Seuls les IDs de scénarios C0 expressément approuvés sont visibles et sélectionnables.
3. Les entrées manquantes, références inconnues ou décisions absentes provoquent un arrêt explicite et non destructif.
4. Chaque écran, message et rapport porte le mode; un rapport C0 montre le bandeau exact `SIMULATION — PAS UN RÉSULTAT RÉEL`.
5. Les états de workflow restent distincts : `NOT RUN`, `BLOCKED`, `NO_DATA`, `UNKNOWN`, erreur, parcours simulé terminé et valeur zéro fictive.
6. Aucun score, prédiction, classe, métrique, résultat ML ou affirmation de valeur métier n’apparaît.
7. Les erreurs n’exposent ni chemin local privé, ni donnée, ni secret, ni trace interne.
8. Aucun accès réseau, listener, service, transfert, entraînement, inférence ou action réelle n’est proposé ou déclenché.
9. Une simulation terminée ne produit pas d’approbation ou de promotion automatique.
10. Toute sortie persistante a une destination explicitement approuvée; sinon, aucun fichier n’est créé.

### Porte d’entrée avant la réalisation

Avant tout développement futur, le Directeur doit avoir décidé :

- le besoin CLI et le parcours C0;
- le contrat et les états S2 consommés;
- la liste et le protocole des fixtures synthétiques;
- le format du rapport, ses avertissements, sa destination et sa rétention;
- les commandes, limites d’accès, erreurs et comportements sûrs;
- les cas/oracles, preuves et critères d’arrêt, écrits avant le code;
- le scope, l’environnement, les outils et les fichiers permis par le mandat de développement;
- un mandat de test R14 distinct si le produit doit être exécuté.

Une réponse partielle lève seulement sa condition. Si une fixture autorisée manque, aucun scénario C0 ne s’exécute. Si l’autorisation de test manque, les tests restent `BLOCKED` ou `NOT RUN`; le code ne peut pas être présenté comme vérifié.

### Critères de sortie de S3 documentaire

Le dossier peut être remis pour revue lorsque le parcours, les commandes, les fixtures, le rapport, les erreurs, les cas futurs, les coûts et les blocages sont décrits et que les références locales sont cohérentes. Cette sortie est documentaire seulement; elle n’approuve ni l’interface ni les fixtures, et n’autorise pas le développement, l’exécution, le stockage ou le partage.

### Critères de sortie d’une réalisation future éventuelle

Une réalisation ultérieure ne pourrait être déclarée prête à revue que si le Directeur a autorisé le scope, si le plan de test a été écrit avant le code, si le code reste dans la limite C0, si les tests autorisés ont une preuve et si le rapport ne contient aucune conclusion ML/métier. Un test non exécuté garde `NOT RUN` ou `BLOCKED`; une fixture ou un test plan ne donne pas un `PASS` produit.

## 13. Risques et mesures de maîtrise

| Risque | Conséquence possible | Mesure/porte proposée |
|---|---|---|
| Simulation prise pour un run réel | Décision ou communication fondée sur une preuve inexistante. | Bandeau visible dans tous les exports; mode répété; revue des messages par le Directeur. |
| Fixture C0 dérivée d’une donnée réelle | Réutilisation non autorisée de R5/C1 ou fuite de contenu. | Protocole exclusivement synthétique; aucun échantillon, mapping ou fichier réel. |
| `NO_DATA` ou `NOT RUN` rendu comme zéro/succès | Résultat trompeur et fausse assurance. | Statuts distincts, cas négatifs pré-code et unités/supports pour les seuls exemples numériques fictifs. |
| CLI ouvre un chemin arbitraire | Accès non prévu à des fichiers sensibles. | Catalogue fermé; pas de paramètre de chemin libre; refus avant lecture. |
| Rapport révèle des chemins ou secrets | Divulgation de métadonnées sensibles. | Messages neutres, sortie expurgée, aucune trace brute; tests futurs soumis à autorisation. |
| Présence d’une commande réseau ou d’un mode réel | Action hors mandat ou transfert non voulu. | Pas de route/listener/option de mode réel; toute évolution exige une nouvelle décision. |
| CLI présentée comme preuve de qualité ML | Confusion entre workflow et performance. | Pas de métrique, prédiction, label ou claim; rapport rappelle l’absence d’entraînement/inférence. |
| Exigence R15 candidate transformée en critère obligatoire | Scope non décidé et code prématuré. | Traçabilité par ID et état candidat; décision du Directeur avant adoption. |
| Test plan interprété comme test passé | Faux `PASS` ou conformité revendiquée. | Statut exact R14, aucune preuve d’exécution, séparation de la QA documentaire et produit. |
| Effort ou portée dépasse S3 | Dérive vers données réelles, API, UI ou déploiement. | Enveloppe 14–22 h; arrêter et soumettre toute extension au Directeur. |

## 14. Effort, calendrier et coûts

- **Enveloppe de planification S3 :** 14–22 h, inchangée par rapport à la roadmap générale; le détail des sous-sprints totalise exactement cette plage.
- **Durée indicative :** 2–4 semaines à 6–10 h/semaine, hors attentes et décisions.
- **Frais directs planifiés :** aucun achat, abonnement, compte, service cloud ou licence payante n’est autorisé ou choisi dans ce document.
- **Matériel et coûts locaux :** disponibilité, électricité, stockage et capacité de la machine ne sont pas vérifiés; coûts `UNKNOWN`.
- **Budget et coût total :** `UNKNOWN`; aucune valeur locale, fiscale, de travail, de support ou de rétention n’est inférée.
- L’enveloppe horaire provient de la roadmap de référence; aucun taux ou coût monétaire du temps de travail n’est calculé.

## 15. Traçabilité vers les exigences et tests existants

| Sujet | Références candidates | Relation avec S3 | Limite conservée |
|---|---|---|---|
| Séparation des statuts/modes et messages | R15-REQ-010/013; R14 `UNIT-001`, `API-002` | Les cas S3 vérifient à terme que les états affichés ne sont pas confondus. | R15 reste candidat; aucun test produit exécuté ou autorisé. |
| Refus d’action non autorisée | R15-REQ-009/012/024; R14 `UNIT-002` | Le workflow simulé doit rester dans un scope et bloquer les actions non prévues. | N’atteste aucun contrôle de sécurité réel. |
| Traces, références et preuve | R15-REQ-007/008/020; R14 `INT-001`, `REQ-001` | Le rapport cite les références synthétiques nécessaires et les limites. | Aucun registre actif, aucun lineage de run réel ou chaîne testée. |
| Séparation du mode de démonstration | R15-REQ-021/025; R14 `DEMO-001`, `DEMO-002` | S3 couvre seulement la préparation documentaire et le mode synthétique C0 futur. | `DEMO-001` reste `NOT RUN`; `DEMO-002` demeure bloqué; aucun statut R14 n’est modifié. |
| Contrats de domaine, fixtures et états | S2, R6 et R12 | Les états et références de S3 dépendent de décisions S2 et du contrat adopté. | S2 reste un document préparatoire; aucun schéma ou outil n’est actif. |
| UX/accessibilité de la sortie texte | R13 et R14, le cas échéant | Lisibilité, textes explicites et fonctionnement clavier sont des sujets de conception à confirmer. | R13 reste préliminaire; aucune conformité WCAG ou revue utilisateur n’est revendiquée. |

Les identifiants `S3-T01–T23`, `S3-Q01–Q14` et les noms C0 de ce dossier sont des clés de planification locales. Ils ne créent pas de nouveaux IDs dans les registres R14/R15 et ne mettent pas à jour leur statut.

## 16. Références internes

- [Roadmap générale S0–S7](../ROADMAPS_ET_AUDIT/ROADMAP_EM_MLOPS_DEPLOY.md) — portée et estimation de S3 à 14–22 h.
- [Sprint 0 — Cadrage, besoin et portes de décision](SPRINT_0_CADRAGE_ET_DECISIONS.md) — besoin et périmètre à décider.
- [Sprint 1 — Stack, versions, machine et coûts](SPRINT_1_STACK_VERSIONS_MACHINE_COUTS.md) — options de CLI, environnement et coûts non approuvées.
- [Sprint 2 — Contrats de domaine, manifeste et invariants](SPRINT_2_CONTRATS_MANIFESTE_INVARIANTS.md) — dépendance de contrat, états et références.
- [R15 — Exigences consolidées](../10_SYNTHESE_ET_TRACABILITE/R15_EXIGENCES_CONSOLIDEES.md) et [matrice R15](../10_SYNTHESE_ET_TRACABILITE/R15_MATRICE_TRACABILITE.md) — exigences candidates.
- [R14 — Stratégie de tests et recette](../09_UX_TESTS_ET_QUALITE/R14_STRATEGIE_TESTS_ET_RECETTE.md) et [matrice R14](../09_UX_TESTS_ET_QUALITE/R14_MATRICE_PREUVES_DEMO.md) — aucun test produit autorisé/exécuté; statuts de référence conservés.
- [R13 — Spécification UX préliminaire](../09_UX_TESTS_ET_QUALITE/R13_SPECIFICATION_UX_PRELIMINAIRE.md) — référence préliminaire, non approbation de parcours.

Ces liens renvoient à des documents de référence. Le présent plan ne modifie aucun d’eux et ne consulte aucun artefact R5 non-Markdown.

## 17. Limites de la présente rédaction

Le document spécifie un futur parcours potentiel, pas une CLI disponible. Les commandes, fixtures, états, champs, messages, formats et critères sont des propositions jusqu’à décision explicite du Directeur. C0 ne prouve ni entraînement, ni détection, ni performance ML. Les exigences R15 restent candidates, les recommandations R16 non décisionnelles et les tests R14 produit non exécutés. Aucune capacité, autorisation, donnée, destination, budget, machine ou dépense n’est réputée disponible ou approuvée.
