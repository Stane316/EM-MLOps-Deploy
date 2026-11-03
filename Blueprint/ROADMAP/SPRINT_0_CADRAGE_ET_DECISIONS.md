# Sprint 0 — Cadrage, besoin et portes de décision

**Projet :** EM MLOps Deploy  
**Version du document :** 0.1 — rédaction préparatoire  
**Date :** 28 octobre 2026  
**Statut :** à présenter au Directeur; non approuvé, non démarré  
**Référence :** roadmap générale S0–S7, tranche S0 « besoin et périmètre »  
**Effort planifié conservé :** 8–12 h, environ 1–2 semaines à 6–10 h/semaine, hors attente de décision. Aucun coût monétaire du temps du stagiaire n’est calculé.

> **Portée stricte.** Ce dossier développe le cadrage documentaire de S0 et ses sous-sprints S0.1–S0.5. Il ne lance aucun sprint produit et n’autorise ni code produit, test produit, installation, accès interne, compte, service, achat, transfert de données, publication ou déploiement. Les sous-sprints décrivent la rédaction, la revue et les décisions qui restent à obtenir.

## 1. But de S0

S0 doit transformer le sujet général « EM MLOps Deploy » en un **périmètre de travail compréhensible, limité et décidé par le Directeur** avant que S1 compare les versions, la machine, les options de stack, l’hébergement et les coûts. S0 doit faire apparaître les inconnues plutôt que les combler.

S0 ne sélectionne pas une architecture ou un fournisseur. Il ne confirme pas que la donnée, le poste, le modèle, un budget ou un environnement sont disponibles ou autorisés. Une réponse de l’utilisateur dans cette conversation ne remplace pas l’approbation formelle du Directeur lorsqu’elle est requise.

### Résultat visé

À l’issue de S0, on doit disposer soit :

1. d’une décision écrite du Directeur sur le besoin, la valeur, le périmètre, les exclusions, les exigences candidates prioritaires et les contraintes d’entrée de S1; soit
2. d’un statut explicite `BLOCKED`, `REWORK`, `DEFERRED` ou `NO-GO`, avec les questions manquantes et les éléments qui empêchent la suite.

**L’absence de réponse n’est jamais un accord tacite.** Elle ne donne pas un GO à S1, au traitement de données, au code ou aux tests.

## 2. Règles de gouvernance et limites obligatoires

### 2.1 Les deux rôles du projet

| Rôle | Mandat dans S0 | Ce qui n’est pas délégué |
|---|---|---|
| **Directeur d’EM Consulting Bénin** | Bénéficiaire de la solution; référent métier et technique/ML; décide du besoin, du périmètre, des données, des autorisations, des critères, des coûts et de la suite. Répond aux questions et signe les décisions/recettes qui lui appartiennent. | Aucune décision n’est prise à sa place par la rédaction, un score, un fournisseur ou le stagiaire. |
| **Stagiaire / porteur** | Prépare le dossier, les options, les questions, la matrice de disposition R15 et les preuves documentaires; exécute uniquement le travail autorisé par le Directeur. | Ne s’auto-autorise pas, ne décide pas de la finalité ou des droits des données, ne valide pas ses propres résultats et ne signe pas à la place du Directeur. |

Aucun autre rôle interne de projet n’est créé dans cette roadmap. Si une obligation impose une consultation ou une intervention externe, le Directeur en décide séparément; cette éventualité ne constitue pas un troisième rôle dans l’équipe projet. Les fournisseurs éventuellement étudiés en S1 ne sont pas des rôles de gouvernance.

### 2.2 Contraintes de preuve et de données

- `R5` reste strictement `RAW_CODE_ONLY`; la valeur cible `result=-1/1` demeure opaque. Aucun nom de classe (« phishing/légitime ») ou claim métier ne doit être inféré.
- Ne pas ouvrir, lire, hasher ou parser les artefacts R5 non-Markdown. Cette interdiction s’applique aussi à la préparation de S0.
- Aucun test produit R14 n’est documenté comme exécuté. Les fixtures ou simulations peuvent démontrer un workflow ou des états; elles ne prouvent pas la performance ML réelle.
- Les 25 lignes de R15 sont des exigences candidates; les recommandations, rangs et scores R16 sont des avis d’analyse, pas des décisions.
- La décision R5 antérieure ne vaut pas permission pour un nouvel usage, une nouvelle destination ou un fournisseur. C1 demeure conditionnel. C0 demeure un repli synthétique, uniquement si le Directeur en autorise expressément l’usage comme fixture.
- Le script amont d’évaluation d’un modèle ouvert, signalé par l’utilisateur, n’a pas été vérifié : chemin, version, provenance, licence et résultats restent inconnus. **Ne pas l’exécuter en S0.** Avant tout réemploi ultérieur, en faire un inventaire documentaire et obtenir une autorisation distincte.
- Aucune information de coût public n’est un devis ou un TCO. `UNKNOWN` n’équivaut pas à zéro.

### 2.3 Poste HP et capacité

Le poste communiqué est un HP ProBook 450 G5, avec Intel Core i5-8250U et environ 24 Go de RAM, selon les informations déjà rapportées. S0 peut demander au Directeur si l’affectation d’un poste local est envisageable; la vérification du CPU exact, du système, du stockage libre, de la disponibilité et de l’autorisation d’usage appartient à une étape ultérieure, sur mandat approprié. Aucune inspection de machine n’est faite ici. **Aucun GPU NVIDIA n’est présumé.**

