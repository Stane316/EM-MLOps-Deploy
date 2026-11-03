# Sprint 3-03 — Tests hors ligne et traçabilité

**Place :** Sprint 3 → troisième sous-sprint documentaire  
**Mapping :** tests hors ligne de P4 et cibles d’inférence du Tableau 10 (PDF v3.0, pp. 14–16).  
**État :** `VALIDATED_BY_USER` comme documentation Sprint 3; tous les tests produit restent `NOT RUN`.  
**Dépend de :** Sprint 3-01/02, P3 réellement livrée, contrat/modèle/entrées autorisés et mandat de tests distinct.  
**Porte :** aucune validation documentaire ne réalise P3/P4 ou n’autorise les tests.

## 1. But et référence officielle

Décrire les preuves futures de l’inférence de référence hors ligne, en distinguant le bon fonctionnement technique, l’absence de réseau et le lien entre sortie et version du modèle. Le Tableau 9, p. 14, fixe les tests hors ligne comme activité P4 et « Inférence phishing hors ligne tracée » comme livrable. Le Tableau 10, p. 16, indique la cible : entrées traitées sans requête réseau, sortie liée à la version du modèle; test avec sortie réseau désactivée; 100 % des entrées et 0 requête DNS/HTTP.

Les valeurs sont des cibles prévisionnelles, non des résultats. Le modèle, le jeu d’entrées, le dénominateur, la machine et la méthode de test ne sont pas établis ici. Aucun test, inference ou probe réseau n’est effectué.

## 2. Règles de preuve et états futurs

1. Tous les tests de cette fiche sont `NOT RUN`; ne pas convertir leur présence en résultat PASS.
2. Le résultat d’une inférence et sa référence à la version du modèle sont deux preuves distinctes; aucune sortie n’est considérée traçable si la version manque.
3. La cible « 100 % des entrées » exige une population autorisée et un dénominateur explicite, décidé avant la campagne future.
4. La cible « 0 requête DNS/HTTP » exige un environnement et une méthode de mesure autorisés; aucune requête, capture ou test réseau n’est exécuté maintenant.
5. Une entrée invalide, modèle absent ou prérequis P3 manquant doit rester erreur/blocage selon le contrat futur; ne pas produire un résultat de succès par défaut.
6. L’inférence P4 ne fournit ni seuil, ni performance, ni qualité métier; métriques d’évaluation et comparaison relèvent de P5.
7. Une preuve de version du modèle ne vaut pas approbation humaine ou promotion; SQLite applicative et MLflow restent des responsabilités distinctes selon le PDF.

## 3. Matrice documentaire des tests futurs

| ID documentaire | Scénario candidat | Préconditions futures | Oracle/preuve à définir | État |
|---|---|---|---|---|
| P4-PREREQ | Refus d’inférence si P3 ou sa référence manque. | Livrable P3 attendu et règles P2 réels. | P4 ne démarre pas; blocage et cause fidèles au contrat P2/P3; aucun résultat inféré. | `NOT RUN` |
| P4-ONNX | Vérification du modèle ONNX exact approuvé. | Artefact/version et autorisations exacts; runtime CPU choisi ultérieurement. | Conformité au contrat ONNX/adaptateur à définir à partir des artefacts autorisés; version et provenance identifiées. | `NOT RUN` |
| P4-ADAPTER-OK | Parcours nominal adaptateur → inférence locale. | Entrée et modèle de référence autorisés; contrats P2/P3 disponibles. | Entrée traitée et sortie liée à la version exacte; aucun champ/score non spécifié ajouté. | `NOT RUN` |
| P4-INPUT-INVALID | Entrée absente, invalide ou non conforme au contrat. | Cas négatif autorisé et contrat d’entrée approuvé. | Erreur/blocage contrôlé; aucune sortie de succès ou valeur par défaut trompeuse. | `NOT RUN` |
| P4-MODEL-ERROR | Modèle absent, incompatible ou version non résolue. | Erreurs et états spécifiés avec P2/P3; artefact exact autorisé. | Cause visible; aucune inférence présentée comme exécutée/traçable sans version. | `NOT RUN` |
| P4-OFFLINE | Traiter la population d’entrées approuvée avec sortie réseau désactivée. | Dénominateur, runtime et environnement de test approuvés; méthode R14/mandat distinct. | Cible PDF : 100 % des entrées ciblées traitées; 0 requête DNS/HTTP. | `NOT RUN` |
| P4-VERSION-TRACE | Vérifier la relation sortie → version de modèle. | Identifiant/version immuable fourni par la chaîne P2/P3/P4 future. | Chaque sortie mesurée est rattachée à la version exacte; les cas sans version sont bloqués/non traçables. | `NOT RUN` |
| P4-P5-BOUNDARY | Confirmer que l’inférence de référence n’est pas présentée comme évaluation. | Rapport/trace P4 futur et plan de campagne P5. | Aucun Macro-F1, précision, rappel, PR-AUC, claim ou comparaison n’est revendiqué comme résultat P4. | `NOT RUN` |

