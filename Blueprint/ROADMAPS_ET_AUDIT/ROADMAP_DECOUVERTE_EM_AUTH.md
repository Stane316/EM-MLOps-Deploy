# Feuille de route de découverte — EM-AUTH

**Version :** 0.1 · **Date :** 28 octobre 2026  
**Statut :** découverte conditionnelle; dossier produit incomplet; **aucun GO de conception ou développement**.  
**Objet :** proposer les étapes pour établir un brief actuel et un périmètre validable avant de construire une roadmap technique détaillée.

> EM-AUTH et EM MLOps Deploy sont deux produits distincts. Le nom « EM-AUTH » ne suffit pas à établir qu’il s’agit d’un système de connexion, de gestion d’identités, d’authentification ou d’un service donné. Aucun utilisateur, parcours, client, menace, donnée, intégration, architecture, modèle/IA, fournisseur ou marché ne peut être inféré des documents examinés. Le document Cybermarché/EMshield dans `uploads/` est une référence éditoriale seulement et n’est pas utilisé pour remplir ces inconnues.

## 1. Conclusion et recommandation

Le seul élément EM-AUTH retrouvé est une **analyse préparatoire pré-R3 archivée**, accompagnée d’un `README` qui marque le périmètre distinct. Aucun brief actuel, PRD, cahier des charges, décisions de produit, matrice d’exigences, architecture, utilisateurs confirmés, contraintes d’exploitation, critères de recette ou prix pertinents n’a été établi par les éléments disponibles.

La seule recommandation raisonnable maintenant est de mener une phase courte de **découverte et validation**, puis d’arrêter ou de rédiger un PRD/roadmap après décision explicite. Ce document n’invente pas un MVP. Les options ci-dessous sont des questions/branches d’analyse, pas des fonctionnalités proposées ni des choix d’architecture.

| État | Point |
|---|---|
| **Faits documentaires** | Un dossier séparé EM-AUTH existe dans les archives; l’analyse retrouvée est antérieure à R3 et ne suffit pas pour définir un produit complet. |
| **Décisions validées** | EM-AUTH reste un produit distinct d’EM MLOps Deploy; le document Cybermarché/EMshield ne sert pas de source fonctionnelle. |
| **Recommandation** | Obtenir un brief actuel et faire ratifier problème, utilisateurs, valeur, périmètre et autorité de recette avant architecture, coût ou code. |
| **Hypothèses** | La disponibilité d’un sponsor, d’utilisateurs, de propriétaires techniques ou d’un budget n’est pas confirmée; rien n’est supposé dans les estimations ci-dessous. |
| **Inconnues bloquantes** | Le besoin, les fonctionnalités, les interfaces, l’authenticité éventuelle du besoin d’identité, les données, les intégrations, le modèle opérationnel, les exigences non fonctionnelles, le calendrier et le budget. |
| **Contradictions** | Aucune contradiction produit actuelle ne peut être arbitrée sans brief. Tout conflit entre l’archive et le brief futur devra être enregistré, pas résolu par inférence. |
| **Revalidation requise** | Toutes les affirmations de l’analyse pré-R3 doivent être confirmées par leurs propriétaires et par des sources actuelles; aucun ancien nombre/choix ne devient une exigence. |

## 2. Limites de portée et conditions de séparation

- Ne pas transférer à EM-AUTH les cas d’usage, données C1/C0, architecture, modèle, tests R14/R15/R16, risques, KPI ou prix d’EM MLOps Deploy.
- Ne pas supposer qu’EM-AUTH consomme une identité, offre un mécanisme d’authentification, fournit un service SaaS, utilise l’IA, traite des données personnelles, ou se destine à un client ou pays particulier.
- Ne pas reprendre de Cybermarché/EMshield utilisateurs, fonctionnalités, affirmations, chiffres ou besoins; ce document est éditorial seulement.
- Ne pas convertir l’analyse pré-R3 en backlog ou plan de sprint avant la validation du brief; conserver l’archive comme provenance.
- Aucune connexion à un compte, dépôt, environnement, fournisseur, service interne ou système de production n’est autorisée par cette roadmap.
- Aucun code, test produit, installation, service, compte, achat, scan, transfert, publication ou déploiement ne sera réalisé dans la présente phase documentaire.

## 3. Questions de découverte — critères d’entrée avant toute conception

Le sponsor produit ou demandeur doit répondre à ces questions et identifier les sources/approbateurs de chaque réponse :

### Besoin et marché

