# Sprint 4 — Runner local isolé et traitement C1 conditionnel

**Projet :** EM MLOps Deploy  
**Version du document :** 0.1 — rédaction préparatoire  
**Date :** 28 octobre 2026  
**Statut :** proposition documentaire à présenter au Directeur; S4 n’est pas lancé et aucune réalisation produit n’est autorisée par ce document.  
**Référence de séquencement :** roadmap générale S0–S7, Sprint 4 « Runner local isolé et traitement C1 conditionnel ».  
**Charge planifiée conservée :** 16–24 h, environ 2–4 semaines à 6–10 h/semaine, hors décisions et attente. Cette enveloppe n’est ni un engagement ni un coût monétaire.

> **Portée stricte.** Ce dossier planifie S4 et ses sous-sprints S4.1–S4.8. Il ne crée ni runner, code, test produit, environnement, fixture, dossier de preuve, donnée ou modèle. Il n’autorise aucune installation, inspection de machine ou de système interne, accès à des fichiers, lecture/traitement de données, achat, compte, service, transfert, scan, téléchargement/exécution de modèle ou script, publication, démonstration ou déploiement. Les cas de tests et le run éventuel décrits ici sont futurs et conditionnels; aucun n’est exécuté ou autorisé par ce document.

## 1. But et résultat attendu de S4

S4 prépare, puis seulement après des décisions et autorisations distinctes, la conception d’un **runner batch à tâche unique** qui pourrait exécuter une activité bornée dans un environnement local vérifié et isolé. La partie réelle sur C1 reste conditionnelle à une nouvelle autorisation couvrant le fichier exact, le nouvel usage, les droits/provenance, le mapping primaire, le protocole, les ressources et les preuves.

Si une condition C1 n’est pas satisfaite, l’option de repli est **un workflow C0 synthétique**, uniquement si le Directeur a expressément autorisé ses fixtures et son exécution. C0 peut illustrer un chemin de workflow; il ne réalise pas un apprentissage, une inférence ou une évaluation ML réelle. Si ni C0 ni C1 ne sont autorisés, S4 reste `BLOCKED` et aucun run n’a lieu.

### Résultats visés si le Directeur autorise une réalisation ultérieure

1. Un dossier de préflight qui vérifie les autorisations, les références, le scope, l’environnement et les limites avant tout lancement.
2. Une méthode d’isolation justifiée pour la machine et l’environnement effectivement confirmés; si l’isolation ne peut être démontrée pour le scope autorisé, aucun run réel.
3. Un plan de runner unique, sans service permanent, endpoint, listener, orchestration distribuée, promotion automatique ou accès réseau par défaut.
4. Des limites d’entrée, de durée, de ressources, d’écriture, d’annulation et d’arrêt, avec seuils décidés après confirmation des capacités; aucun chiffre matériel n’est inventé.
5. Un dossier de décision C0/C1; aucune autorisation R5 antérieure n’est étendue à un nouvel usage.
6. Des tests de préflight, d’autorisation, d’arrêt, de limite, d’isolation et de statut définis **avant le code**; leurs exécutions nécessitent un mandat R14 séparé.
7. Si toutes les portes C1 passent et qu’un run est spécifiquement autorisé : un résultat limité au protocole décidé, accompagné de références et de limites observées. Sinon, les états restent exactement `BLOCKED`, `NOT RUN` ou `SIMULATED` selon le cas, sans résultat réel revendiqué.

### Hors résultat de S4

- Aucune API d’inférence, service continu, endpoint public, cloud, GPU, entraînement générique ou production.
- Aucun traitement de données client, internes, logs, alertes, URL réelles ou autres sources non autorisées.
- Aucune réutilisation de résultat, script ou artefact R5 pour contourner les portes de S4.
- Aucun claim de détection « phishing/légitime », score, seuil, précision, performance opérationnelle, conformité ou sécurité globale sans autorisations et preuves distinctes.
- Aucune création d’un run, modèle, artefact ou rapport qui n’existe pas réellement et n’a pas été produit dans un mandat autorisé.

## 2. Dépendances, préconditions et état actuel

### 2.1 Entrées requises avant la partie concernée

| Entrée / décision | Preuve attendue du Directeur | Règle si absente |
|---|---|---|
| Besoin et périmètre S0 | Décision datée, scope et exclusions; lien vers la version correspondante. | Aucun objectif de run final; rester au plan documentaire ou `BLOCKED`. |
| Décisions S1 sur stack, versions et environnement | Choix/réserves écrits par le Directeur; version et conditions. | Aucun langage, runtime, outil, système ou environnement n’est retenu/inspecté. |
| Contrat et états S2 | Objets, références, statuts et transitions décidés par le Directeur, ou points ouverts identifiés. | Pas d’implémentation contre un contrat non approuvé; garder les termes candidats. |
| Parcours et limites S3 | Mode et messages approuvés; les fixtures C0 éventuelles ont une permission précise. | Aucun repli C0 présumé autorisé. |
| Autorisation de développement | Mandat séparé pour scope, dépôt/emplacement, outils, fichiers, machine et limites. | Pas de code, d’installation, de modification ou de runner. |
| Autorisation d’accès à l’environnement | Décision précise du Directeur pour les vérifications permises, cible/machine et méthode. | Pas d’accès, d’inventaire technique, d’inspection ou de test machine. |
| Autorisation spécifique de C1 | Permission datée sur le jeu/fichier exact, la nouvelle finalité et les actions permises; provenance/droits documentés. | C1 reste `BLOCKED`; aucun accès, import, lecture, copie ou traitement. |
| Mapping cible et protocole ML | Source primaire autorisée pour le mapping; protocole, split, métriques, supports et critères décidés. | `result=-1/1` reste opaque; pas de labels sémantiques, entraînement ou métriques métier. |
| Règles de stockage et de preuve | Destination autorisée, accès, minimisation et durée de conservation décidés. | Aucun résultat ou artefact réel n’est conservé; pas de destination implicite. |
| Mandat de test R14 | Tests, environnement, entrées, commandes/méthodes, preuve, arrêt et limites autorisés séparément. | Tests produit `BLOCKED` ou `NOT RUN`; aucun `PASS` n’est attribué. |

### 2.2 État actuel de S4

Les documents S0–S3 sont des plans préparatoires; ils ne prouvent pas leur approbation ni une autorisation de code ou de test. Aucune permission spécifique pour un runner, une machine, une isolation, C0 exécuté, un nouvel usage de C1 ou un test produit n’est établie par ce dossier. S4 débute donc au statut **`BLOCKED — planification documentaire seulement`**. Les portes ne peuvent être levées que par une décision explicite du Directeur, limitée à son objet, sa version et sa durée/conditions éventuelles.

### 2.3 Règle d’héritage des autorisations

- L’autorisation R5 antérieure portait sur une portée restreinte et ne permet pas une nouvelle finalité, un nouveau fichier, un nouveau run, un transfert ou une réévaluation.
- Une permission de lire/auditer une source ne vaut pas permission d’entraîner, d’évaluer, de copier, de stocker ou de transmettre.
- Une approbation de C0 n’autorise pas C1; une approbation de C1 ne donne pas le droit d’utiliser une autre version ou destination.
- Un mandat de développement ne vaut pas mandat d’exécution; un mandat de test ne couvre que les cas, données et environnement qu’il nomme.
- Toute extension de scope exige une nouvelle décision; aucune réponse ou absence de réponse ne crée d’autorisation tacite.

## 3. Gouvernance et contraintes immuables

### 3.1 Les deux seuls rôles du projet

