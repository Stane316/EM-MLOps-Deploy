# Sprint 1-01 — Prérequis, traçabilité P1→P2 et limites

**Place :** Sprint 1 → premier sous-sprint documentaire  
**Mapping de travail :** préparation documentaire de P2 — Socle applicatif (PDF v3.0, p. 14)  
**État :** `VALIDATED_BY_USER` le 3 novembre 2026; validation documentaire seulement. P1/P2 produit non attestées comme exécutées.  
**Dépend de :** validation utilisateur de Sprint 0, reçue le 3 novembre 2026; PDF officiel v3.0.  
**Ne débloque pas :** implémentation de P2 ou réalisation des livrables officiels P1.

## 1. But

Établir une frontière vérifiable entre :

1. le paquet documentaire Sprint 0, que l’utilisateur a validé;
2. la phase officielle P1 et ses livrables à produire;
3. la phase officielle P2 et son socle applicatif futur;
4. la documentation de Sprint 1, autorisée maintenant, sans travaux produit.

Le travail évite de déduire qu’une validation de dossier vaut réalisation de la phase qu’il décrit. Il relie chaque item P2 à une page du PDF, au prérequis P1, à la fiche Sprint 1 correspondante et à une preuve future.

## 2. Sources et ordre de priorité

1. PDF officiel v3.0 — Tableau 9, p. 14; architecture/outils pp. 11–13; critères de test pp. 15–16.
2. Notice permanente du PDF.
3. Paquet Sprint 0 `VALIDATED_BY_USER` — cadre documentaire et limites, sans valeur d’exécution P1.
4. Registre d’avancement P1–P6 — phases/durées/dépendances.
5. Mémo technique daté du 3 novembre 2026 et état initial PC — données de préparation, non décisions.
6. Ancienne fiche S1 et anciens S0–S7 — contexte historique; non supérieurs au PDF.

Signaler chaque fait comme `OFFICIEL PDF`, `VALIDÉ PAR L’UTILISATEUR`, `FAIT RAPPORTÉ`, `PROPOSITION`, `À DÉCIDER` ou `NON EXÉCUTÉ`.

## 3. État des entrées P1

### 3.1 Statut attesté

- `ROADMAP/SPRINT_0/` décrit la manière de préparer et d’exécuter la documentation correspondant au cadrage P1.
- L’utilisateur a validé ce **paquet de planification** et autorisé la documentation de Sprint 1.
- Aucune pièce disponible dans ce cycle ne prouve que l’exécution de P1, ses livrables officiels ou l’acceptation de ces livrables par le Directeur ont eu lieu.

### 3.2 Porte P1 à vérifier avant P2

| Livrable officiel P1 selon le PDF p. 14 | État de preuve actuel pour une future exécution | Règle de travail Sprint 1 |
|---|---|---|
| Spécification technique | Non livrée comme livrable de la réalisation P1 dans le workspace de cette mission; l’existence d’un plan de rédaction ne vaut pas spécification. | Réutilisation comme entrée P2 seulement après production, revue et versionnement; sinon les champs dépendants restent `BLOCKED`. |
| Maquettes | Non livrées comme maquettes finales P1; les descriptions de la fiche Sprint 0 sont des exigences de planification. | Ne pas dessiner/valider une UI produit par anticipation; inscrire les dépendances de navigation et d’état. |
| Backlog | Le plan de backlog est décrit; aucun backlog produit P1 validé et accepté n’est attesté dans ce cycle. | Aucun item de code n’est présenté `READY` avant traçabilité aux exigences/critères P1 validés. |
| Plan de tests | La fiche 0-03 précise une méthode et des scénarios futurs; ce n’est ni un plan P1 approuvé ni une preuve de test produit. | Les essais restent `NOT RUN`; les oracles et critères doivent être issus des livrables P1 approuvés. |
| Préparation de l’environnement local | Le dossier 0-03 récapitule une préparation documentaire et des versions candidates; aucune pile n’a été installée ou testée. | Le poste demeure `FAIT RAPPORTÉ`; aucun état de préparation opérationnelle n’est déclaré. |

La ligne « non livrée dans le présent cycle » ne prétend pas établir que personne ne possède un livrable ailleurs; elle borne l’information dont dispose l’agent ici. Si un livrable P1 exact est transmis plus tard, en consigner la version, la date, son statut et son autorité sans le modifier silencieusement.

