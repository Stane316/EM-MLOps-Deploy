# Sprint 0-02 — Domaines, états, manifestes, écrans et CLI

**Place :** Sprint 0 → deuxième sous-sprint documentaire  
**Rattachement officiel :** P1 — spécification des domaines, écrans, CLI, états et manifestes (PDF v3.0, pp. 8–9 et 14)  
**État :** fiche de planification validée par l’utilisateur le 3 novembre 2026; les futures spécifications produit et maquettes ne sont pas réalisées ou approuvées par cette validation.  
**Dépend de :** Sprint 0-01, pour le périmètre et la terminologie reliés au PDF.  
**Sortie vers :** Sprint 0-03, pour transformer les contrats et parcours en plan de tests, backlog et préparation locale.

## 1. But

Définir ce que la future spécification technique et les maquettes doivent expliciter pour les concepts, les modes/états, les manifestes, les six écrans Web et les six commandes CLI du PDF. Le résultat attendu est un contrat lisible et traçable, pas un modèle physique, une API réellement exécutée, une interface codée ou un choix de framework.

## 2. Garde-fous de conception

- Le PDF v3.0 prévaut; les conceptions R12/R13/R14 ou les roadmaps S0–S7 restent historiques.
- Ne pas ajouter d’écran, commande, rôle, modèle de données ou fonctionnalité sans source. Si un détail nécessaire n’est pas indiqué, le marquer `PROPOSITION` ou `À DÉCIDER`.
- Web et CLI appellent la même logique métier; un run créé via Web doit être consultable via CLI et produire des rapports identiques, selon le PDF p. 9.
- Le mode décrit la nature d’une exécution; l’état d’exécution décrit son déroulement; l’état de mesure décrit une mesure. Ne pas fusionner ces catégories.
- Les mesures absentes ne sont jamais traduites en zéro observé.
- Simulation et inférence hors ligne ne requièrent pas d’appel réseau. Aucune URL analysée n’est résolue ou appelée.
- La maquette reste textuelle/basse fidélité. Aucun outil Figma, compte externe ou service de génération n’est requis.

## 3. Travail détaillé de l’agent

### Tâche 01 — Modèle de domaine logique

À partir des écrans/commandes du PDF, décrire les objets conceptuels minimum nécessaires. Concepts à examiner — sans imposer ces noms comme un schéma :

- **Source/catalogue** : ressources proposées, métadonnées et limites;
- **Dataset/référence de données** : source/version, schéma, labels/mapping et contraintes documentées;
- **Modèle/version** : identifiant/version/format et référence exacte;
- **Scénario** : scénario de simulation ou de workflow identifiable par `<scenario-id>`;
- **Run/exécution** : mode, état, références, paramètres et résultats associés;
- **Évaluation/protocole** : mesures, classe/support, protocole, résultats et état des mesures;
- **Revue/décision** : version exacte examinée, commentaire et décision tracée;
- **Rapport** : contenu lisible/JSON exportable et lien au run/version concerné.

Pour chaque concept, spécifier à produire : définition; responsabilités; identifiant; version; liens vers d’autres concepts; champs requis/facultatifs si le PDF le permet; validation; erreurs; état vide; écran/commande qui l’utilise; exigences et tests qui le couvrent.

**À ne pas décider en Sprint 0-02 :** tables SQLite, ORM, noms de classes/code, endpoints, migration de base, technologies concrètes, identifiants définitifs autres que ceux du contrat CLI. Le PDF prescrit SQLite dans P2, mais P1 ne crée pas la base.

### Tâche 02 — Modes et états

Reproduire et définir les libellés officiels du PDF p. 8, puis décrire leur sens et leur place dans les parcours. Ne pas les enrichir par analogie avec d’autres projets.

| Catégorie | Valeurs officielles | Travail de conception requis |
|---|---|---|
| Mode d’exécution | `SIMULATION`; `INFÉRENCE DE RÉFÉRENCE`; `ÉVALUATION`; `RÉEL NON-PRODUCTION`; `PRODUCTION` | Décrire ce que chaque mode permet de conclure, ses entrées/références et ses limites; séparer les modes des états. |
| État d’exécution | `NON EXÉCUTÉ`; `BLOQUÉ`; `SIMULÉ`; `EN COURS`; `RÉUSSI TECHNIQUEMENT`; `ÉCHEC TECHNIQUE`; `À REVOIR` | Décrire définition, déclencheur, transitions autorisées et affichage; les transitions non fixées restent ouvertes. |
| État de mesure | `AUCUNE DONNÉE`; `INCONNU`; `PÉRIMÉ`; `ERREUR DE MESURE`; `ZÉRO OBSERVÉ` | Décrire source/date/support; distinguer absence, inconnue, périmée, erreur et zéro effectivement mesuré. |