| Rôle | Mandat proposé pour S4 | Décisions réservées |
|---|---|---|
| **Directeur d’EM Consulting Bénin** | Bénéficiaire de la solution, référent métier et technique/ML; décide du scope, des données, des permissions, des ressources, des critères et de toute autorisation. | Autorise/refuse le runner, l’environnement, le mode, C1/C0, les tests, les limites, la destination des preuves et la suite. |
| **Stagiaire / porteur** | Prépare les options, le dossier de sécurité/isolation, le préflight, les tests planifiés et les preuves documentaires; réalise uniquement les tâches explicitement autorisées par le Directeur. | Ne décide pas des droits/finalités, ne s’auto-autorise pas, ne choisit pas une cible ou un budget et ne valide pas seul un résultat. |

Aucun rôle générique d’owner/propriétaire, de data owner, d’opérateur tiers, d’IT, de sécurité, de testeur indépendant ou d’approbateur externe n’est ajouté à l’équipe. Si le Directeur estime nécessaire une consultation externe, il la décide séparément; cette éventualité ne constitue pas un troisième rôle projet.

### 3.2 Contraintes non négociables

- **R5 :** `RAW_CODE_ONLY`; `result=-1/1` reste opaque. Ne pas ouvrir, lire, hasher ou parser les artefacts R5 non-Markdown. Cette interdiction vaut aussi pour l’identification, la préflight, les tests et la préparation de preuve.
- **C1 :** un usage antérieurement autorisé dans R5 ne se transfère pas à S4. Le jeu exact, sa provenance, ses droits, le nouvel usage, le mapping et le protocole doivent être revus séparément avant le moindre accès ou traitement.
- **C0 :** fixtures synthétiques indépendantes des données réelles; protocole et exécution soumis à l’accord explicite du Directeur. Aucune fixture n’est créée dans ce travail.
- **R15 :** les exigences candidates ne sont pas des critères acceptés par défaut.
- **R16 :** recommandations et scores ne sont pas des décisions de stack, d’architecture, d’isolation ou de modèle.
- **R14 :** aucun test produit n’est documenté comme exécuté. Les tests planifiés ici ne sont ni écrits dans le produit ni exécutés.
- **Pas d’accès machine :** la capacité et l’affectation de l’environnement ne sont pas vérifiées; seules des informations confirmées ultérieurement par le Directeur pourraient être utilisées pour planifier.
- **Pas d’élévation de privilèges :** la conception future vise le minimum de privilèges permis; aucune méthode d’isolation ou capacité OS n’est présumée disponible.
- **Pas de réseau par défaut :** absence de listener et d’appel externe comme contrainte de conception; aucune vérification réseau ou scan n’est effectué ici.
- **Pas de déploiement/promote :** l’artefact éventuel ne reçoit pas de statut de modèle approuvé ou prêt à servir; S4 reste une tranche batch non-production proposée.
- **Pas de résultat implicite :** une préflight complète ne constitue pas une permission d’exécuter; seul un mandat du Directeur le peut.

## 4. Portée de l’activité et branches de données

### 4.1 Branche A — C0 synthétique, si autorisée

Cette branche est un repli pédagogique pour vérifier la forme du préflight, les refus, les statuts d’exécution, les limites, l’arrêt et la structure de preuve. Elle ne traite aucun dataset, ne charge aucun modèle, n’effectue aucune prédiction et ne mesure aucune performance ML. Elle ne devient exécutable que si le Directeur autorise séparément le protocole de fixtures et l’action correspondante.

Exemples de scénarios à discuter :

- préflight bloqué parce qu’une décision ou une référence manque;
- workflow déclaré `NOT RUN` sans mesure ni artefact;
- entrée synthétique inconnue ou volontairement absente;
- signal de timeout/limite illustré par une fixture sans déclencher une charge réelle;
- parcours de succès **simulé** de bout en bout, visiblement distinct d’un run réel.

Si le protocole C0 n’est pas approuvé, cette branche reste documentaire. Aucun cas d’exemple n’est généré dans la présente rédaction.

### 4.2 Branche B — C1 réel, strictement conditionnelle

Cette branche n’est envisageable qu’après décision nouvelle du Directeur couvrant précisément : le fichier et la version, la provenance, les droits/licences applicables, la finalité, les transformations, la destination, l’environnement, les accès, la rétention, l’évaluation, les limites de ressources et les actions permises. Les inconnues ne sont pas remplacées par les autorisations ou résultats précédents.

Avant tout run réel, il faudrait aussi disposer d’une source primaire autorisée pour établir le mapping de cible et d’une décision du Directeur sur le protocole d’évaluation. En l’absence de mapping valide, aucun nom de classe, claim « phishing/légitime », métrique sémantique ou seuil métier ne peut être produit. `result=-1/1` reste opaque; aucun fichier R5 non-Markdown n’est consulté pour établir le mapping.

Si une seule porte manque, **ne pas traiter C1**. Rester sur C0 uniquement si celui-ci a été autorisé; sinon S4 reste `BLOCKED`/`NOT RUN`.

### 4.3 Tableau des branches et règles de sortie

| Branche | Entrées | Action future possible | Sortie honnête | État actuel |
|---|---|---|---|---|
| C0 documentaire | Documents et exemples textuels uniquement | Décrire le flow et les critères | Aucune exécution produit; aucun rapport d’exécution | Autorisé comme rédaction uniquement |
| C0 synthétique | Fixtures artificielles approuvées, autorisation d’exécution précise | Tester le parcours du runner/états sans modèle/donnée réelle | `SIMULATED` en mode; sorties explicitement synthétiques, sans score ML | `BLOCKED` / `NOT RUN` |
| C1 réel | Fichier exact, droits/nouvel usage, mapping, protocole, machine et mandat approuvés | Une tâche batch unique, si le runner est justifié et isolé | Mesures uniquement si réellement obtenues et autorisées; limites conservées | `BLOCKED` |
| Données internes/client ou sources Web/URL | Aucune entrée autorisée dans S4 | Aucune action prévue | `NOT APPLICABLE` au scope actuel; toute proposition exige un nouveau cadrage | Hors périmètre |
| Production / service continu | Aucun | Aucune action prévue | Hors portée S4 | Non autorisé |

Les mots `SIMULATED`, `NOT RUN`, `BLOCKED`, `NO_DATA`, `UNKNOWN` et un résultat numérique sont des dimensions distinctes. S2 demeure la dépendance pour le vocabulaire final; aucun état n’est modifié par ce document.

## 5. Architecture candidate du runner — à arbitrer

### 5.1 Chaîne conceptuelle

```text
Décision et mandat du Directeur — scope exact
                │
                ▼
Demande / références approuvées (S2) ──> préflight sans effet d’exécution
                │                                   │
                │                                   ├── porte manquante ──> BLOCKED
                │                                   └── préconditions constatées
                │                                         (ne vaut pas un GO)
                ▼
Autorisation distincte de lancement par le Directeur
                │
                ▼
Runner batch à tâche unique — mode C0 synthétique ou C1 autorisé
                │
                ├── limites d’entrée / temps / ressources / écriture
                ├── arrêt contrôlé / erreur / état inconnu
                └── référence de résultat seulement si réellement produit
                             │
                             ▼
Dossier de preuve dans une destination autorisée — aucune promotion
```

Le schéma est conceptuel. Il ne crée pas de runner, de CLI réelle, de processus, de volume ou de destination. Le runner ne doit pas écouter sur un port, recevoir de requêtes réseau, planifier des tâches en arrière-plan ou lancer plusieurs tâches simultanément en S4.

### 5.2 Principes d’isolation et limites

