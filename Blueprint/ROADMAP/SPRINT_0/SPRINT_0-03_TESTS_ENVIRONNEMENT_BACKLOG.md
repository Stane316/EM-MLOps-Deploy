# Sprint 0-03 — Tests, environnement local, backlog et clôture

**Place :** Sprint 0 → troisième sous-sprint documentaire  
**Rattachement officiel :** P1 — plan de tests et préparation de l’environnement local; livrable backlog (PDF v3.0, pp. 14–16)  
**État :** fiche de planification validée par l’utilisateur le 3 novembre 2026; aucun test produit, installation ou choix définitif de stack effectué.  
**Dépend de :** Sprint 0-01 (baseline/traçabilité) et Sprint 0-02 (domaines, états, manifestes, écrans, CLI).

## 1. But et résultat attendu

Préparer trois éléments d’entrée à la revue P1 :

1. **Plan de tests** : quels critères du PDF seront vérifiés, par quels cas, quels oracles et quelles preuves, à quel moment futur.
2. **Fiche de préparation locale** : matériel rapporté, versions candidates, besoins d’espace, étapes et décisions encore ouvertes; aucune préparation matérielle n’est réalisée dans ce cycle.
3. **Backlog P1** : travaux nécessaires pour produire spécification, maquettes et backlog approuvables, organisés par dépendances et critères vérifiables.

La fiche présente la méthode de production de ces livrables. Elle n’est pas un résultat d’exécution de tests ou d’installation, et ne vaut pas clôture de la phase P1.

## 2. Plan de tests à produire pendant P1

### 2.1 Niveaux de vérification à distinguer

Le plan P1 devra séparer :

- **Revue documentaire/conception** : traçabilité, cohérence des termes, couverture des six écrans et six commandes, validité des décisions/inconnues.
- **Tests unitaires futurs** : règles de domaine, validation des manifestes, transitions et calculs lorsque le code existe et qu’il est autorisé.
- **Tests de contrat/parité futurs** : même entrée/état/référence entre Web et CLI; cohérence des champs de rapport.
- **Tests d’intégration futurs** : catalogue, stockage local, génération et export, seulement après conception et code approuvés.
- **Scénarios d’acceptation locaux futurs** : état vide, simulation, référence manquante, données invalides, revue et localité.
- **Contrôles hors ligne futurs** : vérifier l’absence de requêtes DNS/HTTP pour l’inférence hors ligne, avec méthode et preuve définies.

Tous les tests produit restent `NOT RUN` dans le présent dossier. L’approbation du plan n’est pas une autorisation d’exécuter les tests.

### 2.2 Matrice des scénarios officiels

Les scénarios proviennent notamment du PDF pp. 15–16. Compléter les colonnes de preuve/oracle au moment de produire le plan de tests P1, puis les réviser avant tout code futur.

| Scénario | Précondition/fixture | Résultat attendu à spécifier | Preuve future | État maintenant |
|---|---|---|---|---|
| État vide | Catalogue/runs vides dans un environnement de test futur, sans données internes | État vide explicite; aucune valeur absente affichée comme zéro; aucun run implicite | Cas d’acceptation + capture/log expurgé selon politique future | À planifier; `NOT RUN` |
| Simulation réussie | Scénario et fixtures synthétiques explicitement approuvés | Mode `SIMULATION`; statut `SIMULÉ`; aucune conclusion de performance ML | Rapport marqué simulation, références/états déterministes | À planifier; `NOT RUN` |
| Référence obligatoire absente | Référence ou version volontairement absente d’une fixture synthétique | Run bloqué ou complétude refusée selon contrat; cause visible; pas de run complet | Résultat de précondition + rapport/JSON validé | À planifier; `NOT RUN` |
| Donnée non conforme | Manifeste/fixture synthétique invalide | Validation et erreur lisibles; aucune poursuite comme si la donnée était valide | Rapport de validation/erreur et test de schéma | À planifier; `NOT RUN` |
| Parité Web/CLI | Même run et mêmes références, lors d’un test futur autorisé | Même contenu métier obligatoire pour rapports du même run | Comparaison de champs et statuts; cible PDF « 0 divergence » | À planifier; `NOT RUN` |
| Revue sans auto-promotion | Version exacte et décision/revue testée sans déploiement réel | Commentaire/décision tracés; aucune promotion ou action automatique | Trace revue et preuve d’absence de transition automatique | À planifier; `NOT RUN` |
| Localité / simulation et inférence hors ligne | Environnement de test identifié et mécanisme de preuve réseau approuvé | Aucun appel réseau requis; pour l’inférence hors ligne, 0 requête DNS/HTTP visée par la cible PDF | Méthode de sortie réseau désactivée/observation approuvée; journal expurgé | À planifier; `NOT RUN` |
| JSON valide | Rapport synthétique conforme au contrat/schema futur | JSON parseable et conforme au schéma choisi; champs obligatoires présents | Validation par schéma + artefact anonymisé | À planifier; `NOT RUN` |
| Complétude des références | Exécutions terminées futures | 100 % des références obligatoires présentes; aucun run complet sans elles | Contrôle automatisable et liste de références | À planifier; `NOT RUN` |
| Déterminisme de simulation | Même version de scénario/fixtures/environnement | 10/10 exécutions successives identiques selon l’oracle défini | Comparaison d’état et structure, avec différences tolérées explicitées | À planifier; `NOT RUN` |

