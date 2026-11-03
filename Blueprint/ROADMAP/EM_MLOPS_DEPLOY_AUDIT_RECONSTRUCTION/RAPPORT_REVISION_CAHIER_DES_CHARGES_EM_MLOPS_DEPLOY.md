# Rapport de révision comparative — Cahier des charges EM MLOps Deploy

**Version du rapport :** 1.0  
**Date :** 1er novembre 2026  
**Objet :** analyse du retour du Directeur, audit section par section de la V2 et justification de la reconstruction en V3  
**Diffusion :** rapport interne de révision documentaire

## 1. Conclusion de l’audit

Le défaut central de la V2 est **documentaire et éditorial, plutôt qu’un manque d’éléments techniques**. Le document contient une grande partie de la matière utile au projet — périmètre, interface Web/CLI, workflow, outils, données, métriques, sécurité et chemin de développement — mais l’organise comme un dossier de décisions, de portes et d’autorisations adressé au Directeur.

Cette construction donne au cahier le rôle de solliciter le commanditaire, de lui demander de confirmer le problème, de fixer le périmètre et les critères, puis d’autoriser les phases. Elle contraste avec le retour reçu : le document doit **présenter le projet, son contexte, ses objectifs, sa solution, ses moyens, son planning et ses critères**, et non demander au dirigeant de concevoir la réponse ou de choisir les outils.

La V3 conserve les éléments techniques pertinents après réévaluation, retire le questionnaire et le vocabulaire d’arbitrage, distingue les rôles établis des utilisateurs visés, et recompose la matière en cahier des charges de projet. Elle comprend la présentation générale, le contexte/problématique, les objectifs, la solution envisagée, le périmètre, les acteurs, les méthodes et outils, l’architecture, les exigences, les données, la démarche, le planning, les livrables, les critères, les risques, la conclusion et une bibliographie concise.

## 2. Analyse du retour du Directeur

Le retour est interprété comme quatre exigences documentaires principales :

1. **Changer la nature du document.** La V2 ne doit pas être défendue comme un cahier déjà approprié; sa structure et son ton sont refondus.
2. **Présenter le résultat du travail de conception.** Les outils et méthodes sont justifiés et décrits comme l’orientation technique du projet, non exposés comme un catalogue à arbitrer.
3. **Rendre visible la planification.** Le cahier doit contenir des phases, des activités, des dépendances, des livrables et des charges estimatives sans inventer de dates officielles.
4. **Permettre une évaluation intelligible.** Les critères de fonctionnement du produit sont séparés des mesures de qualité du modèle et de la valeur métier; les seuils ML non justifiables ne sont pas fabriqués.

La V3 ne demande pas au Directeur de choisir l’architecture, le framework, le tracker, les métriques ou le jeu de données. Les autorisations qui restent opérationnellement nécessaires sont formulées seulement pour les cas qui les requièrent, en particulier l’accès futur aux données internes et le déploiement sur une cible réelle.

## 3. Sources examinées et limites d’accès