## 3. Entrées de travail et sources à garder distinctes

| Entrée documentaire | Usage dans S0 | Limite |
|---|---|---|
| `Blueprint/CAHIER_DES_CHARGES_EM_MLOPS_DEPLOY.docx` — version 1.1 | Source de cadrage et de questions à soumettre au Directeur. | Sa révision documentaire n’est pas une approbation du produit, du budget ou de la stack. S0 ne le modifie pas. |
| `Blueprint/ROADMAPS_ET_AUDIT/ROADMAP_EM_MLOPS_DEPLOY.md` | Source de la séquence S0–S7, des charges et des portes. | Planification conditionnelle; aucun sprint lancé. |
| `Blueprint/10_SYNTHESE_ET_TRACABILITE/R15_EXIGENCES_CONSOLIDEES.md` et `R15_MATRICE_TRACABILITE.md` | Disposition une par une des 25 exigences candidates. | Aucune exigence n’est adoptée avant une décision explicite du Directeur. |
| `Blueprint/11_CAHIER_DES_CHARGES/R16_DECISIONS_ET_PORTES.md` et `R16_ARCHITECTURE_BACKEND.md` | Recommandations, options et questions de décision à soumettre. | Les scores/architectures demeurent analytiques, non empiriques et non approuvés. |
| `Blueprint/03_EXIGENCES_ET_DECISIONS/REGISTRE_QUESTIONS_OUVERTES.md` | Références Q-072 à Q-075 pour les décisions de baseline et de recommandation. | Les questions restent ouvertes jusqu’à réponse datée du Directeur. |
| `Blueprint/02_RECHERCHE_ET_SOURCES/R4_MATRICE_OPTIONS_MLOPS.md`, `R4_ETAT_DE_L_ART_MLOPS.md`, `Blueprint/05_ML_TRACKING_ET_ARTEFACTS/R6_COMPARAISON_OUTILS_TRACKING.md` | Comparatifs à reprendre ultérieurement lors de S1. | Aucune installation, adoption ou commande n’en découle. |
| `Blueprint/08_INFRASTRUCTURE_ET_COUTS/R11_REGISTRE_PRIX_ET_RESPONSABILITES.md` | Références de prix à revalider en S1 si une option devient pertinente. | Prix publics partiels, datés et non contractuels. |

Ces sources restent conservées à leur emplacement; le présent dossier les référence sans les fusionner ni les modifier.

## 4. Carte générale de S0

| Élément | Définition de travail — à faire valider |
|---|---|
| **Objectif** | Obtenir du Directeur une définition du besoin, du bénéficiaire, de la valeur, du périmètre et des conditions nécessaires à l’étude S1. |
| **Hypothèse de travail** | Une tranche verticale local-first/CLI/rapport peut être comparée en S1; elle n’est ni une option approuvée ni la seule solution possible. |
| **Bénéficiaire** | Le Directeur. Le stagiaire est le porteur technique travaillant sous sa direction. Aucun utilisateur tiers n’est présumé. |
| **Questions à fermer ou déclarer ouvertes** | Besoin et résultat attendu; scénario d’usage; exigences R15 retenues/modifiées/différées/rejetées; limites de données; besoin d’interface, de persistance, d’hébergement et de reprise; budget plafond; disponibilité et preuves attendues. |
| **Hors S0** | Choix final de stack/fournisseur/région/GPU; accès ou inventaire technique du poste; manipulation de données; récupération ou évaluation d’un modèle; code, installation, tests produit, scan, transfert, achat et déploiement. Ces questions alimentent S1 ou une décision/autorisation distincte. |
| **Charge** | 8–12 h de travail documentaire. À 6–10 h/semaine, environ 1–2 semaines d’effort, hors délai de réponse du Directeur. |
| **Coût direct prévu** | Aucun service, abonnement, achat ou frais logiciel n’est prévu pour la rédaction locale de S0. Le coût global n’est pas réputé nul : l’énergie, l’équipement, le temps de travail, le support, le conseil éventuel et les frais futurs ne sont pas chiffrés. Aucun coût monétaire du stagiaire n’est calculé. |
| **Sortie vers S1** | Une décision du Directeur permet seulement de comparer les options documentaires de stack, versions, machine et coûts. Elle n’autorise pas l’installation, un test produit ou un achat. |

## 5. Découpage en sous-sprints

Les sous-sprints s’exécutent dans l’ordre. Le stagiaire peut préparer les fiches, mais les décisions sont réservées au Directeur. Les estimations totalisent exactement l’enveloppe de S0 : **8–12 h**.

| Sous-sprint | Sujet | Effort stagiaire | Dépend de | Livrable / porte |
|---|---|---:|---|---|
| **S0.1** | Besoin, valeur et usage attendu | 1,5–2 h | Démarrage documentaire | Énoncé de problème et réponse du Directeur, ou statut `UNKNOWN/BLOCKED`. |
| **S0.2** | Périmètre, bénéficiaire, parcours et exclusions | 1,5–2,5 h | S0.1 | Carte de périmètre versionnée, avec inclusions/exclusions décidées ou ouvertes. |
| **S0.3** | Disposition des exigences candidates R15 et arbitrages R16 | 2–3 h | S0.1–S0.2 | Matrice de décision par ID; aucune priorité/score n’est approuvé par inférence. |
| **S0.4** | Portes données, scénario C1/C0 et modèle | 1,5–2,5 h | S0.2–S0.3 | Fiche de contraintes/permissions et choix explicite, blocage ou question ouverte; aucune donnée traitée. |
| **S0.5** | Questionnaire, registre de décision et passage conditionnel vers S1 | 1,5–2 h | S0.1–S0.4 | Réponses consolidées, réserves, état de sortie et demandes précises pour S1. |
| **Total** |  | **8–12 h** |  | **1–2 semaines d’effort indicatives; attentes exclues.** |

