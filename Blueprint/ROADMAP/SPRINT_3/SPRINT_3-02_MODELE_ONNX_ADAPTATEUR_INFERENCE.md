# Sprint 3-02 — Modèle ONNX et adaptateur d’inférence

**Place :** Sprint 3 → deuxième sous-sprint documentaire  
**Mapping :** activités P4 du Tableau 9 : vérification du modèle ONNX et adaptateur d’inférence.  
**État :** `VALIDATED_BY_USER` comme documentation Sprint 3; aucun modèle, adaptateur, package ou code n’est utilisé ou créé.  
**Dépend de :** Sprint 3-01; livrables réels P2/P3, artefact/version de modèle autorisés et décisions distinctes avant toute réalisation.  
**Porte :** P4 dépend de P3; les dossiers documentaires Sprint 1/2 ne réalisent pas P2/P3.

## 1. But et sources

Décrire, sans inventer de contrat produit, ce qu’il faudra préciser avant d’effectuer l’inférence de référence hors ligne. Le [PDF officiel v3.0](../../Documentation/CAHIER_DES_CHARGES_OFFICIEL_EM_MLOPS_DEPLOY.pdf) prescrit en P4 la vérification du modèle ONNX et un adaptateur d’inférence (Tableau 9, p. 14). Il retient ONNX Runtime (CPU) pour l’inférence portable/localement exécutée (Tableau 8, p. 12) et un runner local/batch pour la simulation puis l’inférence ONNX (Tableau 7, p. 11). Le livrable P4 est une « Inférence phishing hors ligne tracée ».

Cette fiche est une spécification documentaire candidate. Elle ne choisit ni n’examine un fichier de modèle, ne définit pas de nouvelle API, de signature, de noms de champs ou de transformation et ne prouve pas la compatibilité d’un modèle.

## 2. Contrat documentaire à résoudre plus tard

| Élément | Exigence source / proposition | État courant |
|---|---|---|
| Artefact de référence | `OFFICIEL PDF` : P4 vérifie un modèle ONNX de référence; P4 vise l’inférence phishing hors ligne. | Aucun fichier, source, nom, checksum ou modèle n’est sélectionné/fourni dans ce dossier. |
| Format/compatibilité | `PROPOSITION` : une future vérification pourra comparer format/interface déclarés et runtime approuvé au contrat P3/P4. | Pas d’inspection/chargement du modèle; version ONNX Runtime et compatibilité inconnues. |
| Runtime | `OFFICIEL PDF` : ONNX Runtime (CPU), exécution portable/locale; le cahier écarte la désérialisation exécutable pour l’inférence. | Mention de référence seulement; aucune version, installation, test ou machine choisie. |
| Entrées | `OFFICIEL PDF` : P4 traite les entrées sans requête réseau; P3/P2 doivent fournir des références et contrats effectifs. | Données, structure, cardinalité et dénominateur de test inconnus; aucune entrée/fichier créé. |
| Adaptateur | `OFFICIEL PDF` : un adaptateur d’inférence est une activité P4. `PROPOSITION` : garder le raccord limité au contrat fourni par le runner/services P2/P3. | Aucun appel, fonction, endpoint, commande ou module défini. |
| Sortie | `OFFICIEL PDF` : la sortie est liée à la version du modèle. | Identifiant, emplacement, format et référence exacte à fournir par les contrats P2/P3; aucune sortie produite. |
| Erreurs/blocages | `OFFICIEL PDF` : le contrôle des préconditions et l’état `BLOQUÉ` appartiennent au flux applicatif (pp. 11–12). | Les erreurs précises de modèle/adaptateur restent à définir à partir des contrats réels. |
| Suivi/approbation | SQLite applicative et MLflow sont distincts; une trace technique n’est pas une approbation. | Réutiliser seulement les références P3 réellement livrées; ne pas créer un nouveau registre. |

Les propositions (par ex. compatibilité d’interface ou gestion de version) ne sont pas des critères actifs tant que le Directeur/porteur ne les a pas décidées et tracées selon les autorisations applicables.

## 3. Séquence future à spécifier — aucun code exécuté

1. **Résoudre le gate** : vérifier que les services, références et simulation P2/P3 sont réellement livrés et acceptés; sinon ne pas démarrer P4.
2. **Identifier l’artefact autorisé** : disposer du modèle exact, de sa source/provenance, de sa version et des droits/permissions applicables. Aucun téléchargement ou modèle de remplacement n’est présumé.
3. **Vérifier le contrat ONNX** : définir à partir des documents livrés les métadonnées d’entrée/sortie, contraintes de runtime CPU et erreurs attendues. Ne pas inventer de dimension, nom de champ, opset ou classe.
4. **Définir l’adaptateur** : décrire le flux entre runner/services P2/P3, l’entrée approuvée, l’exécution ONNX hors ligne et la sortie tracée; ne pas ajouter d’interface ou d’API.
5. **Relier la sortie à la version** : enregistrer ultérieurement la référence exacte du modèle avec la sortie selon le mécanisme P2/P3 réel; ne pas considérer un tag MLflow comme approbation humaine.
6. **Tester hors ligne sous mandat séparé** : contrôler le traitement des entrées et l’absence de requête DNS/HTTP dans l’environnement approuvé. Aucun test de ce type n’est réalisé ici.