| Source | État de consultation | Usage dans la révision |
|---|---|---|
| V2 Markdown, `/Blueprint/ROADMAP/EM_MLOPS_DEPLOY_AUDIT_RECONSTRUCTION/CAHIER_DES_CHARGES_EM_MLOPS_DEPLOY_V2.md` | Texte complet, 580 lignes. | Audit des préliminaires, des 17 sections numérotées et de la conclusion. |
| PDF V2 transmis, `CAHIER_DES_CHARGES_EM_MLOPS_DEPLOY_v2.0_ANIAMBOSSOU_Sane.pdf` | Extraction texte réalisée; 25 pages. La structure et le contenu correspondent à la source V2, avec une couverture destinée au Directeur. | Vérification de la version effectivement présentée; confirmation du cadrage « proposition pour arbitrage et autorisation ». |
| V2 DOCX produit antérieurement | 229 paragraphes et 14 tableaux; les titres correspondent au Markdown. | Contrôle de cohérence de la copie Word historique; conservée sans modification. |
| Cahier EM MLOps Deploy V1.1 transmis en PDF et DOCX de pré-révision du 28 octobre 2026 | Sommaires et principales sections accessibles. Présentation, objectifs, exigences, parcours, architecture, sécurité, tests, plan, livrables, indicateurs, risques, budget et responsabilités. | Référence historique de structure; son propre ton de « proposition pour décision » n’est pas repris. |
| Cahier Cybermarché / EMshield attribué à Félix HOUNNOU | Version texte disponible dans `/home/user/uploads/Cahier_des_charges_Cybermarche_EMshield.docx.md`; sections de présentation, contexte, problématique, objectifs, périmètre, outils, architecture, planning, livrables, critères, risques, responsabilités et références consultées. | Référence de mise en forme et de séquence de lecture seulement. Aucun contenu propre à Cybermarché/EMshield n’est transposé. |
| Cahier EM AUTH transmis en PDF | PDF de 18 pages extrait; son domaine est l’authentification et la gestion des accès. | Vérification qu’il s’agit d’un document distinct et non d’une source de besoins MLOps. Ses exigences métier ne sont pas réutilisées. |
| Modèle générique et `03_Sources_et_Conventions.md` | Consultés. Le modèle insiste sur le besoin, les objectifs testables, les acteurs, le périmètre et les critères. La note de conventions indique que les normes citées n’ont pas été lues intégralement. | Reprise des principes utiles de clarté et de testabilité; aucune conformité normative n’est revendiquée. La consigne générique d’exclure la solution et le planning est écartée, car elle contredit la demande explicite du Directeur. |
| R3, objectifs/KPI, R16, roadmap S0–S7, notes V2 et index roadmap | Documents de cadrage accessibles et consultés. | Établissement des objectifs, des orientations techniques, des sources publiques déjà recherchées et de la base de planification. R16 reste une source de recommandations, non une approbation. |
| Référence EM Charity | Aucun document identifié sous ce nom dans le workspace ou les fichiers transmis; aucune source EM Charity n’a été accessible dans cet examen. | Aucun contenu n’est attribué à EM Charity ni utilisé. Le cahier Cybermarché/EMshield de Félix est la référence comparable effectivement consultée. |

**Limites de l’examen.** Le PDF V2 est désormais lisible par extraction texte; les difficultés initiales de lecture directe ne limitent donc plus l’audit de la version transmise. Les autres PDF consultés sont des cahiers, non des artefacts R5. Aucun artefact R5 non-Markdown n’a été ouvert, lu, haché ou analysé.

## 4. Matrice d’audit des préliminaires et des sections V2