La méthode d’isolation reste à décider après examen autorisé de l’environnement réel. Un processus séparé, un utilisateur OS restreint, un conteneur ou un autre mécanisme sont des pistes à évaluer, pas des choix confirmés. La simple séparation en processus ne prouve pas une isolation de sécurité. Le Directeur doit pouvoir refuser le run réel si la capacité d’isolation ne peut pas être justifiée pour l’environnement et l’action envisagés.

Exigences candidates à vérifier avant tout run futur :

- privilèges minimum compatibles avec l’action autorisée; aucune élévation non nécessaire;
- accès en lecture limité aux références expressément permises et en écriture à une sortie autorisée;
- réseau désactivé ou limité à ce qui est explicitement décidé; par défaut, aucun accès sortant;
- entrée identifiée et bornée; aucune recherche de fichiers hors des références autorisées;
- paramètres de temps, mémoire, CPU et espace décidés à partir d’une capacité confirmée; aucun seuil numérique n’est inventé dans S4;
- mécanisme d’arrêt et comportement en cas de dépassement ou de signal d’annulation définis avant le code;
- processus et fichiers temporaires fermés/nettoyés conformément à une règle approuvée; aucune suppression de donnée préexistante;
- sorties, erreurs et journaux minimisés; aucune donnée brute/secrète dans les logs;
- version de code, configuration, environnement et méthode reliées au résultat lorsque réellement disponibles;
- pas de service de fond, pas de listener, pas de promotion, pas d’accès à d’autres systèmes.

### 5.3 Limites qui doivent rester inconnues tant que non vérifiées

| Sujet | Ce qui est nécessaire | État actuel / règle |
|---|---|---|
| Machine et ressources | Modèle, OS, CPU/RAM/espace libre, affectation et disponibilité confirmés par le Directeur dans un cadre autorisé. | Non vérifiés; aucun accès/inspection dans cette rédaction. |
| Isolation | Mécanisme disponible et pertinent pour le système, les données et l’action. | Non choisi; un run réel est bloqué tant que la justification est insuffisante. |
| Limites numériques | Durée, mémoire, CPU, entrée et espace de sortie. | Aucune valeur fixée; à proposer seulement après confirmation de capacité et décision du Directeur. |
| Réseau | Politique nécessaire, possibilités de désactivation/contrôle et conséquences. | Aucun réseau n’est prévu par défaut; aucune inspection réseau effectuée. |
| Stockage / preuves | Emplacement, accès, rétention, effacement et format. | Non définis; aucune persistance réelle autorisée ici. |
| Dépendances / versions | Runtime, paquets, licences et versions exactes. | Options S1 à arbitrer/revalider; rien n’est installé ou résolu. |

## 6. Préflight et politique de blocage

Le préflight est un garde-fou de conception, non une autorisation automatique. Même si toutes les vérifications techniques semblent satisfaire le plan, **le lancement exige la décision explicite du Directeur sur la tâche précise**.

### 6.1 Liste candidate de préflight

| Contrôle avant lancement | Vérification future proposée | Si absent ou ambigu |
|---|---|---|
| Mode et scope | Le mode C0/C1, l’action et les exclusions correspondent au mandat daté. | Refuser le lancement; `BLOCKED`. |
| Autorisation | La décision du Directeur couvre le fichier/fixture, usage, environnement, tâche, durée et sortie exacts. | Refuser sans ouvrir l’entrée. |
| Provenance et droits | Référence source et droits/finalité connus pour le nouvel usage et les transformations prévues. | C1 `BLOCKED`; ne pas télécharger, copier ou traiter. |
| Mapping/protocole | Source primaire autorisée, mapping accepté, split/protocole/mesures approuvés si une évaluation réelle est demandée. | Pas d’apprentissage/évaluation métier; rester C0 autorisé ou bloquer. |
| Référence de l’entrée | Identifiant/version exacte et résolution autorisée pour la ressource du mandat. | Pas de recherche de fichier ou de remplacement automatique. |
| Environnement | Machine/OS et capacité confirmés; versions et contraintes compatibles avec le plan approuvé. | Aucun accès à la machine; reporter ou bloquer. |
| Isolation | Méthode justifiée et autorisée pour l’environnement et le type d’entrée. | Run réel bloqué; pas de présomption de sécurité. |
| Limites | Valeurs de durée, ressource, taille d’entrée/sortie et arrêt approuvées. | Ne pas lancer avec des limites par défaut non décidées. |
| Réseau | Aucune dépendance réseau imprévue; tout besoin éventuel a reçu une décision et une autorisation distinctes. | Refuser ou rester sans réseau; aucune tentative de connexion. |
| Destination et sortie | Emplacement des artefacts/logs, accès et conservation validés. | Ne pas écrire de résultat réel; pas de rapport de succès. |
| Version et traçabilité | Code/configuration/environnement/protocole identifiés selon le contrat S2 décidé. | Le dossier reste incomplet; aucun claim de reproductibilité. |
| Arrêt/retour | Conditions d’arrêt, sortie contrôlée et suite en cas d’erreur documentées. | Ne pas lancer. |

### 6.2 Résultat du préflight

Les valeurs de statut doivent reprendre le contrat S2 que le Directeur a approuvé; à défaut, elles restent des propositions. Le préflight peut documenter « conditions décrites présentes », mais il ne doit pas fournir une valeur automatique `GO`, `APPROVED` ou `READY_TO_RUN`. Décision de lancement et préflight sont deux actes séparés.

- Une condition essentielle manquante ou une contradiction : `BLOCKED`, sans entrée lue.
- Aucun essai lancé : `NOT RUN`, sans mesure, artefact ni succès associé.
- Entrée ou mapping inconnu : `UNKNOWN`; aucune conversion par défaut.
- Mode C0 autorisé et exécuté : le mode reste synthétique et les sorties ne deviennent pas des résultats ML.
- Un run réel ne peut commencer qu’après autorisation explicite supplémentaire, pas par le seul résultat d’une liste de vérifications.

## 7. Données, provenance, mapping et résultat

### 7.1 Conditions préalables à une nouvelle utilisation C1

Avant une éventuelle action future portant sur C1, le Directeur doit décider et faire documenter, au minimum :

1. le jeu et la version exacts ainsi que la source primaire utilisée pour les identifier;
2. la provenance, les droits/licences applicables, les restrictions, le pays/destination si un transfert était un jour envisagé, et les limites de conservation;
3. la finalité précise, les tâches autorisées et interdites, les transformations et les personnes/accès dans le périmètre projet (Directeur et stagiaire/porteur uniquement);
4. la source primaire qui établit la signification de la cible, et la décision sur le mapping avant tout label sémantique;
5. le protocole d’évaluation, les partitions, la méthode de prévention des fuites, les métriques pertinentes et seuils si nécessaires;
6. les références exactes de code, environnement, paramètres, entrée et sortie, et la politique de preuve;
7. l’autorisation spécifique de traitement et de run, distincte de l’autorisation de planifier.

Cette liste est un gate de diligence; aucune revue juridique, de droits ou de provenance n’est effectuée dans ce document. L’absence d’une preuve ne se compense pas par l’existence d’un run historique ou d’une recommandation R16.

### 7.2 Règle `RAW_CODE_ONLY`

`R5` demeure `RAW_CODE_ONLY`; `result=-1/1` reste opaque. S4 ne doit pas ouvrir, lire, hasher ou parser les artefacts R5 non-Markdown et ne doit pas s’en servir comme test, entrée, fixture ou source de mapping. Aucun code d’évaluation amont n’est exécuté. Si la cible C1 n’a pas de mapping primaire explicitement autorisé, aucun apprentissage/évaluation ou claim sémantique ne peut être présenté; rester sur C0 synthétique uniquement si C0 est autorisé, sinon bloquer.