Les transitions, effets d’une revue et combinaisons complètes de valeurs doivent être reliés aux exigences du PDF. Ne pas présenter `RÉUSSI TECHNIQUEMENT` comme une validation métier du modèle ou de sa qualité.

### Tâche 03 — Contrat logique des manifestes

Le PDF nomme les manifestes et la commande `emmlops dataset validate <manifest>`, mais la fiche présente ne fige pas les types ou champs que le PDF ne définit pas. La spécification devra :

1. déterminer, à partir du PDF, quels types de manifeste sont nécessaires au socle initial;
2. tracer chaque type/champ vers un parcours, un écran, une commande ou un critère;
3. pour chaque champ retenu, préciser nom logique, type, présence requise, format, règle de validation, exemple fictif éventuel et message d’erreur;
4. décrire la version de schéma, compatibilité, références croisées, validation des chemins locaux et comportement sur un manifeste absent/invalide/partiellement connu;
5. préciser quelles métadonnées sont nécessaires pour les sources, versions, licences, labels/mappings et limites en se fondant sur l’écran Catalogue du PDF;
6. définir le rapport de validation et les conditions qui bloquent un run complet.

**Limites :** aucun manifeste réel n’est généré; aucun dataset/modèle n’est téléchargé; aucun schéma JSON, fichier de configuration, URI ou commande de validation n’est exécuté. Si le PDF ne permet pas de conclure, inscrire l’option et la question à décider plutôt que d’ajouter un type de manifeste caché.

### Tâche 04 — Spécification des six écrans Web

Le PDF v3.0 pp. 8–9 décrit exactement six écrans. Les maquettes et contrats doivent les couvrir tous, sans écran de configuration, connexion, administration ou autre fonction ajoutée.

| Écran officiel | Contenu prescrit par le PDF | Éléments de conception à préciser |
|---|---|---|
| **Vue d’ensemble** | Runs par mode et statut, derniers événements, blocages; état vide explicite. | Informations visibles dans l’état initial; distinction modes/statuts; représentation des blocages et absence de runs. |
| **Catalogue** | Sources, modèles, versions, licences, labels, mappings, limites. | Séparation dataset/modèle/scénario si justifiée; références exactes; source/version; état incomplet et validation. |
| **Runs** | Création d’une simulation, étape courante, historique, références, résultats, erreurs. | Préconditions de lancement; progression; état `BLOQUÉ`; différence simulation/inférence/évaluation; détails consultables. |
| **Évaluation** | Métriques par classe, supports, matrice de confusion, protocole. | Mesures avec supports; état de mesure; absence distincte de zéro; protocole et version de données/modèle. |
| **Revue** | Dossier d’une version exacte, commentaire et décision tracés. | Version précise; contexte et preuves; commentaire; décision humaine; absence d’auto-promotion. |
| **Rapports** | Consultation et export Markdown/JSON. | Run/version lié; présentation de statuts et références; export des formats prescrits; erreur/rapport indisponible. |

Pour chaque écran, produire une maquette qui montre au minimum son état nominal ou vide et, lorsque pertinent, un état bloqué/erreur ou « à revoir ». Les rôles graphiques et les actions visuelles ne créent pas une nouvelle autorité métier.

### Tâche 05 — Contrat des six commandes CLI

Le nom et la syntaxe ci-dessous sont ceux du PDF v3.0, p. 9. La conception explique préconditions, entrées, résultat métier, statut, erreurs, références et format; elle ne crée pas de commande ou d’option supplémentaire.

```text
emmlops catalog list
emmlops dataset validate <manifest>
emmlops simulation run --scenario <scenario-id>
emmlops run show <run-id>
emmlops report export <run-id> --format md|json
emmlops model inspect <model-version>
```