| Section V2 | Observation | Nature du problème | Action dans V3 | Justification |
|---|---|---|---|---|
| Couverture, statut, décision attendue et sommaire | La couverture dit « proposition autonome pour arbitrage et autorisation »; l’encadré « Décision attendue » demande de valider le besoin et d’autoriser la phase suivante. | Posture décisionnelle trop dominante; annonce le mauvais type de document avant le contenu du projet. | Remplacer par une couverture de cahier de projet avec titre, version, organisation, porteur et objet; conserver un résumé exécutif descriptif. | Répondre directement au retour du Directeur et rendre le document présentable comme cahier des charges, sans demande de décision sérielle. |
| 1. Décision proposée en une page | La page résume des recommandations utiles, mais utilise les rubriques « Recommandation », « Pourquoi cette proposition » et « Décision immédiate demandée ». | Mauvaise fonction de section; répétition de l’encadrement de décision dès l’ouverture. | Supprimer cette section comme section décisionnelle; redistribuer le contenu factuel dans le résumé, la solution et le périmètre. | Le lecteur doit comprendre le projet avant d’être exposé à un processus d’approbation. |
| 2. Objet, statut et règles de preuve | Le statut des sources, les limites des tests et les règles R5 sont importants, mais détaillés dans un vocabulaire de preuve et de non-autorisation. | Surpondération de la gouvernance et répétition de réserves opérationnelles. | Conserver une brève note de portée et les contraintes déterminantes dans les sections données, planning et risques; retirer les longues règles de lecture du cahier. | Préserver les garanties nécessaires sans transformer le document en dossier de gouvernance. |
| 3. Besoin, valeur et utilisateurs | Le besoin est énoncé comme une hypothèse; la valeur et les utilisateurs sont souvent renvoyés à des confirmations futures. Les rôles de projet sont présents, mais les profils futurs sont mêlés aux inconnues. | Le problème n’est pas formulé comme un sujet de projet cohérent; distinction insuffisante entre faits et bénéficiaires visés. | Reformuler la problématique comme défi d’ingénierie/démonstration, sans prétendre à une défaillance interne; séparer les deux rôles documentés des profils utilisateurs visés. | Le cahier présente le contexte connu sans inventer un processus existant ni des utilisateurs rencontrés. |
| 4. Périmètre et trajectoire du produit | Le MVP Web + CLI et les phases ML sont détaillés, mais presque tous les éléments sont encadrés par des conditions, « recommandations » et portes. | Périmètre techniquement riche mais éditorialement provisoire; trajectoire plus défensive que descriptive. | Organiser le périmètre en MVP, extensions planifiées et exclusions; présenter une progression explicite de la simulation à l’évaluation, l’entraînement et au déploiement contrôlé. | Donner une ligne de projet lisible et séquencée, comme attendu dans un cahier professionnel. |
| 5. Exigences candidates V2 | Les exigences observables sont précises, mais toutes portent le statut « candidate », avec renvois R15 et gates. | La forme empêche de lire les comportements attendus comme le périmètre de conception de la V3. | Reformuler en fonctions et qualités attendues du produit, avec critères observables, sans exposer R15 comme un questionnaire de baseline. | Garder la testabilité des exigences sans transférer au Directeur la rédaction de chaque règle technique. |
| 6. Parcours, modes et statuts | Le parcours, les états, les modes, l’interface Web et la CLI sont décrits avec beaucoup de précision, mais fréquemment comme commandes et concepts candidats. | Niveau de détail parfois trop fin pour la lecture du besoin; répétition de limites déjà présentes ailleurs. | Conserver un parcours commun et un tableau court modes/états; déplacer les détails d’implémentation vers la spécification de réalisation. | Maintenir la distinction simulation/réel et l’absence de confusion entre zéro, absence et erreur, sans surcharge. |
| 7. Architecture recommandée | L’architecture et les justifications sont utiles; la section compare des options et répète plusieurs fois le caractère non adopté des choix. | Posture de recommandation/arbitrage au lieu d’une architecture projet décrite; alternatives excessives. | Présenter le noyau Django local, la CLI partagée, SQLite, MLflow, le runner et les outils ML comme choix de conception cohérents, avec leur motif et leur limite. | Le travail technique choisit une solution raisonnée; le cahier expose le résultat de cette conception plutôt qu’un catalogue à choisir. |
| 8. Données et modèles de démonstration | La recherche est substantielle et documente plusieurs jeux, licences et limites; le volume et les portes détaillées dominent le cahier. | Granularité de note de recherche; risque de confondre candidats de recherche, sources utilisées et données réellement traitées. | Retenir un parcours de phishing public pour le premier examen, résumer les extensions anomalies/alertes, décrire les risques déterminants et préciser qu’aucun dataset n’est téléchargé ou traité. | Faire apparaître une stratégie utilisable sans présenter une validation expérimentale qui n’existe pas. |
| 9. Évaluation, métriques et critères de réussite | Les métriques par tâche et les invariants de plateforme sont de bonne qualité; les mesures sont néanmoins présentées comme recommandations candidates. | Les critères de réussite sont enfouis dans la comparaison de métriques; aucun tableau synthétique d’acceptation ne relie objectifs et critères. | Séparer les critères fonctionnels, de provenance, de reproductibilité, de performance de classification et de ressources; ne fixer aucun seuil ML arbitraire. | La réussite du produit et celle d’un modèle sont distinctes; l’évaluation publique ne devient pas une promesse de performance. |
| 10. Sécurité, gouvernance et limites de données | Contrôles pertinents : localité, absence de réseau, protection des secrets, traçabilité, séparation des modes. La section traite aussi longuement de rôles, propriétaires et permissions hypothétiques. | Mélange entre exigences produit et dossier de gouvernance; répétitions avec les sections données, déploiement et arbitrage. | Conserver quelques contraintes techniques concrètes dans exigences, architecture et risques; traiter les données internes et la cible réelle uniquement dans leurs phases. | Proportionner la sécurité à la solution et éviter les réserves répétées. |
| 11. CI/CD, déploiement, exploitation et amélioration | Le chemin futur est juste mais très conditionnel; les fournisseurs, identités et cibles restent inconnus. | Bonne trajectoire mais section longue et orientée vers les préconditions, sans plan projet synthétique. | Garder tests CI sur fixtures, revue humaine, staging manuel et monitoring ultérieur; ne pas inventer de fournisseur ni d’intégration d’entreprise. | Représenter l’évolution demandée avec un ordre logique et des dépendances réalistes. |
| 12. Étapes et portes de décision | La section est ordonnée, mais déclare qu’aucune durée ne peut être fixée et organise les étapes autour des décisions attendues. | Omission importante du planning estimatif demandé; dispositif de gates sans calendrier de travail. | Remplacer par un planning de phases avec charges, activités, dépendances et livrables; distinguer effort estimé, délai d’attente et extensions non estimées. | Le Directeur a explicitement demandé un planning; les estimations peuvent être relatives et non contractuelles. |
| 13. Plan de vérification et recette proposée | Quatorze scénarios détaillés sont indiqués comme futurs; la section précise qu’aucun test n’est exécuté. | Niveau de détail de plan de test, redondance avec les critères, risque de faire du cahier un dossier de recette. | Résumer les critères et garder les cas d’acceptation structurants comme objectifs futurs; ne pas modifier les statuts R14. | Le cahier définit ce qui compte comme succès; la matrice d’exécution appartient à une phase produit ultérieure. |
| 14. Arbitrages réellement réservés au Directeur | La section demande des décisions sur besoin, périmètre, direction produit, prochaine phase, données internes, cible et dépense. | Contradiction directe avec le retour du Directeur; section la plus problématique du ton. | Supprimer la section; présenter une solution intégrée et limiter les permissions aux prérequis opérationnels réels. | Ne pas demander au Directeur de définir le produit ou de choisir les outils et données publics. |
| 15. Traçabilité des 25 exigences R15 | Tableau exhaustif de 25 exigences, toutes en statut « candidate », avec renvois à des sections de la V2. | Contenu de traçabilité interne et statut documentaire qui n’aide pas le lecteur à comprendre le projet. | Ne pas reproduire la matrice R15 dans le cahier final; garder les exigences utiles sous forme de fonctions et critères dans la V3 et préserver R15 à sa place. | Éviter de confondre la référence historique avec la baseline lisible du projet; ne pas modifier les sources R15. |
| 16. Glossaire | Définitions utiles des principaux termes MLOps. | Section pertinente mais réduite à quelques termes et placée après une longue matrice R15. | Conserver un glossaire compact à la fin, aligné sur les termes utilisés en V3. | Faciliter la lecture pour les destinataires non spécialistes sans répéter des explications. |
| 17. Sources et documents de référence | Bibliographie très détaillée avec chemins internes, références historiques, dates de consultation et limites. | Trop volumineuse pour le cahier présenté; mélange entre bibliographie de recherche, inventaire de projet et audit. | Garder une bibliographie concise de documents de cadrage et de sources techniques primaires; conserver les détails historiques dans ce rapport et la note V2. | Assurer la vérifiabilité sans transférer toute la recherche interne au lecteur du cahier. |
| Conclusion | Répète la recommandation et se termine par une « décision attendue » d’acceptation et d’autorisation. | Répétition de la demande d’arbitrage; absence d’une conclusion de projet autonome. | Conclure sur l’objectif, la progression et la valeur des preuves prévues, sans solliciter une décision au sein de la conclusion. | Le cahier doit se terminer sur une synthèse du projet, non sur un formulaire de décision. |

