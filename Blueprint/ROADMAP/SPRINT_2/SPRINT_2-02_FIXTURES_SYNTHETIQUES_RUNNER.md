# Sprint 2-02 — Fixtures synthétiques et runner de simulation

**Place :** Sprint 2 → deuxième sous-sprint documentaire  
**Mapping :** préparation des deux activités P3 du Tableau 9 : fixtures synthétiques et runner.  
**État :** `VALIDATED_BY_USER` comme fiche documentaire Sprint 2 le 3 novembre 2026; aucune fixture, aucun runner, code ou environnement n’est créé.  
**Dépend de :** Sprint 2-01 pour les gates et contrats P2 disponibles; P2 demeure non attestée comme réalisée avant toute exécution P3.  
**Ne débloque pas :** création de données, exécution du runner, installation de MLflow, réalisation P3/P4 ou tests produit.

## 1. But et sources

Décrire la future simulation de bout en bout au niveau documentaire, avec fixtures synthétiques, chemin du runner et preuves attendues. Le PDF officiel (Tableau 9 p. 14) fixe l’objectif P3; l’architecture pp. 11–13 décrit le runner local/batch, les services communs, les états et le tracking. Les décisions P2 et les autorisations futures restent des prérequis.

L’expression **fixture synthétique** signifie une donnée de test fictive et contrôlée à définir sous autorisation future. Cette fiche ne crée aucun exemple concret, fichier, payload ou dataset et n’en propose pas de téléchargement.

## 2. Périmètre documentaire

### Inclus

- rôle et provenance à documenter pour une fixture synthétique;
- préconditions requises avant que le runner P3 puisse démarrer;
- séquence logique d’un workflow de simulation, en utilisant les services/états P2 lorsqu’ils existeront;
- distinction entre lancement demandé, exécution simulée, erreur/blocage et résultat confirmé;
- références/version de la fixture et critères de reproductibilité à définir;
- sorties attendues et limites à associer au rapport futur P2.

### Exclu

- génération, copie, modification, chargement ou exécution de fixtures dans le cadre présent;
- modèles, inférence ONNX, métriques ML, données réelles ou claims de performance;
- code du runner, interface/CLI, configuration, base, job, service ou pipeline;
- choix d’un format concret d’entrée/sortie sans contrat P2;
- toute interprétation de C0 ou d’une ancienne commande comme décision actuelle;
- action sur le PC utilisateur, service réseau, téléchargement ou écriture de fichier produit.

## 3. Contrat documentaire de fixture

| Élément à documenter pour une fixture future | Règle/critère proposé | État actuel |
|---|---|---|
| Usage | Soutenir un scénario P3 nommé et traçable; aucun usage hors scénario. | À confirmer à partir du livrable P2. |
| Nature | Synthétique, non dérivée d’un jeu réel/personnel/client sauf autorisation distincte et vérification explicite. | Aucune fixture créée; aucun contenu fourni. |
| Version | Référence/version exacte si la fixture est ultérieurement approuvée et conservée. | Politique P2 de référence/version inconnue. |
| Champs | Conformes au contrat P2; ne pas réinventer l’objet, l’ID ou le statut. | Bloqué jusqu’à preuve P2. |
| Valeurs invalides | Prévoir, sous mandat futur, une variante malformée/manquante pour les scénarios d’erreur. | Scénarios décrits seulement; aucune donnée générée. |
| Reproductibilité | Même version de fixture et mêmes paramètres autorisés doivent produire la structure/états attendus selon le critère approuvé. | Cible future; aucune répétition effectuée. |
| Minimisation | N’inclure ni secret, token, donnée personnelle, chemin privé, vraie URL, modèle ou payload réel. | Exclusion obligatoire dans cette préparation. |
| Conservation | Emplacement, droit d’accès et rétention à décider avant toute écriture réelle. | Aucun emplacement ou délai retenu. |

Aucune donnée de l’ancienne expérience R5 ne sert de fixture; le dossier respecte strictement `RAW_CODE_ONLY` et ne touche pas aux artefacts R5 non-Markdown.

## 4. Séquence logique du runner à spécifier plus tard