## 4. Périmètre, tâches et résultats

### Inclus

1. relever les activités P2 exactes et les livrables du PDF p. 14;
2. établir la matrice de dépendance à P1 et indiquer les entrées P1 absentes ou à confirmer;
3. répartir les activités P2 sur Sprint 1-01/02/03 sans ajouter de fonctionnalité;
4. préparer les portes/documentation nécessaires avant toute réalisation future;
5. préserver les statuts d’exécution `NOT STARTED`.

### Exclu

- exécuter P1 ou prétendre que ses livrables ont été approuvés;
- démarrer le code P2, créer une branche/dépôt, un squelette, une migration ou un rapport de produit;
- installer, tester, benchmarker ou accéder à l’environnement;
- demander/inscrire des décisions de modèles/données/fournisseurs hors du P2;
- exposer une API, une URL, un service, un compte ou un coût comme décision acquise.

### Matrice de traceabilité minimale

| Attente P2 du PDF | Page | Prérequis P1 | Sous-sprint Sprint 1 | Preuve future avant passage en réalisation |
|---|---:|---|---|---|
| Services applicatifs | 14; contexte architectural pp. 11–12 | Spécification des domaines, contrats, préconditions et erreurs. | Sprint 1-03 | Spécification P1 approuvée; responsabilités/logique commune Web-CLI définies; critères de test. |
| Base SQLite applicative | 14; Tableau 7 p. 11; outils p. 12 | Modèle logique/invariants P1; données de catalogue et statuts définis. | Sprint 1-02/03 | Modèle P1 validé; distinction des bases applicable; décision explicite sur la portée SQLite P2. |
| Catalogue | 14; Tableau 2 p. 6 et Tableau 7 p. 11 | Domaines, champs, références, provenance/licence/schéma/mappings. | Sprint 1-03 | Contrat P1 approuvé et scénarios catalogue vide/complété définis. |
| États | 14; Tableau 2 p. 6; §6 p. 11 | Modes/états/transitions et blocages spécifiés en P1. | Sprint 1-03 | Matrice d’états P1 approuvée; cas de préconditions et erreurs. |
| Génération de rapports | 14; capacités p. 6, architecture pp. 11–13 | Contrat Markdown/JSON versionné, identifiants et références obligatoires. | Sprint 1-03 | Schémas/critères de rapport P1; parité future attendue. |
| CLI de base | 14; CLI `emmlops` pp. 8–9 et 11–13 | Six commandes officielles et règles de service commun. | Sprint 1-03 | Contrats P1 approuvés et tests de contrat décrits avant code. |
| Dashboard de base | 14; six écrans pp. 8–9 et Tableau 7 p. 11 | Maquettes P1 et états essentiels. | Sprint 1-03 | Maquettes P1 examinées et critères d’acceptation associés. |
| Socle Web + CLI avec catalogue et rapports | 14 | Ensemble des P1 précédents; gate officiel P1→P2. | Sprint 1-01/03 | Dossier P1 réellement produit; décision d’exécution ultérieure distincte. |

## 5. Étapes de travail du sous-sprint

### Tâche 01 — Capturer l’approbation documentaire de Sprint 0

- Enregistrer la date et la portée de la validation utilisateur (3 novembre 2026).
- Ne pas transformer `VALIDATED_BY_USER` en `APPROVED_BY_DIRECTOR` sans preuve.
- Noter que le feu vert transmis concernait la documentation de Sprint 1, pas le code ni les livrables P1.

### Tâche 02 — Lire le tableau officiel P2 et les phases liées

- Transcrire les activités, le livrable et la dépendance P2 directement du Tableau 9 p. 14.
- Utiliser pp. 11–13 pour les composants et les frontières de l’architecture.
- Distinguer les activités P3–P6 (runner/MLflow, ONNX, données/entraînement, extensions/CI/CD/monitoring) et les noter comme hors-P2.
- En cas de doute sur une exigence, citer sa page et laisser la question ouverte; ne pas se fonder uniquement sur une roadmap ancienne.

### Tâche 03 — Vérifier les preuves de livrables P1

- Inventorier uniquement les fichiers effectivement présents et pertinents.
- Distinguer chaque plan P1, spécification P1, maquette P1, backlog P1 et statut de validation.
- Si une preuve manque, écrire `NON DOCUMENTÉ`/`BLOCKED`; ne pas inférer l’achèvement depuis la validation du Sprint 0.