### 7.3 Références et transformations

Une référence documentaire n’est pas une permission. Toute copie, conversion, normalisation, création de split ou extraction serait une transformation distincte qui exigerait un scope et une autorisation. Cette rédaction ne choisit ni méthode de vérification d’intégrité ni hash de données. Si une méthode de vérification de l’identité d’un futur fichier est envisagée, elle doit être approuvée sur l’objet exact et ne doit jamais toucher à un artefact R5 non-Markdown.

## 8. Plan de tests futurs — avant le code

Les cas ci-dessous sont des intentions de tests à concevoir; ils ne sont ni écrits comme tests de produit ni exécutés. En l’absence d’autorisation produit et d’environnement confirmé, ils restent `BLOCKED`. Pour les tests R14, chaque autorisation future devra couvrir cas, méthode, entrée, environnement, limites, arrêt et preuve.

| ID candidat S4 | Type futur | Précondition / scénario | Oracle à faire approuver avant code | Statut actuel |
|---|---|---|---|---|
| S4-T01 | Gate autorisation | Mandat absent, expiré, incomplet ou ne couvrant pas le scope. | Runner non lancé; aucune entrée lue; statut explicite `BLOCKED`. | `BLOCKED` |
| S4-T02 | Référence d’entrée | Référence inconnue, version absente ou non permise. | Refus avant toute lecture; aucun remplacement automatique. | `BLOCKED` |
| S4-T03 | C1 sans droits/nouvel usage | Pas de décision spécifique au fichier et à la finalité. | Aucun accès, téléchargement, copie, entraînement ou évaluation. | `BLOCKED` |
| S4-T04 | Mapping inconnu | Mapping primaire absent ou non approuvé. | Pas de classe, seuil ou métrique métier; `result=-1/1` reste opaque. | `BLOCKED` |
| S4-T05 | C0 distinct de C1 | Scénario synthétique et demande d’action C1 comparés. | Les modes et références ne se substituent pas; pas de bascule silencieuse. | `BLOCKED` |
| S4-T06 | Préflight incomplet | Chaque gate obligatoire retirée séparément dans une fixture synthétique autorisée. | Chaque cas bloque pour sa propre raison; aucun lancement ou résultat. | `BLOCKED` |
| S4-T07 | Limite d’entrée | Fixture dépassant une limite approuvée. | Refus avant traitement, message sûr et état explicite. | `BLOCKED` |
| S4-T08 | Limite de durée | Scénario de timeout contrôlé, si test autorisé. | Arrêt selon règle; état `FAILED`/`BLOCKED`/autre seulement selon contrat décidé; pas de succès. | `BLOCKED` |
| S4-T09 | Limite de ressources | Dépassement simulé ou fixture de test approuvée. | Arrêt sûr; aucun processus persistant ou tâche supplémentaire. | `BLOCKED` |
| S4-T10 | Annulation/arrêt | Signal d’arrêt contrôlé dans un environnement autorisé. | Arrêt dans les conditions approuvées; résultat partiel identifié, non déclaré complet. | `BLOCKED` |
| S4-T11 | Réseau non permis | Tentative de dépendance réseau dans un scénario de test autorisé. | Aucun appel/connexion n’est effectué; fermeture sûre et preuve sans scan de cible réelle. | `BLOCKED` |
| S4-T12 | Isolation | Cas d’accès hors scope avec fixture sentinelle. | L’accès est refusé et le résultat consigne la limite observée; aucune extrapolation à la sécurité générale. | `BLOCKED` |
| S4-T13 | Chemin/permission | Chemin extérieur aux références autorisées. | Aucun accès; message sans chemin privé. | `BLOCKED` |
| S4-T14 | Mode simulé | Workflow C0 explicitement autorisé. | Rapport et statuts gardent le mode simulation; aucun résultat ML réel. | `BLOCKED` |
| S4-T15 | `NOT RUN` / `BLOCKED` | Préflight rejeté ou runner non démarré. | Aucun résultat, métrique ou artefact d’exécution associé. | `BLOCKED` |
| S4-T16 | `NO_DATA` / `UNKNOWN` / zéro | Fixtures synthétiques distinctes représentant les états. | Causes distinctes; zéro seulement avec unité/support/fenêtre fictifs, jamais comme valeur par défaut. | `BLOCKED` |
| S4-T17 | Erreur de traitement | Échec contrôlé dans un scénario synthétique autorisé. | Erreur visible, aucune conversion en `COMPLETED`, aucun rapport de succès. | `BLOCKED` |
| S4-T18 | Référence de sortie | Erreur de stockage ou destination non approuvée. | Pas d’écriture non permise; pas d’artefact annoncé comme créé. | `BLOCKED` |
| S4-T19 | Promotion interdite | Mesure ou run simulé/réel terminé sans décision du Directeur. | Aucune transition d’approbation, promotion ou déploiement automatique. | `BLOCKED` |
| S4-T20 | Traçabilité | Version d’entrée/code/configuration/environnement/protocole manquante. | Dossier incomplet; aucune claim de reproductibilité/complétude. | `BLOCKED` |
| S4-T21 | R5 protégé | Contrôle par fixture sentinelle de la règle d’exclusion; aucun chemin/artefact R5 non-Markdown utilisé. | Aucun accès, lecture, parsing ou hash de contenu R5; aucun mapping de `result`. | `BLOCKED` |
| S4-T22 | Arrêt en cas de conflit | Scope du mandat, du préflight et de l’entrée contradictoire. | Arrêt avant action; conflit remonté au Directeur sans arbitrage automatique. | `BLOCKED` |

Ces cas ne changent pas les statuts R14 existants; ils les complètent comme propositions locales pour S4. Une vérification documentaire de ce plan n’est pas un test unitaire ou de runner. Aucun test produit R14 n’est `PASS` dans S4 à ce stade.

## 9. Découpage en sous-sprints

Les sous-sprints sont ordonnés de façon à décider les gates et écrire les tests avant toute implémentation future. Ils respectent l’enveloppe de la roadmap générale : **16–24 h**; les délais d’approbation, d’audit de droits, de vérification externe et d’attente sont exclus.

| Sous-sprint | Sujet | Effort indicatif | Résultat principal |
|---|---|---:|---|
| **S4.1** | Entrée, scope et décision C0/C1 | 2–3 h | Fiche de portée et gates; branche réelle bloquée sans nouvelle autorisation. |
| **S4.2** | Environnement et méthode d’isolation candidate | 2,5–3,5 h | Options d’isolation/risques et critères de vérification; aucune machine inspectée. |
| **S4.3** | Préflight, références et règle de refus | 2–3 h | Liste de préflight et états de refus à faire approuver. |
| **S4.4** | Limites, arrêt et comportement du runner | 2,5–3,5 h | Contrat des limites d’entrée/temps/ressources et arrêt, sans valeurs inventées. |
| **S4.5** | Provenance, mapping et protocole C1 conditionnel | 2–3 h | Gate documentaire C1; maintien `RAW_CODE_ONLY`; aucune donnée traitée. |
| **S4.6** | Cas de tests et oracles pré-code | 2–3 h | Matrice S4-T01–T22; tests réels toujours non autorisés. |
| **S4.7** | Réalisation future conditionnelle du runner | 3–5 h | Si autorisé : une tâche batch isolée et bornée; sinon `BLOCKED`, pas de code/run. |
| **S4.8** | Revue, preuves et porte de sortie | 2–2,5 h | Dossier de décision et statut exact; aucune promotion ni autorisation implicite. |
| **Total** |  | **16–24 h** | **2–4 semaines indicatives à 6–10 h/semaine; attentes exclues.** |