Les cibles « 6/6 écrans », « 100 % des scénarios réussis », « 0 divergence », « 100 % des références », « 10/10 identiques », « 100 % JSON valides » et « 0 requête DNS/HTTP » sont des **cibles prévisionnelles du PDF**, non des mesures ou engagements obtenus. La mesure de performance ML (p. ex. Macro-F1) appartient à l’évaluation/entraînement ultérieurs, ne doit pas être simulée dans P1 et dépend de protocoles/données dûment autorisés.

### 2.3 Éléments à préciser dans le plan P1

Pour chaque cas, inscrire : exigence source/page; niveau de test; données/fixture; préconditions; résultat attendu/oracle; champs/mesures observés; politique de preuve; responsable à désigner; environnement; nettoyage/rétention; décision/autorisation requise; critères de réussite/échec/bloqué. Si un propriétaire, un seuil ou une tolérance manque, marquer `À DÉCIDER` plutôt que de l’inventer.

## 3. Préparation de l’environnement local

### 3.1 Rapport utilisateur disponible

Le rapport `EM_MLOPS_DIAGNOSTIC_20261103_111832.json` a été fourni par l’utilisateur le 3 novembre 2026. Le JSON brut n’est pas copié dans le projet. Les informations suivantes sont rapportées et non vérifiées indépendamment :

| Champ | Valeur dans le rapport | Point à conserver ouvert |
|---|---|---|
| OS | Windows 11 Professionnel; affichage 26H2; build `26300`; 64 bits | Canal de mise à jour exact inconnu. |
| Machine/CPU | HP ProBook 450 G5; Intel Core i5-8250U; 4 cœurs/8 processeurs logiques | Information issue du rapport; état courant non confirmé. |
| RAM | 23,86 GiB total; 3,11 GiB disponibles au moment de la collecte | Lecture instantanée, pas une mesure au repos. |
| Graphique | Intel UHD Graphics 620 | Aucun GPU NVIDIA dédié n’est présumé; le parcours de référence du PDF vise le CPU. |
| Stockage | C: NTFS fixe/local, 237,62 GiB total, 17,5 GiB libres | Aucun volume externe listé; ne pas supposer un espace externe. |
| Python | Lanceur `py`; entrée Python 3.11 et entrée CPython 3.11.15 via uv | Sondes standards indiquées indisponibles; version/architecture exactes non établies pour chaque entrée. |
| Outils | PowerShell 5.1 x64; Git Windows 2.53.0; VS Code 1.143.1 x64 | Présence rapportée; aucun dépôt ou droit n’est démontré. |

Le texte français du rapport apparaît partiellement mal encodé; les sondes Python sont limitées. Le rapport ne prouve pas la résolution d’une pile, la présence d’un disque externe, un dépôt Git, le canal Windows, une autorisation d’installation ou des performances. L’ancien script Windows ne doit pas être relancé.