## 6. Sous-sprints détaillés

### S0.1 — Besoin, valeur et usage attendu

**But.** Écrire le problème que la solution doit aider à traiter, sans présumer qu’un processus interne précis existe ou qu’il fonctionne mal.

**Travail documentaire du stagiaire**
1. Résumer le brief et le cahier des charges en une formulation neutre du besoin.
2. Séparer faits déjà cités, décisions de cadrage antérieures, hypothèses et inconnues.
3. Préparer les questions : quelle tâche le Directeur veut-il accomplir; quelle décision ou sortie attend-il; quel résultat actuel sert de comparaison; que signifie la valeur pour lui; quelle conséquence aurait une erreur?
4. Éviter de transformer une métrique de modèle, une UI, un endpoint ou une plateforme en besoin présumé.

**Questions adressées au Directeur**
- Quel problème concret souhaitez-vous résoudre en premier?
- Quelle tâche faites-vous aujourd’hui, ou quel résultat voulez-vous obtenir?
- Quelle sortie vous serait utile : rapport, comparaison de versions, contrôle du workflow ou autre?
- Comment jugerez-vous qu’une amélioration existe? Existe-t-il une baseline observée, ou doit-elle rester `UNKNOWN`?
- Quelles conséquences d’une fausse alerte, d’un faux négatif, d’une absence de résultat ou d’un résultat tardif doivent être prises en compte?

**Livrable.** Une fiche d’une page : `problème`, `bénéficiaire`, `usage`, `sortie attendue`, `valeur`, `baseline/méthode de mesure`, `risques d’erreur`, `hypothèses`, `inconnues`, `décision/date du Directeur`.

**Contrôle documentaire avant sortie.** Chaque phrase est classée comme fait, proposition, réponse du Directeur ou inconnue. Aucun seuil n’est inventé; aucune économie, performance ou valeur métier n’est revendiquée sans mesure.

**Critère de sortie.** Le Directeur confirme, corrige, reporte ou refuse l’énoncé du besoin. Sans réponse, statut `S0.1_DECISION_PENDING`; le stagiaire ne déduit pas un besoin métier à sa place.

**Effort.** 1,5–2 h. **Coût direct prévu :** aucun service/achat; temps du stagiaire non monétisé.

### S0.2 — Périmètre, bénéficiaire, parcours et exclusions

**But.** Définir la première tranche que S1 devra comparer, les conditions de réussite et ce qui ne sera pas traité.

**Travail documentaire du stagiaire**
1. Décrire un seul parcours candidat de bout en bout, sans le présenter comme adopté : cadrer → autoriser → préparer → exécuter éventuellement → évaluer → revoir → arrêter.
2. Identifier le Directeur comme bénéficiaire et décideur; préciser que le stagiaire prépare et réalise uniquement sous son mandat.
3. Proposer les options d’interface à arbitrer : CLI/rapport local, UI locale, Web ou API; aucune interface n’est choisie au stade S0.
4. Lister les exclusions par défaut : multi-utilisateurs/clients, multi-tenant, décisions cyber automatiques, endpoint public, service continu, intégration SIEM, GPU, Kubernetes, données client/internes et cloud non autorisé.
5. Séparer les critères de structure du workflow des critères de qualité ML. Un rapport complet ne démontre pas la qualité du modèle; une simulation ne démontre pas une performance réelle.

**Questions adressées au Directeur**
- Quel acte précis devez-vous pouvoir accomplir à la fin de la première tranche?
- Le traitement doit-il être batch/local, ou une interaction Web/API est-elle réellement nécessaire? Pour quel parcours?
- Quelles fonctions doivent être exclues de la première démonstration?
- Quelles conditions rendent une démonstration acceptable ou non acceptable?
- Une expérience synthétique C0 est-elle autorisée pour valider seulement le workflow, ou faut-il rester au cadrage documentaire?

**Livrable.** Carte `IN_SCOPE / OUT_OF_SCOPE / CONDITIONAL / UNKNOWN`, diagramme textuel du parcours, critères de sortie candidats et décision du Directeur. La formulation « recommandation local-first/CLI » doit rester visiblement `PROPOSÉE — NON APPROUVÉE` tant qu’aucune décision n’est enregistrée.

**Critère de sortie.** Le Directeur confirme une portée limitée ou demande un remaniement. Toute API, UI, donnée réelle, transfert ou exécution qui n’est pas couverte reste exclue.

**Effort.** 1,5–2,5 h. **Coût direct prévu :** aucun; aucune réalisation technique.

### S0.3 — Disposition des exigences candidates R15 et arbitrages R16

**But.** Obtenir une disposition lisible de chacune des 25 exigences candidates; ne pas convertir R15 ou les scores R16 en baseline par défaut.