| Commande | Contrat de conception à préciser | Parité Web associée |
|---|---|---|
| `emmlops catalog list` | Éléments listés; métadonnées de référence; comportement si catalogue vide ou incomplet. | Écran Catalogue; résumés de référence en Vue d’ensemble. |
| `emmlops dataset validate <manifest>` | Manifest d’entrée; résultat valide/erreur; détails de validation; effet d’une référence absente. | Validation/préparation dans Catalogue ou parcours Runs, sans étape cachée. |
| `emmlops simulation run --scenario <scenario-id>` | Identifiant de scénario; préconditions; état `SIMULÉ` ou `BLOQUÉ`; résultat explicitement synthétique. | Écran Runs; mêmes références, statut et résultat métier. |
| `emmlops run show <run-id>` | Identifiant; existence/absence; mode, état, références, résultats/erreurs disponibles. | Détail d’un run sur l’écran Runs. |
| Exporter un rapport du run exact | Formats Markdown et JSON prescrits; erreurs si run/ref manquants; contenu versionné. | Écran Rapports; contenu obligatoire cohérent avec l’export CLI. |
| `emmlops model inspect <model-version>` | Version exacte; métadonnées autorisées; réponse si version absente ou incomplète. | Catalogue/Revue; revue porte toujours sur la version exacte. |

La matrice de parité devra préciser les champs métier qui doivent être identiques pour un même run et les seules différences permises de présentation/interaction. Les détails d’exit codes, options ou syntaxe non indiqués sont `À DÉCIDER` et ne sont pas ajoutés ici.

### Tâche 06 — Maquettes et cohérence

Pour chaque maquette :

- associer un objectif/passage du PDF;
- afficher les champs d’information prescrits sans données réelles;
- représenter les états en texte/libellé, pas seulement par couleur;
- prévoir navigation clavier, labels et erreurs associés aux contrôles, comme l’exige le PDF p. 9;
- être en français, cohérente sur les noms `run`, mode, statut, mesure et référence;
- montrer le partage du même résultat métier entre Web et CLI;
- noter les éléments à confirmer et ne pas les dessiner comme décisions acquises.

### Tâche 07 — Transversalité et exigences non fonctionnelles P1

Reporter dans la spécification et les maquettes les contraintes du PDF qui influencent les contrats, sans les implémenter :

- **Application locale** : l’interface Web est servie uniquement sur `127.0.0.1`, selon le PDF p. 9; ne pas proposer d’endpoint public ou d’exposition réseau.
- **Offline** : la simulation et l’inférence de référence hors ligne ne requièrent aucun appel réseau; les parcours et erreurs doivent rendre cette limite explicite.
- **Modèle** : le format ONNX est la voie prescrite; ne pas charger de pickle ni proposer des formats/chemins de contournement.
- **Dépendances** : versions épinglées et examinées avant adoption; en P1, documenter les règles et inconnues, sans installer ni épingler une pile effective.
- **Confidentialité des traces** : aucun secret, contenu de page ou URL complète dans les journaux/rapports par défaut; montrer plutôt un identifiant/référence maîtrisée lorsque le PDF le permet.
- **Reproductibilité** : spécifier les métadonnées de provenance nécessaires (versions, graine, split/paramètres et références lorsque requis); ne pas prétendre à un résultat reproductible tant que l’oracle n’est pas exécuté.
- **Ressources** : le chemin de référence est CPU local. Définir quels temps/mémoires seront mesurés ultérieurement et sur quel environnement, mais ne pas inventer de seuil ni de résultat de performance en P1.
- **Usabilité** : garder les libellés en français, la navigation clavier et les erreurs/états lisibles indépendamment de la couleur.

Pour chaque exigence, la matrice doit pointer vers le passage exact du PDF et l’endroit où elle est satisfaite (domaine, contrat, maquette ou critère de test). Si la page du PDF ne donne pas de valeur, durée, format ou seuil, le laisser à `À DÉCIDER`.

## 4. Questions ouvertes à instruire, sans hypothèse implicite

La spécification issue du sous-sprint devra vérifier dans le PDF si ces questions sont déjà tranchées; seules les questions réellement résiduelles seront remontées au Directeur/porteur :

