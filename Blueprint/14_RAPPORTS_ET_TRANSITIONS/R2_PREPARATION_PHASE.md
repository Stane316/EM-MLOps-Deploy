# Fiche détaillée de préparation — Phase R2

**Projet :** EM MLOps Deploy  
**Phase visée :** R2 — Gouvernance, confidentialité, données et périmètre juridique  
**Date de préparation :** 26 octobre 2026  
**Version :** 1.0 — mise à jour à la clôture documentaire R2  
**Statut :** `R2 EXÉCUTÉE — CLÔTURE DOCUMENTAIRE AVEC RÉSERVES`  
**Autorisation :** le feu vert explicite reçu couvrait R2 uniquement. Il n’autorise ni accès interne, ni usage de données, ni code produit, ni publication, ni déploiement, ni R3.

## 1. Finalité de R2

Établir, avec des sources juridiques actuelles et des hypothèses clairement séparées, le cadre de gouvernance et de protection des données pertinent pour les **scénarios réellement envisagés** pour EM MLOps Deploy. La phase doit déterminer les obligations susceptibles de s’appliquer, les contrôles nécessaires et les éléments qui ne peuvent être confirmés que par l’entreprise ou une personne qualifiée.

R2 doit produire une **analyse de cadrage traçable**, pas une certification de conformité, un avis juridique individualisé ou une preuve qu’un traitement interne existe.

### Question centrale

> Dans chacun des scénarios MVP envisagés, quelles données sont traitées, pour quelle finalité, par qui, où, sous quelle autorité et pendant combien de temps ; quelles obligations légales/contractuelles s’appliquent ; quels contrôles sont obligatoires, recommandés ou encore à faire valider ?

## 2. Périmètre

### Inclus

- Vérification des textes béninois applicables au traitement de données personnelles, notamment le Code du numérique et les textes qui le modifient, dans leur version actuelle et officielle.
- Vérification des ressources officielles de l’APDP : guides, formulaires, formalités et informations sur les droits, avec date et portée de chaque ressource.
- Analyse par scénario des données d’entraînement, des données d’inférence, des métadonnées de modèles, des logs, des comptes, des soumissions utilisateur, des artefacts, des fournisseurs et des éventuels transferts.
- Qualification des rôles (responsable, sous-traitant, destinataire ou autres catégories selon le texte applicable), de la finalité, de la minimisation, des durées, des droits, de la sécurité et des formalités potentielles.
- Distinction explicite entre obligation juridique, guidance de l’autorité, condition contractuelle, standard volontaire et recommandation d’ingénierie.
- Mise à jour des registres de sources, décisions, questions, risques et journal ; formulation des blocages restant à confirmer.

### Exclus de R2

- Développement, installation, téléchargement ou exécution de code et de modèles.
- Collecte, copie, import ou test de données internes, personnelles ou client.
- Soumission de formulaires, vérification backend, tests de sécurité, scan, test de pénétration, accès cloud/DNS ou modification d’un système.
- Déploiement, création de comptes, achat ou souscription de service.
- Validation du cahier des charges par le directeur : elle reste un point de gouvernance ultérieur et préalable à tout développement.
- Conclusion juridique définitive sans analyse du scénario réel et sans revue qualifiée lorsque nécessaire.

## 3. Méthode et niveaux de preuve