**Travail documentaire du stagiaire**
1. Reporter dans l’annexe A les IDs et thèmes de R15, sans réécrire la matrice source.
2. Préparer pour chaque ID les cases `retenir dans le périmètre`, `modifier`, `différer`, `rejeter` ou `laisser ouvert`, ainsi qu’un motif et un critère de vérification.
3. Demander une disposition séparée de Q-072/Q-073 (autorité et priorités), Q-074 (décision formelle sur le dossier et la suite) et Q-075 (disposition de la recommandation MVP, options et critères R16).
4. Rappeler que les scores R16 sont des jugements analytiques, pas des mesures, votes ou approbations.

**Décision réservée au Directeur.** Il statue sur les exigences, les priorités, les compromis, les réserves et la suite. Le stagiaire n’attribue pas d’approbateur supplémentaire et n’inscrit pas une exigence comme approuvée faute de réponse.

**Livrable.** Annexe A renseignée ou explicitement en attente; journal de décision local; liste des exigences qui restent `CANDIDATE`, `OPEN` ou `DEFERRED`. Les mises à jour des registres gouvernés ne sont pas faites dans ce sprint sans demande/autorisation distincte.

**Critère de sortie.** Chaque ligne a une décision attribuée au Directeur, ou reste explicitement `OPEN — pas de décision reçue`. Une réponse partielle n’autorise que le périmètre exact qu’elle couvre.

**Effort.** 2–3 h. **Coût direct prévu :** aucun; aucun coût de temps du stagiaire calculé.

#### Annexe A — Formulaire de disposition R15 (à remplir par le Directeur)

Pour chaque ligne, cocher **une** décision et indiquer date, motif, version examinée et, si pertinent, critère d’acceptation. `Retenir` signifie seulement intégrer la proposition à la baseline de cadrage du Directeur; cela n’autorise pas à lui seul un test, une donnée, une installation ou une mise en œuvre.

| ID R15 | Thème résumé | Décision du Directeur : retenir / modifier / différer / rejeter / ouvert | Motif, modification ou critère; date |
|---|---|---|---|
| R15-REQ-001 | Traçabilité et gestion de la baseline des exigences | ☐ Retenir ☐ Modifier ☐ Différer ☐ Rejeter ☐ Ouvert |  |
| R15-REQ-002 | Besoin, bénéficiaire, valeur et méthode de mesure | ☐ Retenir ☐ Modifier ☐ Différer ☐ Rejeter ☐ Ouvert |  |
| R15-REQ-003 | Provenance, droits, finalité et autorisation des données | ☐ Retenir ☐ Modifier ☐ Différer ☐ Rejeter ☐ Ouvert |  |
| R15-REQ-004 | Portée C1/C0, mapping et codes de cible opaques | ☐ Retenir ☐ Modifier ☐ Différer ☐ Rejeter ☐ Ouvert |  |
| R15-REQ-005 | Protocole d’évaluation, séparation et validité des mesures | ☐ Retenir ☐ Modifier ☐ Différer ☐ Rejeter ☐ Ouvert |  |
| R15-REQ-006 | Métriques, seuils, baseline et coûts d’erreur | ☐ Retenir ☐ Modifier ☐ Différer ☐ Rejeter ☐ Ouvert |  |
| R15-REQ-007 | Lien entre données, code, run, évaluation, artefact et décision | ☐ Retenir ☐ Modifier ☐ Différer ☐ Rejeter ☐ Ouvert |  |
| R15-REQ-008 | Versions exactes et reproductibilité conditionnelle | ☐ Retenir ☐ Modifier ☐ Différer ☐ Rejeter ☐ Ouvert |  |
| R15-REQ-009 | Autorité humaine pour les transitions et décisions | ☐ Retenir ☐ Modifier ☐ Différer ☐ Rejeter ☐ Ouvert |  |
| R15-REQ-010 | Séparation documentaire/simulation/réel/production | ☐ Retenir ☐ Modifier ☐ Différer ☐ Rejeter ☐ Ouvert |  |
| R15-REQ-011 | Contrat d’API uniquement si un besoin est confirmé | ☐ Retenir ☐ Modifier ☐ Différer ☐ Rejeter ☐ Ouvert |  |
| R15-REQ-012 | Identité, permissions et refus d’accès | ☐ Retenir ☐ Modifier ☐ Différer ☐ Rejeter ☐ Ouvert |  |
| R15-REQ-013 | Sémantique des états et distinction absence / zéro / erreur | ☐ Retenir ☐ Modifier ☐ Différer ☐ Rejeter ☐ Ouvert |  |
| R15-REQ-014 | Mandat explicite avant tests de sécurité | ☐ Retenir ☐ Modifier ☐ Différer ☐ Rejeter ☐ Ouvert |  |
| R15-REQ-015 | Inventaire de composants/licences/avis si une stack est retenue | ☐ Retenir ☐ Modifier ☐ Différer ☐ Rejeter ☐ Ouvert |  |
| R15-REQ-016 | Santé, arrêt, rollback et exploitation si un service existe | ☐ Retenir ☐ Modifier ☐ Différer ☐ Rejeter ☐ Ouvert |  |
| R15-REQ-017 | Sauvegarde, restauration, rétention et objectifs associés | ☐ Retenir ☐ Modifier ☐ Différer ☐ Rejeter ☐ Ouvert |  |
| R15-REQ-018 | Accessibilité conditionnelle à une interface approuvée | ☐ Retenir ☐ Modifier ☐ Différer ☐ Rejeter ☐ Ouvert |  |
| R15-REQ-019 | Parcours et tâches validés avec le Directeur | ☐ Retenir ☐ Modifier ☐ Différer ☐ Rejeter ☐ Ouvert |  |
| R15-REQ-020 | Gestion et conservation des preuves | ☐ Retenir ☐ Modifier ☐ Différer ☐ Rejeter ☐ Ouvert |  |
| R15-REQ-021 | Critères de recette et acceptation formelle | ☐ Retenir ☐ Modifier ☐ Différer ☐ Rejeter ☐ Ouvert |  |
| R15-REQ-022 | Budget, infrastructure, région, offre et coût total | ☐ Retenir ☐ Modifier ☐ Différer ☐ Rejeter ☐ Ouvert |  |
| R15-REQ-023 | Revalidation datée des sources qui changent | ☐ Retenir ☐ Modifier ☐ Différer ☐ Rejeter ☐ Ouvert |  |
| R15-REQ-024 | Historique et contrôle des changements de baseline | ☐ Retenir ☐ Modifier ☐ Différer ☐ Rejeter ☐ Ouvert |  |
| R15-REQ-025 | Garde-fous de périmètre et nouvelles autorisations | ☐ Retenir ☐ Modifier ☐ Différer ☐ Rejeter ☐ Ouvert |  |