1. Quel problème précis EM-AUTH doit-il résoudre, pour qui, dans quel contexte et avec quelle valeur vérifiable?
2. Qui sont les utilisateurs, opérateurs, administrateurs, approbateurs et acteurs externes? Lesquels sont confirmés, observés ou seulement supposés?
3. Quel est le produit/service concerné, qui le possède et quels processus existants sont touchés? Quelle preuve montre le besoin?
4. Quelle est la portée explicitement exclue? Quel critère justifie l’arrêt si le besoin n’est pas confirmé?

### Produit et exigences

5. Quels sont les parcours actuels/cibles, les cas d’erreur et le périmètre du premier incrément? Où sont le brief, les décisions, prototypes et critères d’acceptation à jour?
6. Les interfaces visées sont-elles web, mobile, API, poste de travail ou autre — ou sont-elles encore inconnues? Quels navigateurs/appareils et environnements doivent être supportés?
7. Y a-t-il des exigences de langue, accessibilité, performance, disponibilité, continuité, données hors ligne, intégration ou rétention? Qui a approuvé chacune?
8. Quels scénarios doivent réussir et échouer? Qui signe l’acceptation? Quels cas sont bloquants?

### Données, sécurité et conformité

9. Quelles données sont traitées, où, pour quelle finalité et sur quelle base/droit? Qui en est propriétaire? Quelle classification, durée et procédure d’effacement s’appliquent?
10. Quels acteurs de menace et frontières de confiance sont documentés? Quelles sources appuient le modèle de menace? Quelles lois, règles contractuelles ou politiques sont applicables et qui les confirme?
11. Y a-t-il des exigences d’identité/authentification, de secrets, de sessions, de rôles, de journalisation, d’audit ou de récupération? **Ne pas présumer qu’elles existent**; préciser par scénario et autorité.
12. Quels systèmes existants/internes doivent être intégrés? Qui autorise cet accès et qui en sera le propriétaire technique?

### Opérations et budget

13. Qui opère le produit après recette, traite une panne, répond aux utilisateurs et maintient les dépendances? Quel support est requis et à quelles heures?
14. Quel calendrier, disponibilité étudiant, sponsor, équipe, devis, budget plafond, monnaie et autorité d’achat sont confirmés?
15. Quelles cibles d’hébergement et contraintes géographiques, de réseau, d’identité, de sauvegarde, de monitoring ou de récupération sont réelles?

Si les réponses ne sont pas disponibles, conserver explicitement `UNKNOWN`, demander un propriétaire et éviter d’en déduire un composant ou une charge de prix.

## 4. Roadmap de découverte — sprints futurs, sans implémentation

Les estimations ci-dessous sont des charges de **découverte documentaire**, pas une promesse de livraison ni l’estimation d’une application déjà définie. Hypothèse de planification ajustable : étudiant disponible 6–10 heures focalisées par semaine, journée équivalente à 6 heures. Aucune disponibilité réelle n’est confirmée; les délais d’obtention des réponses des parties prenantes sont exclus et inconnus.

### Sprint A0 — Brief actuel, sponsor et décision de poursuivre

- **Tâches :** solliciter le brief courant, son owner, sponsor, date/version et les pièces de preuve; confirmer que le produit est bien EM-AUTH et préciser son rapport aux autres produits sans présumer d’intégration; repérer les décisions actuelles et la liste des acteurs à interroger.
- **Tests/validation à préparer :** checklist de complétude du brief, vérification de provenance/autorité et relevé des ambiguïtés; aucun test logiciel.
- **Livrables :** brief reçu ou constat écrit d’absence; registre « connu / non vérifié / inconnu / contradictoire »; décision `CONTINUER / DEMANDER DES INFOS / ARRÊTER` par le sponsor.
- **Critères de sortie :** demandeur/sponsor nommé et source actuelle identifiée, ou travail arrêté à la découverte faute d’owner.
- **Effort :** 6–10 h (1–2 semaines au rythme supposé).  
  **Actions utilisateur :** fournir le brief actuel; nommer sponsor/approbateur; corriger la séparation de périmètre si nécessaire.  
  **Coût :** pas de service ou achat dans la présente étape; temps de sponsor/étudiant `UNKNOWN`.

### Sprint A1 — Entretiens de besoin, parcours et critères de valeur