### Tâche 04 — Attribuer les prérequis et les blocs

Pour chaque item P2, inscrire : page source, livrable P1 dont il dépend, critère de sortie, test futur, décision humaine requise, statut et effet si absent. Décrire les morceaux de conception qui peuvent avancer sans entrée P1; éviter de figer leurs champs ou interfaces.

### Tâche 05 — Créer le crosswalk avec la fiche historique

Reporter le résultat de la réconciliation §5 du document maître : garder l’ancien S1.1/S1.7 comme méthodes candidates, utiliser l’ancien S1.2/S1.3 uniquement comme données de contexte, et exclure/defer l’hébergement/coûts/modèle qui ne sont pas au périmètre P2.

## 6. Rôles et validations

| Rôle | Action dans Sprint 1-01 |
|---|---|
| Agent documentaire | Préparer la matrice, consulter les sources, constater les fichiers disponibles et marquer les lacunes. |
| Utilisateur / porteur | Corriger la cartographie documentaire et approuver le paquet Sprint 1 ou demander une révision. |
| Directeur / commanditaire | Valider les livrables P1 et toute décision métier/produit nécessaire avant P2; la décision n’est pas présumée. |

Aucun accès au poste ou aux systèmes d’EM Consulting n’est demandé. Une réponse ou une approbation documentaire ne rend pas automatiquement une activité opérationnelle autorisée.

## 7. Livrables et critères de sortie

### Livrables à produire dans l’exécution documentaire de Sprint 1

- matrice `P2 du PDF → entrée P1 → sous-sprint → livrable → critère/preuve`;
- registre de disponibilité des livrables P1, avec source, statut et inconnue;
- tableau des frontières P2/P3/P4/P5/P6;
- questions ouvertes et effets sur la sortie P2.

### Critères vérifiables

- [x] Les activités, durée, livrable et dépendance de P2 sont exacts au regard de la p. 14.
- [x] Sprint 0 est identifié `VALIDATED_BY_USER`; P1 produit n’est pas déclaré achevé.
- [x] Chaque item P2 référence un livrable P1 ou expose son statut `BLOCKED/À CONFIRMER`.
- [x] La base applicative est distinguée de la base de tracking MLflow.
- [x] Les outils/activités de P3–P6 sont correctement différés.
- [x] Les décisions du Directeur sont visibles et non inventées.
- [x] Aucun test, code, installation, commande, téléchargement ou service n’est exécuté/créé.

## 8. Questions ouvertes, risques et porte d’arrêt

| Question/risque | Impact si non résolu | Traitement |
|---|---|---|
| Les livrables P1 ont-ils été exécutés et formellement approuvés? | Le périmètre P2 ne peut pas être gelé. | Garder `UNKNOWN`/`BLOCKED` jusqu’à preuve; ne pas inférer. |
| Une spécification P1 existe-t-elle ailleurs? | Les composants/champs/interfaces peuvent être incomplets. | Demander la référence exacte à l’étape de revue, pas une transmission de données sensibles. |
| Les critères d’acceptation du socle sont-ils déjà décidés? | Les tests/acceptation P2 ne peuvent être finalisés. | Reporter aux livrables P1; proposer une liste de décisions. |
| Le Directeur autorise-t-il la réalisation P1/P2? | Aucun travail d’implémentation ne peut démarrer. | Cette fiche ne demande pas ni ne présume une autorisation; porte distincte. |
| Confusion entre ancien S1 et nouveau Sprint 1 | Reprise d’options cloud, modèles, coûts ou estimations hors PDF. | Lien historique/actif explicite et crosswalk conservé. |

**État courant au 3 novembre 2026 :** Sprint 0–6 sont `VALIDATED_BY_USER` comme documentation; l’utilisateur a autorisé Sprint 7 documentaire seulement, prêt pour revue (`READY_FOR_USER_REVIEW`) et hors P1–P6; cela ne crée pas P7. P1–P6 produit ne sont pas attestées, P5 reste bloquée par P4 et P6 par P5. Aucune validation documentaire n’autorise une action produit. Après revue de Sprint 7, attendre les corrections ou instructions avant tout autre sprint documentaire.