1. **Demande/entrée P2** : recevoir une requête de simulation conforme aux contrats P2 effectivement disponibles; aucune commande ni interface n’est fixée ici.
2. **Préflight** : vérifier références, version, mode et présence des entrées synthétiques nécessaires selon P2.
3. **Blocage précoce** : si une précondition manque, rendre le motif de blocage; ne pas lancer le runner et ne pas produire de métrique.
4. **Simulation** : parcourir uniquement les étapes synthétiques prévues par un scénario autorisé; aucune inférence/modèle ni accès réseau n’est ajouté.
5. **Traçabilité P3** : décrire les références et états pertinents vers l’intégration MLflow prévue par le PDF, seulement si celle-ci est réellement mise en œuvre et autorisée plus tard.
6. **Rapport P2** : utiliser le mécanisme P2 lorsqu’il existe; distinguer le mode simulation, les étapes réellement observées, les erreurs et les limites.
7. **Arrêt/fin** : préserver l’état réel du workflow; un échec, un blocage ou une absence de tracking ne devient pas succès.

Cette séquence est un modèle documentaire à rapprocher des contrats P2. Elle ne prescrit ni fonctions Python, ni API, ni fichiers, ni IDs, ni options CLI, ni configuration MLflow.

## 5. Tâches, entrées et livrables

### Tâches documentaires

1. Reporter la dépendance P2 et chaque contrat requis identifié par Sprint 2-01.
2. Définir les attributs conceptuels nécessaires à une fixture, sans valeurs concrètes.
3. Décrire la séquence, les points de contrôle et les sorties attendues du runner.
4. Indiquer les chemins d’erreur et de blocage qui seront détaillés dans Sprint 2-03.
5. Relier les critères de répétabilité au Tableau 10, p. 16, sans interpréter la cible comme un résultat.
6. Marquer toute règle de stockage, version, isolation ou autorisation `À DÉCIDER` quand elle n’est pas prescrite.

### Entrées

- PDF officiel v3.0, pp. 11–16;
- Sprint 2-01 et ses preuves de prérequis P2;
- contrats P2 réellement fournis ultérieurement, s’ils existent;
- décisions/mandats explicites futurs sur fixtures, runner et tests.

### Livrables futurs

- protocole documentaire de fixtures synthétiques et de versions;
- diagramme/description des étapes du runner et des préconditions;
- table des états/références à transmettre au plan de tests;
- critères de répétabilité et limites, reliés à une preuve future.

## 6. Responsabilités et critères de sortie

- **Agent documentaire :** définir les exigences de contenu et de traçabilité en restant au niveau conceptuel.
- **Utilisateur/porteur :** revue du dossier documentaire et correction de vocabulaire.
- **Directeur :** décision future sur toute fixture, donnée, destination ou action produit; aucun choix n’est supposé.

### Critères vérifiables

- [x] Les fixtures sont limitées aux scénarios synthétiques prévus par P3.
- [x] Le runner est décrit sans code, commande, module, environnement ou configuration.
- [x] Chaque étape dépend d’un contrat P2 ou indique le blocage si ce contrat manque.
- [x] Les erreurs de précondition et la séparation simulation/réel ne sont pas traitées comme un succès ou une évaluation ML.
- [x] La répétabilité du PDF est notée comme cible future, non comme résultat.
- [x] Aucun fichier/fixture, modèle, jeu de données, runner ou test produit n’a été créé/exécuté.

## 7. Inconnues, risques et porte d’arrêt

| Inconnue/risque | Effet | Traitement |
|---|---|---|
| Le contrat P2 d’entrée et de sortie n’existe pas encore ici. | Fixture/runner pourraient diverger du socle réel. | Laisser champs/formats `BLOCKED`; ne pas les inventer. |
| Source et structure des fixtures futures inconnues. | Risque de dériver d’une donnée réelle ou d’un contenu non autorisé. | Exiger protocole synthétique approuvé et traçable avant création. |
| Politique d’ID/version non décidée. | Répétabilité ou correspondance ambiguë. | Reprendre seulement une politique P2 validée; sinon `UNKNOWN`. |
| Le runner est assimilé à l’inférence. | La simulation serait présentée comme résultat modèle. | Exclure ONNX/inférence, réservés à P4. |
| C0 historique considéré comme exigence officielle. | Ajout d’un mode ou d’un workflow non prescrit. | Employer le terme officiel « simulation »; marquer C0 historique seulement. |

**Point d’arrêt :** fournir la spécification documentaire et ses dépendances. En l’absence du livrable P2, poursuivre uniquement le cadrage abstrait; aucune fixture, implémentation ou exécution ne peut démarrer.