- **Tâches :** avec autorisation, mener des entretiens ciblés; distinguer rôles confirmés de persona supposée; cartographier le processus actuel, irritants, exceptions, valeurs recherchées, périmètre et critères d’arrêt; consigner contradictions et provenance.
- **Tests/validation à préparer :** guide d’entretien et protocole de consentement/confidentialité validés avant échange; revue de cohérence du parcours avec le sponsor/utilisateurs; aucun test produit.
- **Livrables :** synthèse neutre des besoins; diagrammes de parcours/acteurs seulement si corroborés; backlog de questions et glossaire; critères de réussite mesurables proposés, non approuvés.
- **Critères de sortie :** sponsor confirme le problème et les bénéficiaires, ou la découverte recommande explicitement de recadrer/arrêter; chaque exigence distingue preuve et hypothèse.
- **Effort :** 8–14 h (1–3 semaines).  
  **Actions utilisateur :** autoriser/organiser les entretiens; confirmer participants et confidentialité; arbitrer la valeur recherchée.  
  **Coût :** outils d’entretien éventuels et temps de participants `UNKNOWN`; aucun achat prévu.

### Sprint A2 — Données, risques, obligations et exigences non fonctionnelles

- **Tâches :** établir l’inventaire de données et de flux à partir du brief validé; identifier propriétaires, finalité, classification, base légale/contractuelle applicable, rétention, accès, dépendances et frontières; recueillir exigences de sécurité, disponibilité, support et continuité. Obtenir une revue des experts habilités lorsqu’elle est nécessaire.
- **Tests/validation à préparer :** checklist de traçabilité des sources/approbateurs, revue du modèle de menace et des contraintes; aucune collecte de données et aucun scan.
- **Livrables :** registre risques/inconnues propre à EM-AUTH; matrice des données et dépendances déclarées; liste des exigences non fonctionnelles candidates; avis/points réservés aux responsables conformité/sécurité.
- **Critères de sortie :** chaque flux a owner/finalité/source ou est explicitement `UNKNOWN`/hors périmètre; les risques graves et décisions d’autorité sont attribués; aucune menace n’est importée d’EM MLOps.
- **Effort :** 8–14 h (1–3 semaines), hors consultations spécialisées.  
  **Actions utilisateur :** désigner data owner et responsables sécurité/juridique/IT appropriés; donner les politiques/sources publiques actuelles nécessaires, sans secrets.  
  **Coût :** conseil, revue spécialisée et outillage potentiels `UNKNOWN`; aucune prestation réservée.

### Sprint A3 — Comparaison d’options techniques et opérationnelles

- **Porte d’entrée :** A0–A2 acceptés; objectif, flux, contraintes et non-fonctionnels assez clairs pour comparer des solutions.
- **Tâches :** seulement alors, établir des options adéquates aux besoins confirmés : forme d’application, intégrations, stockage, contrôles d’accès si requis, audit/observabilité, exécution, hébergement, exploitation, continuité et dépendances; comparer risque, maintenance, accessibilité, compatibilité et coût. Ne pas sélectionner un service avant d’avoir fixé utilisateur, données, région, charge et support.
- **Tests/validation à préparer :** stratégie de qualité et d’acceptation à produire avant code; cas de parcours positifs/négatifs et tests non fonctionnels dérivés des exigences approuvées; protocoles et responsables identifiés, sans exécution.
- **Livrables :** matrice d’options avec hypothèses/références/décisions manquantes; architecture conceptuelle ou ADR uniquement après approbation; analyse de capacité, dépendances et risques; recommandation révocable.
- **Critères de sortie :** au moins une option vérifiable et une option de repli comparées par rapport aux exigences; aucun fournisseur/prix/cible décrit comme choisi sans décision explicite.
- **Effort :** 10–16 h (1–3 semaines).  
  **Actions utilisateur :** fournir contraintes IT et attentes d’exploitation; désigner reviewer technique et décideur.  
  **Coût :** prix non chiffrable avant charge/région/stack; toute vérification officielle sera datée et tracée avant décision budgétaire.

### Sprint A4 — PRD, plan de tests et décision de roadmap