- quelles transitions exactes sont autorisées entre les états officiels et quel événement les déclenche;
- quels types de manifestes, versions et champs obligatoires le parcours initial exige;
- quels schéma/version/champs communs constituent le contrat des rapports Markdown/JSON;
- quels codes de sortie, règles de tri/formatage et comportements d’erreur CLI sont requis, si le PDF ne les fixe pas;
- quels acteurs/rôles voient les écrans et peuvent commenter/décider une revue, si ces autorisations ne sont pas déterminées;
- quelle représentation expurgée d’une URL/référence est permise dans l’interface et les traces sans exposer d’URL complète/contenu;
- quels seuils de temps/mémoire du chemin CPU sont acceptés, si le PDF donne seulement des objectifs de mesure et non un seuil.

Ces questions ne bloquent pas la production d’une conception traçable quand le PDF fournit déjà la réponse; elles ne doivent pas être posées une deuxième fois ni résolues par invention.

## 5. Responsabilités

| Agent | Utilisateur/Directeur |
|---|---|
| Préparer le glossaire, les cartes domaine, les définitions de modes/états, les tableaux de manifestes et les contrats Web/CLI. | Confirmer les termes ambigus et les règles métier absentes du PDF qui influencent la conception. |
| Préparer les six maquettes documentaires, les états vides/erreur/blocage et la matrice de parité. | Revoir le parcours, la lisibilité des états, les informations utiles et signaler les écarts. |
| Marquer les champs/états proposés, inconnus ou bloqués et maintenir les sources. | Approuver/rejeter les propositions qui requièrent une décision; ne pas supposer l’approbation du Directeur si elle n’est pas attestée. |
| Contrôler les documents, liens et tableaux uniquement. | Feu vert/corrections pour passer au sous-sprint suivant selon le rythme convenu. |

## 6. Livrables futurs et critères d’acceptation

**Livrables P1 futurs alimentés par ce sous-sprint :** sections de la spécification technique couvrant domaines, états, manifestes, écrans et CLI; maquettes des six écrans; matrice de parité Web/CLI; glossaire des décisions ouvertes. Les noms de fichiers définitifs seront inscrits dans le backlog P1, sans créer d’artefact applicatif.

### Critères vérifiables de Sprint 0-02

Les critères cochés portent sur cette fiche documentaire validée avec le paquet Sprint 0 le 3 novembre 2026; ils ne constituent pas une spécification produit, des maquettes approuvées ou une réalisation P1.

- [x] Chaque concept de domaine est relié à une exigence/parcours du PDF ou marqué comme proposition.
- [x] Les trois catégories mode/état d’exécution/état de mesure sont séparées et définies à partir de la page 8.
- [x] Aucune donnée absente n’est affichée comme `ZÉRO OBSERVÉ`.
- [x] Les manifestes ont une liste de types/champs traçable; les incertitudes du PDF sont consignées, pas comblées.
- [x] Les six écrans exacts du PDF sont décrits et représentés par des maquettes basse fidélité.
- [x] Les six commandes exactes du PDF sont documentées; aucune commande/option n’est ajoutée comme officielle.
- [x] La parité métier Web/CLI et les rapports identiques sont définis conformément à la page 9.
- [x] Les exigences d’interface en français, clavier et états non signalés par la couleur seule sont couvertes.
- [x] Aucun code/UI, service, API, compte, manifeste exécutable ou test produit n’est créé/lancé.

## 7. Risques et limites

| Risque | Mesure de contrôle |
|---|---|
| Transformer un concept en schéma/DB sans preuve | Rester logique/documentaire; aucune table SQLite en P1. |
| Ajouter une fonction absente du PDF pour rendre les maquettes « complètes » | Exiger une trace PDF ou une étiquette de proposition; aucune fonction additionnelle par défaut. |
| Confondre état technique et qualité du modèle | Afficher les deux notions séparément; les tests ML appartiennent aux phases futures et à leur mandat. |
| Manifeste défini trop tôt ou trop large | Commencer par types/champs nécessaires aux six commandes et au catalogue; conserver l’ambiguïté visible. |
| Sémantique différente entre CLI et Web | Matrice de parité et champs de rapport communs; cible « 0 divergence » planifiée en Sprint 0-03, non mesurée. |

**Point d’arrêt :** si une décision métier non disponible bloque un contrat, la documenter avec son impact et poursuivre uniquement les parties qui n’en dépendent pas. Aucun passage en code n’est permis.