### 3.2 Décision de version à documenter, non à appliquer

Le mémo technique préparatoire propose CPython 3.14.10 pour certaines versions candidates; le rapport utilisateur liste Python 3.11/3.11.15. Le plan de préparation P1 doit comparer :

- un chemin Python 3.14 avec la famille de versions candidates étudiée (p. ex. NumPy 2.5.4, SciPy 1.18.1);
- un chemin Python 3.11 avec bibliothèques adaptées (la recherche a relevé NumPy 2.4.6 et SciPy 1.17.0 comme candidates), sans prétendre que toute la pile a été résolue;
- les contraintes de support et de patch au moment où une installation serait séparément autorisée.

La spécification doit nommer la version retenue ou déclarer `À DÉCIDER/BLOCKED`; ne pas choisir par disponibilité supposée et ne pas remplacer le Python global. Aucune dépendance n’est installée, aucun environnement virtuel n’est créé et aucune commande n’est exécutée dans ce cycle.

### 3.3 Contenu de la fiche d’environnement P1

La fiche future devra documenter : OS/architecture cible; interpréteur et architecture; mode d’environnement isolé; dépendances candidates et compatibilité documentaire; emplacement du code et des données; budgets d’espace connus/inconnus; CPU/mémoire; besoins hors ligne; étapes de validation après autorisation; sauvegarde/retour arrière; commandes exactes et leur portée si elles sont autorisées. Les différences entre le Linux de l’agent et le Windows utilisateur doivent rester explicites.

## 4. Backlog P1 à préparer

Le backlog futur doit soutenir les livrables officiels P1 et la dépendance à P2. Pour chaque item, préciser :

- intitulé et description limités au PDF;
- source/exigence et page;
- prérequis/dépendances;
- livrable associé (spécification, maquette, backlog ou préparation/test plan);
- critère d’acceptation observable;
- cas de test futur et preuve attendue;
- responsable réel ou `À DÉSIGNER`;
- statut (`OPEN`, `READY`, `BLOCKED`, `DONE` uniquement avec preuve);
- décision ou autorisation nécessaire;
- risque/impact si l’item reste ouvert.

Ordonnancer par dépendances, sans créer des sous-sprints additionnels à Sprint 0-01/02/03 ni attribuer des durées nouvelles. Les tâches code/install/test appartiennent à des phases ultérieures et restent bloquées par l’autorisation distincte.

## 5. Questions ouvertes à porter au backlog P1

À confirmer seulement si elles ne sont pas déjà tranchées par le PDF ou les documents actifs :

- Quelle version Python et quelle architecture seront retenues pour l’environnement local, compte tenu du rapport Windows et des compatibilités candidates?
- Quel chemin d’installation/environnement isolé et quel emplacement de projet/données sont autorisés, et quelle commande exacte pourra être utilisée après accord?
- Quelle capacité disque/RAM devra être disponible au début d’une éventuelle installation ou validation, compte tenu du caractère ponctuel des chiffres rapportés?
- Qui sera propriétaire des tests futurs et qui signera l’acceptation; quels environnements sont permis?
- Quelles fixtures synthétiques et quelles données de test peuvent être employées, sous quel droit/autorisation, sans télécharger de dataset ni de modèle dans le présent cycle?
- Quelle méthode de preuve réseau sera autorisée pour démontrer l’absence de requêtes DNS/HTTP sur un parcours hors ligne?
- Quelles tolérances exactes de déterminisme, de comparaison JSON/Markdown et de ressources CPU seront utilisées si le PDF ne donne que des cibles?
- Quel paquet de preuve permet de clôturer P1 et quelles décisions sont requises avant le dossier Sprint 1; ne pas déduire que Sprint 1 correspond à P2.

Chaque question doit être associée à un effet concret sur une spécification, un test ou une porte. Si elle ne change aucun livrable P1, la garder non bloquante ou l’écarter; ne pas inventer une réponse ni solliciter une autorisation opérationnelle dans ce dossier.

## 6. Configuration externe, rôles et actions interdites