## 5. Références de structure et conventions utilisées

### 5.1 Cahier Cybermarché / EMshield de Félix HOUNNOU

Le cahier accessible présente une progression conventionnelle utile : présentation, contexte et problématique, vision/objectifs, spécifications et périmètre, acteurs, fonctions, outils, architecture, planning, livrables, critères, risques, responsabilités et références. La V3 en reprend la logique de lecture et le niveau de présentation attendu, **sans copier le contenu du projet Cybermarché/EMshield, ses publics, ses contraintes, ses cibles ou ses affirmations propres**.

### 5.2 V1.1 EM MLOps et cahier EM AUTH

Le cahier V1.1 EM MLOps et le DOCX de pré-révision présentent déjà des sections de contexte, objectifs, spécifications, planning, livrables, indicateurs, risques et responsabilités. Ils sont utiles comme historique de structure, mais conservent un cadrage « proposition pour décision » et une forte proportion de questions et de réserves. Le PDF EM AUTH concerne un produit différent; aucune exigence d’authentification n’est transférée à EM MLOps.

### 5.3 Modèle générique

Les apports réutilisés sont la séparation entre contexte, objectifs, utilisateurs, périmètre et critères, ainsi que la distinction entre faits documentés et profils seulement envisagés. Le modèle générique déconseille également de décrire solution et planning dans un cahier des charges. Cette prescription ne peut pas être appliquée ici : le Directeur demande explicitement les outils, la méthode, la solution et le planning. Elle ne supplante donc pas le besoin du projet. Aucun niveau de conformité ISO, AFNOR ou autre norme n’est revendiqué.

## 6. Principales transformations apportées en V3