- **Tâches :** rédiger ou mettre à jour des spécifications EM-AUTH distinctes à partir des décisions approuvées; classer chaque exigence obligatoire/optionnelle/rejetée; chiffrer les scénarios avec quantités, tarifs officiels datés et lignes inconnues; établir les sprints de construction, ressources, owners et portes d’approbation; documenter critères de recette et limites.
- **Tests/validation à préparer :** test plan par exigence, jeux de données/fixtures seulement après autorisation, oracles/signataires, environnements autorisés et règles de statut; tests à écrire avant le code futur; aucun test produit dans la découverte.
- **Livrables :** PRD/brief approuvé, architecture conditionnelle, matrice de tests, roadmap détaillée, estimation des coûts et registre d’inconnues, décision explicite `GO / REWORK / NO-GO`.
- **Critères de sortie :** sponsor approuve besoin/périmètre; propriétaires acceptent responsabilités; décideur confirme budget, calendrier et ressources; test plan précède l’implémentation; sans ces approbations, aucun développement.
- **Effort :** 8–14 h (1–3 semaines), après réponse aux décisions précédentes.  
  **Actions utilisateur :** relire/approver PRD, architecture, coût, recette et GO séparément; confirmer le calendrier et le budget.  
  **Coût :** frais d’hébergement/logiciel non décidés; temps de rédaction/revue `UNKNOWN` en valeur monétaire.

### Synthèse de la phase de découverte

| Sprint | Effort étudiant estimatif | Durée indicative à 6–10 h/semaine |
|---|---:|---:|
| A0 | 6–10 h | 1–2 semaines |
| A1 | 8–14 h | 1–3 semaines |
| A2 | 8–14 h | 1–3 semaines |
| A3 | 10–16 h | 1–3 semaines |
| A4 | 8–14 h | 1–3 semaines |
| **Total** | **40–68 h** (≈ 7–12 jours de 6 h) | **4–12 semaines** de travail, hors attentes et consultations |

À 8 h/semaine, la charge seule représente environ **5–9 semaines** de travail effectif. Les réponses du sponsor, entretiens, expertises, validation juridique et arbitrages peuvent allonger le calendrier de façon indéterminée.

## 5. Architecture, stack, ressources, IA et hébergement — statut actuel

Aucun élément de cette section n’est sélectionné. Une architecture technique détaillée avant le brief risquerait de répondre au mauvais problème.

| Sujet | État actuel | Décision à prendre après découverte |
|---|---|---|
| Architecture logicielle | `UNKNOWN`. Aucun besoin prouvé de web, API, mobile, service local, SaaS ou architecture distribuée. | Lier les options aux parcours, utilisateurs, exigences et opérateurs confirmés; préférer la solution la plus simple qui couvre les exigences approuvées. |
| Langage/framework | `UNKNOWN`. Aucun stack produit documenté et validé. | Compatibilité, compétences réellement disponibles, soutien, sécurité, licences, cycle de mise à jour et coûts de maintenance. |
| Identité/accès | `UNKNOWN`. Ne pas déduire d’une chaîne « AUTH » une fonctionnalité de login. | Déterminer si l’authentification/autorisation fait partie du produit, est fournie par un système tiers, ou n’est pas pertinente; définir propriétaires et scénarios. |
| Données/stockage | `UNKNOWN`. Pas de type, volume, sensibilité, durée ou région approuvés. | Cartographie des flux, minimisation, classification, chiffrement requis, rétention/suppression, sauvegarde et propriétaire. |
| Ressources matérielles | `UNKNOWN`. Aucun poste, serveur, appareil, GPU, réseau ou capacité confirmés pour EM-AUTH. | Inventaire autorisé des postes/environnements; nombre d’utilisateurs/concurrence/latence; tests de charge définis avant implémentation si requis. |
| IA/modèles | **Aucun besoin IA établi.** Aucun dataset, modèle ou cas d’usage IA EM-AUTH identifié. | Commencer par décider si une IA est nécessaire; comparer avec une solution sans IA. Toute option ML nécessite données/droits/mesure/risque propres à EM-AUTH, sans transfert de R5/C1. |
| Déploiement/hébergement | `UNKNOWN`; aucune région, cible, fournisseur, owner ou compte choisi. | Comparer local/on-prem, VM, plateforme managée ou autre selon données, utilisateurs, réseau, continuité et capacités d’opération confirmés. |
| Opérations/observabilité | `UNKNOWN`; pas de support, astreinte, SLA, logs, incidents ou owner documentés. | Attribuer les rôles, procédures, contrôles, rétention et limites de réponse avant toute mise en service. |
| Dépendances | Aucune dépendance fonctionnelle attribuable à EM-AUTH confirmée. | Identifier et valider chaque source système, bibliothèque, service externe, droits d’accès et stratégie de repli. |

## 6. Scénarios de coûts et tarifs

À ce stade, un montant de coût d’exécution serait inventé : aucune charge, stack, région, usage, volume, fournisseur, contrat ni budget n’est établi. Aucun prix produit EM-AUTH n’est donc retenu ou indiqué comme actuel. Avant toute décision future, les tarifs officiels doivent être consultés à la date pertinente, conserver l’URL, la région et les hypothèses de calcul, puis être complétés par les postes hors tarif public. Les sources Azure/GCP/AWS de la roadmap EM MLOps ne sont **pas** un proxy de fournisseur ou de coût pour EM-AUTH.