1. **Sources normatives officielles d’abord.** Retrouver le texte officiel de la loi, ses modifications et le texte consolidé en vigueur ; relever les articles exacts, la date, le champ d’application, les exceptions et les renvois. Une fiche SGG ou un guide APDP ne remplace pas le texte.
2. **Sources de l’APDP ensuite.** Consulter les guides, procédures, formulaires et pages à jour ; noter s’il s’agit d’un guide, d’un formulaire ou d’une obligation explicitement adossée à un article. Ne pas convertir une recommandation du guide en règle légale sans fondement textuel.
3. **Appliquer à des scénarios délimités.** Tant que le directeur n’a pas confirmé le traitement réel, analyser des scénarios conditionnels et présenter les hypothèses. Une absence de réponse interne n’empêche pas la recherche documentaire ; elle empêche une conclusion sur l’entreprise.
4. **Traiter les contrats et conditions séparément du droit public.** Conditions d’hébergement, notebooks, licences de datasets, logiciels et GitHub ne sont pas toutes des lois ; elles peuvent toutefois interdire ou conditionner un usage.
5. **Utiliser les normes et référentiels comme instruments volontaires.** NIST AI RMF et OWASP Secure AI/ML Model Ops, cités dans les documents initiaux, devront être vérifiés dans leur version courante s’ils aident à concevoir les contrôles. Ils ne seront pas présentés comme des obligations béninoises sans incorporation applicable. [SRC-007, SRC-008]
6. **Faire relire les interprétations difficiles.** Si le champ d’application, le transfert, une formalité APDP ou une base juridique reste ambigu, documenter la question et recommander un avis professionnel compétent plutôt que trancher par inférence.
7. **Maintenir la traçabilité.** Toute conclusion importante doit renvoyer à un `SRC-###` avec URL, auteur/autorité, date publiée ou date affichée, date de consultation, article/section pertinent, assertion soutenue et limites.

### Catégories obligatoires dans les livrables R2

- **Loi / obligation identifiée** — texte et article vérifiés, applicabilité au scénario argumentée.
- **Guide/interprétation APDP** — source officielle, mais qualification distincte de la loi.
- **Condition contractuelle/licence** — fournisseur ou détenteur des droits, clause pertinente.
- **Standard volontaire** — version, organisme, usage dans la matrice de contrôle.
- **Recommandation d’ingénierie** — responsable proposé, risque traité, priorité et raison.
- **Fait interne fourni / vérifié** — personne, rôle, date et preuve, sans extrapolation.
- **Hypothèse / blocage** — scénario conditionnel, élément manquant, responsable à confirmer.

## 4. Scénarios de travail à examiner

Les scénarios ci-dessous servent à organiser l’analyse ; ils ne sont pas approuvés comme périmètre produit.

| Scénario | Données envisagées | Première orientation | Conditions avant conclusion |
|---|---|---|---|
| **A — démonstration tabulaire publique** | Dataset UCI public sous licence, vecteurs de caractéristiques, métadonnées de run/modèle. | Candidat au risque le plus faible pour une preuve de workflow, sous attribution et vérification de provenance. Pas de données réelles de visiteurs. | Vérifier texte consolidé, licence exacte, attribution, stockage, logs et éventuelle politique interne d’utilisation de jeux publics. Aucun téléchargement/usage n’est autorisé par cette fiche. |
| **B — données synthétiques** | Exemples synthétiques fabriqués sans dérivation de données privées. | À privilégier pour tester des interfaces et états de workflow sans importer de données personnelles. | Démontrer que les données ne sont pas de simples pseudonymisations ou reproductions de données internes ; documenter que la performance modèle n’est pas validée. |
| **C — URLs, journaux, emails ou données client réelles** | Soumissions, URLs, adresses IP, événements, contenu de page ou logs. | **À considérer bloqué par défaut.** Le contexte peut rendre certaines valeurs personnelles, confidentielles ou soumises à contrat ; ne pas supposer l’anonymat. | Finalité, propriétaire, base juridique, droits, classification, autorisation, minimisation, sécurité, rétention, partage/transfert et formalités à vérifier avant tout accès ou traitement. |
| **D — calcul/notebook ou stockage tiers** | Données et modèles envoyés sur Kaggle, cloud ou autre service externe. | Kaggle n’est pas recommandé pour un travail au bénéfice d’un tiers selon les conditions consultées ; les autres services demandent leur propre revue. [SRC-021, SRC-022] | Conditions en vigueur, région, rôle du fournisseur, transferts, accès, sauvegarde, rétention, sous-traitants et permission interne. |
| **E — formulaire public de contact** | Nom, adresse électronique, téléphone optionnel, sujet et message visibles dans le formulaire public. | Simple observation publique ; aucun lien établi avec le produit et aucun flux backend vérifié. Ne pas réutiliser comme jeu de données du projet. [SRC-012] | Si le traitement du site devient pertinent à la portée, obtenir son propriétaire, sa notice, ses flux, sa durée et ses responsabilités par voie autorisée. |