## 4. Limites et décisions réservées

### Ce qui est prescrit

- vérification du modèle ONNX;
- adaptateur d’inférence;
- inférence de référence exécutée hors ligne et tracée;
- ONNX Runtime sur CPU, à partir des outils du PDF;
- P4 suit P3 et précède l’audit/évaluation/entraînement P5.

### Ce qui n’est pas établi par le PDF ou le dossier courant

- nom, source, licence/provenance, empreinte, version ou signature exacte du modèle;
- format et schéma détaillés des entrées, valeurs/features, prétraitement, classes et structure de sortie;
- noms d’opérations, modules, classes, endpoints, fichiers, IDs ou clés de version;
- version d’ONNX Runtime/pytest/Python ou résultat de compatibilité;
- méthode approuvée de stockage de la sortie et des références;
- matrice de support CPU, seuils de performance, score ML ou validation de qualité;
- comportement de fallback, retry, réseau ou appel service si la référence manque.

L’inférence hors ligne ne vaut pas évaluation des performances, qualité des classes ou utilité métier. Les métriques de classification, l’audit des données et la comparaison avec les baselines sont du ressort P5.

## 5. Tâches documentaires et livrables

### Tâches

1. Relier les preuves P3 requises à chaque entrée de l’adaptateur, sans créer de contrat parallèle.
2. Définir la liste des décisions à prendre pour le modèle exact, ses versions, ses entrées et sa sortie tracée.
3. Préparer une checklist documentaire de conformité à ONNX/CPU qui n’exige aucune lecture de modèle maintenant.
4. Décrire le parcours futur sans appel réseau; garder DNS/HTTP comme assertions de test, non observations actuelles.
5. Associer chaque erreur à un statut/rapport P2/P3 réel ou marquer le statut `À DÉCIDER`.
6. Relier la traçabilité P4 au livrable attendu « Inférence phishing hors ligne tracée » et aux tests de Sprint 3-03.

### Livrables documentaires

- inventaire des métadonnées et preuves qu’il faudra obtenir pour l’artefact exact;
- diagramme/description conceptuel de l’adaptateur et des préconditions;
- registre des inconnues de version, entrées, sortie, statut et références;
- checklist des décisions et autorisations requises avant l’implémentation;
- aucun modèle, code, fichier d’entrée/sortie ou test produit.

## 6. Responsabilités, risques et critères de sortie

- **Agent documentaire :** rester au niveau conceptuel, attribuer les exigences aux sources et garder toutes les versions comme non verrouillées.
- **Utilisateur/porteur :** revue de la fiche et indication des corrections.
- **Directeur :** toute décision produit sur modèle, source, usage, version, accès ou autorisations, si elle lui est explicitement soumise.

| Risque | Effet | Contrôle documentaire |
|---|---|---|
| Choisir un modèle pour compléter le plan | Provenance, droits et adéquation non établis | Aucun modèle sélectionné/téléchargé/ouvert; demander une preuve future exacte. |
| Deviner le schéma d’entrée ou de sortie | Adaptateur incompatible avec P2/P3 | Aucun champ/formulaire inventé; bloquer sur les contrats réels. |
| Transformer le livrable de référence en évaluation | Résultat P4 confondu avec P5 | Aucun score ou métrique de classification; évaluation en P5. |
| Reprendre un runner/C1 historique | Déplacement de scope et nouveau traitement de données | Runner en P3; les propositions C1/S4 restent historiques. |
| Appeler une sortie `tracée` sans référence de modèle | Livrable P4 incomplet ou claim trompeur | La référence exacte doit être reliée au modèle, sans schéma inventé; cas futur `NOT RUN`. |

### Critères de sortie documentaire

- [x] Les deux activités ONNX/adaptateur du Tableau 9 sont décrites, sans code ni modèle sélectionné.
- [x] ONNX Runtime (CPU) est cité comme outil officiel; aucune version n’est verrouillée/testée.
- [x] L’adaptateur reste dépendant des contrats P2/P3; champs et schémas absents sont `UNKNOWN`.
- [x] La relation sortie/version du modèle est tracée comme exigence future, sans registre ou API inventé.
- [x] L’offline est séparé de l’évaluation P5; aucun score, label ou résultat ML n’est revendiqué.
- [x] Aucun modèle, donnée, fichier, code, environnement, installation, inférence ou test produit n’a été touché.

**Point d’arrêt :** la fiche permet de poursuivre la seule documentation de tests futurs. Aucune vérification ONNX, installation, adaptation, entrée ou inférence ne peut être commencée sans P3 réelle et autorisations distinctes.