Charge basse : 2 + 2,5 + 2 + 2,5 + 2 + 2 + 3 + 2 = **16 h**. Charge haute : 3 + 3,5 + 3 + 3,5 + 3 + 3 + 5 + 2,5 = **24 h**. Ces valeurs conservent la planification de référence; tout dépassement de scope ou d’enveloppe doit être soumis au Directeur avant poursuite.

## 10. Sous-sprints détaillés

### S4.1 — Entrée, scope et décision C0/C1

**But.** Définir exactement si S4 reste documentaire/C0 ou si une voie réelle C1 pourrait être examinée, sans présumer de droits, de données ou de valeur métier.

**Travail documentaire du stagiaire**
1. Reprendre les décisions datées S0–S3 et leurs limites; relever ce qui est réellement approuvé et ce qui demeure `OPEN`, `UNKNOWN` ou `BLOCKED`.
2. Définir la tâche unique envisagée, son mode, les entrées/sorties attendues, les exclusions et l’absence de production/endpoint.
3. Créer deux parcours séparés sur papier : C0 synthétique autorisé; C1 réel uniquement après nouveau dossier d’autorisation.
4. Documenter qu’une autorisation antérieure R5 ne se transfère pas au nouveau run, à un autre fichier, à une nouvelle destination ou à un nouvel objectif.
5. Soumettre les critères qui feraient abandonner C1 et rester sur C0 ou arrêter complètement.

**Questions adressées au Directeur**
- Quel besoin précis du projet justifierait un runner batch, et quelle tâche unique est visée?
- S4 doit-il rester exclusivement C0, ou le Directeur souhaite-t-il ouvrir une décision distincte sur C1?
- Quel est le périmètre et quelles actions sont interdites (accès, transformations, stockage, réseau, tests, sortie)?
- Le Directeur confirme-t-il qu’aucune exécution réelle ne peut commencer avant un mandat qui nomme fichier, usage, environnement et critères?

**Livrables.** Fiche d’entrée S4; matrice `mode / entrée / action / autorisation / sortie / statut`; liste des exclusions et conditions de blocage.

**Critère de sortie.** Le scope est explicitement décidé ou S4 reste `BLOCKED`; C0 n’est pas réputé autorisé par défaut et C1 n’est pas une continuation automatique de R5.

**Dépend de.** S0–S3; aucune donnée, installation ou inspection.

**Effort.** 2–3 h. **Coût :** aucun service/achat prévu; coût total `UNKNOWN`.

### S4.2 — Environnement et méthode d’isolation candidate

**But.** Définir les éléments qui devront être vérifiés sur un environnement réellement autorisé et la preuve nécessaire avant tout run réel.

**Travail documentaire du stagiaire**
1. Lister les informations environnementales à confirmer par le Directeur : machine disponible et affectée, OS/architecture, CPU/RAM/espace libre, restrictions d’installation, accès et réseau.
2. Comparer de façon conceptuelle les options d’isolation possibles sans choisir ou installer un outil : processus restreint, mécanisme OS, conteneur ou autre approche justifiée.
3. Pour chaque option, documenter frontière, privilèges, accès fichiers, réseau, limites, sortie, arrêt, journaux et hypothèses.
4. Expliquer qu’une séparation de processus n’est pas une garantie de sandbox et qu’un conteneur, s’il était envisagé, n’est pas automatiquement sûr.
5. Définir les critères de no-go si l’environnement ne fournit pas l’isolation ou les limites nécessaires.
6. Ne pas accéder au poste, à un compte, au réseau ou à un système interne dans le présent travail.

**Questions adressées au Directeur**
- Une machine est-elle réellement affectée au projet et dans quelles limites? L’état actuel reste non vérifié.
- Quels accès locaux/fichiers, outils et privilèges seraient permis par un mandat précis?
- Le réseau peut-il être exclu du mode de travail, ou faut-il maintenir un blocage en cas d’incertitude?
- Quels éléments devraient être observés/confirmés par le Directeur avant qu’un choix d’isolation soit formulé?

**Livrables.** Fiche de capacité à remplir par le Directeur; matrice d’options d’isolation; critères de vérification et de no-go; liste des inconnues.

**Critère de sortie.** Aucune méthode n’est déclarée disponible ou sûre sans preuve sur l’environnement précis; si l’isolation ne peut pas être justifiée, la branche réelle reste `BLOCKED`.

**Dépend de.** S4.1 et décision S1; aucune inspection matérielle ou installation.

**Effort.** 2,5–3,5 h. **Coût :** matériel, énergie et exploitation `UNKNOWN`; aucun fournisseur choisi.

### S4.3 — Préflight, références et règle de refus

**But.** Décrire une procédure qui arrête le runner avant toute action lorsqu’une permission, une entrée ou une condition indispensable est absente.

**Travail documentaire du stagiaire**
1. Transposer la liste de préflight de la section 6 en ordre de vérification et pour chaque contrôle identifier la preuve attendue.
2. Préciser ce qui peut être vérifié documentairement avant permission (référence de décision, scope, critères) et ce qui exigerait un accès après autorisation (présence d’un fichier, capacité, version locale).
3. Définir la priorité des refus : autorisation/scope d’abord, puis mode, provenance, entrée, environnement, isolation, limites et destination.
4. Écrire les comportements d’échec fermé : pas de lecture d’entrée lorsque le scope ou la permission manque; pas de mode par défaut; pas de création de rapport trompeur.
5. Séparer « préflight complet » de « décision de lancer »; le second reste réservé au Directeur.
6. Lier les statuts aux termes S2 une fois approuvés; si le contrat S2 reste ouvert, laisser les noms comme candidats.

**Questions adressées au Directeur**
- Quelles preuves écrites démontrent, pour lui, une permission applicable à la tâche et au fichier exacts?
- Quelles vérifications le stagiaire serait-il autorisé à faire sur l’environnement, et par quel mandat?
- Une porte manquante doit-elle bloquer entièrement le run ou permettre uniquement un scénario C0 autorisé?
- Quel message minimal est acceptable pour une décision manquante sans exposer de données?

**Livrables.** Liste ordonnée de préflight; tableau `contrôle / preuve / action si échec / état`; fiche d’arrêt avant lecture/exécution.

**Critère de sortie.** Chaque porte possède une condition observable et un comportement sûr; le préflight ne produit jamais de GO automatique.

**Dépend de.** S4.1–S4.2 et états S2; aucun check système ou données.

**Effort.** 2–3 h. **Coût :** aucun coût direct estimé; destination de preuve inconnue.

### S4.4 — Limites, arrêt et comportement du runner

**But.** Définir les contrôles opérationnels à spécifier avant le code d’une tâche batch unique.

**Travail documentaire du stagiaire**
1. Définir les classes de limite : taille/type/nombre d’entrées; durée; CPU/mémoire/espace; sortie; réseau; privilèges; durée de rétention temporaire.
2. Documenter l’autorité qui fixe les valeurs : le Directeur après confirmation des ressources, de la tâche, de la donnée et du protocole; aucune valeur chiffrée ne se déduit de ce document.
3. Définir la réaction si une limite est atteinte : arrêter, conserver un état d’erreur ou de blocage exact, ne pas poursuivre/retry automatiquement, ne pas déclarer l’évaluation complète.
4. Prévoir interruption manuelle et arrêt en cas de conflit, d’entrée inattendue, de donnée non autorisée, d’accès réseau ou de fuite potentielle.
5. Préciser quelles sorties temporaires peuvent exister, comment les protéger et comment leur nettoyage serait autorisé; ne rien supprimer ici.
6. Interdire queue, parallélisme, tâche périodique, retry non borné et action de promotion dans S4.