## 5. Lots de travail proposés

### R2-A — Délimitation des traitements et des actifs

- Dessiner les flux potentiels : chargement du dataset, entraînement, artefact, registre, promotion, service d’inférence, requête, réponse, logs, sauvegardes et monitoring.
- Pour chaque flux : origine, type, finalité, sujet, propriétaire, lieu, destinataire, durée, accès, export, suppression et dépendance externe.
- Distinguer les données de contenu, données de modèle, métadonnées techniques, identifiants utilisateurs et traces de sécurité.
- Étiqueter les éléments internes non confirmés comme `INCONNU`/`BLOCKED`; ne pas déduire un traitement à partir de la seule existence d’une page publique.

**Sortie :** matrice de flux et inventaire des données par scénario.

### R2-B — Vérification du droit béninois en vigueur

- Partir des enregistrements officiels SGG des lois n° 2017-20 et n° 2020-35, puis retrouver les textes complets et amendements connexes dans les dépôts officiels.
- Vérifier la version consolidée en vigueur à la date de recherche, les dispositions de protection des données, les définitions, le champ d’application, les droits, obligations, sécurité, transferts, formalités, sanctions et éventuelles exceptions qui sont réellement pertinentes.
- Relever les articles exacts et vérifier leur articulation ; ne pas s’appuyer uniquement sur le résumé d’un guide.
- Rechercher les textes réglementaires ou décisions/APDP applicables au cas concret et relever les dates.
- Si le scénario comporte des personnes, fournisseurs ou données d’autres juridictions, examiner séparément si une autre loi s’applique ; ne pas importer automatiquement le RGPD ou un régime étranger.

**Sortie :** tableau « texte – article – exigence – scénario – preuve – incertitude – besoin d’avis ».

### R2-C — Lecture ciblée des ressources APDP

- Réexaminer les guides 2021/2022 déjà repérés, les outils et droits APDP ; télécharger/réviser les chunks restants si nécessaire.
- Identifier les formulaires et formalités officielles actuels et leurs conditions d’emploi ; distinguer une procédure de conformité d’une exigence législative.
- Vérifier les ressources les plus récentes plutôt que supposer que les guides 2021/2022 reflètent tous les changements.

**Sortie :** inventaire des procédures APDP pertinentes, niveau d’autorité, date et lien avec les articles.

### R2-D — Données, licences, fournisseurs et transferts

- Vérifier les licences de chaque option de dataset, les obligations d’attribution et les limites éventuelles sur le contenu incorporé.
- Pour tout service externe envisagé, vérifier contrat/conditions, localisation, rétention, accès fournisseur, suppression, sous-traitants et transferts.
- Revalider la clause Kaggle avant tout usage ; la recommandation actuelle est de ne pas l’utiliser pour un travail au bénéfice d’un tiers sans accord écrit ou conditions différentes.
- Définir des frontières de dépôt : pas de données/artefacts confidentiels dans un dépôt personnel, public ou non ; pas de secrets dans le contrôle de version.

**Sortie :** matrice « source/outil – droit/conditions – usage proposé – autorisation – état ».

### R2-E — Contrôles de sécurité et gouvernance

Évaluer selon le scénario et les obligations confirmées : identité et habilitations, séparation des rôles, approbation humaine, gestion des secrets, isolation réseau, sécurité des artefacts et dépendances, journalisation minimale, sauvegarde, rétention/suppression, réponse aux incidents et propriétaire d’exploitation. Comparer les contrôles aux standards volontaires seulement après en avoir vérifié la version et la portée.

**Sortie :** matrice « risque – exigence légale/contractuelle ou recommandation – contrôle – responsable – preuve de mise en œuvre – phase ».

### R2-F — Conclusions, arbitrages et point de phase