- Aucun service ou compte externe n’est nécessaire à la rédaction du plan de tests, de la fiche environnement ou du backlog.
- Pas d’API, secret, GitHub, CI, DNS, domaine, cloud ou téléchargement; aucune configuration réseau.
- L’agent prépare la matrice et signale les inconnues; il ne lance rien sur le PC utilisateur.
- Le porteur/utilisateur relit le backlog et demande des corrections; le Directeur valide les décisions métier/critères relevant de lui.
- Aucune donnée client/interne; aucune lecture/hash/parsing d’artefact R5 non-Markdown.

## 7. Critères d’acceptation de Sprint 0-03

Les critères cochés sont documentaires; Sprint 0 a été validé par l’utilisateur le 3 novembre 2026. Les tests planifiés restent `NOT RUN` et P1 n’est pas déclarée exécutée.

- [x] Les scénarios officiels des pp. 15–16 sont tous couverts dans le plan futur avec précondition, oracle, preuve et statut `NOT RUN`.
- [x] Les cibles numériques du PDF sont correctement étiquetées comme prévisionnelles; aucun résultat de test n’est inventé.
- [x] Les états `AUCUNE DONNÉE` et `ZÉRO OBSERVÉ` restent distincts; une mesure manquante n’est pas convertie en zéro.
- [x] Le rapport Windows est résumé comme information rapportée avec ses limites; le JSON brut n’est pas recopié.
- [x] Les incompatibilités candidates Python 3.11/3.14 et l’absence de résolution complète sont explicites.
- [x] Le plan ne requiert aucune installation/test produit dans le cycle courant; l’ancien script PowerShell n’est pas relancé.
- [x] Le backlog futur est traçable aux exigences P1 et aux critères; les owners, choix et estimations manquants restent `À DÉCIDER`.
- [x] La porte de sortie demande la revue/approbation du Sprint 0 et arrête la préparation avant Sprint 1.

## 8. Porte de sortie et transfert

### Sortie permise

- `READY_FOR_USER_REVIEW` : plan de tests, préparation locale et structure du backlog sont documentés; aucune exécution produit.
- `BLOCKED` : critère de conception ou décision essentielle manquante; préciser l’item et l’impact.
- `REWORK` : l’utilisateur demande une correction du dossier avant Sprint 1.

### Feu vert documentaire — historique et état courant

Sprint 0–6 sont `VALIDATED_BY_USER` comme documentation; l’utilisateur a autorisé Sprint 7 documentaire seulement, prêt pour revue (`READY_FOR_USER_REVIEW`) et hors P1–P6; cela ne crée pas P7. P1–P6 produit ne sont pas attestées, P5 reste bloquée par P4 et P6 par P5. Aucune validation documentaire n’autorise une action produit. Après revue de Sprint 7, attendre les corrections ou instructions avant tout autre sprint documentaire.

## 9. Prompt autonome du sous-sprint 0-03 (trace du cycle Sprint 0)

> **Statut :** l’instruction de remise ci-dessous décrit le cycle Sprint 0, validé par l’utilisateur le 3 novembre 2026. Sprint 1 a ensuite été validé comme documentation et seul Sprint 2 documentaire a reçu un feu vert; l’instruction d’arrêt ci-dessous est historique. Les interdictions d’implémentation restent en vigueur.
>
> Complète uniquement la documentation de Sprint 0-03 pour EM MLOps Deploy, à partir du PDF officiel v3.0 et des livrables validés de Sprint 0-01/0-02. Produis la matrice de tests futurs, la fiche de préparation locale et la structure du backlog P1. Préserve les cibles du PDF comme cibles non mesurées; chaque scénario doit inclure source, précondition, oracle, preuve et statut. Utilise le rapport PC comme donnée rapportée seulement; ne copie pas son JSON brut et ne relance pas l’ancien script PowerShell. Ne crée/installe/lance aucun produit, package, compte, service, modèle ou dataset. Respecte `RAW_CODE_ONLY` et ne touche pas aux artefacts R5 non-Markdown. Mets les inconnues et les besoins d’autorisation en évidence. Présente le résultat, demande l’approbation du paquet Sprint 0 et arrête-toi avant Sprint 1.