**Questions adressées au Directeur**
- Quelles limites d’entrée, de temps et de ressources sont nécessaires à la tâche qu’il envisage?
- Quel comportement d’arrêt est acceptable en cas de timeout, interruption, panne ou sortie partielle?
- Les sorties temporaires sont-elles permises? Où et pour quelle durée?
- Le run doit-il être immédiatement annulé si l’entrée, le mapping ou la destination ne correspond pas au mandat?

**Livrables.** Contrat candidat de limite/arrêt; table des états de fin; liste des seuils à décider après inventaire autorisé.

**Critère de sortie.** Chaque classe de limite a une mesure future, un oracle et une action d’arrêt; aucune limite numérique ou performance n’est inventée.

**Dépend de.** S4.2–S4.3; capacité machine non vérifiée; aucun stress/load test.

**Effort.** 2,5–3,5 h. **Coût :** aucune dépense estimée; matériel et temps local `UNKNOWN`.

### S4.5 — Provenance, mapping et protocole C1 conditionnel

**But.** Garder toute utilisation éventuelle de C1 derrière un gate de droits, provenance, mapping et protocole, sans ouvrir le dataset dans le présent travail.

**Travail documentaire du stagiaire**
1. Préparer le dossier de décision sur le jeu exact, la source, la version, la provenance, les droits, le nouvel objectif et la destination éventuelle.
2. Distinguer consultation documentaire, lecture, copie, préparation, entraînement, évaluation et transfert comme permissions séparées.
3. Demander au Directeur de fournir/autoriser une source primaire qui établit le mapping de cible; ne déduire aucun sens de `result=-1/1`.
4. Lister les choix du protocole qui exigeraient une décision : split, prévention de fuite, seed/méthode, métriques, supports, seuils, baseline, limites et critères d’arrêt.
5. Définir les règles pour rester en C0 ou arrêter complètement si une condition C1 ne peut être établie.
6. Ne pas re-exécuter, copier ou réinterpréter les artefacts, codes, scores ou script de R5; ne pas faire de recherche/scan de fichier.

**Questions adressées au Directeur**
- Quel document prouve la provenance et les droits du fichier exact pour le nouvel usage envisagé?
- Quelle finalité et quelles transformations seraient réellement permises?
- Quelle source primaire établit le mapping et le Directeur accepte-t-il cette interprétation pour la portée décidée?
- Quels seuils/métriques seraient nécessaires, et sont-ils établis par un besoin métier ou restent-ils `UNKNOWN`?
- Si l’une de ces questions n’a pas de réponse, confirme-t-il le repli C0 (si autorisé) ou l’arrêt complet?

**Livrables.** Questionnaire C1; gate de source/droits/mapping; protocole candidat; fiche d’abandon/maintien C0; statut d’accès laissé `BLOCKED` en l’absence de décision.

**Critère de sortie.** C1 n’est pas déclaré prêt tant que toutes les permissions, le mapping et le protocole n’ont pas une preuve propre; R5 reste `RAW_CODE_ONLY` et ses artefacts non-Markdown restent intacts/non consultés.

**Dépend de.** Décision S0/S2, S4.1 et S4.3; aucun fichier/dataset examiné.

**Effort.** 2–3 h. **Coût :** droits, éventuel conseil, données et temps non évalués; aucun budget inféré.

### S4.6 — Cas de tests et oracles avant le code

**But.** Écrire les vérifications de gouvernance, de limite, d’isolation et de sémantique avant tout développement et éviter de faire passer un plan pour une preuve.

**Travail documentaire du stagiaire**
1. Transformer S4-T01–T22 en fiches comprenant source/exigence, précondition, entrée, mode, oracle, tolérance, arrêt, preuve et statut de gouvernance.
2. Inclure les tests de refus avant lecture; tests d’arrêt, timeout, limite, annulation, erreur, destination indisponible et référence manquante.
3. Décrire comment tester le non-accès réseau sans scan/attaque ni dépassement de mandat; toutes vérifications techniques futures exigent une autorisation précise.
4. Définir les cas séparés pour C0 et C1; ne pas mélanger les résultats de fixtures et de données réelles.
5. Prévoir les cas `result` opaques sans ouvrir les artefacts R5; si un test de non-sémantique est utile, il n’emploie qu’une sentinelle synthétique approuvée.
6. Faire approuver les cas/oracles par le Directeur avant tout code; inscrire comme `BLOCKED` tout cas sans donnée, environnement ou autorisation.
7. Ne sélectionner aucun framework/runner de test avant décision S1 et validation de licence/version dans une tâche ultérieure autorisée.

**Questions adressées au Directeur**
- Quels cas sont obligatoires, quels risques sont hors test et quels critères d’arrêt s’appliquent?
- Le Directeur approuve-t-il le protocole C0 des tests; une branche C1 est-elle autorisée à être testée?
- Quelles preuves de test peuvent être conservées et où, si le stockage est décidé?
- Quel écart conduit à arrêter le run plutôt qu’à poursuivre en mode simulation?

**Livrables.** Plan de tests versionné et relu; matrice S4-T01–T22; preuves/états attendus; décisions et blocages visibles.

**Critère de sortie.** Les oracles sont rédigés et validés avant le code; aucun test n’est lancé par ce sous-sprint; aucun `PASS` produit n’est attribué.

**Dépend de.** S4.1–S4.5, exigences R15 décidées et autorisation R14 distincte pour les futurs essais.

**Effort.** 2–3 h. **Coût :** aucun outil ou runner choisi; frais futurs non autorisés.

### S4.7 — Réalisation future conditionnelle du runner

**But.** Décrire le minimum de réalisation à entreprendre seulement après les gates, sans effectuer ici le code ou les essais.

**Travail futur, non effectué dans ce dossier**
1. Construire un runner batch à tâche unique dans le seul scope approuvé; aucun serveur ou listener.
2. Implémenter le préflight et le refus fermé conformément au contrat S2 et aux décisions du Directeur.
3. Appliquer l’isolation, le moindre privilège et les limites de ressources qui auront été justifiés sur l’environnement confirmé.
4. Exécuter C0 uniquement avec fixtures synthétiques approuvées, ou C1 uniquement avec autorisation nouvelle et spécifique.
5. Consigner références, versions, état, limites et observations réellement obtenues; ne rien inventer pour remplir des champs manquants.
6. Écrire/valider les tests avant le code et les exécuter seulement dans un mandat R14 distinct.
7. En cas de doute, erreur, dépassement, conflit ou permission absente, arrêter et conserver `BLOCKED`, `NOT RUN` ou l’état exact approuvé.

**Questions adressées au Directeur**
- Autorisez-vous cette réalisation, sur quels fichiers, environnement et outils précis?
- Autorisez-vous C0, C1, les deux dans des périmètres séparés, ou aucun run?
- Quelle version de code, configuration et méthode d’isolation doit faire foi?
- Quels tests peuvent être exécutés, avec quelles limites et preuves?

**Livrables si mandat distinct.** Runner local à une tâche, préflight, documentation de limites, références de résultat et rapport d’exécution si un run réel/simulé a effectivement eu lieu et est autorisé; sinon statut `BLOCKED/NOT RUN` selon le cas.

**Critère de sortie.** Aucun lancement sans mandat et préconditions; pas d’accès réseau, pas de promotion; aucun mapping inventé; tous résultats sont associés à leur mode réel/simulé et à leur preuve.

**Dépend de.** S4.1–S4.6, S1/S2/S3 décidés, environnement confirmé et autorisations distinctes de code, données et test.