| Scénario de planification | Ce qu’il peut couvrir après validation | Coût hébergement/logiciels identifiable aujourd’hui | Postes potentiellement payants/variables | Décision/limite |
|---|---|---:|---|---|
| **A. Découverte seule** | Travail documentaire et entretiens autorisés; aucune application, compte ou service nouveau. | **0** de dépense cloud prévue par cette feuille de route, car aucun service n’est choisi/activé. | Temps de l’étudiant, sponsor, participants et reviewers; éventuel outil de réunion/sondage; conseils spécialisés : tous `UNKNOWN`. | C’est le seul scénario chiffrable en périmètre, pas en coût total. Ne pas présenter `0` comme coût du futur produit. |
| **B. Prototype local / validation UX, si un besoin de prototype est approuvé** | Prototype sans données réelles ni intégration, sur du matériel existant uniquement si disponibilité confirmée. | Cloud : `0` par hypothèse locale; logiciels gratuits éventuels seulement après sélection, vérification licence et sécurité. | Achat/mise à niveau matériel, électricité, outils UX, temps, stockage et support : `UNKNOWN`. | Aucun prototype n’est autorisé actuellement; le scénario doit être estimé une fois les besoins de validation et le matériel confirmés. |
| **C. MVP hébergé / opération réelle, si retenu après PRD** | Produit répondant aux exigences confirmées, avec hébergement, données et support adéquats; aucun fournisseur préconisé. | **UNKNOWN** — impossible d’évaluer une charge fiable sans architecture/quantités/région. Prix officiels à rechercher au Sprint A3/A4. | Compute, stockage, bases, réseau/egress, sauvegardes, logs, monitoring, DNS/TLS, identité, licences, support, taxes/FX, maintenance, sécurité, continuité et temps opérateur : inconnus ou variables. | Exiger hypothèses de trafic, charge, disponibilité, rétention, région, durée et devis avant budget/achat. `UNKNOWN` n’est pas zéro. |

Aucun budget maximal, autorité d’achat, monnaie, coût horaire, traitement fiscal ou marge de risque n’est connu. Ne pas acheter, créer de compte, activer d’essai payant ou déployer pour « mesurer » les coûts.

## 7. Préconditions d’une éventuelle roadmap d’implémentation

Une roadmap technique et opérationnelle détaillée ne pourra être élaborée qu’après réception et décision sur :

1. le brief actuel et la personne qui en répond;
2. le problème, les utilisateurs, les processus, la valeur et les preuves;
3. le périmètre fonctionnel et exclusions explicitement approuvés;
4. les données, droits, finalités, propriétaires et contraintes applicables;
5. les interfaces, systèmes et intégrations autorisés;
6. les exigences de sécurité, de disponibilité, d’accessibilité et de support pertinentes;
7. les propriétaires produit/technique/sécurité/opérations/recette et leurs responsabilités;
8. les ressources disponibles, la compétence réelle, le calendrier et le budget;
9. les critères de recette et un plan de tests écrit avant tout code;
10. la décision écrite `GO` de l’autorité habilitée.

**État de la porte : `BLOCKED / informations et décision manquantes`.** Cette conclusion est documentaire et révisable dès qu’un brief actuel est fourni.

## 8. Références et traçabilité

- [Manifeste central](../MANIFEST.md) — référence des artefacts et séparation de périmètre.
- [Archive de scope distinct EM-AUTH — README](../99_ARCHIVE/SEPARATE_SCOPE_EM_AUTH/README.md) et l’analyse pré-R3 archivée dans le même dossier : source historique à revalider, pas PRD actuel.
- [Audit documentaire et journal de purge](AUDIT_DOCUMENTAIRE_ET_JOURNAL_PURGE.md) et [inventaire baseline](INVENTAIRE_FICHIERS_BASELINE_2026-10-28.csv) : limites et provenance du relevé.
- `uploads/Cahier_des_charges_Cybermarche_EMshield.docx.md` : référence éditoriale seulement, non utilisée comme contenu produit.

**Statut final :** aucune architecture, stack, IA, hébergement, budget ou feature EM-AUTH n’est retenu. La suite demandée est la réception d’un brief actuel et des réponses/autorités ci-dessus; toute construction reste suspendue.