### S0.4 — Portes données, scénario C1/C0 et modèle

**But.** Déterminer ce que le Directeur autorise ou refuse pour la planification future, sans charger, analyser ou transférer des données et sans lancer un modèle.

**Travail documentaire du stagiaire**
1. Distinguer le candidat C1 (UCI Phishing Websites) des fixtures C0 synthétiques et des autres données, qui restent hors périmètre.
2. Pour C1, demander au Directeur de confirmer le fichier exact, source/provenance, droits/licence, finalité, nouvel usage, mapping primaire, transformation, destination, durée et preuve acceptable. Si un champ essentiel est inconnu, inscrire `BLOCKED/UNKNOWN`.
3. Demander si C0 est autorisé uniquement pour illustrer les transitions et rapports, sans dériver de données réelles. Le rapport d’une simulation doit être étiqueté comme synthétique.
4. Recueillir le choix de principe du Directeur sur l’objectif ML et les familles de modèles possibles, sans sélectionner de modèle ni déclarer de résultat.
5. Inscrire le script d’évaluation amont à l’inventaire documentaire préalable à tout réemploi : emplacement déclaré, version/commit, provenance, licence, modèle concerné, données autorisées et résultats/limitations déjà fournis. Le script n’est ni exécuté ni accepté comme preuve de performance par S0.

**Questions adressées au Directeur**
- C1 est-il seulement un candidat documentaire, ou autorisez-vous expressément un nouvel usage du fichier exact? Si oui, quelles permissions, finalité et limites?
- Le mapping primaire de `result=-1/1` est-il disponible et autorisé? Sinon, confirmez que les valeurs restent brutes et qu’aucun score métier ne sera présenté.
- C0 est-il autorisé pour des fixtures synthétiques, et quelle mention doit indiquer qu’elles ne démontrent pas la performance ML?
- Le transfert vers un GPU/service/hébergeur est-il interdit par défaut, ou souhaitez-vous qu’une option de transfert précis soit étudiée en S1 sans l’exécuter?
- Le modèle visé doit-il être un baseline classique local, un modèle ouvert récupéré, un service hébergé, ou aucun modèle tant que des preuves ne sont pas réunies?

**Livrable.** Fiche de décision de données et modèle avec état par option : `CANDIDATE`, `AUTHORIZED_FOR_DOCUMENTATION_ONLY`, `BLOCKED`, `AUTHORIZED_FOR_A_SPECIFIC_FUTURE_USE` ou `REJECTED`; fichier/usage/version/destination/durée doivent être explicites si une autorisation future est envisagée.

**Critère de sortie.** Aucun nouveau traitement ni transfert ne commence. Si le Directeur ne répond pas, C1 reste bloqué pour tout nouvel usage; C0 reste non exécuté/non autorisé jusqu’à décision.

**Effort.** 1,5–2,5 h. **Coût direct prévu :** aucun téléchargement, modèle, GPU ou service; coûts futurs `UNKNOWN`.

### S0.5 — Questionnaire, registre de décision et passage conditionnel vers S1

**But.** Consolider les réponses du Directeur et fournir à S1 des contraintes suffisamment précises pour comparer les options sans les choisir à sa place.

**Travail documentaire du stagiaire**
1. Envoyer/présenter le questionnaire ci-dessous au Directeur, sans demander de secrets ou de données brutes.
2. Reporter chaque réponse, date, version examinée, justification et réserve dans le journal local de S0.
3. Marquer les réponses comme `DÉCIDÉ`, `À CONFIRMER`, `INCONNU`, `NON APPLICABLE` ou `REFUSÉ`; ne jamais remplacer un état par zéro ou une valeur par défaut.
4. Préparer un paquet d’entrée S1 : contraintes d’interface, stockage, localisation, calcul, budget, données, mode de récupération et preuves requises.
5. Recommander une sortie uniquement : `READY_FOR_S1_DOCUMENTARY_COMPARISON`, `BLOCKED`, `REWORK`, `DEFERRED` ou `NO-GO`.

**Critère de sortie.** S1 peut commencer comme **comparaison documentaire** uniquement si le Directeur autorise explicitement la suite et si son périmètre est clair. Cette sortie n’autorise pas l’installation, l’accès à la machine, un achat, un compte, un transfert ou un test. Si ces réponses manquent, S0 demeure `DECISION_PENDING`.