**Effort.** 3–5 h dans l’enveloppe planifiée si tous les gates sont déjà levés. Toute complexité ou travail de diligence au-delà de cette plage doit être soumis au Directeur avant poursuite.

### S4.8 — Revue, preuves et porte de sortie

**But.** Vérifier le respect du mandat, établir l’état exact et empêcher que les résultats d’un run soient étendus à une autre version, tâche ou finalité.

**Travail documentaire du stagiaire**
1. Relier chaque sortie aux références approuvées, à la version du code/configuration/environnement et au protocole réellement utilisé, sans exposer de données dans le rapport.
2. Distinguer les preuves C0 et C1; présenter les exécutions non faites en `NOT RUN` ou `BLOCKED`, sans faux résumé de succès.
3. Comparer les résultats d’un run réel uniquement aux tolérances préalablement approuvées; si aucune mesure n’a été obtenue ou si l’environnement diffère, déclarer la limite.
4. Vérifier les événements d’arrêt, limites, erreurs et sorties partielles; aucune action de nettoyage destructrice ou de promotion n’est réalisée sans mandat.
5. Faire examiner le dossier par le Directeur et consigner ses décisions, corrections, réserves ou refus.
6. Préparer la demande distincte pour toute évolution; un succès de run local ne donne pas de GO au Sprint 5 ou à la production.

**Questions adressées au Directeur**
- Les preuves sont-elles suffisantes pour la portée exact d’un test autorisé ou faut-il le laisser incomplet?
- Les limites et écarts sont-ils correctement exposés sans transformer un échec/inconnu en succès?
- Le résultat est-il à conserver, à supprimer selon une politique approuvée, ou à laisser non persisté?
- S4 est-il clos documentairement, en rework, reporté, bloqué ou refusé? Quelle nouvelle décision serait requise pour la suite?

**Livrables.** Matrice de sortie, rapport de limites, état C0/C1, journal des décisions et questions ouvertes; aucun dossier réel créé sans destination autorisée.

**Critère de sortie.** La porte correspond aux preuves réelles et au scope; une activité non exécutée reste `NOT RUN/BLOCKED`; aucun test, run ou résultat n’est présenté comme autorisé hors de son mandat.

**Dépend de.** S4.7 si et seulement si autorisé; sinon revue du plan documentaire seulement.

**Effort.** 2–2,5 h. **Coût :** aucun service/achat; coût total non établi.

## 11. Questions de décision à adresser au Directeur

| ID documentaire | Question d’arbitrage | Défaut prudent |
|---|---|---|
| S4-Q01 | S4 doit-il rester un plan de conception, viser C0 seulement, ou préparer une éventuelle voie C1? | Aucun run ni accès; `BLOCKED`. |
| S4-Q02 | Quelle tâche unique du runner répond à un besoin approuvé? | Ne pas implémenter un runner générique. |
| S4-Q03 | Quelle décision précise autoriserait un nouveau traitement C1 et du fichier exact? | R5 antérieur ne s’étend pas; pas d’accès C1. |
| S4-Q04 | Quelle preuve primaire établit provenance/droits/finalité de C1? | Aucun traitement ou transfert sans preuve et décision. |
| S4-Q05 | Le mapping cible est-il établi par une source primaire autorisée et approuvé? | `result=-1/1` opaque; aucune classe ou métrique métier. |
| S4-Q06 | Quel protocole d’évaluation, split, support, métrique et critère sont requis? | Pas d’évaluation/claim si le protocole n’est pas décidé. |
| S4-Q07 | Quelle machine/environnement le Directeur confirme-t-il disponible et sous quelles limites? | Aucune inspection; capacité `UNKNOWN`. |
| S4-Q08 | Quel mécanisme d’isolation est acceptable et comment ses limites seront-elles vérifiées? | Pas de run réel tant que l’isolation n’est pas justifiée. |
| S4-Q09 | Quelles limites d’entrée, temps, CPU/mémoire/espace et arrêt sont autorisées? | Pas de valeurs par défaut ou de run illimité. |
| S4-Q10 | Le réseau doit-il rester entièrement absent du runner? | Aucun appel/endpoint/service par défaut. |
| S4-Q11 | Où une sortie pourrait-elle être écrite et pour quelle durée? | Aucun résultat persistant. |
| S4-Q12 | Quels tests sont autorisés, avec quel mandat R14, environnement et preuve? | Aucun test produit exécuté. |
| S4-Q13 | C0 est-il autorisé si C1 est bloqué, ou S4 doit-il s’arrêter? | Ne pas supposer C0 disponible. |
| S4-Q14 | Qui dans l’équipe valide les décisions, les résultats et la sortie? | Le Directeur décide; le stagiaire prépare sous sa direction. |
| S4-Q15 | Le Directeur souhaite-t-il autoriser code, run et tests comme actes séparés? | Aucun code, run ou test au seul titre du présent plan. |

Les questions ci-dessus sont des identifiants de planification S4 et ne modifient pas les registres centraux. Une réponse doit être datée, attribuée au Directeur et limitée à la version et au scope concernés.

## 12. Risques et mesures de maîtrise

| Risque | Conséquence possible | Mesure documentaire / porte |
|---|---|---|
| Le runner démarre avant permission | Accès ou traitement hors scope. | Préflight en refus fermé; mandat précis et décision explicite avant lancement. |
| Isolation présumée sans preuve | Fausse assurance de sécurité; lecture/effet hors limite. | Ne pas assimiler processus ou conteneur à une garantie; run réel bloqué tant que la méthode n’est pas justifiée. |
| C1 traité sous l’autorisation R5 passée | Nouvelle finalité ou droits non couverts. | Permission spécifique au fichier exact et au nouvel usage; aucun accès avant décision. |
| `result=-1/1` interprété | Claim métier faux et violation de `RAW_CODE_ONLY`. | Aucune ouverture des artefacts; mapping uniquement par source primaire autorisée; sinon rester bloqué. |
| Ressources ou limites inventées | OOM, durée imprévue, disponibilité de machine supposée. | Pas de seuil numérique avant confirmation; pas d’accès machine dans ce travail. |
| Timeouts ou erreurs convertis en succès | Preuve trompeuse, run déclaré complet à tort. | États distincts, tests futurs de panne/arrêt et rapports fidèles. |
| Accès réseau/transfert inattendu | Sortie de données ou service non autorisé. | Aucun réseau par défaut; pas d’appel distant; nouveau mandat si besoin. |
| Simulation C0 présentée comme modèle réel | Décision fondée sur une simulation, métrique fictive ou faux résultat. | Étiquetage visible, aucune métrique ML, rapport précisant les limites. |
| Résultat persisté sans destination approuvée | Conservation, accès ou localisation non maîtrisés. | Aucun stockage réel avant décision d’accès/rétention et destination. |
| Extension de S4 vers service ou production | Scope creep, coût et risque non examinés. | Scope strict batch non-production; décision et plan distincts requis. |

## 13. Effort, calendrier et coûts

- **Enveloppe de planification :** 16–24 h, identique à la roadmap générale; totalisation S4.1–S4.8 en section 9.
- **Durée indicative :** 2–4 semaines à 6–10 h/semaine, hors attente, décisions et diligence des droits.
- **Effort supplémentaire non estimé :** attente de décision, validation juridique/provenance, confirmation de capacité, levée de blocages ou changement de périmètre. Ces activités ne sont pas ajoutées silencieusement à la charge.
- **Dépenses directes :** aucun achat, fournisseur, compte, service ou licence payante n’est autorisé/choisi dans ce document.
- **Ressources et coût total :** machine, énergie, stockage, droits, consultation, maintenance et coûts d’exploitation restent `UNKNOWN`; aucun budget ou disponibilité n’est inféré.
- L’enveloppe horaire provient de la roadmap de référence; aucun taux ou coût monétaire du temps de travail n’est calculé.