- Classer chaque issue : résolue par recherche ; recommandation du stagiaire ; confirmation interne nécessaire ; avis juridique requis ; bloquée sans autorisation.
- Formuler les conditions d’usage des données pour le MVP, les révisions V2/long terme et les déclencheurs de nouvelle revue.
- Mettre à jour les registres et livrer un rapport de phase, une matrice d’actions et la fiche détaillée de R3.
- Arrêter après livraison et attendre l’autorisation explicite de poursuivre.

## 6. Points internes à demander — format réduit

Ne demander aucun mot de passe, secret, donnée nominative ou dépôt privé dans un questionnaire. La recherche publique doit être faite avant de solliciter les décideurs. Les points suivants peuvent être confirmés en entretien bref, si leur réponse est disponible :

1. **Finalité et public :** quel problème et quel utilisateur sont réellement visés par le MVP ? La plateforme est-elle interne uniquement ?
2. **Données :** quelles catégories de données sont envisagées, qui en est propriétaire et quelles données sont explicitement interdites ? Les données publiques/synthétiques suffisent-elles ?
3. **Rôles :** qui peut autoriser les données, approuver la promotion, administrer la cible et assurer l’exploitation ? Existe-t-il un référent vie privée/juridique/sécurité ?
4. **Systèmes et hébergement :** quels dépôts, outils, contrats, régions cloud, APIs ou politiques sont réellement imposés ? Le dépôt personnel est-il exclu pour le code de l’entreprise ?
5. **Conservation et partage :** quelles règles internes/contractuelles régissent les logs, artefacts, sauvegardes, transferts et suppression ?
6. **Limites de projet :** échéance, budget, matériel et critères de recette effectivement prévus ?

Ces réponses sont nécessaires pour conclure sur des traitements internes ; leur absence n’empêche pas l’analyse documentaire. Les éléments non confirmés seront explicitement marqués `BLOCKED`.

## 7. Livrables R2 remis à la clôture

1. `REGLES_DONNEES_ET_CONFIDENTIALITE.md` — rapport de synthèse juridique/gouvernance, sources, scénarios, limites et recommandations.
2. `REGISTRE_EXIGENCES_JURIDIQUES.md` — articles, exigences, scénarios, preuves, incertitudes et avis requis.
3. `MATRICE_FLUX_DONNEES_AUTORISATIONS.md` — données, finalités, rôles, lieux, transferts, conservation, accès/export/suppression et statuts par flux.
4. `MATRICE_EXIGENCES_CONTROLES.md` — obligations conditionnelles, recommandations, responsables à confirmer et preuves attendues.
5. `MATRICE_ACTIONS_R2.md` et `BILAN_R2.md` — classement des constats, actions/gates, bilan des six lots et décision d’arrêt.
6. `FICHE_PREPARATION_R3.md` — préparation de la phase suivante uniquement ; R3 reste non autorisée.
7. Registres, index et journal de recherche mis à jour à la clôture R2 ; les sources R2 se terminent à `SRC-066`. L’analyse préparatoire distincte pré-R3 a ensuite ajouté `SRC-067–SRC-078` ; le prochain identifiant courant est `SRC-079`.

Les livrables exposent les limites de la recherche ; ils ne constituent pas un avis juridique, un audit technique ou une confirmation de faits internes.

## 8. Critères d’acceptation de R2 — état à la clôture

- [~] Textes officiels pertinents et amendement repéré vérifiés à la date de coupure ; catalogue SGG et portail JO consultés, mais pas de consolidation authentifiée ni de dépouillement exhaustif.
- [x] Exigences juridiques renvoyées à des articles, scénarios, preuves et incertitudes dans le registre juridique.
- [x] Loi, guides APDP, conditions/licences, référentiels volontaires et recommandations d’ingénierie clairement séparés.
- [x] Flux et classes d’actifs décrits pour les scénarios conditionnels ; aucune architecture interne n’est présentée comme fait.
- [~] Fiches de datasets et conditions de services recensées ; aucun fichier de dataset ni PDF lié aux formulaires n’a été audité et aucun fournisseur n’est approuvé.
- [~] Transferts, conservation, accès, suppression, logs et rôles cartographiés ou marqués explicitement `INCONNU / BLOCKED`.
- [x] Formalités APDP, avis juridiques et critères de revue identifiés sans déclaration de conformité.
- [x] Les faits internes absents sont conservés comme `INCONNU / BLOCKED`, sans attribution inventée.
- [x] Sources, décisions, questions, risques, index et journal mis à jour avec les réserves.
- [x] Aucun code, dataset, système ou environnement interne n’a été touché ; aucune donnée personnelle de projet n’a été transmise.
- [x] Bilan R2 et fiche de préparation R3 remis ; arrêt après R2. R3 reste non autorisée.