**Effort.** 1,5–2 h. **Coût direct prévu :** aucun service/achat; aucun taux horaire du stagiaire appliqué.

## 7. Questionnaire d’arbitrage S0 — adressé au Directeur

Les réponses peuvent être `À préciser` ou `Inconnu`. Les options proposées ci-dessous servent à préparer S1; aucune option n’est sélectionnée par défaut.

| ID | Question du Directeur | Options et limites à considérer | Réponse / décision / date |
|---|---|---|---|
| Q0.1 — usage | Quel usage doit être prioritaire et quelle décision la solution doit-elle aider à prendre? | Cadrage/rapport; évaluation batch tabulaire; comparaison multi-runs; suivi de versions; autre; aucun besoin confirmé. |  |
| Q0.2 — valeur | Quel bénéfice observer, comment le mesurer et quelle baseline existe? | Baseline documentée; baseline à établir; aucun seuil encore; l’absence d’une mesure reste `UNKNOWN`. |  |
| Q0.3 — périmètre | Quel parcours minimum inclure et quelles fonctions exclure? | Un seul workflow; pas d’endpoint public; pas de production; préciser toute exception sans la traiter comme autorisation opérationnelle. |  |
| Q0.4 — interface | Quelle modalité est nécessaire à vos tâches? | CLI + rapport local; UI locale; Django/Web; API privée; aucune interface décidée. Web/API ajoutent identité, réseau, support et coût à comparer. |  |
| Q0.5 — données | Quelles données sont admissibles, pour quelle finalité et selon quelles limites? | C0 synthétique; C1 local après preuve/autorisation distincte; données internes/client : hors scope sans nouveau cadrage. `result=-1/1` reste opaque. |  |
| Q0.6 — base/persistance | Quel besoin réel de persistance, concurrence ou partage faut-il satisfaire? | JSON; SQLite fichier local; PostgreSQL (moteur DB); Supabase (plateforme managée autour de Postgres); Render (hébergement et service Postgres distinct). Ces couches ne sont pas équivalentes. |  |
| Q0.7 — région/hébergement | Faut-il héberger quoi que ce soit; quelle localisation est acceptable? | Aucun hébergement; local; région physique confirmée au Bénin; Lagos; Europe seulement après décision sur transfert/résidence et contrat. Aucun fournisseur n’est choisi. |  |
| Q0.8 — CPU/GPU/machine | Le poste HP peut-il être affecté et autorisé? Une charge GPU est-elle réellement anticipée? | HP ProBook 450 G5, i5-8250U et ~24 Go RAM rapportés, à confirmer; CPU-first; aucune NVIDIA présumée. GPU seulement si un benchmark futur et autorisé le justifie. |  |
| Q0.9 — modèle/source | Quelle famille ou méthode d’obtention doit être comparée en S1? | LogisticRegression scikit-learn; RandomForest comparatif; modèle à poids ouverts depuis source canonique; API/modèle hébergé; aucun modèle. Licence du code, poids et données séparée. |  |
| Q0.10 — sauvegarde/reprise | Quel niveau de sauvegarde et de restauration est nécessaire? | Pas de service distant; copie locale contrôlée; backup fournisseur; RPO/RTO à définir. Un test de restauration ultérieur exigerait autorisation distincte. |  |
| Q0.11 — budget | Quel plafond ponctuel et récurrent, devise et périmètre fiscal? | Plafond mensuel : ___ XOF/USD/EUR; ponctuel : ___; HT/TTC/à confirmer. Les prix publics ne sont pas des devis/TCO; TVA, change et frais doivent être vérifiés. |  |
| Q0.12 — disponibilité/preuves | Quelle disponibilité de machine et quelles preuves faut-il obtenir avant S1? | Confirmation par le Directeur du CPU exact (i5-8250U rapporté), OS, RAM, espace libre, affectation et autorisation; devis écrit avec région physique; limites/backup/contrat; source/version/licence du modèle si retenu. |  |
| Q0.13 — transfert | Un fichier pourrait-il un jour quitter l’environnement local? | Refus par défaut; ou demande séparée indiquant fichier exact, destination/région, finalité, chiffrement, durée, accès, contrat et permission. Une réponse ne transfère rien à elle seule. |  |

### Règle de passage questionnaire → S1

S1 peut comparer des options même si le Directeur ne choisit pas encore un fournisseur ou une version, mais doit alors marquer ces choix `NON DÉCIDÉS` et conserver les comparaisons comme propositions. Il ne peut ni inspecter le poste, ni installer, télécharger, créer un compte, commander, transmettre des données ou lancer un test sans autorisation spécifique.

## 8. Journal local de décision S0

Les identifiants ci-dessous sont des repères **locaux au présent dossier**, pas des `DEC-*`, des exigences ou des enregistrements dans les registres gouvernés.

| Repère S0 local | Sujet | Décision à consigner | État |
|---|---|---|---|
| S0-DEC-01 | Besoin, valeur et baseline | Texte/version examinés; décision, motif, critère de mesure et inconnues. | `OPEN` |
| S0-DEC-02 | Périmètre et parcours | Inclus, exclus, mode, interface et bénéficiaire. | `OPEN` |
| S0-DEC-03 | Disposition R15 | Une disposition par ID (annexe A), motif et date. | `OPEN` |
| S0-DEC-04 | Données/modèle | C1/C0, droits, finalité, mapping, format, transfert éventuel et réserves. | `OPEN` |
| S0-DEC-05 | Contraintes de S1 | Besoin d’interface, DB/persistance, région, CPU/GPU, backup, budget et preuves. | `OPEN` |
| S0-DEC-06 | GO documentaire vers S1 | `READY_FOR_S1_DOCUMENTARY_COMPARISON`, `BLOCKED`, `REWORK`, `DEFERRED` ou `NO-GO`; portée exacte. | `OPEN` |