| Sujet | Traitement V3 | Motif |
|---|---|---|
| Nature du document | Passage d’une « proposition pour arbitrage » à une présentation du projet et de sa conception. | Alignement avec le retour du Directeur. |
| Contexte et problème | Énoncé du défi d’ingénierie sans affirmer qu’un processus interne est déjà défaillant. | Ne pas inventer de problème métier observé. |
| Acteurs | Directeur et porteur identifiés comme rôles documentés; utilisateurs futurs et fonctions non nommées séparés. | Répondre à « acteur/responsabilités » sans fabriquer de titulaires. |
| Solution technique | Web local Django, CLI partagée, noyau local, SQLite, MLflow, scikit-learn, ONNX Runtime CPU, Git et tests. | Exposer des choix justifiés plutôt qu’une liste de décisions ouvertes. |
| Progression ML | Socle et simulation réelle; modèle de référence; évaluation publique; baseline entraînée ensuite; extensions séparées. | Respecter l’ordre de preuve demandé et distinguer simulation et performance ML. |
| Données | PhiUSIIL comme premier jeu public de travail après audit; jeux d’anomalies et d’alertes différés. | Avoir un parcours concret tout en documentant les risques de schéma, labels, licence et fuite. |
| CI/CD et déploiement | Tests CI et staging manuel prévus après le MVP, selon disponibilité d’un dépôt/runner/cible; production hors estimation. | Ne pas inventer de plateforme ou d’environnement interne. |
| Planning | Estimation de 130–204 h pour le MVP V3; extensions hors périmètre de l’estimation de base clairement séparées. | Réconcilier les charges existantes avec l’ajout du Web et de MLflow. |
| Critères de succès | Séparation workflow, traçabilité, parité Web/CLI, évaluation ML et mesure des ressources. | Pas de score ML arbitraire; pas de confusion entre succès technique et valeur métier. |

### 6.1 Base de l’estimation V3

La roadmap antérieure donne **102–156 h** pour S0–S7, principalement sur un parcours CLI/rapport. La cible V3 comprend aussi un dashboard Web et le suivi local de MLflow. Le planning ajoute donc **20–32 h** pour l’interface Web et **8–16 h** pour l’intégration locale de MLflow, soit **130–204 h** pour le MVP. La conversion est de 22–34 journées de six heures; à 6–10 h de travail focalisé par semaine, l’ordre de grandeur est de 13–34 semaines selon le rythme. L’attente, les revues, les coûts et les congés ne sont pas inclus.

Les extensions anomalies/alertes ne sont pas chiffrées faute d’un audit de données et de protocole par tâche. Une enveloppe distincte de 16–32 h est donnée pour une intégration CI/CD/staging simple si un dépôt, un runner et une cible existent déjà; elle n’est pas incluse au total MVP. La production n’est ni estimée ni promise.

## 7. Limites, sécurité de preuve et état de réalisation

- V3 décrit une cible de conception. Aucun code produit, entraînement, évaluation de dataset, scan, transfert, installation de service, publication ou déploiement n’a été effectué pour produire les livrables documentaires.
- Aucun dataset ni modèle n’a été téléchargé ou traité dans cette révision.
- Les tests produit R14 ne sont pas déclarés exécutés; le cahier n’en change aucun statut.
- `R5` demeure strictement `RAW_CODE_ONLY`; `result=-1/1` reste opaque. Aucun artefact R5 non-Markdown n’a été lu, haché ou parsé.
- Aucun jeu de données interne n’est présumé disponible. Les usages internes et les cibles de déploiement ne sont pas réputés autorisés du seul fait de leur mention dans le cahier.
- Les sources techniques et de données reprises dans la bibliographie V3 proviennent de la recherche documentaire déjà revalidée le 1er novembre 2026 dans la note stratégique V2; aucune nouvelle recherche Web n’a été lancée pour cette reconstruction. Les pages dynamiques seront revalidées au moment d’une implémentation.
- Le rapport et les documents de référence ne remplacent aucun original. La V2, son PDF transmis, la V0.1, R3–R7, R14, R15, R16 et la roadmap restent distincts et conservés.

## 8. Livrables de cette révision

- [Cahier des charges EM MLOps Deploy V3 — DOCX](CAHIER_DES_CHARGES_EM_MLOPS_DEPLOY_V3.docx)
- [Source éditable V3 — Markdown](CAHIER_DES_CHARGES_EM_MLOPS_DEPLOY_V3.md)
- [Rapport de révision comparative — présent fichier](RAPPORT_REVISION_CAHIER_DES_CHARGES_EM_MLOPS_DEPLOY.md)