`[~]` indique un travail documentaire effectué avec une limite de source ou de fait interne, et non une validation complète.

## 9. Dépendances et conditions de sortie

### Conditions pour commencer — état historique

1. La consolidation pré-R2 et la fiche de préparation ont été consultées dans le cadre du feu vert reçu.
2. L’utilisateur a donné une autorisation explicite pour **R2 uniquement** ; les travaux documentaires ont été exécutés dans cette limite.
3. Aucun accès privé ni usage de données internes n’a été présumé par l’autorisation ; aucune telle action n’a eu lieu.

### Conditions qui peuvent bloquer une conclusion, mais pas la recherche documentaire

- texte officiel consolidé ou interprétation de l’amendement indisponible ;
- absence de description fiable du traitement, du responsable ou du lieu ;
- contrat, politique interne ou autorisation de données non communiqué ;
- incertitude sur une formalité, transfert ou obligation nécessitant avis professionnel.

Dans ces cas, poursuivre l’analyse publique en scénarios, consigner l’incertitude, limiter les recommandations et empêcher toute utilisation réelle jusqu’à résolution.

## Addendum de suivi — après clôture R2

L’utilisateur a ensuite autorisé explicitement la phase documentaire R3 et validé les recommandations de cadrage (DEC-020/021). Cette autorisation est postérieure à l’état historique de cette fiche : R3 a été réalisée dans `../02-recherche-metier/CHOIX_CAS_USAGE_DEMO.md` et `../02-recherche-metier/OBJECTIFS_ET_KPI.md`, avec bilan sous `../02-recherche-metier/BILAN_R3.md`. Elle n’a pas autorisé téléchargement/traitement de données, entraînement, code, accès interne, publication ou déploiement.

### Point d’arrêt final

À la fin de R2, remettre les livrables, résumer les résultats et les blocages, préparer la fiche de phase suivante et **attendre une nouvelle autorisation explicite**. La validation du dossier final et l’autorisation de développement restent réservées au directeur conformément au cadrage existant.

## 10. Sources initiales et compléments de R2 — références et limites

- SGG : fiches des lois n° 2017-20 et n° 2020-35 ; le texte consolidé doit être vérifié. [SRC-014, SRC-015]
- APDP : les guides 2021/2022 ont été récupérés dans leurs trois chunks et lus en R2 ; procédures, droits et métadonnées de formulaires consultés ; aucun PDF lié aux formulaires/annexes n’a été lu. Cela n’établit pas une décision APDP sur le projet. [SRC-049 à SRC-053]
- Kaggle : conditions affichées en date du 22-06-2025 et politique de confidentialité (date d’effet affichée 05-02-2024) reconsultées en R2 ; revalider encore avant tout usage. [SRC-021, SRC-063]
- UCI : fiches et licences déclarées de Phishing Websites et PhiUSIIL consultées ; aucun dataset n’a été téléchargé ni audité localement. [SRC-025 à SRC-027]
- NIST AI RMF, CSF, SSDF/SP 800-218A et OWASP Secure AI/ML Model Ops consultés comme repères volontaires ; aucune conformité, certification ou mise en œuvre n’est constatée. [SRC-007, SRC-008, SRC-064]

**État final de cette fiche :** R2 documentaire terminée avec réserves ; livrables remis ; aucune action R3/implémentation/déploiement autorisée ; arrêt et attente d’une nouvelle instruction explicite.