**Modèle de réponse du Directeur**

```text
Projet / document examiné : EM MLOps Deploy — Sprint 0, version 0.1
Date de revue : ____________________
Directeur / autorité de décision : ____________________
Décision sur S0 :  □ accord de cadrage  □ corrections  □ différé  □ refus
Décision sur S1 documentaire :  □ autorisée dans le périmètre ci-dessous  □ non autorisée
Périmètre et réserves : _______________________________________________
Réponses questionnaire : _____________________________________________
Disposition R15 jointe / annexe A remplie :  □ oui  □ non
Q-074 / Q-075 :  □ répondues séparément  □ restent ouvertes
Aucune permission d’installation, test produit, transfert, achat ou déploiement n’est accordée par cette réponse, sauf mandat séparé ci-joint : ____________________
Signature / référence de confirmation : _______________________________
```

## 9. Vérifications documentaires et critères d’acceptation de S0

Ces vérifications portent uniquement sur le dossier S0; elles ne sont pas des tests produit et n’utilisent pas les artefacts R5 non-Markdown.

| Contrôle documentaire à réaliser avant la clôture | Résultat attendu |
|---|---|
| Les réponses du Directeur sont attribuées à une version et une date. | Pas de décision imputée par inférence; absence de réponse = `OPEN`. |
| Le bénéficiaire et le décideur sont identifiés comme le Directeur; le stagiaire est porteur sous direction. | Aucun rôle projet générique, owner ou troisième acteur n’est créé. |
| Chaque exigence R15-REQ-001 à -025 a une disposition ou un état `OPEN` clairement maintenu. | Aucune exigence candidate n’est présentée comme approuvée par défaut. |
| Le besoin, le périmètre et les critères sont cohérents entre eux. | Une simulation n’est jamais assimilée à une performance ML; un seuil inconnu reste inconnu. |
| Les portes données, finalité, mapping, destination et rétention sont explicites. | C1 sans permission/fichier/mapping confirmé reste `BLOCKED`; `-1/1` reste brut et opaque. |
| Les choix stack/fournisseur/GPU/budget sont distingués des questions à comparer. | Aucun fournisseur, région, GPU, DB ou version n’est sélectionné dans S0. |
| L’effort S0 reste de 8–12 h et aucun coût monétaire du stagiaire n’apparaît. | Les coûts directs non chiffrés sont `UNKNOWN`, et non réputés gratuits. |
| Les actions hors mandat sont exclues. | Aucun code, test produit, installation, compte, achat, transfert, accès ou déploiement. |

**Aucun test produit R14 n’est lancé pour satisfaire ces critères.** Si un jour une implémentation est autorisée, les tests de chaque futur code doivent être écrits et approuvés avant ce code; le plan de tests à lui seul ne vaut pas permission d’exécution.

## 10. Critères de sortie et états de S0

| État | Définition | Conséquence |
|---|---|---|
| `DRAFT_READY_FOR_DIRECTOR` | Sous-sprints documentaires et formulaires préparés, réponses non encore reçues. | Présenter le dossier au Directeur; aucune suite n’est autorisée. |
| `DECISION_PENDING` | Une réponse ou arbitrage requis manque, ou aucune preuve de décision datée n’est enregistrée. | S0 demeure ouvert; pas de choix technique ou d’activité produit. |
| `READY_FOR_S1_DOCUMENTARY_COMPARISON` | Le Directeur a explicitement autorisé l’étude documentaire de S1 et a défini les contraintes minimum nécessaires. | S1 peut comparer versions/options/prix et inventaire à demander; pas d’installation/test/achat/transfert. |
| `REWORK` | Le Directeur demande des corrections au besoin, périmètre, exigences ou questions. | Corriger le présent dossier seulement selon la demande; conserver la trace de version. |
| `DEFERRED` | Le Directeur reporte le sujet ou une décision importante. | Noter la condition/date de reprise si donnée; aucune relance/activité implicite. |
| `NO-GO` | Le Directeur refuse ou arrête la tranche. | Documenter la décision et les limites; ne pas poursuivre S1 ou S2. |

### Porte globale S0 → S1

- **GO documentaire limité :** une décision datée du Directeur autorise S1 et fixe les questions à comparer. S1 reste une étude, pas une opération.
- **Pas de décision / réponse ambiguë :** `DECISION_PENDING`; ne pas interpréter un silence, une lecture ou un accord partiel comme un GO.
- **Données, mapping ou transfert non autorisés :** S1 peut seulement comparer des options en gardant C1 `BLOCKED`; aucun fichier ne circule.
- **Aucune machine confirmée :** S1 peut examiner des profils indicatifs; aucun accès ou inventaire de machine n’est effectué sans mandat.

## 11. Dépendances avec les sprints suivants