## 14. Portes d’entrée, sortie et états

### Porte d’entrée avant toute réalisation

Le Directeur doit avoir explicitement décidé, dans des versions traçables :

1. besoin S0 et périmètre du runner;
2. stack/environnement et contraintes S1;
3. contrat, statuts et références S2;
4. parcours C0 et messages S3;
5. mode exact C0 ou C1 et permission correspondante;
6. pour C1 : fichier/version, provenance, droits, finalité, mapping, protocole et destination;
7. méthode d’isolation, ressources, limites, réseau et arrêt;
8. tests et oracles rédigés avant le code;
9. mandat de développement et, séparément, mandat R14 de test/run.

Toute condition absente bloque l’action concernée. Une réponse partielle ne lève que la condition nommée; le silence n’est pas un accord.

### Critères de sortie documentaire

S4 est prêt à revue documentaire lorsque :

- les branches C0/C1 sont distinctes, avec critères de maintien/arrêt;
- le préflight, l’isolation, les limites et l’arrêt sont spécifiés sans valeurs ou ressources inventées;
- les conditions de nouvel usage C1 et le statut `RAW_CODE_ONLY` sont conservés;
- les tests sont des plans futurs avec états `BLOCKED`/`NOT RUN` honnêtes;
- les critères, risques, questions et preuves sont reliés aux décisions pertinentes;
- aucun code, donnée, run, rapport produit ou test produit n’est créé par la rédaction.

Cette sortie documentaire n’autorise pas l’implémentation ou les essais.

### Critères d’une réalisation future éventuelle

Une branche réelle ne pourrait quitter `BLOCKED` que si le droit, le scope, le mapping, la machine, l’isolation, les limites, le protocole et les autorisations sont tous établis. En cas d’impossibilité d’isoler, de manque de capacité ou de doute, la branche réelle s’arrête; C0 n’est possible qu’avec son autorisation propre. Tout résultat s’applique au seul environnement, fichier, code, version et protocole exécutés; il ne vaut pas validation métier générale, sécurité, production ou déploiement.

### États de sortie documentaire candidats

| État | Sens | N’autorise pas |
|---|---|---|
| `READY_FOR_DIRECTOR_REVIEW` | Le plan est cohérent pour décision; aucune option n’est automatiquement adoptée. | Code, accès, traitement ou tests. |
| `REVIEW REQUIRED` | Une décision humaine du Directeur manque pour une partie du plan. | Une approbation implicite. |
| `REWORK` | Le Directeur demande une correction ou une réduction du périmètre. | La poursuite opérationnelle. |
| `DEFERRED` | La suite est reportée par décision explicite. | Une action pendant l’attente. |
| `NO-GO` | Le Directeur refuse le scope concerné. | Continuer sous un autre nom ou mode. |
| `BLOCKED` | Une condition indispensable manque. | Un lancement ou un `PASS`. |

**État actuel :** `BLOCKED — planification documentaire seulement`.

## 15. Traçabilité vers R15, R14 et les phases précédentes

| Sujet S4 | Références candidates | Usage dans ce plan | Limite conservée |
|---|---|---|---|
| Provenance, droits, finalité, mapping et protocole | R15-REQ-003–006; R14 `DATA-001`, `ML-001`, `ML-002`, `ML-003` | Définir les portes C1 et les conditions d’évaluation. | Les IDs R15 restent candidats; aucune donnée n’est consultée et aucun nouveau droit n’est accordé. |
| Références exactes et reproductibilité | R15-REQ-007/008/020; R14 `ML-004` | Relier les versions qui auraient réellement été utilisées. | Aucun run ou lineage opérationnel établi. |
| Autorisation et transitions | R15-REQ-009/012/024; R14 `UNIT-002`, `SEC-001` | Refuser le lancement sans portée et autorisation explicites. | Aucun contrôle technique vérifié; rôles limités au Directeur et au stagiaire/porteur. |
| États de run, simulation, erreur et données absentes | R15-REQ-010/013; R14 `UNIT-001`, `DEMO-001` | Garder mode et statut distincts; C0 n’est pas un résultat réel. | Les tests restent `BLOCKED`/`NOT RUN`; aucun statut R14 n’est changé. |
| Acceptation et preuve de sortie | R15-REQ-021/025; R14 `REQ-001`, `REC-001` | Documenter un résultat borné et les limites. | Aucun test produit ou recette ne sont réalisés dans cette tâche. |
| Découpage technique | S0–S3 et roadmap générale | S4 dépend des décisions S0/S1/S2/S3. | La roadmap reste conditionnelle; aucune phase n’est autorisée par sa seule présence. |

Les identifiants `S4-T01–T22`, `S4-Q01–Q15` et les sous-sprints sont propres à ce plan; ils n’ajoutent pas de lignes à R14/R15 et ne mettent pas à jour leurs statuts.

## 16. Références internes

- [Roadmap générale S0–S7](../ROADMAPS_ET_AUDIT/ROADMAP_EM_MLOPS_DEPLOY.md) — scope et effort de référence de S4 (16–24 h).
- [Sprint 0 — Cadrage, besoin et portes de décision](SPRINT_0_CADRAGE_ET_DECISIONS.md) — conditions préalables de besoin et données.
- [Sprint 1 — Stack, versions, machine et coûts](SPRINT_1_STACK_VERSIONS_MACHINE_COUTS.md) — options techniques et capacité non vérifiée.
- [Sprint 2 — Contrats de domaine, manifeste et invariants](SPRINT_2_CONTRATS_MANIFESTE_INVARIANTS.md) — contrat, états et références à faire décider.
- [Sprint 3 — CLI, rapport lisible et workflow synthétique C0](SPRINT_3_CLI_RAPPORT_WORKFLOW_C0.md) — modes et fixtures C0 proposés.
- [R15 — Exigences consolidées](../10_SYNTHESE_ET_TRACABILITE/R15_EXIGENCES_CONSOLIDEES.md) et [matrice R15](../10_SYNTHESE_ET_TRACABILITE/R15_MATRICE_TRACABILITE.md) — exigences candidates.
- [R14 — Stratégie de tests et recette](../09_UX_TESTS_ET_QUALITE/R14_STRATEGIE_TESTS_ET_RECETTE.md) et [matrice R14](../09_UX_TESTS_ET_QUALITE/R14_MATRICE_PREUVES_DEMO.md) — tests produit non autorisés/non exécutés; statuts inchangés.
- [R5 — Plan d’évaluation documenté](../05_ML_TRACKING_ET_ARTEFACTS/R5_PLAN_EVALUATION_CODE_BRUT.md) — contexte textuel de `RAW_CODE_ONLY`; aucun artefact R5 non-Markdown n’est consulté.

Ces sources sont des documents de référence; leur présence ne vaut ni approbation ni autorisation de données, d’accès, de run ou de test.

## 17. Limites de la présente rédaction

Ce document est un plan de préparation, pas une spécification d’implémentation approuvée ni un mandat d’exécution. Les conditions d’isolation, seuils de ressources, stack, environnement, provenance/droits C1, mapping, protocole, fixtures C0, destination et tests restent à décider. Aucun matériel, coût, droit, budget, fichier, modèle, accès ou résultat n’est réputé disponible. Aucun code ou test produit n’a été créé ou exécuté; aucun artefact R5 non-Markdown n’a été ouvert, lu, hashé ou parsé.