Les IDs `P4-*` sont locaux à cette fiche, pas des IDs officiels, des tests automatisés existants ou des statuts produit. Le PDF n’explicite pas la liste exacte d’entrées, les formats, la référence de version ni l’outil de mesure réseau; ils restent `À DÉFINIR` avant toute exécution autorisée.

## 4. Cibles officielles et preuves futures

| Cible officielle du Tableau 10, p. 16 | Preuve future attendue | Statut actuel |
|---|---|---|
| Entrées traitées sans requête réseau | Population/dénominateur approuvés, protocole décrit, résultats par entrée et versions effectives. | Cible seulement; aucune entrée ou campagne établie. |
| Sortie liée à la version du modèle | Identité/version exacte du modèle sur chaque sortie, relation avec l’artefact autorisé. | Cible seulement; aucune version ou sortie. |
| Test avec sortie réseau désactivée | Environnement futur autorisé, méthode de coupure/mesure et résultats documentés. | Aucun environnement ni test réseau exécuté. |
| 100 % des entrées | Numérateur/dénominateur avant test, gestion explicite des entrées bloquées/invalides. | Cible seulement; dénominateur inconnu. |
| 0 requête DNS/HTTP | Protocole de vérification hors ligne et preuve de test dans le contexte autorisé. | Cible seulement; 0 observation actuelle n’est pas revendiquée. |

Les preuves doivent rapporter les erreurs et blocages réels, pas seulement les cas réussis. Un résultat manquant ne devient jamais zéro ni succès.

## 5. Tâches et livrables documentaires

### Tâches

1. Lier chaque test candidat au livrable P4 et aux entrées P2/P3 nécessaires.
2. Définir le dénominateur et les règles de comptage avant le mandat futur, sans inventer la population.
3. Préciser la future preuve d’absence de DNS/HTTP sans accéder au réseau maintenant.
4. Décrire la capture de la version exacte du modèle sans créer schéma/ID/registre fictif.
5. Étiqueter toutes les cibles comme `OFFICIEL PDF — PRÉVISIONNEL` et chaque test `NOT RUN`.
6. Distinguer la QA documentaire de la vérification du code, modèle, réseau, performance ou résultat métier.

### Livrables documentaires

- matrice de tests hors ligne et d’erreurs;
- liste d’oracles, préconditions, dénominateurs et preuves futures à valider;
- tableau des cibles officielles, toutes sans résultat actuel;
- porte de blocage P3→P4 et décisions requises avant réalisation.

## 6. Responsabilités, risques et critères de sortie

- **Agent documentaire :** maintenir la matrice, garder `NOT RUN`, ne pas réaliser de test ou d’accès.
- **Utilisateur/porteur :** corriger/revoir la documentation et le wording des tests futurs.
- **Directeur :** décider des entrées/modèle et permissions produit qui lui sont explicitement soumises; aucune décision n’est supposée.

| Risque | Effet | Contrôle documentaire |
|---|---|---|
| 100 % annoncé sans dénominateur | Cible non reproductible ou trompeuse | Population et règles de comptage requises avant le mandat futur. |
| 0 DNS/HTTP annoncé sans test | Fausse preuve d’exécution hors ligne | Cible explicitement non mesurée; pas de claim actuel. |
| Sortie détachée de sa version | Inférence non reproductible | Lien sortie/version exigé par l’oracle futur; aucun schéma inventé. |
| Inférence interprétée comme précision du modèle | Claim prématuré avant P5 | Aucun indicateur de classification dans P4; renvoi à P5. |
| Test créé sans P3/autorisation | P4 sans ses dépendances officielles | `BLOCKED_FOR_P4_EXECUTION` tant que P3 et mandat séparé ne sont pas attestés. |

### Critères vérifiables

- [x] Le test hors ligne et le lien sortie/version du modèle sont reliés au PDF.
- [x] Les cibles 100 % et 0 DNS/HTTP sont prévisionnelles et ne sont pas présentées comme résultats.
- [x] Dénominateur, environnement, modèle et méthode réseau restent des prérequis à décider/autoriser.
- [x] Les erreurs de précondition, entrée et modèle sont couvertes au niveau documentaire, sans inventer de statut.
- [x] Les tests sont tous `NOT RUN`; aucun score ou résultat P5 n’est revendiqué.
- [x] Aucun code, modèle, entrée, test, probe réseau, rapport produit ou preuve de performance n’a été créé/exécuté.

**Porte d’arrêt :** Sprint 0–6 sont `VALIDATED_BY_USER` comme documentation; l’utilisateur a autorisé Sprint 7 documentaire seulement, prêt pour revue (`READY_FOR_USER_REVIEW`) et hors P1–P6; cela ne crée pas P7. P1–P6 produit ne sont pas attestées, P5 reste bloquée par P4 et P6 par P5. Aucune validation documentaire n’autorise une action produit. Après revue de Sprint 7, attendre les corrections ou instructions avant tout autre sprint documentaire.