| Phase suivante | Entrée attendue depuis S0 | Activités restant séparées |
|---|---|---|
| **S1 — Stack, versions, machine et coûts** | Besoin et périmètre décidés; préférences/contraintes du Directeur; budget plafond ou `UNKNOWN`; limites de transfert et données. | Comparaison et revalidation documentaire; confirmation de capacité seulement sous autorisation. Pas d’installation, achat, compte ou test. |
| **S2 — Modèle de données et manifeste** | Exigences de S0/R15 disposées; champs, états, accès, rétention et stockage à définir. | Spécification puis code uniquement après autorisation distincte; tests écrits avant code. |
| **S3 — CLI, rapport et C0** | Interface et critères approuvés; fixtures C0 et statut de simulation autorisés. | Aucun workflow produit ou fixture généré/exécuté tant que mandat distinct absent. |
| **S4 — Baseline CPU / C1** | Fichier exact, droits/nouvelle finalité, mapping, protocole, machine et autorisation explicites. | Sans portes, aucun run; `result=-1/1` reste `RAW_CODE_ONLY`. |
| **S5–S7 — preuve, démonstration, recette** | Décisions et critères des phases précédentes, arrêt/retour, stockage et coûts. | Chaque activité requiert son mandat et ses preuves; aucun démarrage automatique à la sortie de S0. |

## 12. Risques de S0 et mesures

| Risque | Conséquence | Mesure de cadrage |
|---|---|---|
| Une recommandation R16 est lue comme approbation. | Choix technique/budget attribué au Directeur sans décision. | Marquer chaque option `PROPOSÉE / NON APPROUVÉE`; Q-074/Q-075 restent visibles. |
| Une exigence R15 candidate est traitée comme obligation adoptée. | Développement sur une baseline non validée. | Annexe A avec disposition du Directeur par ID; pas d’acceptation tacite. |
| C1 est réutilisé au-delà de la permission antérieure. | Traitement/transfert sans finalité/droits confirmés. | Fichier exact, nouvel usage, source, licence, mapping et destination en portes séparées. |
| `result=-1/1` est interprété. | Métriques ou claim métier trompeurs. | Conserver codes bruts tant qu’une source primaire et une décision explicite manquent. |
| Une simulation est présentée comme résultat ML. | Démonstration invalide ou trompeuse. | Étiqueter C0 comme synthétique et limiter sa preuve au workflow. |
| Le poste ou GPU est présumé disponible. | Sizing/coût faussé ou accès non autorisé. | Confirmer disponibilité/CPU/disque/permission; aucun GPU NVIDIA présumé. |
| Prix public pris pour un budget total. | Coûts cachés (taxes, transferts, sauvegarde, support, renouvellement). | Chiffrer devise, date, unité, taxes/FX et coûts exclus en S1; demander décision du Directeur. |
| Questions de rôle générique introduites par les sources antérieures. | Autorité diffuse ou décision déléguée implicitement. | Dans ce projet, adresser les décisions au Directeur; le stagiaire prépare/réalise sous son mandat. |

## 13. Effort, coût et calendrier de S0

- **Effort stagiaire estimatif :** 8–12 h réparties selon le tableau S0.1–S0.5; une journée vaut 6 h d’effort, soit environ 1,3–2 jours.
- **Durée indicative :** environ 1–2 semaines à 6–10 h/semaine, hors délai de réponse, arbitrage et éventuelles corrections demandées par le Directeur. Ces délais d’attente sont inconnus et non chiffrés.
- **Coûts directs planifiés :** aucun service/cloud, achat, compte, licence payante, GPU ou transfert nécessaire à la préparation documentaire. Une dépense externe éventuelle requiert un devis et une décision séparée du Directeur.
- **Coût global :** `UNKNOWN`; l’électricité, le poste, le temps de travail, les consultations éventuelles et les coûts futurs ne sont pas évalués ici.
- **Temps du stagiaire :** charge horaire conservée pour planification uniquement; **aucun coût monétaire n’est attribué**.

## 14. Références et limites de cette rédaction

- [Roadmap générale S0–S7](../ROADMAPS_ET_AUDIT/ROADMAP_EM_MLOPS_DEPLOY.md)
- [R15 — exigences consolidées](../10_SYNTHESE_ET_TRACABILITE/R15_EXIGENCES_CONSOLIDEES.md)
- [R15 — matrice des 25 exigences](../10_SYNTHESE_ET_TRACABILITE/R15_MATRICE_TRACABILITE.md)
- [R16 — décisions, critères et portes](../11_CAHIER_DES_CHARGES/R16_DECISIONS_ET_PORTES.md)
- [R16 — architecture candidate](../11_CAHIER_DES_CHARGES/R16_ARCHITECTURE_BACKEND.md)
- [Questions ouvertes, notamment Q-072–Q-075](../03_EXIGENCES_ET_DECISIONS/REGISTRE_QUESTIONS_OUVERTES.md)
- [Comparaison des options MLOps R4](../02_RECHERCHE_ET_SOURCES/R4_MATRICE_OPTIONS_MLOPS.md)
- [Comparaison tracking/registry R6](../05_ML_TRACKING_ET_ARTEFACTS/R6_COMPARAISON_OUTILS_TRACKING.md)
- [Registre des prix et responsabilités R11](../08_INFRASTRUCTURE_ET_COUTS/R11_REGISTRE_PRIX_ET_RESPONSABILITES.md)

Ce document est une décomposition de planification et un formulaire de décision. Il ne clôt aucune question, n’adopte aucune recommandation, n’autorise pas de donnée/modèle ou d’action réelle et ne modifie pas le cahier des charges existant.
