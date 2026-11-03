# Journal de recherche — EM MLOps Deploy

**État courant (28-10-2026) :** R5 reste incomplète; mapping sémantique `result` inconnu et `RAW_CODE_ONLY` (`-1`/`1`) seul permis. Le run assistant-side distinct autorisé sous DEC-040 a réussi (SRC-117); métriques acceptées par l’utilisateur uniquement pour documentation `RAW_CODE_ONLY` (Q-038 résolue dans cette portée); aucun run PC par l’assistant. Workspace organisé sous `Blueprint/` après SRC-118/DEC-041; migration locale `PASS`. La recherche publique R6 a été réalisée sous DEC-042/SRC-119–126. Après confirmation séparée SRC-127/DEC-043, le rapport R5 et le JSON de paramètres ont passé un contrôle local de taille/SHA-256 (`MATCH`, SRC-128); aucun autre fichier R5 n’a été contrôlé. R6 reste `IN PROGRESS`, sans outil/registre/manifeste opérationnel ni test end-to-end. Q-031–033 et droits/provenance restent ouverts; Q-038 est résolue uniquement pour l’acceptation documentaire `RAW_CODE_ONLY`; Q-040 est un point de diligence DVC; Q-041 attend la validation de la shortlist R7 et les faits de plateforme/owner. R7 : recherche publique/read-only et shortlist conditionnelle sous SRC-131/DEC-046; aucune technologie sélectionnée et aucune exécution opérationnelle. R10 : l’utilisateur a accepté la portée documentaire comparatrice seulement sous SRC-178/DEC-050; aucune adoption/scan. R11 : autorisée sous SRC-179/DEC-051 pour prix publics illustratifs et inventaire vierge; livrables remis pour revue, QA documentaire bornée PASS, aucun provider ou scénario retenu. R12 : documentation neutre/générique autorisée sous DEC-052/053/SRC-199–200; trois livrables conceptuels remis pour revue, fondés sur R1–R11, sans recherche composant-spécifique; aucun choix final, API réelle, service, intégration active ou ADR. R13 : documentation UX préliminaire autorisée sous DEC-054/SRC-201; références officielles W3C d’accessibilité SRC-202–204 consultées; wireframes textuels et registre vide; aucune session/utilisateur ou UI. Rôles restent inconnus; tous les critères d’accessibilité sont `REVIEW REQUIRED / NOT RUN`; parcours critiques non approuvés avant R14. Q-053–064 et les gates R1–R12 restent ouverts. R16 : dossier v1.1 finalisé en documentation seulement sous DEC-057/058 et SRC-207/217. La recommandation MVP, les options/fallbacks et six comparaisons pondérées sont harmonisés dans BPL-118–127; le statut de préparation est `PRÊT SOUS RÉSERVE`, sans approbation du directeur. Les 25 exigences R15 restent candidates; Q-074/Q-075 et RSK-089/090 ouverts. Les revalidations SRC-208–216 restent read-only ciblées; aucun nouveau dépôt, aucune transmission au directeur et aucun autre artefact R5 non-Markdown consulté. Aucun test/code produit, service, compte, achat, accès entreprise, transfert, publication, DNS, exposition ou déploiement. Les entrées ci-dessous conservent leur portée historique.

## 2026-10-26 — R0 : audit initial et proposition du Plan directeur

**Objectif :** reconstituer le contexte, comparer le blueprint et le prompt maître, relever les incohérences et proposer le plan de recherche.  
**Documents examinés :** `uploads/BLUEPRINT_EM_MLOPS_DEPLOY.md` (v0.1, daté du 24-10-2026) ; `uploads/PROMPT_RECHERCHE_EM_MLOPS_DEPLOY.md` (v1.0, sans date dans le document).

**Actions exécutées :** lecture des deux pièces ; consultation des pages publiques Accueil, Cybersécurité & Recherche, À propos et Prestations ; rédaction de l’audit, du plan directeur et des registres initiaux.

**Résultats clés :** terminologie harmonisée en EM MLOps Deploy ; distinction entre entraînement de démo et fonction produit ; déploiement réel contrôlé attendu, mais cible/autorisation non définies ; mentions publiques de produits non assimilées à des preuves techniques.

**Contrôles :** lecture documentaire PASS ; pages publiques consultées PASS (portée limitée) ; GitHub détaillé NOT RUN ; analyses de versions/licences/prix/vulnérabilités NOT RUN ; tests et déploiement NOT RUN ; validation du directeur NOT RUN.

## 2026-10-26 — R1 : découverte métier et inventaire documentaire

**Autorisation :** l’utilisateur a approuvé la poursuite du travail documentaire conformément au plan. Cette autorisation a été interprétée comme le démarrage de R1 uniquement.

**Objectif :** consolider les besoins, utilisateurs et ressources à partir des informations accessibles, sans inventer de faits internes.

**Actions réellement exécutées :**
- Reprise des informations classées dans le prompt maître et le blueprint.
- Réutilisation des pages officielles consultées le même jour en R0 comme contexte public, avec leurs limites inchangées.
- Recherche Web ciblée pour tenter d’identifier un lien GitHub public de l’entreprise : `site:emconsultingbenin.com GitHub EM Consulting Benin dépôt code` et `EM Consulting Benin GitHub organization repository official`.
- Le résultat le plus visible était un profil nommé EMSCompany, sans preuve d’affiliation à EM Consulting Benin ; il n’a pas été attribué à l’entreprise ni audité. Aucun dépôt officiel n’a été confirmé.
- Création de `02-recherche-metier/ETAT_DES_LIEUX_BESOINS.md`, `INVENTAIRE_RESSOURCES.md` et `QUESTIONS_DIRECTEUR.md`.
- Mise à jour du registre des questions et des sources.

**Résultats établis :**
- Les objectifs généraux et les attentes de démonstration sont fournis dans le prompt maître, mais le processus métier réel n’est pas confirmé.
- Les rôles du blueprint restent hypothétiques.
- Aucun modèle, dataset, dépôt, compte, environnement, outil précis, budget ou délai n’a été communiqué.
- Les mentions de Kaggle et d’« Aginity » ne prouvent ni l’accès ni l’adéquation ; le produit Aginity exact reste à identifier.
- Aucun lien GitHub officiel n’a pu être confirmé. Une recherche sans résultat probant ne prouve pas l’absence d’un compte ou dépôt.

**Statut R1 : PARTIEL / BLOQUÉ POUR VALIDATION DU COMMANDITAIRE.** Le besoin et l’inventaire sont documentés avec des statuts explicites, mais les réponses du directeur/référent et les ressources internes manquent.

**Contrôles :** recherche Web de découverte PASS (résultat insuffisant pour confirmer un compte) ; audit de dépôt GitHub NOT RUN ; entretien avec le directeur NOT RUN ; tests code/modèle/sécurité/performance NOT RUN ; déploiement NOT RUN.

**Point de contrôle :** ne pas démarrer R2 avant décision explicite de l’utilisateur. Options : fournir des réponses/documents autorisés pour compléter R1, ou accepter les inconnues comme BLOQUÉES et autoriser la progression documentaire avec le scénario de repli restrictif.

## 2026-10-26 — consolidation recherche-led avant R2 (R2 non commencée)

**Autorisation / limite :** l’utilisateur a demandé de reprendre les questions, hypothèses et décisions R1, d’effectuer d’abord la recherche publique et de produire la consolidation ainsi qu’une fiche détaillée R2, puis de s’arrêter. Cette instruction autorise la consolidation documentaire seulement. Elle ne transforme pas la validation interne R1 en validation du directeur et n’autorise pas R2, le développement, l’accès à des données internes ou un déploiement.

**Sources publiques consultées :** nouvelles pages publiques d’EM Consulting (formations, contact, catalogue matériel) ; enregistrements officiels SGG des lois 2017-20 et 2020-35 ; PDF du Code et ressources APDP (fichiers récupérés partiellement) ; conditions et documentation Kaggle ; pages Coginiti/Aginity ; fiches UCI de Phishing Websites et PhiUSIIL et résumé de l’article source PhiUSIIL ; guide d’architecture MLOps Google Cloud ; revue systématique et étude qualitative MLOps ; documentation et pages de dépôt/release MLflow, Kubeflow Pipelines, BentoML et FastAPI ; deux dépôts GitHub publics de projets phishing utilisés comme exemples/pistes uniquement. Les entrées détaillées et leurs limites sont SRC-011 à SRC-045 dans `REGISTRE_SOURCES.md`.

**Résultats de recherche repris :**
- Les pages publiques de l’entreprise donnent un contexte commercial/formation/cybersécurité, mais ne démontrent aucun système ou actif interne. Une page de contact expose des champs personnels ; le formulaire n’a pas été soumis et aucun backend n’a été vérifié.
- Les fiches UCI indiquent une différence de taille, d’ancienneté et de contrat d’entrée entre Phishing Websites (2015, caractéristiques pré-calculées) et PhiUSIIL (2024, URL et caractéristiques de pages web). Les licences affichées sont CC BY 4.0 avec attribution. Aucun dataset n’a été téléchargé ou testé.
- Un dépôt communautaire rapporte un risque potentiel de fuite d’étiquettes/collecte dans PhiUSIIL. Cette allégation n’a pas été reproduite ; elle est enregistrée comme piste d’audit R5, pas comme fait.
- Les conditions Kaggle actives consultées datent du 22-06-2025 ; la section 06 restreint les Services à l’usage propre, interne, personnel et non commercial et exclut leur utilisation au bénéfice d’un tiers. Recommandation : ne pas utiliser Kaggle pour un projet au bénéfice de l’entreprise sans exception écrite ou termes différents.
- Aginity Workbench n’est plus disponible selon l’éditeur ; Coginiti Data Workbench est décrit comme IDE SQL/données, non comme plateforme MLOps.
- La comparaison publique des outils soutient une voie légère (pipeline simple, tracking/registry candidat, serving séparé, validation humaine) et reporte Kubernetes/KFP, multi-tenant et réentraînement automatique jusqu’à preuve du besoin.
- Les sources béninoises/APDP sont identifiées, mais le texte consolidé actuel et l’applicabilité à un scénario concret n’ont pas été étudiés complètement. Aucun avis de conformité n’est émis ; R2 reste à faire après autorisation.

**Livrables et registres mis à jour :** `03-recherche-gouvernance/CONSOLIDATION_PRE_R2.md`, `FICHE_PREPARATION_R2.md`, `REGISTRE_SOURCES.md` (SRC-011 à SRC-045), `REGISTRE_DECISIONS.md` (DEC-008 à DEC-012), `REGISTRE_QUESTIONS_OUVERTES.md` (classement A/B/C, Q-015/Q-016), `REGISTRE_RISQUES.md` (RSK-015 à RSK-020). Les documents R1, l’index et le plan sont complétés par un addendum de séquencement dans le même tour.

**Non exécuté :** analyse complète de la loi consolidée ; avis juridique ; audit approfondi de dépôts, dépendances, licences tierces ou vulnérabilités ; clonage/exécution d’un dépôt tiers ; téléchargement/analyse/entraînement d’un dataset ; tests logiciels du projet, modèle, performance ou sécurité ; accès à un dépôt privé, système, compte, DNS ou cloud d’entreprise ; création de comptes/services ; déploiement ; validation du directeur. Seuls des scripts ponctuels de maintenance documentaire et de QA des liens/identifiants ont été exécutés. Aucun PASS de test produit ou de conformité n’est revendiqué.

**Point de contrôle :** R1 demeure partielle pour la validation interne. La consolidation pré-R2 est remise pour revue ; R2 n’a pas commencé. Arrêt ici, dans l’attente de l’autorisation explicite de l’utilisateur pour R2.

## 2026-10-26 — contrôle qualité documentaire pré-remise

- Vérification des liens Markdown relatifs dans les 14 fichiers sous `docs/` : **0 lien local cassé**.
- Contrôle de continuité et d’unicité : SRC-001–SRC-045, DEC-001–DEC-012, Q-001–Q-016 et RSK-001–RSK-020 ; aucun doublon ni trou dans les séquences.
- Vérification de la structure des lignes des quatre registres : **0 ligne mal formée** ; tous les identifiants de source cités dans les livrables sont enregistrés.
- Les contrôles sont documentaires uniquement : pas de tests du logiciel, du modèle, de sécurité, de performance ou de déploiement ; aucun PASS de ces catégories n’est revendiqué.
- La fiche était marquée PRÉPARÉE — NON DÉMARRÉE et l’index indiquait que R2 n’avait pas commencé à la date de ce contrôle pré-R2 ; ces états historiques ont été remplacés après l’autorisation R2 et la clôture ci-dessous.

## 2026-10-26 — R2 : gouvernance, données et confidentialité

**Autorisation / périmètre :** feu vert explicite utilisateur pour les six lots documentaires R2 (R2-A à R2-F) uniquement. R3, accès aux données/systèmes internes, implémentation, publication et déploiement restent non autorisés. Aucune approbation du directeur n’a été enregistrée.

**R2-A — flux et actifs :** créé `03-recherche-gouvernance/MATRICE_FLUX_DONNEES_AUTORISATIONS.md`. Décrit les flux potentiels chargement, prétraitement, entraînement, registre/artefact, inférence, logs/monitoring, sauvegarde/suppression, service tiers et publication ; distingue contenu, features/labels, modèle/artefacts, métadonnées, identifiants et logs. Les scénarios UCI/synthétiques/internes/externe/Web sont conditionnels ; tous les faits internes non confirmés restent `INCONNU / BLOCKED`.

**R2-B — droit béninois :** téléchargé depuis le SGG le PDF officiel de la loi 2017-20 (247 pages), extrait textuellement avec avertissement OCR les pages ciblées 141–184 et contrôlé la définition à partir des pages extraites. Images du PDF relues visuellement pour les pages 6, 7, 17, 19, 20, 155, 156, 162, 163, 168, 180 et 183 ; cela ne constitue pas une revue complète du Code. Consulté la loi 2020-35, le catalogue SGG (pages de lois 1–20), des textes 2024–2026, les décisions Constitutionnelles et le portail Journal officiel. Créé `REGISTRE_EXIGENCES_JURIDIQUES.md`; versions, articles, portée et réserves inscrits sous `SRC-046–048` et `SRC-054–061`, `SRC-066`. Relevé également l’articulation à faire confirmer entre les délais de réponse des art. 420 et 437 (question Q-025 / risque RSK-029). Effet interne/publication de Malabo, statut du texte CEDEAO révisé et exhaustivité du corpus restent non résolus.

**R2-C — APDP :** récupéré les trois chunks du guide pratique 2021 et les trois chunks du guide 2022 ; consulté les procédures, droits, outils, délibérations affichées et pages/API des formulaires (13 métadonnées sur 3 pages). Guides distingués de la loi ; divergence du délai « deux mois » de la page pratique et art. 412 consignée. Les PDFs liés aux formulaires/annexes n’ont pas été lus et aucune demande n’a été déposée. Références `SRC-049–053`, `SRC-065`.

**R2-D — licences/services/transferts :** reconsulté les conditions Kaggle (version affichée 22-06-2025) et sa politique de confidentialité (date d’effet affichée 05-02-2024) ; consulté les fiches UCI Phishing Websites et PhiUSIIL, les conditions CC BY 4.0 et les fiches licences candidates antérieures. Aucun fichier de dataset téléchargé, aucune licence de fichier/dépendance auditée, aucune API ou région cloud sélectionnée, aucune donnée envoyée à Kaggle ou tiers. Références `SRC-021`, `SRC-025–027`, `SRC-062–063` et sources outils précédentes.

**R2-E — sécurité/gouvernance :** consulté les références NIST/OWASP et décrit dans `MATRICE_EXIGENCES_CONTROLES.md` les obligations conditionnelles vs recommandations, propriétaires à confirmer et preuves attendues. Aucun contrôle IAM, secret, réseau, artefact, log, backup, incident ou exploitation n’a été testé ; les référentiels restent volontaires. Références `SRC-007`, `SRC-008`, `SRC-064`.

**R2-F — conclusion :** créé `REGLES_DONNEES_ET_CONFIDENTIALITE.md`, `MATRICE_ACTIONS_R2.md`, `BILAN_R2.md` et `FICHE_PREPARATION_R3.md`. R2 terminée sur le plan documentaire avec réserves ; arrêt après R2, R3 non autorisée.

**Registres mis à jour :** `REGISTRE_SOURCES.md` prolongé de `SRC-046` à `SRC-066` (prochain `SRC-067`) ; `REGISTRE_DECISIONS.md` jusqu’à `DEC-016` ; `REGISTRE_QUESTIONS_OUVERTES.md` jusqu’à `Q-025` ; `REGISTRE_RISQUES.md` jusqu’à `RSK-029` ; `INDEX.md` et fiche R2 alignés sur la clôture ; ce journal mis à jour.

**Résultats/limites :** aucune donnée personnelle/confidentielle/propriétaire de projet n’a été traitée ; aucune ressource interne, dépôt privé, compte, endpoint, DNS ou environnement n’a été accédé. La recherche du JO n’a retourné aucun numéro confirmé ; zéro résultat n’est pas preuve d’absence. Le Code n’est pas une consolidation authentifiée et n’a pas été lu intégralement. Aucun avis juridique, avis APDP, audit technique ou constat de conformité n’est revendiqué.

**Non exécuté :** téléchargement/audit d’un dataset, entraînement/évaluation, code produit, audit de dépôt/dependances complètes, tests de sécurité/performance, formulaire APDP, création de compte, envoi à un service, publication, déploiement ou validation du directeur.

**Point d’arrêt :** R2 documentaire terminée. Attendre une nouvelle autorisation explicite pour toute phase ultérieure ; la présente autorisation ne vaut pas consentement d’accès interne, permission de données/publication/déploiement, ni validation du directeur.

## 2026-10-26 — clôture R2 et préparation documentaire pré-R3 (sans démarrer R3)

**Instruction / portée :** l’utilisateur a demandé le bilan explicite de R2 et la préparation documentaire pour R3, sans lancer la phase complète, coder, télécharger/traiter des données, conduire d’expérience, contacter le directeur, accéder à l’interne, publier ou déployer. L’instruction est consignée sous `DEC-019` ; elle n’est pas une autorisation R3.

**Bilan R2 :** complété `03-recherche-gouvernance/BILAN_R2.md` pour récapituler les objectifs et recherches effectués, les six lots, critères/limites, sources R2, recommandations, décisions prises et en attente, livrables et arrêt. La clôture documentaire R2 reste avec réserves ; aucune conformité n’est attestée.

**Pages officielles EM Consulting reconsultées :** accueil, À propos, cybersécurité, prestations, formations et catalogue matériel (catalogue récupéré sur trois chunks). Résultats enregistrés SRC-068–073 ; traitement comme autoprésentation publique, sans inférer ressources, clients, contrats, disponibilité, matériel détenu ou intégration EM MLOps. Les compteurs contradictoires de la page À propos ne sont pas validés.

**Réponse EM-AUTH :** enregistrée en SRC-067 comme contexte transmis par l’utilisateur, exclusivement EM-AUTH. Les thèmes disponibles (problème, utilisateurs/environnements, sécurité adaptative, contraintes d’usage, ambition régionale, ordre de développement) ont été comparés un par un aux besoins et sources MLOps. Aucune fonctionnalité ou exigence EM-AUTH n’est importée. Le détail verbatim n’étant pas inscrit au workspace, l’analyse ne fabrique aucun seuil/persona/mécanisme.

**Repères techniques :** consultés Rules of ML, ML Test Score, guide scikit-learn d’évaluation, pages dédiées de métriques précision/rappel/F1 et guide des pièges/fuites ; enregistrés SRC-074–078 avec limites de chunks/portée. Ils soutiennent des options de cadrage, pas des seuils ou une exécution.

**Préparation R3 :** créé `03-recherche-gouvernance/ANALYSE_PREPARATOIRE_R3_CONTEXTE_EM_AUTH.md`, reproduisant les dix questions, classant faits/principes/hypothèses/inconnues, comparant C0–C3 et simulation/entraînement limité/hybride, proposant des métriques et un repli, reliant Q-001–Q-025 et présentant la fiche de R3 selon le plan directeur. Orientation provisoire C1 avec C0 comme repli et hybride comme option de démo — non approuvée ; aucun dataset n’a été téléchargé/audité et aucun entraînement n’a eu lieu. `FICHE_PREPARATION_R3.md` a été alignée et conserve ses questions.

**Registres :** `REGISTRE_SOURCES.md` va maintenant de SRC-001 à SRC-078 (prochain SRC-079) ; `REGISTRE_DECISIONS.md` jusqu’à DEC-019 ; `REGISTRE_QUESTIONS_OUVERTES.md` conserve Q-001–Q-025, avec les statuts humains maintenus ; `REGISTRE_RISQUES.md` jusqu’à RSK-032 ; `INDEX.md`, `FICHE_PREPARATION_R2.md` et le présent journal alignés sur le statut réel.

**Non exécuté :** aucun code, téléchargement ou traitement de données, entraînement, benchmark, test, questionnaire/entretien/contact du directeur, compte/dépôt, accès à un environnement interne, sélection fournisseur, publication ou déploiement.

**Point d’arrêt au moment de l’analyse préparatoire :** bilan R2 et préparation documentaire pré-R3 livrés ; R3 n’était alors pas autorisée. L’instruction ultérieure de l’utilisateur est consignée ci-dessous.

## 2026-10-26 — R3 : Cas d’usage, objectifs et indicateurs

**Autorisation / portée :** l’utilisateur a explicitement donné son feu vert à R3 et validé les recommandations préparatoires pour le projet (DEC-020/021). Aucune autorisation n’a été donnée pour contacter le directeur, accéder à des systèmes internes, télécharger/traiter des datasets, entraîner, coder, publier ou déployer. R3 a donc été menée au niveau recherche documentaire et livrables.

**Recherche documentaire :** reconsulté les pages officielles UCI pour Phishing Websites et PhiUSIIL. Enregistré les métadonnées sous SRC-079/080 : C1 (11 055 instances, 30 caractéristiques entières, fiche déposée en 2015, CC BY 4.0; UCI mentionne les limites de fiabilité des jeux de données de phishing) ; C2 (235 795 instances, 54 caractéristiques, URLs/pages Web, dépôt 2024, fichier cité de 54,2 MB, CC BY 4.0). Aucune archive ou donnée n’a été téléchargée ; schémas complets, labels dans le fichier, doublons, provenance et fuite non audités.

**Livrables R3 :** créé `02-recherche-metier/CHOIX_CAS_USAGE_DEMO.md` et `OBJECTIFS_ET_KPI.md`, ainsi que `BILAN_R3.md` et `FICHE_PREPARATION_R4.md`. C1/UCI est recommandé comme cas documentaire principal, C0 synthétique comme repli, stratégie hybride comme chemin de démo conditionnel. Comparaison séparée des familles de cas (phishing/anomalies/alertes), des candidats de données (C0–C3) et des méthodes d’entraînement. Les KPI modèle (matrice de confusion, mesures par classe, courbe PR) sont séparés des KPI de plateforme (provenance, rejouabilité, approbation, cycle), sans seuil chiffré inventé.

**Résultats/limites :** R3 est clôturée documentairement avec réserves d’approbation métier. La validation utilisateur accepte la direction de cadrage, mais ne vaut ni décision du directeur, ni autorisation du dataset, ni validation juridique, ni seuil métier. Le jeu reste non téléchargé/non audité ; aucun entraînement, benchmark ou test n’a eu lieu. C3 est bloqué, C2 différé, données internes et métriques terrain inconnues.

**Registres :** sources SRC-001–080 (prochain SRC-081) ; décisions DEC-001–022 ; questions Q-001–025 (arbitrages humains non clos par inférence) ; risques RSK-001–032 ; index et fiche de préparation R3 alignés sur l’autorisation et la clôture.

**Point d’arrêt à la clôture de R3 (26-10-2026) :** R3 documentaire réalisée. **À cette date, R4 n’était pas autorisée.** Présenter bilan R3 et fiche R4 ; attendre une autorisation explicite avant R4. Aucune action d’accès, donnée, code, expérience, publication ou déploiement n’est accordée.


## 2026-10-26 — R4 : Paysage MLOps et comparaison d’approches/outils

**Autorisation / portée :** l’utilisateur a explicitement autorisé la phase documentaire R4 et ses lots R4-A à R4-F (DEC-023). Aucun feu vert R5/R6/R7 ; aucune autorisation d’installation, test, benchmark, accès interne, téléchargement/audit de données, code, entraînement, contact du directeur, achat, publication ou déploiement.

**Recherche documentaire effectuée :**
- Reconsultation MLflow Tracking/Model Registry et release 3.17.2 du 21-10-2026 ; différenciation de tracking, versions/lineage/aliases, backend et limites de gouvernance.
- Reconsultation Kubeflow Pipelines overview/getting started et release 2.17.3 du 22-10-2026 ; workflows en conteneurs sur Kubernetes et nécessité d’un backend conforme.
- Consulté BentoML Services et release 1.4.40 du 23-10-2026, licence du dépôt Apache-2.0 ; note de version sur certifi/uv liée à une compromission d’AC.
- Consulté guide FastAPI de conteneurisation et release 0.162.0 du 23-10-2026 ; distingué framework d’API du tracking/orchestration/registry.
- Reconsulté Kaggle Terms affichées actives le 22-06-2025 ; restrictions de service au bénéfice d’un tiers séparées des droits d’un dataset.
- Consulté pages Aginity/Coginiti : Aginity Workbench n’est plus disponible au téléchargement/licence ; Coginiti Data Workbench est un IDE data/SQL, prix affiché 189 USD/utilisateur/an pour une licence individuelle, offre entreprise sur devis.
- Revu les canaux de support publiés pour MLflow, KFP, BentoML et FastAPI ; l’aperçu de prix/support BentoML n’a pas rendu son contenu en récupération directe et reste à revalider. Aucun supporteur ou SLA n’est confirmé pour EM Consulting.
- Comparaison qualitative des coûts build/buy/hybrid sans inventer de devis, dimensionnements ou TCO.

**Livrables créés :**
- `05-recherche-mlops/ETAT_DE_L_ART_MLOPS.md` (paysage, besoins R3, versions/licences et shortlist conditionnelle).
- `05-recherche-mlops/MATRICE_OPTIONS_MLOPS.md` (critères éliminatoires, coverage par couche, build/buy/hybrid et coûts relatifs).
- `05-recherche-mlops/OUTILS_KAGGLE_AGINITY.md` (conditions et identité produit).
- `05-recherche-mlops/BILAN_R4.md` et fiche préparatoire `02-recherche-metier/FICHE_PREPARATION_R5.md` (R5 proposée, mais non démarrée).
- `REGISTRE_SOURCES.md` complété avec SRC-081–095 ; décisions ajoutées jusqu’à DEC-025, questions Q-026/027, risques RSK-033–035 ; index/journal et notes historiques R3 mis à jour.

**Résultat documentaire :** recommandation conditionnelle à étudier : runner simple + MLflow OSS pour tracking/registry et gate humain, serving reporté à R7, KFP réservé à V2 si besoins/cluster démontrés. Aucun outil n’est adopté ni stack approuvée par l’utilisateur/directeur. Coûts précis, ressources, backend, identité, support et cible interne restent inconnus. Voir `05-recherche-mlops/BILAN_R4.md`.

**Contrôles de non-exécution :** pages et releases officielles consultées ; versions/licences principales datées. `INSTALL/TEST/BUILD/CODE/DATA_DOWNLOAD/DATA_AUDIT/BENCHMARK/INTERNAL_ACCESS/PURCHASE/CONTACT_DIRECTOR/PUBLISH/DEPLOY` = NOT RUN. Revue SBOM/CVE exhaustive = NOT RUN, réservée à R10. QA documentaire PASS : liens locaux `docs/**/*.md` sans chemin cassé, structure des tableaux cohérente, registres séquentiels SRC-001–095 / DEC-001–025 / Q-001–027 / RSK-001–035 ; liens externes non testés. Voir BILAN_R4.md.

**Point d’arrêt à la clôture R4 :** R4 documentaire clôturée avec réserves ; **à cette date, R5 n’était pas encore autorisée**. L’utilisateur a ensuite lancé R5, décision documentée dans l’entrée ci-dessous (DEC-026). L’autorisation ultérieure ne lève pas les permissions distinctes pour données, machine, expérience, code/environnement ou déploiement.


## 2026-10-26 — R5 : Données, modèle, entraînement et évaluation

**Autorisation / portée :** l’utilisateur a explicitement demandé de passer au sprint R5, selon R5-A–R5-E (DEC-026). Sa condition R5-B impose que l’audit du fichier se fasse uniquement si l’artefact est explicitement autorisé ; R5-D conditionne l’exécution à des autorisations distinctes de phase, fichier, machine et code/environnement. R5-A et R5-C documentaires peuvent progresser. R6/R7 restent non autorisées.

**Recherche documentaire R5-A :**
- Reconsulté l’entrée UCI `Phishing Websites` (id 327) et l’API metadata, sans suivre ni appeler le lien de données : noté DOI, créateurs déclarés, sources de collecte déclarées, champs publics et versions/fichiers listés (SRC-096).
- Revu la notice du dépôt University of Huddersfield, son déposant/créateurs et les représentations ARFF/PDF listées ; aucun fichier n’a été ouvert/téléchargé (SRC-097).
- Consulté le legal code CC BY 4.0 et la privacy notice UCI ; consigné les limites de la licence, obligations d’attribution et différence entre l’avis du site UCI et la confidentialité du contenu dataset (SRC-098–099).
- Constat : la page UCI et le dépôt institutionnel listent plusieurs artefacts/version/formats ; le fichier exact n’est pas choisi. CC BY 4.0 est une licence publique écrite dans la mesure des droits du licensor ; pas d’autorisation interne EM ou de droits amont complets confirmés. C1 reste `BLOCKED` pour téléchargement/audit.

**Livrables R5 créés :**
- `04-recherche-ml-et-donnees/STRATEGIE_DATASET_MODELE_DEMO.md` — source, provenance, licence, variantes d’artefact et repli C0 documentaire.
- `04-recherche-ml-et-donnees/PLAN_ENTRAINEMENT_EVALUATION.md` — protocole candidat de split, preprocessing, baselines et mesures, conditionnel à l’audit.
- `04-recherche-ml-et-donnees/PREUVES_EXPERIENCE_MODELE.md` — statuts `NOT RUN/BLOCKED`, sans métriques inventées.
- `04-recherche-ml-et-donnees/BILAN_R5.md` — état partiel des lots et gates ; `02-recherche-metier/FICHE_PREPARATION_R5.md` mise à jour.
- Registres actualisés : SRC-096–099, DEC-026, Q-027–029, RSK-036–038, index/journal.

**Contrôles de non-exécution :** `DOWNLOAD/OPEN_DATA_FILE/DATA_AUDIT/SYNTHETIC_GENERATION/CODE/INSTALL/TRAIN/TEST/BENCHMARK/METRIC_CALCULATION/INTERNAL_ACCESS/PUBLISH/DEPLOY` = NOT RUN. Aucune donnée réelle ou synthétique n’a été générée ; aucun fichier de données ni document décrivant les caractéristiques n’a été téléchargé/inspecté.

**QA documentaire R5 : PASS (26-10-2026)** — aucun lien Markdown local cassé dans `docs/**/*.md`, tableaux cohérents, registres séquentiels sans doublon : SRC-001–099, DEC-001–026, Q-001–029, RSK-001–038. Liens externes non testés exhaustivement.

**Point de contrôle à cette étape du 26-10-2026 :** R5 était partielle, non clôturée. R5-B restait `BLOCKED` jusqu’au choix et à l’autorisation écrite de l’artefact exact ; R5-D et R5-E restaient `NOT RUN` jusqu’aux gates d’environnement/code/exécution. Ces statuts ont été actualisés après l’autorisation UCI `data.csv` et l’audit R5-B consignés dans l’entrée du 27-10-2026 ci-dessous.


## 2026-10-27 — Recommandation de fichier R5 et informations poste

**Message utilisateur à cette étape (27-10-2026, avant la confirmation ultérieure du fichier) :** l’utilisateur indique valider les recommandations générales R5, demande de choisir l’artefact le plus approprié parmi les variantes et transmet la sortie OS Windows. Interprétation consignée sous DEC-028 : accord général sur l’orientation méthodologique, mais aucun artefact précis ni périmètre de téléchargement/audit n’était encore explicitement autorisé. Cette situation a été modifiée par l’autorisation spécifique de `data.csv` consignée dans l’entrée R5-B plus récente ci-dessous ; cela ne vaut toujours pas permission R5-D.

**Vérification documentaire complémentaire :** la page actuelle UCI id 327 liste `Training Dataset.arff` (782,1 KB), `.old.arff` (166,9 KB), un document de caractéristiques, et un lien ZIP de 987,5 KB ; la fiche actuelle annonce 11 055 instances/30 features (SRC-096). L’aperçu indexé de la route UCI historique annonce 2 456 instances/30 attributs, alors que l’ouverture de cette route redirige vers la fiche actuelle. Aucun lien de données/ZIP n’a été ouvert ; la relation du décompte ancien à `.old.arff` n’est pas confirmée (SRC-100).

**Recommandation enregistrée :** l’orientation initiale DEC-027 (ARFF courant) a été révisée après inspection de l’API metadata, qui expose le lien exact `data_url=https://archive.ics.uci.edu/static/public/327/data.csv`. DEC-029 recommande maintenant ce CSV direct comme candidat pratique pour Windows/Python, sans prétendre qu’il est identique au fichier ARFF. `.old.arff` et les fichiers Huddersfield ne sont pas recommandés comme source principale tant que leurs versions restent inconnues. Aucune performance ne peut être inférée du format seul.

**Poste rapporté (SRC-101) :** Windows 11 Pro, version 10.0.26300, build 26300. CPU/RAM/GPU/architecture/Python/espace libre et autorisations non communiqués. Un petit pipeline DummyClassifier/logistique devrait être léger sur CPU, mais aucun environnement n’a été autorisé ou exécuté.

**Mises à jour :** DEC-027–029, SRC-100/101, Q-028/029, RSK-036/039, stratégie de dataset, plan d’évaluation, preuves, fiche R5, bilan R5 et index révisés. **QA documentaire PASS (27-10-2026)** : 0 lien Markdown local cassé, 0 bloc de tableau à colonnes incohérentes, séquences sans doublon SRC-001–101 / DEC-001–029 / Q-001–029 / RSK-001–039. Liens externes non audités exhaustivement.

## 2026-10-27 — Inventaire PowerShell et préparation R6

**Demande utilisateur :** fournir des commandes exactes PowerShell pour modèle matériel, CPU, RAM, Python et capacités connexes ; prendre en compte Google Colab ; préciser la suite et préparer une fiche si la phase suivante est R6.

**Phase suivante selon le Plan directeur, à la date de cette préparation (27-10-2026) :** R6 — « Tracking, artefacts, registre et provenance », dépendante de R4–R5. R5 n’était alors pas clôturée (R5-B `BLOCKED`, R5-D/E `NOT RUN`) ; le bon choix était une fiche de préparation et les prérequis, pas le démarrage de R6. L’audit R5-B ultérieur actualise l’état de R5-B, mais la demande de préparation n’équivaut toujours pas à un feu vert R6.

**Livrables préparatoires créés :**
- `04-recherche-ml-et-donnees/COMMANDES_INVENTAIRE_PC_POWERSHELL.md` — commandes en lecture seule pour OS, modèle, CPU, RAM, GPU, disque, Python/paquets et Git. Elles n’ont pas été exécutées par l’assistant.
- `05-recherche-mlops/FICHE_PREPARATION_R6.md` — objectifs, lots, métadonnées candidates, options, dépendances, critères, gates et distinction préparation/autorisation.
- `04-recherche-ml-et-donnees/BILAN_R5.md` addendum et `01-pilotage/INDEX.md` mis à jour.

**Colab :** traité comme un notebook hébergé et service externe ; aucun compte/runtime ouvert, aucun dataset transféré. L’évaluation des conditions, du stockage, de la région, des accès et l’autorisation de transfert restent nécessaires avant tout upload (Q-022, RSK-040).

**Registres :** Q-030 consigne le feu vert R6 en attente ; RSK-040 consigne le risque de transfert cloud. R6 reste `NON AUTORISÉE / NON DÉMARRÉE` jusqu’à clôture de R5 et autorisation explicite.

**QA documentaire PASS (27-10-2026)** après ajout des fiches : liens Markdown locaux sans cible manquante, tableaux à colonnes cohérentes et registres séquentiels sans doublon SRC-001–101 / DEC-001–029 / Q-001–030 / RSK-001–040. Aucune exécution PowerShell, ouverture de dataset, installation, entraînement ou session Colab n’a eu lieu.

## 2026-10-27 — Audit R5-B autorisé et synchronisation des livrables

**Autorisation exacte :** l’utilisateur a sélectionné et autorisé par écrit l’URL UCI API `https://archive.ics.uci.edu/static/public/327/data.csv` pour téléchargement et audit local R5-B. Cette permission ne s’étend pas à `Features.docx`, aux ARFF/ZIP/autres fichiers, à un transfert vers Colab, à l’installation de paquets ou à l’entraînement. L’utilisateur indique que le protocole général R5-C a été validé auprès du responsable métier/technique ; aucune extrapolation du mapping de `result` à partir de sources secondaires.

**Téléchargement et audit réellement effectués :**
- Téléchargé vers `data/raw/uci_phishing_327_data.csv` : 800 200 octets, SHA-256 `35dd9aa6870643c292d68343d926869095292a7406d198305cae7435069b59c2` ; source/provenance et limites consignées sous SRC-102 et `data/raw/README.md`.
- Audit en lecture seule dans l’espace de travail isolé de la conversation, Python 3.13.16, bibliothèque standard `csv` ; pas sur le HP de l’utilisateur, aucun paquet installé, aucun Colab.
- 11 055 lignes × 31 colonnes ; pas de cellule vide ou non entière. `result` brut : `-1` 4 898 et `1` 6 157 ; aucune classe sémantique n’a été associée.
- 5 849 lignes complètes uniques ; 2 637 groupes de lignes entièrement identiques, 5 206 répétitions excédentaires ; 5 785 vecteurs de features distincts ; 2 614 groupes répétés couvrant 7 884 lignes ; 64 vecteurs ont les deux codes cibles, 357 lignes.
- Le rapport `04-recherche-ml-et-donnees/AUDIT_FICHIER_UCI_API_DATA_CSV.md` indique les limites : l’absence d’URL brute dans ce CSV ne prouve pas l’absence de risque amont ; l’équivalence avec les ARFF n’a pas été testée. Aucun split, modèle, score ou métrique n’a été calculé.

**Conséquence de protocole :** ne pas réaliser un split aléatoire par lignes ; conserver chaque vecteur exact dans un seul groupe/split, y compris les 64 groupes à labels conflictuels. Pas de déduplication/réconciliation sans règle justifiée et accord. Une source UCI primaire autorisée reste requise pour mapper les codes. La machine, le code/environnement, les dépendances et l’entraînement nécessitent des permissions distinctes ; R5-D/E restent `NOT RUN`.

**Synchronisation documentaire :** actualisés `BILAN_R5.md`, `STRATEGIE_DATASET_MODELE_DEMO.md`, `PLAN_ENTRAINEMENT_EVALUATION.md`, `PREUVES_EXPERIENCE_MODELE.md`, `02-recherche-metier/FICHE_PREPARATION_R5.md`, la fiche de préparation R6, `REGISTRE_SOURCES.md` (SRC-102/103 déjà consignées), le point de contrôle Q-021/Q-028/Q-029, l’index et l’état courant de ce journal. Q-028 est résolue pour le seul fichier et la portée R5-B. R6 reste non autorisée.

**Contrôles de non-exécution :** aucun dictionnaire UCI, ARFF ou ZIP téléchargé ; aucun split, code ML, installation, entraînement, benchmark, calcul métrique, accès interne, transfert cloud ou publication. Le PC de l’utilisateur n’a pas été accédé ; ses sorties matérielles sont déclaratives sous SRC-103.

**QA documentaire post-synchronisation — PASS (27-10-2026) :** contrôlé 38 fichiers Markdown, 97 liens Markdown locaux sans cible manquante, 83 blocs de tableaux sans incohérence, séquences sans trou ni doublon SRC-001–103 / DEC-001–029 / Q-001–030 / RSK-001–040. À la date de ce contrôle, avant l’autorisation et la consultation du DOCX officiel, `SRC-104` était seulement le prochain identifiant à créer dans l’index, le registre Sources et cette note ; la séquence a ensuite été prolongée par SRC-104 dans l’entrée ultérieure ci-dessous. La copie du CSV fait 800 200 octets et son SHA-256 correspond au registre/audit : `35dd9aa6870643c292d68343d926869095292a7406d198305cae7435069b59c2`. Liens externes, droits, provenance amont, mesures de modèle et exactitude de toute sortie d’inventaire locale non vérifiés par ce QA. Aucun test/entraînement de modèle n’a été effectué.

## 2026-10-27 — R5 : source primaire autorisée, protocole confirmé ; R6 différée

**Séquencement décidé par l’utilisateur :** après avoir demandé de passer à R6, l’utilisateur a choisi de terminer/lever les gates R5 d’abord, puis a choisi de résoudre ces gates avant de clôturer la phase. En conséquence, R6 est différée et aucun lot R6-A–F n’a été lancé. R5 reste ouverte.

**Autorisations supplémentaires R5 :**
- L’utilisateur a autorisé spécifiquement le téléchargement et la lecture du document officiel UCI `Phishing Websites Features.docx` (dataset 327), limité à ses descriptions de features et au codage de `result` ; voir DEC-031.
- L’utilisateur confirme la règle de split : grouper par vecteur exact des 30 caractéristiques, garder les groupes conflictuels ensemble, sans déduplication/réconciliation silencieuse ; viser 70/15/15 au niveau groupe seulement si faisable et arrêter sinon.
- Ces permissions n’autorisent toujours pas le training, l’installation, le code, l’accès au HP, Colab ou un autre fichier.

**Action effectuée sur le document officiel :**
- L’UCI actuel liste le document de caractéristiques et le dossier de fichiers renvoie vers `/machine-learning-databases/00327/` ; le document officiel a été récupéré à `https://archive.ics.uci.edu/ml/machine-learning-databases/00327/Phishing%20Websites%20Features.docx`.
- Fichier `data/raw/uci_phishing_327_features_authorized.docx`, 38 995 octets ; SHA-256 `f6f9326f45659a7b5ef947fa744cec2c379dbea17de56d34436312407faca43c` ; provenance, portée et limite consignées sous SRC-104 et dans `data/raw/README.md`.
- Lecture du texte OOXML avec `zipfile` et `xml.etree` de la bibliothèque standard Python 3.13.16. Le document décrit les caractéristiques/règles qualitatives, mais ne définit pas la variable cible `result` ni la correspondance des codes `-1` et `1` aux classes. Les termes « phishing »/« legitimate » dans des règles descriptives par feature ne sont pas utilisés comme mapping de target. Les exemples URL et coordonnées personnelles dans le document ne sont pas reproduits.
- Pas d’autre document, ARFF, ZIP ou article téléchargé/consulté pour ce mapping.

**Résultat / gates :** le mapping sémantique demeure inconnu, conformément à la consigne de ne pas extrapoler de sources secondaires. La règle groupée est confirmée, mais aucun split n’a été construit ; le traitement/reporting analytique des 64 groupes contradictoires et la faisabilité des supports restent à vérifier avant un éventuel run autorisé. R5-D/E restent `NOT RUN`.

**Registres et livrables actualisés :** SRC-104 ajouté ; DEC-030 consigne le séquencement R5 d’abord et DEC-031 l’autorisation du DOCX/règle groupée ; Q-021 et Q-030 actualisées ; RSK-038 précisée. Révisés `BILAN_R5.md`, audit R5-B, stratégie, plan, preuves, fiche de préparation R5/R6, index et README de données. Le prochain identifiant source est SRC-105 ; prochain DEC-032.

**Prochaine étape :** obtenir une autre référence primaire autorisée qui établit le mapping, ou décider de garder les codes bruts et de clôturer R5 avec l’état exact. Avant tout training, permissions distinctes de machine, code/environnement, installation et exécution. Reprendre R6 seulement après clôture de R5.

**QA documentaire post-mise à jour — PASS (27-10-2026) :** contrôlé 38 Markdown, 99 liens locaux sans cible manquante, 84 blocs de tableaux cohérents ; séquences sans trou/doublon SRC-001–104 / DEC-001–031 / Q-001–030 / RSK-001–040 et aucune référence vers un identifiant absent (les mentions de prochains identifiants sont exclues). Le CSV et le DOCX ont les tailles/SHA-256 consignés dans leurs rapports et README. Liens externes, provenance/droits amont et sorties PC non vérifiés par ce QA. Aucun split, code de modèle, installation, entraînement, benchmark, métrique, Colab ou accès au PC de l’utilisateur n’a eu lieu.

## 2026-10-27 — R5 : consultation de l’article original autorisée ; mapping toujours inconnu

**Autorisation et périmètre :** l’utilisateur a autorisé séparément la consultation de l’article original de Mohammad, Thabtah et McCluskey, uniquement pour vérifier le codage de `result` (DEC-032). Les sources secondaires n’ont pas été utilisées pour établir le mapping ; aucun autre document de données ou artefact UCI/Huddersfield n’a été consulté ou téléchargé.

**Source primaire consultée :** la notice officielle du dépôt University of Huddersfield `https://eprints.hud.ac.uk/id/eprint/16229/` identifie l’article de 2012 et fournit une version acceptée en accès libre. Le PDF a été lu en ligne à `https://eprints.hud.ac.uk/id/eprint/16229/1/The_7th_ICITST_2012_Conference_-An_Assessment_of_Features_Related_to_Phishing_Websites_using_an_Automated_Technique.pdf`. La notice IEEE `https://ieeexplore.ieee.org/document/6470857` a été consultée pour vérifier le titre/publication ; la page publique n’expose qu’une partie du texte. Aucune copie locale du papier n’a été conservée (SRC-105).

**Constat :** l’article traite de règles de caractéristiques et d’une collecte expérimentale de 2 500 URL dans son contexte ; il ne relie pas les codes `-1`/`1` à la variable `result` du CSV UCI actuel (11 055 lignes), ni ne démontre que son jeu expérimental correspond à cet export. Les libellés qualitatifs ne sont pas transposés aux codes observés. Le mapping reste donc inconnu.

**Synchronisation :** DEC-032 consigne l’autorisation et son exécution ; SRC-105 ajouté ; Q-021 actualisée ; RSK-038 actualisée pour les deux sources primaires consultées. RSK-026 a été corrigée après l’audit du CSV (suppression du faux état « aucun fichier inspecté ») ; RSK-039 a été corrigée pour citer l’inventaire SRC-103 et maintenir son statut déclaratif. Les livrables R5, R6 préparatoire, INDEX, registres et bilan ont été synchronisés. **QA post-synchronisation — PASS (27-10-2026)** : 38 fichiers Markdown sous `docs/`, 99 liens locaux valides sans cible manquante, 84 tableaux Markdown valides sans rangées incohérentes, séquences continues sans trou/doublon SRC-001–105 / DEC-001–032 / Q-001–030 / RSK-001–040, 0 référence locale d’identifiant absente. Les empreintes CSV/DOCX concordent avec le registre/README ; l’article n’a pas de copie locale. Cette QA ne vérifie pas les liens externes, les droits/provenance amont, ni les déclarations de l’inventaire PC.

## 2026-10-27 — R5 : choix d’une nouvelle source primaire à fournir

L’utilisateur a choisi la voie consistant à fournir/autoriser une autre source primaire pour le mapping de `result` (DEC-033). Il n’a pas encore indiqué l’URL, le DOI ni le document exact. Le choix n’autorise donc pas de recherche large, ni la consultation ou le téléchargement d’un artefact indéterminé. Aucune source ni aucun fichier supplémentaire n’a été consulté ; les codes `-1`/`1` restent bruts et le mapping sémantique inconnu. Aucun split, entraînement, métrique ou transfert n’a été effectué. R6 reste différée.

**QA documentaire après DEC-033 — PASS (27-10-2026) :** 38 fichiers Markdown sous `docs/` ; 99 liens locaux valides, 0 cible manquante ; 84 tableaux Markdown valides, 0 rangée incohérente ; séquences sans trou/doublon SRC-001–105 / DEC-001–033 / Q-001–030 / RSK-001–040 ; 0 référence locale d’identifiant absente. Hashes/taille CSV et DOCX conformes. Les liens externes, les droits/provenance amont et l’inventaire PC ne sont pas validés par cette QA.

**État / prochain choix à l’étape précédente :** R5 restait ouverte ; R5-D/E `NOT RUN`; aucun split, entraînement, installation, métrique ou transfert n’avait eu lieu. Le choix initial d’attendre une autre source est devenu historique après la déclaration SRC-106 et l’autorisation DEC-034 consignées dans l’entrée R6 ci-dessous.

## 2026-10-27 — R6-A–F : conception documentaire autorisée et livrée

**Autorisation / séquencement :** l’utilisateur confirme ne pas disposer d’un document exact établissant le mapping de `result` dans le CSV UCI actuel et demande de conserver ce point comme inconnu. Il autorise ensuite expressément le travail documentaire R6-A–F malgré l’état R5 non résolu (SRC-106, DEC-034). Cette instruction supersède le report R6 de DEC-030 sans clôturer R5. R5-D/E restent `NOT RUN`; aucun split, modèle, run ou résultat n’existe.

**Recherche documentaire effectuée pour la comparaison et les contrôles candidats :** reconsulté les pages officielles MLflow Tracking/Model Registry, tracking server, artifact store et basic HTTP auth ; DVC versioning/remote-storage/experiments ; OWASP Secure AI/ML Model Ops ; documentation Python 3.11 `pickle`. Références ajoutées SRC-107–110. Ces pages sont des descriptions/recommandations d’éditeurs/organisme, pas des preuves d’architecture ou de contrôle interne ; les pages « latest » sont dynamiques. Aucun test d’outil ou audit interne n’a eu lieu.

**Livrables R6 produits :**
- R6-A : `05-recherche-mlops/SCHEMA_METADONNEES_R6.md` et `schema_metadata_r6.json` ; dictionnaire et règles conditionnelles proposés, sans exemple de run.
- R6-B : `05-recherche-mlops/MANIFESTE_INTEGRITE_R6.md` ; champs et procédure candidats, non exécutés. Hash identité binaire ≠ provenance, licence, sécurité ou approbation.
- R6-C : `05-recherche-mlops/REGISTRE_ETATS_R6.md` ; cycle d’états/transitions proposé, aucune entrée ou transition activée.
- R6-D : `05-recherche-mlops/COMPARAISON_OUTILS_R6.md` ; comparaison manifest + stockage, MLflow OSS (shortlist R4 à revalider), DVC OSS (comparateur versioning justifié). Aucune adoption, installation ou test.
- R6-E : `05-recherche-mlops/WORKFLOW_R6.md` ; workflow source → run → évaluation → artefact → revue, sans run fictif/réel.
- R6-F : `05-recherche-mlops/SECURITE_EXPLOITATION_R6.md` ; contrôles candidats, preuves attendues et risques ; aucun contrôle interne revendiqué.
- Synthèse/suivi : `05-recherche-mlops/BILAN_R6.md` et `FICHE_PREPARATION_R6.md` actualisée.

**Synchronisation :** mis à jour `INDEX.md`, `REGISTRE_SOURCES.md` (SRC-106–110), `REGISTRE_DECISIONS.md` (DEC-034 ; DEC-033 historique/supersédée), `REGISTRE_QUESTIONS_OUVERTES.md` (Q-021/Q-030 actualisées, Q-031–033 ajoutées), `REGISTRE_RISQUES.md` (RSK-041–045), `BILAN_R5.md`, `AUDIT_FICHIER_UCI_API_DATA_CSV.md`, `STRATEGIE_DATASET_MODELE_DEMO.md`, `PLAN_ENTRAINEMENT_EVALUATION.md`, `PREUVES_EXPERIENCE_MODELE.md` et `02-recherche-metier/FICHE_PREPARATION_R5.md`. Les documents R5 rappellent le mapping inconnu, les codes bruts, les permissions distinctes et le fait que R6 n’est pas une clôture R5.

**QA documentaire post-synchronisation R6 — PASS (27-10-2026) :** Python bibliothèque standard uniquement, aucun paquet installé ; 45 fichiers Markdown sous `docs/`, 138 liens Markdown locaux vérifiés, 0 cible manquante ; 91 tableaux repérés hors blocs de code, 0 ligne de largeur incohérente ; JSON Schema R6-A syntaxiquement parse par `json` (pas de validateur JSON Schema externe ni validation sémantique complète) ; registres continus sans doublon SRC-001–110 / DEC-001–034 / Q-001–033 / RSK-001–045 ; 0 référence à un ID non enregistré après exclusion des mentions explicites du prochain ID ; tailles/empreintes des fichiers R5 autorisés correspondent : CSV 800 200 octets, SHA-256 `35dd9aa6870643c292d68343d926869095292a7406d198305cae7435069b59c2` ; DOCX 38 995 octets, SHA-256 `f6f9326f45659a7b5ef947fa744cec2c379dbea17de56d34436312407faca43c`. Le premier contrôle de références avait signalé SRC-111 uniquement parce qu’il apparaissait comme pointeur explicite « prochain identifiant » dans le registre/index ; après exemption de ces pointeurs, la séquence/citations passe sans ID manquant. Aucun lien externe, permission/licence amont, système interne, sécurité, compatibilité ou performance n’est validé par cette QA.

**Non exécuté / point d’arrêt à ce moment, avant la clarification SRC-112 :** aucune installation, configuration, test ou adoption d’outil ; aucun compte/service/stockage interne accédé ; aucun code, split, run, entraînement, métrique, artefact de modèle, Colab, transfert, publication ou déploiement. R5 reste incomplète/bloquée sur `result` ; les codes `-1`/`1` restent bruts. R6-A–F sont livrées au niveau documentaire seulement. Le statut et la portée ont été précisés ensuite dans l’entrée suivante.

## 2026-10-27 — Demande de complétion R5 et préparation R7

**Instruction utilisateur (SRC-111, DEC-035) :** l’utilisateur valide les recommandations concernant les questions ouvertes R5, demande de terminer R5, de rédiger la fiche de préparation R7 et autorise des implémentations/tests et autres actions si nécessaires. Cette autorisation générale est notée ; le choix exact d’utilisation des codes de label, la machine/workspace, les dépendances/installations et la portée de l’exécution doivent être explicités avant l’entraînement ou des tests techniques. Aucun accès au HP utilisateur n’est possible depuis l’espace de travail de l’assistant. Aucun transfert Colab/cloud n’est déduit.

**Fiche préparatoire R7 :** créée `05-recherche-mlops/FICHE_PREPARATION_R7.md` sur la base de la définition R7 du Plan directeur. Elle distingue simulation, démonstration réelle contrôlée et production ; propose des portes pour cible, artefact, évaluation, package, revue humaine, test non-production, exposition contrôlée, retrait et rollback. La fiche n’est pas le workflow/deployment plan R7 final ; elle ne prétend à aucune cible, owner, endpoint ou contrôle interne et ne lance pas R7.

**Questions ajoutées :** Q-034 demande si R5 peut être évaluée avec `result` comme codes bruts `-1`/`1`, sans claim « phishing/légitime » ; Q-035 demande la portée exacte d’exécution R5 (workspace, machine, installation de dépendances, training/tests sur le seul CSV audité) ; Q-036 clarifie si l’autorisation générale concerne R5 seulement ou des tests de prototype R7. RSK-046 suit le risque d’une interprétation trop large de l’autorisation générale. Aucun choix supplémentaire de label ou de cible n’est inféré.

**Synchronisation R5/R7 :** `BILAN_R5.md`, l’audit CSV, la stratégie dataset, le plan d’évaluation, les preuves d’expérience, la fiche de préparation R5, l’index, registres et journal mis à jour pour indiquer l’aval général et les précisions encore manquantes ; R5-D/E restent `BLOCKED / NOT RUN`. Q-021 garde `result` inconnu. La fiche `FICHE_PREPARATION_R7.md` est listée dans l’index et liée depuis le bilan R5.

**QA documentaire post-synchronisation — PASS (27-10-2026) :** Python standard library seulement ; 46 fichiers Markdown sous `docs/`, 140 liens locaux sans cible manquante, 93 tableaux sans rangée incohérente ; JSON R6-A syntaxiquement valide sans validateur externe ; registres continus/sans doublon SRC-001–111 / DEC-001–035 / Q-001–036 / RSK-001–046 ; 0 référence d’ID absente en excluant les pointeurs explicites du prochain identifiant ; taille/SHA-256 du CSV et DOCX R5 conformes. Les liens externes, autorisations d’exécution, droits amont, contrôles internes, conformité, sécurité, performances et comportement d’outils ne sont pas validés par cette QA.

**État au moment de cette entrée :** aucun fichier de données réutilisé pour entraînement, aucun code écrit/exécuté, aucun package installé, aucun split, modèle, métrique, benchmark, service, endpoint, accès système, transfert ou déploiement. Q-034–Q-036 sont alors en attente ; les clarifications et livrables du tour suivant sont consignés ci-dessous.

## 2026-10-27 — Clarification des réponses R5/R7 et préparation du script local

**Réponse utilisateur (SRC-112, DEC-036) :** l’utilisateur choisit `RAW_CODE_ONLY`, c’est-à-dire traiter `result` seulement comme codes opaques `-1`/`1` et n’émettre aucune interprétation phishing/légitime ; il demande un script et des instructions pour l’exécuter lui-même sur son PC, sans accès distant de l’assistant ; R7 demeure limitée à sa fiche de préparation. Aucun accord d’installation de dépendances, de transfert cloud/Colab, de test/prototype R7 ou de déploiement n’est ajouté.

**Registres synchronisés :** SRC-112 et DEC-036 ajoutés ; Q-034 résolue pour raw-code-only ; Q-035 partiellement résolue (PC utilisateur, aucun accès distant/installation; NumPy déclaré mais non vérifié; script à remettre/exécuter) ; Q-036 résolue (R7 préparation seulement). RSK-046 partiellement atténué. Q-021, index, registres, bilan/audit/plan/stratégie/preuves R5, fiche R5 et fiche R7 mis à jour pour distinguer l’inconnue sémantique de la voie raw-code autorisée.

**Livrables code/instructions :** créé `scripts/r5_local_raw_code_eval.py` (NumPy existant + bibliothèque standard seulement) et `docs/04-recherche-ml-et-donnees/GUIDE_EXECUTION_LOCALE_R5.md`. Le script vérifie SHA-256/taille/comptes exacts, préserve les groupes de vecteurs de 30 caractéristiques et les conflits, exige un preview avant l’entraînement, nécessite la même graine/CSV/script via un fichier `split_preview.json` cohérent, n’effectue aucune requête réseau, n’installe rien et n’écrit que des rapports agrégés et des paramètres JSON localement. Métriques par codes bruts uniquement ; no mapping. R7 reste documentaire.

**Vérification exécutée par l’assistant :** parsing AST du script avec la bibliothèque standard Python — PASS (syntaxique seulement). Le script v0.1.0 livré a le SHA-256 `be432a4541a21d9f37927af73257eb203bb12a91117970c8053c74f28f4584ce`. **Non exécuté :** le script n’a pas été importé/lancé ; aucun CSV chargé par le nouveau script, aucun split, modèle, score, test de runtime, installation, accès au PC utilisateur, cloud, service ou déploiement. R5 reste ouverte en attente du run réel et de la revue des résultats de l’utilisateur.

**QA documentaire/statique post-clarification — PASS (27-10-2026) :** 47 fichiers Markdown sous `docs/` (50 au total workspace), 153 liens locaux vérifiés/0 cassé, 98 tableaux/0 largeur incohérente ; JSON R6-A syntaxiquement valide ; script AST parse PASS sans import/exécution ; registres continus sans doublon ni référence manquante SRC-001–112 / DEC-001–036 / Q-001–036 / RSK-001–046 ; SHA-256 CSV/DOCX/script conforme. Aucun lien externe, droit amont, sécurité/comportement logiciel, NumPy du PC ou résultat modèle n’est validé.

## 2026-10-27 — Diagnostic PowerShell et preview assistant-side R5

**Signal utilisateur :** capture/transcription du PC Windows rapporte Python 3.11.9, NumPy 2.2.1, CSV de 800 200 octets et seed12000 (non vérifiés indépendamment). L’invocation `.\r5_local_raw_code_eval.py` depuis la racine échoue car le fichier se trouve dans `scripts\` ; l’argument `12000` a aussi été fourni comme valeur `--preview-report`, alors que ce champ doit être le chemin JSON du preview généré. Aucun script/preview local n’a donc été créé. Le guide a été corrigé pour utiliser `py -3.11 .\scripts\r5_local_raw_code_eval.py` depuis la racine extraite et pour réutiliser le chemin réel du JSON dans l’étape d’entraînement.

**Contrôle comparatif autorisé (SRC-113, DEC-037) :** exécution côté assistant du script sur la copie workspace du seul CSV autorisé, avec `--seed 12000 --preview-only`. La première exécution v0.1.0 a révélé un défaut d’arrondi flottant : train/validation/test = 4049/868/868 groupes au lieu d’attribuer le dernier groupe train selon l’arrondi attendu. Aucun modèle ou score n’a été lancé. Le script a été corrigé pour utiliser `Decimal` et `ROUND_HALF_UP`, puis versionné v0.1.1 ; AST parse PASS et SHA-256 `6c58d5ea75f303432f32b762ffb06166953281e9848e8a97645e02c943b189f2`.

**Preview v0.1.1 rerun :** rapport agrégé conservé dans `results/r5_split_preview_assistant_seed_12000.json`, SHA-256 `534c5ff618ff9db3a2cac28e343027e36f0a8b1373057e944283be4878fdaebd`. Groupes train/validation/test = `4050/868/867` (`70,0086/15,0043/14,9870 %`) ; lignes = `7711/1688/1656` (`69,7512/15,2691/14,9796 %`). Supports bruts `-1/1` : train `3407/4304`, validation `801/887`, test `690/966`; groupes conflictuels préservés `44/8/12` (64). Ces nombres décrivent uniquement une prévisualisation agrégée du split ; aucune ligne individuelle n’est reproduite, aucun modèle n’a été entraîné et aucun score/métrique n’existe. Les codes `-1`/`1` ne sont pas interprétés.

**État/gate :** l’utilisateur doit lire et accepter/rejeter le preview avant tout entraînement. Le PC utilisateur n’a pas été utilisé par l’assistant ; ni installation, transfert cloud/Colab, publication, ni R7 prototype/test n’ont eu lieu. Le rapport n’autorise pas à lancer le modèle avant la revue.

**Contrôle de reproductibilité assistant-side :** rerun de la commande `--preview-only` avec le même CSV autorisé, script v0.1.1 et seed12000 vers un dossier temporaire distinct. Le JSON est identique au rapport conservé à l’exception de `created_at_utc`; les groupes, lignes, supports, conflits, hashes/versions et statut `NOT_RUN` concordent. Toujours aucun entraînement/modèle/métrique.

**QA documentaire finale — PASS (27-10-2026) :** 47 fichiers Markdown sous `docs/` (50 workspace), 163 liens locaux vérifiés/0 cassé, 102 tableaux/0 largeur incohérente ; JSON R6-A parse ; AST script PASS ; registres continus sans doublon ni référence absente SRC-001–113 / DEC-001–037 / Q-001–036 / RSK-001–046. Empreintes CSV/script/preview conformes aux livrables ; preview reproductible hors horodatage. Cette QA ne valide pas le PC/NumPy, droits amont, liens externes, sécurité/performance, contrôles internes ni aucun résultat modèle. Les documents R5, statuts R6/R7, index, registres et journal ont été synchronisés ; le preview doit être accepté/rejeté par l’utilisateur avant toute suite.

## 2026-10-28 — Audit structurel du workspace et proposition Blueprint

**Portée exécutée :** inventaire structurel de référence de 58 fichiers (53 873 216 octets), contrôle SHA-256 sans doublon binaire exact, identification des rôles/phases/statuts apparents, relations et limites de versionnement; revue de la racine et des chemins de liens. Aucun contenu n’a été déplacé, renommé, fusionné, supprimé ou publié. Aucun dossier `Blueprint/`, README racine, manifeste, changelog, `.git` ou configuration de dépendances n’existait dans le snapshot avant les livrables d’audit.

**Livrables créés :** `docs/05-recherche-mlops/R6_WORKSPACE_INVENTORY.csv`, `R6_WORKSPACE_AUDIT_REPORT.md`, `R6_DOCUMENTATION_NAMING_CONVENTION.md` et `R6_WORKSPACE_MIGRATION_PLAN.md`. L’inventaire de base inclut 58 fichiers; il est complété par les trois documents d’audit, tandis que le CSV s’exclut lui-même. État `DRAFT/PROPOSAL`, architecture à valider; aucune migration appliquée. Les origines des documents sources `uploads/`, de la consolidation pré-R2 et de l’analyse pré-R3 restent `PHASE_A_CONFIRMER` lorsque la phase de production n’est pas explicitement établie.

**Constats de précaution :** le PDF de loi sous extension `.bin` est un PDF de 51 227 149 octets; le texte associé est un dérivé. La capture `uploads/image-1.png` montre une ancienne erreur de commande et un chemin PC, pas le preview local réussi rapporté ensuite (SRC-114). Aucun doublon binaire exact trouvé; les recouvrements de contenu ne sont pas fusionnés. QA de liens non finalisée: comptes antérieurs 163 et 159 non réconciliés. La lecture critique intégrale de tous les corps, la revue juridique des droits, l’audit secrets/sécurité, la vérification du PC et des systèmes internes ne sont pas faits.

**Synchronisation de gouvernance :** source registry mis à jour sur SRC-114 et prochain SRC-115; RSK-039 corrigé pour refléter le preview PC rapporté sans prétendre l’avoir vérifié; Q-037 ouvert pour validation de l’architecture et du plan; RSK-047 ouvert sur les risques de migration. Les registres/rapport et INDEX restent à synchroniser sur les livrables de l’audit et la QA finale.

**R5 maintenue :** les previews assistant-side et PC rapporté seed12000 concordent; `result` reste codes opaques `-1`/`1`; aucune acceptation explicite du split ni entraînement/modèle/score. L’essai d’entraînement PC reste bloqué car `12000` a été saisi comme chemin `--preview-report`; aucun accès distant, aucune installation ni transfert cloud. R7 fiche préparatoire seulement.

**Suivi — synchronisation pré-DEC-040 du 28-10-2026 (état historique) :** `INDEX.md`, `REGISTRE_QUESTIONS_OUVERTES.md` (Q-037), `REGISTRE_RISQUES.md` (RSK-047), `REGISTRE_SOURCES.md` (SRC-114; prochain SRC-115), `BILAN_R6.md` et les fiches R6/R7 ont alors été synchronisés avec l’audit. QA alors courante : 50 Markdown sous `docs/`, 170 liens locaux détectés/0 cible cassée, 56 cibles locales, 7 liens externes non testés; 99 tableaux détectés/0 incohérence de largeur dans les rangées contrôlées; séquences SRC-001–114, DEC-001–037, Q-001–037, RSK-001–047 continues sans doublon/trou. JSON syntaxique et AST du script vérifiés; aucun entraînement ni runtime pendant cette QA, qui précédait le GO DEC-040. **Aucune migration appliquée**; l’inventaire comptait alors 61/61 chemins présents et tailles/SHA-256 conformes. Cette photographie est historique; voir l’addendum post-run pour l’état courant.

## 2026-10-28 — Acceptation du split R5 et approbation de base Blueprint

**Réponse utilisateur (SRC-115) :** après la question de revue, l’utilisateur accepte explicitement le split seed12000 (DEC-039). Cette réponse ne donne pas de GO d’entraînement : la question indiquait que toute exécution modèle exige une autorisation distincte; aucun modèle, entraînement, score ou métrique n’a été lancé. `result` reste raw-code-only et les codes `-1`/`1` restent opaques.

L’utilisateur approuve l’architecture fonctionnelle et la convention Blueprint comme **base** (DEC-038), décide que le CSV/DOCX/PDF/texte dérivé et la capture PC restent hors de `Blueprint/` et du dépôt Git, et classe les deux documents de `uploads/` comme sources centrales, non livrables de phase, avec origine `PHASE_A_CONFIRMER`. Les documents historiques pré-R2/pré-R3 restent séparés. Il n’a pas donné le GO de migration : un mapping ancien→nouveau final et une autorisation explicite restent requis. Aucun déplacement, renommage, fusion, suppression, commit ou publication n’a eu lieu.

**Synchronisation immédiatement après cette réponse (état pré-DEC-040) :** SRC-115 enregistré, prochain SRC-116; DEC-038/039 ajoutées; Q-037 partiellement résolue (base approuvée, mapping/GO en attente); RSK-046/047 actualisés. À ce point, les documents de statut R5/R6/R7, l’INDEX, l’inventaire et le plan de migration restaient à resynchroniser/QA, et aucun run modèle n’avait encore été effectué. Ces tâches et l’état R5 ont ensuite été actualisés dans les entrées postérieures.

**Suivi post-décision — synchronisation et QA documentaire du 28-10-2026 :** `data/raw/README.md` et les statuts R5/R6/R7 ont été actualisés; les descriptions de la décision DEC-037 et du risque RSK-039 reflètent maintenant l’acceptation du split sans laisser entendre qu’elle autorise un entraînement. L’INDEX, le rapport et le plan Blueprint, la convention de nommage et les métadonnées de l’inventaire ont été alignés sur DEC-038/039. Les choix confirmés sont appliqués aux propositions de classement seulement; aucun déplacement ni renommage n’a eu lieu.

**QA post-synchronisation pré-run — PASS (snapshot antérieur au GO DEC-040) :** 62 fichiers au workspace (50 Markdown sous `docs/`); 170 liens Markdown locaux, 56 cibles locales distinctes, 0 cible cassée; 7 liens externes non testés; 99 tableaux détectés sous `docs/`, 0 incohérence de largeur par contrôle léger. Séries continues sans doublon/trou : SRC-001–115, DEC-001–039, Q-001–037, RSK-001–047. Les deux JSON alors présents étaient syntaxiquement valides; AST du script R5 vérifié sans exécution; aucun modèle n’avait encore été exécuté à ce point chronologique. Inventaire : 61/61 ressources présentes, tailles et SHA-256 alors synchronisés. Cette QA ne valide ni les liens externes, ni les droits/licences, ni le contenu métier intégral, ni sécurité/contrôles internes, ni PC/NumPy; elle est historique et a été remplacée par la QA après le run.

**Portes à l’issue de cette synchronisation pré-run (état ensuite actualisé) :** aucun GO distinct d’entraînement R5 n’avait encore été donné; le GO de migration Blueprint restait absent. `result` demeure codes opaques `-1`/`1`. Le mapping final devait encore confirmer le placement du preview JSON agrégé et le traitement des deux historiques pré-R2/pré-R3. Le run assistant-side a ensuite été autorisé/exécuté sous DEC-040/SRC-117; le GO migration reste en attente. Aucun déplacement, renommage, fusion, suppression, commit ou publication n’a eu lieu.

## 2026-10-28 — Run R5 assistant-side sous DEC-040

**Périmètre et autorisation :** après acceptation du split exact seed12000 (SRC-115/DEC-039), l’utilisateur a donné un GO explicite limité au seul CSV UCI API `data.csv`, au split accepté et au script v0.1.1 existant, pour un run assistant-side `RAW_CODE_ONLY` et métriques agrégées (DEC-040/SRC-116). Aucun autre dataset, mapping sémantique, modification du script, installation, cloud/Colab, transfert, publication ou action R7 n’était inclus.

**Exécution réellement effectuée :** commande autorisée lancée dans l’espace sandbox assistant le 28-10-2026 à `2026-10-28T00:17:40Z`, Python 3.13.16 / NumPy 2.3.5. CSV exact, empreintes et preview seed12000 validés `PASS`; régression logistique L2 `C=1.0` convergée en 9 itérations, baseline majoritaire du code brut `1`. Le run a réussi (SRC-117). Le script et son SHA-256 `6c58d5ea75f303432f32b762ffb06166953281e9848e8a97645e02c943b189f2` sont inchangés. Aucun run modèle n’a été exécuté par l’assistant sur le PC; pas d’installation/transfert.

**Résultats et limites :** train accuracy/balanced accuracy/log-loss `0.943717 / 0.941935 / 0.136167`; validation `0.920024 / 0.919120 / 0.176025`; test `0.945652 / 0.943892 / 0.145559`, supports bruts test `-1/1 = 690/966`, matrice vraie-lignes/prédit-colonnes `[[644,46],[44,922]]`. Baseline majoritaire test : accuracy `0.583333`, balanced accuracy `0.5`. Ces mesures prédisent exclusivement les codes opaques `-1`/`1`, n’établissent pas une performance phishing/légitime et attendent la revue utilisateur (Q-038); mapping `UNKNOWN`.

**Provenance des artefacts :** rapport `results/r5_raw_code_run_20261028T001740Z/run_report.json`, SHA-256 `201564be8e919a1e3d3c57a43c4924ceab4896108584dd11f02f05aec1eef812`; paramètres `model_parameters.json`, SHA-256 `09d282d81689314d590f5042c134a1cb9ef3c5d9feea5736874dbef65dbe9323`. Après génération, le rapport a été corrigé du `record_type=local_user_run` codé en dur par le script afin d’indiquer `assistant_side_run`; le champ source est conservé et la correction expliquée. Aucune modification du script. SRC-117 consigne l’exécution; DEC-040 marquée exécutée; Q-038 et RSK-048 ajoutées/actualisées; documents R5/R6/R7 synchronisés. Le preview JSON distinct conserve `model_run_status=NOT_RUN`, qui ne décrit que ce preview, pas le run séparé.

## 2026-10-28 — QA finale après run R5 et synchronisation documentaire

QA structurelle non destructive après mise à jour des docs R5/R6/R7, registres, journal et inventaire; aucun nouvel entraînement ni runtime du script pendant cette QA. Résultat : 64 fichiers workspace, dont 50 Markdown sous `docs/`; 179 liens locaux inline vers 58 cibles distinctes, 0 cible cassée et 7 liens externes non testés; 99 séparateurs de tableaux, 0 incohérence de largeur contrôlée. Registres continus sans doublon ni trou : SRC-001–117, DEC-001–040, Q-001–038, RSK-001–048. Quatre JSON syntaxiquement valides; AST du script v0.1.1 valide sans exécution. Les six empreintes R5 de référence (CSV, DOCX, script, preview, rapport, paramètres) concordent. Après recalcul de l’inventaire, les **63/63 ressources** existent et leurs tailles/SHA-256 concordent; aucun chemin non inventorié ou périmé et aucun doublon binaire exact. Les 7 liens externes ne sont pas testés; droits, contenu métier intégral, sécurité, environnement PC/NumPy, contrôles internes et approbations restent hors de portée de cette QA.

## 2026-10-28 — Migration locale vers `Blueprint/` et arrêt avant recherches R6/R7

**Autorisation et périmètre :** la directive maîtresse utilisateur, enregistrée SRC-118/DEC-041, remplace le gate antérieur pour l’organisation documentaire locale : audit, mapping, déplacement/renommage, mise à jour des références/liens, indexation et QA sont autorisés. Elle ne vaut pas autorisation GitHub, publication, commit/push, accès/installation système, compte, DNS, achat, service exposé, déploiement ou code produit. Elle exige l’arrêt après le bilan/plan; recherches restantes R6 et R7 non lancées.

**État observé avant migration :** absence de `Blueprint/` et `.git`; arborescence `data/raw/`, `docs/`, `results/`, `scripts/`, `uploads/`; 64 fichiers après l’inventaire/audit, dont le CSV d’inventaire historique s’excluait lui-même. Les types, tailles et rôles ont été examinés, notamment la signature PDF du fichier `.bin`, les JSON de sortie, la source DOCX et la capture PC. Le détail et les limites figurent dans `14_RAPPORTS_ET_TRANSITIONS/R6_BILAN_REMISE_EN_ORDRE.md`.

**Migration effectuée :** 64 fichiers existants déplacés/renommés sous l’unique racine `Blueprint/`, selon une organisation fonctionnelle et le préfixe `R{PHASE}_...`. Les 63 ressources du manifeste pré-migration ont toutes passé les contrôles taille/SHA-256 au déplacement; l’inventaire a été conservé en archive. Les liens Markdown locaux ont été recalculés; aucune fusion ou suppression de livrable. Le PDF `.bin` a été renommé `.pdf` sur la base de son format réel. `PHASE_A_CONFIRMER` a été conservé pour les origines incertaines; le document EM-AUTH est rangé à part, sans transfert de contenu en exigence MLOps. Le mapping détaillé est dans `14_RAPPORTS_ET_TRANSITIONS/R6_MATRICE_MIGRATION.csv`; point d’entrée courant dans `MANIFEST.md`/`INDEX.md`.

**Statut et QA :** l’opération documentaire locale est `PASS` selon ses critères d’intégrité, de correspondance et de liens. La phase globale R6 reste `IN PROGRESS` : aucun registry, outil, manifeste opérationnel ou test de traçabilité end-to-end n’a été créé; les recherches R6 restantes sont `NOT RUN`. R7 demeure `NOT STARTED` techniquement. R5 conserve son run assistant-side déjà exécuté; aucune ré-exécution, interprétation sémantique de `-1`/`1` ou accès au PC utilisateur n’a eu lieu.

**Gouvernance :** Q-037 est résolue pour la migration locale; Q-039 ouverte comme point d’arrêt après remise; RSK-047 atténué pour le déplacement local; RSK-049 ouvert sur la publication. `.gitignore` met en quarantaine par défaut les fichiers à revue de droits/taille/confidentialité. Aucun `.git`, commit, push, partage, service, compte, achat ou déploiement n’a été créé. Le bilan de réorganisation et le plan R6–R16 sont présentés, puis attendre la validation utilisateur.

## 2026-10-28 — Reprise autorisée de la recherche publique/documentaire R6

**Instruction et portée :** l’utilisateur a demandé de poursuivre les recherches restantes de R6 (SRC-119); DEC-042 précise que cette reprise couvre la recherche publique et la documentation seulement. Elle ne lève pas le gate du test local de manifeste/hash R5 et n’autorise ni rerun, entraînement, installation, chargement/désérialisation de modèle, accès au PC, service, remote, transfert, publication ou R7.

**Recherche officielle effectuée :**
- MLflow releases/docs/repository : v3.17.2 affichée comme la release la plus récente consultée, datée du 21-10-2026; Apache-2.0; politique publique de divulgation; guide pytest et workflow Actions actifs au moment de la consultation (SRC-120–122). Les docs « latest » décrivent Tracking/Model Registry, backend store distinct de l’artifact store, DB requise pour le Registry, Basic Auth optionnel, RBAC depuis 3.13 et `DENY`/permissions sous-ressource depuis 3.17. La sécurité est à configurer explicitement; les docs de formats pickle-free restent expérimentales/évolutives, sans modèle R5 chargé.
- DVC releases/docs/repository : v3.67.1 affichée comme la release la plus récente consultée, datée du 31-03-2026; dépôt canonique `treeverse/dvc` après transfert de stewardship à lakeFS/Treeverse; Apache-2.0 (SRC-123–126). Les docs reconnaissent le Model Registry DVC Studio/GTO, avec métadonnées `artifacts` dans `dvc.yaml` et versions/stages en Git tags; ces tags ne prouvent pas une approbation humaine. Expériences non partagées/poussées par défaut; partage automatique demande Git remote, DVC remote et Studio. Les `.dvc` utilisent MD5 pour le tracking courant; ETag/checksums spéciaux existent pour certaines sorties — ce n’est pas une preuve SHA-256 ni signature.
- Sécurité/CI DVC : la page GitHub ne détecte pas `SECURITY.md`/policy ni avis publiés; ce n’est pas une preuve d’absence de vulnérabilités. Le run Actions planifié #18190 du 28-10 est globalement en échec; annotations visibles uniquement : lint Ubuntu/macOS/Windows, `exit 1`; logs/matrice de tests/cause racine non établis faute de connexion. Le statut porte sur la branche principale, non sur la release 3.67.1. Q-040 est créée avant toute sélection éventuelle.
- Aucun candidat supplémentaire ajouté; aucun clone, téléchargement de binaire, installation ou test de plateforme n’a eu lieu. Tous les détails et limites sont dans SRC-120–126 et `R6_COMPARAISON_OUTILS_TRACKING.md`.

**Critères R6 et preuves R5 (état au moment de cette entrée, avant SRC-129) :** l’examen confirme une chaîne seulement partielle : source/hash/permission documentés mais droits/provenance amont ouverts; code et versions Python/NumPy rapportés sans environnement entièrement verrouillé; rapport R5 SUCCEEDED sans ID de registry; métriques uniquement `RAW_CODE_ONLY`, Q-038 alors en attente; JSON de paramètres numériques sans modèle binaire/package sérialisé; owners, stockage, IAM, logs et rétention inconnus (Q-031–033). `-1`/`1` restent opaques et le mapping inconnu. Q-038 a depuis été résolue pour documentation seulement (SRC-129/DEC-044); les autres gaps et le statut R6 restent inchangés.

**Fiche documentaire et synchronisation (état avant confirmation SRC-127) :** créée `05_ML_TRACKING_ET_ARTEFACTS/R6_MANIFESTE_PREUVE_RUN_R5.md` avec chemins Blueprint courants, tailles, hashes historiques et références de `SRC-117`/QA antérieure; à ce stade, aucun hash des fichiers R5 n’avait été recalculé. Cette fiche n’est pas un manifeste opérationnel, un ID de run ou un record MLflow/DVC. `MANIFEST.md` a été mis à jour pour les seuls documents éditoriaux modifiés, sans inclure les artefacts R5 dans cette opération d’inventaire; le contrôle distinct de deux fichiers est relaté dans l’entrée suivante.

**État à la fin de la reprise documentaire, avant la confirmation distincte :** recherche documentaire R6-D réalisée; R6 global `IN PROGRESS`. Le test local/hash attendait une validation; Q-031–033, Q-038 et droits/provenance amont restaient ouverts/`REVIEW REQUIRED`; DVC non sélectionné; aucun R7 ou rerun.

## 2026-10-28 — Contrôle local manifeste/hash ciblé après autorisation distincte

**Autorisation :** l’utilisateur confirme séparément le contrôle local non destructif sur « ces deux seuls fichiers R5 » (SRC-127), enregistré sous DEC-043. Le périmètre est limité au rapport de run et au JSON de paramètres déjà documentés sous SRC-117.

**Méthode et résultat :** script ponctuel Python standard library `hashlib`, lecture en flux binaire, comparaison des tailles et SHA-256 aux valeurs antérieurement enregistrées. Rapport `13_DATASETS_ET_RESULTATS/R5_RESULTATS_RUN_ASSISTANT_20261028T001740Z.json`: 10 397 octets et SHA-256 `201564be8e919a1e3d3c57a43c4924ceab4896108584dd11f02f05aec1eef812` — `MATCH`. Paramètres `13_DATASETS_ET_RESULTATS/R5_PARAMETRES_MODELE_ASSISTANT_20261028T001740Z.json`: 4 399 octets et SHA-256 `09d282d81689314d590f5042c134a1cb9ef3c5d9feea5736874dbef65dbe9323` — `MATCH` (SRC-128).

**Limites/non-exécution :** seuls ces deux fichiers ont été lus pour le test; aucun autre fichier R5 ouvert/hashé. Aucun JSON parsé, modèle chargé/désérialisé, fichier modifié, entraînement/rerun, installation, transfert, service ou action R7. `MATCH` confirme uniquement l’identité binaire aux références antérieures, pas la provenance, les droits, la sécurité, l’approbation, le sens de `-1`/`1` ou un package modèle. R6 reste `IN PROGRESS`; Q-031–033, Q-038, Q-040 et droits/provenance amont restent ouverts.

**Mise à jour documentaire :** fiche manifeste R5, sources `SRC-127–128`, décision `DEC-043`, risque `RSK-042`, bilans, statut, plan et index synchronisés. R7 demeure `NOT STARTED`.

## 2026-10-28 — QA structurelle Markdown finale et synchronisation d’inventaire

**Méthode et résultat :** contrôle non destructif par bibliothèque standard Python sur les 79 fichiers Markdown de `Blueprint/`; 286 liens Markdown inline locaux vers 84 cibles distinctes, 0 cible manquante; 7 liens externes (6 URL distinctes) identifiés mais non récupérés; 116 séparateurs de tableaux et 1 324 lignes non séparatrices, 0 largeur incohérente. Les registres sont continus, sans doublon ni trou : `SRC-001–128`, `DEC-001–043`, `Q-001–040`, `RSK-001–050`, `BPL-001–092`. Les en-têtes indiquent `SRC-129` et `DEC-044` comme prochains IDs.

**Limites :** la QA lit les documents Markdown pour leur structure, et vérifie seulement l’existence des cibles locales; elle n’ouvre pas leur contenu. Aucun fichier R5 non-Markdown n’a été parsé ou hashé pendant cette QA. Le contrôle distinct DEC-043/SRC-127–128 reste limité au rapport et au JSON de paramètres, tous deux `MATCH`; aucun autre artefact R5 n’a été soumis à contrôle. Pas de parse JSON, chargement de modèle, rerun, installation, transfert, service ou travail R7.

**Manifeste :** taille/SHA-256 resynchronisés pour les 20 documents Markdown touchés, dont la fiche de preuve BPL-092, la mise à jour du bilan et ce journal. `MANIFEST.md` est exclu de sa propre empreinte; aucun artefact R5 n’a été inclus dans cette synchronisation documentaire.

## 2026-10-28 — revue documentaire Q-038 et critères R6 maintenus

**Réponse utilisateur (SRC-129/DEC-044) :** l’utilisateur accepte les chiffres du run uniquement pour documentation `RAW_CODE_ONLY` sur les codes opaques `-1`/`1`. Q-038 est résolue dans cette portée limitée; aucune signification phishing/légitime, revendication de performance ou approbation du modèle n’en découle. L’utilisateur choisit de conserver les critères et le statut actuels de R6; aucun `PASS` ni périmètre réduit n’est déclaré.

**Gates toujours bloquants :** les informations des owners/approbateurs, stockage/IAM/région, logs/rétention et droits/provenance restent inconnues ou réservées aux autorités compétentes (Q-031–033 et Q-021). La trace opérationnelle d’une version test à un artefact n’est pas établie. L’utilisateur autorise la préparation d’une recommandation de test, mais ne fournit pas de système/outillage/environnement/entrée/actions prédéfinis; aucune action précise n’a été exécutée.

**Recommandation de prudence (état avant SRC-130) :** cadrer d’abord les réponses internes et l’environnement/outillage approuvés; soumettre ensuite un protocole borné avant toute opération. Ne pas étendre le contrôle d’empreinte aux autres artefacts R5, installer un outil, accéder à distance, charger un modèle ou transférer des données. La préparation documentaire R7 a depuis été explicitement autorisée sous SRC-130/DEC-045; le statut technique demeure `NOT STARTED`. R6 reste `IN PROGRESS`.

## 2026-10-28 — QA documentaire après synchronisation

**Contrôles passés :** 79 fichiers Markdown; 286 liens locaux vers 84 cibles distinctes, 0 cible manquante; 116 tableaux sans incohérence de largeur; registres continus sans doublon ni trou : SRC-001–129, DEC-001–044, Q-001–040, RSK-001–050, BPL-001–092. Sept liens externes (six URL distinctes) n’ont pas été testés. Aucune référence non enregistrée n’a été trouvée après exclusion des avis de prochain identifiant SRC-130 et DEC-045. Les empreintes des 28 documents Markdown modifiés ont été comparées à MANIFEST.md et correspondent; le manifeste global est exclu de sa propre empreinte.

**Portée/limites :** cette QA vérifie les documents Markdown, largeurs de tableaux, références, liens locaux et empreintes documentaires synchronisées. Aucun fichier R5 non-Markdown n’a été relu/hashé/parser pendant cette QA; le contrôle antérieur DEC-043/SRC-128 sur les deux JSON n’a pas été répété. Aucun test de système/outillage R6, installation, transfert, accès PC, run ou chargement de modèle n’a eu lieu. L’état « aucun travail R7 » décrit le point avant l’instruction SRC-130; voir l’entrée suivante.

## 2026-10-28 — préparation documentaire R7 autorisée

**Autorisation et périmètre (SRC-130/DEC-045) :** l’utilisateur ouvre la préparation documentaire R7 et définit les livrables : un workflow conceptuel de déploiement/promotion/health-check/rollback/arrêt/retrait et un plan de démonstration réelle contrôlée comprenant la matrice simulation/réel/production. Il demande de ne recueillir que les informations internes nécessaires et permises, et conditionne la recherche officielle d’un composant à la shortlist R6/R11 et à une sélection approuvée. Estimation donnée : 16–28 h pour recherche et spécification.

**Livrables créés :** `06_DEPLOIEMENT_ET_OBSERVABILITE/R7_WORKFLOW_DEPLOIEMENT_ROLLBACK.md` et `R7_PLAN_DEMO_REELLE_CONTROLEE.md`. Ils décrivent la séparation des modes, les gates/critères, les prérequis, health-check, promotion, rollback, urgence, retrait, risques et preuves attendues, sans sélectionner de composant, cible, actor réel ou seuil non confirmé. RSK-046 et RSK-051–053, Q-036, INDEX, STATUS et préparation R7 sont synchronisés.

**Limites et suite :** R7 reste `NOT STARTED` au niveau technique. R6 demeure `IN PROGRESS`; R11 et les shortlists d’infrastructure ne sont pas réalisées; Q-001/Q-031–Q-033 restent bloquées/inconnues. Aucune recherche Web/GitHub R7 spécifique à un outil n’a été lancée faute de shortlist/sélection; aucun repo cloné, outil installé, accès interne, secret, endpoint, service, test, déploiement, health-check ou rollback réel n’a eu lieu. Toute action opérationnelle exige une autorisation écrite distincte.

## 2026-10-28 — QA documentaire après préparation R7

**Résultats :** 81 fichiers Markdown; 294 liens locaux vers 86 cibles distinctes, 0 cible manquante; 7 liens externes (6 URL distinctes) identifiés mais non récupérés; 122 tableaux sans incohérence de largeur. Séquences continues et sans doublon : SRC-001–130, DEC-001–045, Q-001–040, RSK-001–053, BPL-001–094. Les seuls prochains IDs sont SRC-131 et DEC-046; ils sont exclus des références orphelines. Les empreintes BPL des 24 documents Markdown modifiés correspondent; `MANIFEST.md` reste exclu de sa propre empreinte.

**Limites :** QA documentaire seulement. Aucun artefact R5 non-Markdown n’a été lu, hashé ou parsé durant la synchronisation; les deux JSON contrôlés antérieurement ne sont pas rehashés. Aucun test, clone, installation, accès interne, service, endpoint, déploiement ou rollback réel. R6 demeure `IN PROGRESS`; R7 technique `NOT STARTED`.

## 2026-10-28 — recherche technique publique R7 et shortlist à valider

**Instruction / décision :** l’utilisateur autorise une recherche approfondie pour repérer des exemples publiés et vérifiables de prototypes, endpoints, services, tests, déploiements et rollbacks, puis souhaite valider les recommandations (SRC-131/DEC-046). Le scope exécuté est une consultation publique Web/GitHub en lecture seule, une comparaison et une shortlist conditionnelle; il ne donne pas d’accès à une cible ou un environnement réel.

**Recherche et résultats :** sources officielles FastAPI, BentoML/BentoCloud, MLflow et KServe inscrites SRC-132–140. Les documents comparent la nature des services/endpoints, probes, exemples de tests, déploiement, promotion et rollback. FastAPI `TestClient` reste un test applicatif en mémoire, pas un serveur TCP réel; un alias MLflow mutable ne constitue pas une bascule de trafic testée; les fonctions BentoCloud de canary/rollback ne prouvent pas une capacité auto-hébergée. Pour KServe, la contradiction de version est réconciliée : docs v0.20/`canaryTrafficPercent` Serverless, `spec.canary` RawDeployment de v0.20, puis pondérations HTTPRoute RawDeployment dans v0.21.0. Les assertions/tests E2E et la validation CRC cités sont ceux rapportés par les mainteneurs, pas des essais EM MLOps.

**Recommandation conditionnelle :** examiner KServe v0.21+ en premier seulement si un cluster Kubernetes/Gateway API compatible est déjà maintenu; BentoML/BentoCloud si un service managé approuvé est acceptable; MLflow si un véritable Model/Registry/backend existent après les gates R6; FastAPI seulement comme couche API légère accompagnée d’un orchestrateur à confirmer. Aucune option n’est sélectionnée. La shortlist est inscrite dans `R7_RECHERCHE_CANDIDATS_TECHNIQUES.md`; Q-036 est résolue pour l’autorisation de recherche, Q-041 reste ouverte pour plateforme/owner/périmètre, et Q-001/Q-031–Q-033/R6/R11 demeurent des gates.

**Non exécuté :** aucun clone, installation, commande, test, service, endpoint, modèle chargé, simulation, accès interne, transfert, compte, déploiement ou rollback. Aucun artefact modèle R5 supplémentaire n’a été ouvert/hashé; le JSON de paramètres n’est pas un modèle prêt à servir. R5 reste `RAW_CODE_ONLY`, `result=-1/1` opaque; R6 reste `IN PROGRESS`.

**QA documentaire (28-10-2026) :** après synchronisation des empreintes de 30 fichiers Markdown seulement, 82 Markdown (archive incluse), 302 liens locaux vers 87 cibles, 0 cible manquante; 12 liens externes non testés; 123 tableaux sans largeur incohérente; séquences continues SRC-001–140, DEC-001–046, Q-001–041, RSK-001–053, BPL-001–095. `MANIFEST.md` exclu de sa propre empreinte. Aucun fichier R5 non-Markdown relu/hashé/parsé dans cette QA; seuls les deux JSON du contrôle DEC-043 antérieur restent concernés, sans recalcul.

## 2026-10-28 — R8 Observabilité, monitoring et réponse opérateur

**Instruction et garde-fous :** l’utilisateur ouvre R8 en recherche/documentation; SRC-141/DEC-047. Il confirme qu’aucun des éléments d’infrastructure R7 discutés (Kubernetes/Gateway API, BentoCloud, registre/backend MLflow) n’est en place et qu’aucun candidat n’est sélectionné. Autorisation d’essais isolés côté assistant dans le workspace si nécessaires, mais simulation de signaux synthétiques limitée à une seule et seulement après validation explicite. Pas de données/logs internes, PC, cible interne ou production.

**Recherche publique effectuée :** consulté les docs/release/licences/politiques officielles Prometheus/Alertmanager (SRC-142), OpenTelemetry Collector (SRC-143), Grafana (SRC-144), Evidently (SRC-145–146) et NannyML (SRC-147). Les versions et limites sont datées; le tableau complet est dans `06_DEPLOIEMENT_ET_OBSERVABILITE/R8_STRATEGIE_OBSERVABILITE.md`. Cette recherche ne vaut ni installation, test, compatibilité EM, choix de stack, SLA de support ou avis de sécurité complet. Relevé de diligence : Grafana OSS AGPL-3.0-only; Evidently docs self-hosting/README divergent sur Cloud; les dépôts Evidently/NannyML n’affichent pas de politique SECURITY; NannyML dernière release observée en 2025; OpenTelemetry Collector composants à maturité mixte; revalidation obligatoire avant tout choix.

**Livrables documentaires créés :**
- `06_DEPLOIEMENT_ET_OBSERVABILITE/R8_STRATEGIE_OBSERVABILITE.md` : contrat d’état/mesure, classes, architecture candidate non adoptée, revue conditionnelle des composants, seuils/cadences, retention et gates.
- `06_DEPLOIEMENT_ET_OBSERVABILITE/R8_ALERTES_ET_REPONSE.md` : niveaux proposés, triage, actions par classe, bruit, rôles, capacités et protocole de simulation `NOT RUN` en attente de validation.
- `06_DEPLOIEMENT_ET_OBSERVABILITE/R8_REGISTRE_SIGNAUX.md` : 16 signaux avec classe, missing-vs-zero, seuil (valeur justifiée ou réservée), fréquence, rôle owner, action, retention, références par signal et champ de revue owner `PENDING` (aucune revue interne reçue).

**Mises à jour / état :** SRC-141–147, DEC-047, Q-042, RSK-054, BPL-096–098; Q-041 actualisée par la confirmation utilisateur d’absence des composants R7 discutés. STATUS/INDEX/README/plan R6–R16 et registres alignés. R8 reste `IN PROGRESS / REVIEW REQUIRED`: owner review interne indisponible; SLO, labels/mapping, sources, canaux, opérateurs/capacité, seuils réels et rétention ouverts. Ne pas ouvrir R9 tant que des gates critiques subsistent.

**Non-exécution :** aucun logiciel installé/téléchargé, repo cloné, config écrite, log/donnée interne consulté, artefact R5 supplémentaire ouvert/hashé/parsé, test local, simulation, endpoint/service/dashboard/notification créé, accès cible, déploiement ou rollback. Aucune valeur de signal réelle ou synthétique n’est produite.

**QA documentaire finale (28-10-2026) :** 85 fichiers Markdown; 325 liens locaux vers 90 cibles, 0 manquant; 12 liens externes Markdown non testés; 131 tableaux sans incohérence de largeur; séquences continues SRC-001–147, DEC-001–047, Q-001–042, RSK-001–054, BPL-001–098; aucune référence d’ID non enregistrée. 84 empreintes Markdown du manifeste vérifiées sans erreur; le manifeste et 13 ressources non-Markdown ont été exclus. Aucun fichier R5 non-Markdown n’a été ouvert/hashé/parsé dans cette QA.


### Addendum — DEC-048, autorisation documentaire R9 (28-10-2026)

La consigne R8 de ne pas commencer R9 reflète le gate en vigueur au moment de l’entrée R8 ci-dessus. L’utilisateur a ensuite sélectionné `r9_doc_only` (SRC-148) : recherche publique officielle et rédaction R9 seulement sont permises malgré les gates R8 ouverts. Aucun gate R8 n’est fermé; aucune donnée/log ou cible interne, aucun test, scan, accès, implémentation, configuration ou déploiement n’est autorisé. Q-042 et les autres unknowns restent `UNKNOWN/RESERVED`; voir DEC-048, Q-043, RSK-055 et les livrables BPL-099–101.

## 2026-10-28 — R9 menace et contrôles candidats, recherche/documentation seulement

- Sources publiques officielles consultées et enregistrées SRC-149–157; NIST IR 8596 est explicitement un draft préliminaire, NIST AI RMF 1.0 est indiqué en révision, ATLAS v2026.09 et ATT&CK v20 sont datés au registre. La page officielle ATLAS General Information a été consultée et relie le dépôt `mitre-atlas/atlas-data`; elle annonce data v2026.09 (SRC-155), ce qui établit le lien officiel avant l’usage du changelog.
- Créé `07_CYBERSECURITE_ET_SUPPLY_CHAIN/R9_MODELE_DE_MENACE.md`, `R9_CONTROLES_SECURITE_CANDIDATS.md` et `R9_MATRICE_MENACES_CONTROLES.md` sous DEC-048. Le schéma et les acteurs sont hypothétiques; 14 scénarios sont classés en priorités documentaires (pas des scores de risque); 19 mesures sont des candidats non vérifiés, sans owner assigné ni risque accepté.
- Q-043/RSK-055 consignent l’absence de périmètre/owner/acceptation confirmé et le risque de transformer des références génériques en faits internes. R8 reste `IN PROGRESS / REVIEW REQUIRED`; Q-042, labels, seuils, propriétaires, canaux, capacité et rétention demeurent ouverts/`UNKNOWN/RESERVED`.
- Non-exécution : aucune donnée ou télémétrie interne, cible, compte, credential, dépôt privé, machine utilisateur, endpoint ou service consulté; aucun test, scan, code, modèle, outil ou paquet utilisé; aucun tabletop réalisé. Les vérifications techniques et tout tabletop futur nécessitent des autorisations distinctes.
- QA documentaire finale R9 : 88 fichiers Markdown; 344 liens locaux / 0 cible manquante; 12 liens externes non testés; 139 tableaux sans incohérence de largeur; IDs continus SRC-001–157, DEC-001–048, Q-001–043, RSK-001–055, BPL-001–101; zéro référence d’ID non enregistrée hors pointeurs de prochain ID. 87 empreintes Markdown vérifiées sans mismatch; manifeste auto-référent et 13 ressources non-Markdown exclus. Aucun fichier R5 non-Markdown ouvert/hashé/parsé.

## 2026-10-28 — R10 supply chain, dépôts GitHub et vulnérabilités (documentation seulement)

- Sous SRC-158/DEC-049, confirmé le périmètre R10 : MLflow, DVC, FastAPI, BentoML et KServe comme comparateurs uniquement. Consultation publique datée SRC-159–177; versions et commit hashes amont servent à circonscrire la source, pas à identifier un artefact installé.
- Rédigé `07_CYBERSECURITE_ET_SUPPLY_CHAIN/R10_REGISTRE_COMPOSANTS_VULNERABILITES.md` et `R10_REVUE_DEPOTS_GITHUB.md` (BPL-102–103); documenté licences, support, dépendances, policies, CI/tests, mises à jour, plages d’avis, conditions, mitigations et limites. Les usages internes, lockfiles, versions résolues, owners et digests restent inconnus.
- Mise à jour importante KServe : le tag v0.21.0 du 25-09 ne contient pas le commit de hardening SSRF `cf14d1f` observé plus tard sur `master`; la page Releases consultée indique encore v0.21.0 comme dernière release et l’advisory n’annonce pas de version corrigée. Le CI/test post-fusion est rapporté publiquement, non exécuté par R10.
- DVC : enchaînement déclaré DVC 3.67.1 → `dvc-data` 3.18.3 → DiskCache et advisory `CVE-2025-69872` consignés sans résolution réelle; scoring GHSA/OSV, NVD/CISA-ADP/Red Hat est explicitement divergent. BentoML CGNAT reste non résolu pour 1.4.40.
- Synchronisé SRC-158–177, DEC-049, Q-044/045, RSK-056–058, STATUS, INDEX, README, plan R6–R16, README cyber/rapports, manifest, changelog et références R10. R10 est `IN PROGRESS — DOCUMENTATION ONLY / REVIEW REQUIRED`; R8 reste ouvert et R9 reste documentaire.
- Aucun SBOM, scan, résolution de dépendances, clone, installation, exécution de code tiers, accès privé/interne/cible, service, cluster, image ou artefact EM inspecté. Aucune adoption, patch policy, exception ou acceptation du risque décidée. R10 reste `IN PROGRESS — DOCUMENTATION ONLY / REVIEW REQUIRED`; revalidation avant implémentation.
- QA documentaire finale R10 (28-10-2026) — PASS, périmètre borné aux 15 fichiers Markdown R10/registre/navigation modifiés : 109 destinations locales vérifiées, 0 cible manquante; 13 liens externes notés/non testés; 36 tableaux sans incohérence de largeur; IDs de registre continus SRC-001–177 (177 lignes; prochain SRC-178), DEC-001–049 (49), Q-001–045 (45), RSK-001–058 (58), BPL-001–103 (103), sans doublon ni référence non enregistrée; 14 empreintes de ressources Markdown modifiées vérifiées sans mismatch, manifeste auto-exclu. Les fragments d’ancre et les liens externes n’ont pas été vérifiés; les cibles locales n’ont pas été lues pour ce contrôle. Aucun fichier R5 non-Markdown n’a été ouvert/hashé/parsé.

## 2026-10-28 — acceptation documentaire R10 et R11 infrastructure/coûts

- L’utilisateur a validé R10 et demandé de passer à R11. DEC-050/SRC-178 enregistre l’acceptation de la seule revue documentaire des cinq candidats comme comparateurs; elle ne vaut ni adoption, ni SBOM/scan, ni action technique. Q-044/Q-045 et RSK-056–058 restent ouverts.
- L’utilisateur a autorisé R11 sous DEC-051/SRC-179 : scénarios séparés démo contrôlée et usage cible conditionnel; benchmark illustratif fondé sur des prix publics officiels datés; aucun provider shortlisté ou recommandé; gabarit d’inventaire vierge; aucun accès aux systèmes internes. Estimation de 16–28 h; aucun compte, service ou achat.
- Consulté et inscrit les pages officielles AWS, Microsoft, Google Cloud et SBEE comme SRC-180–198 (28-10-2026). Les prix réels du projet/devis/TCO restent inconnus. Les calculs Azure Container Apps sont CPU-only et hypothétiques; prix Cloud Run Johannesburg/Tier et tarif EC2 régional restent non établis; tarif SBEE est illustratif.
- Créé les livrables R11 `R11_SCENARIOS_HEBERGEMENT.md`, `R11_RESSOURCES_COUTS_EXPLOITATION.md`, `R11_REGISTRE_PRIX_ET_RESPONSABILITES.md` et `R11_MODELE_CALCUL_COUTS.xlsx`. Le classeur comprend entrées/formules, résultats statiques, sources/URLs, postes TCO incomplets, sensibilité électrique et inventaire vierge. Toute cellule interne reste vide; propriétaires, région, SLA, budget, domaine, sauvegardes et charge restent `UNKNOWN`.
- Synchronisé DEC-050/051, Q-046–052, RSK-059–063, STATUS, INDEX, plan R6–R16, README fonctionnels, registre des sources et statuts des deux livrables R10. R10 est PASS uniquement pour la portée documentaire comparatrice acceptée; R11 reste `IN PROGRESS — DOCUMENTATION LIVRÉE POUR REVUE`, sans choix ni approbation opérationnelle.
- Aucun compte, service, achat, DNS, exposition, upload/transfert, accès interne, exécution IaC/template, installation ou déploiement n’a été effectué. Aucune charge GPU, capacité, région, domaine, budget, SLA, rôle ou restauration n’a été supposé comme fait.
- QA documentaire bornée au workspace Blueprint : 93 fichiers Markdown; 377 destinations locales, 0 manquante; 23 liens externes non retestés dans le contrôle; 198 tableaux, 0 erreur de largeur. IDs continus SRC-001–198, DEC-001–051, Q-001–052, RSK-001–063; BPL-001–107 après mise à jour du manifeste. Fragments d’ancre/liens externes non validés. Workbook : 8 feuilles, formules présentes, saisies trafic/inventaire/owners vides, vérification arithmétique Python indépendante; aucune recalc Excel/LibreOffice disponible. Empreintes synchronisées pour les seules ressources modifiées; manifeste exclu de sa propre empreinte. Aucun artefact R5 non-Markdown relu/hashé/parsé dans cette QA.

## 2026-10-28 — R12 architecture candidate, API, modèle de domaine et intégrations

- Sous SRC-199/DEC-052, l’utilisateur autorise la rédaction documentaire R12 et les trois livrables conceptuels seulement. La clarification SRC-200/DEC-053 choisit une architecture indépendante de la technologie, basée sur les documents déjà présents, sans nouvelle recherche composant-spécifique, et un cycle MLOps générique; C1/C0 ne deviennent pas des exigences approuvées.
- Créé `04_PRODUIT_ET_SPECIFICATIONS/R12_ARCHITECTURE_CANDIDATE.md` : vue logique, responsabilités de modules, flux, alternatives liées aux contraintes, trust boundaries candidates, qualité, trace vers exigences/risques et décisions ouvertes.
- Créé `R12_API_CONCEPTUELLE.md` : opérations/ressources et contrats logiques sans routes, URLs, méthodes ou endpoints; rôles/permissions hypothétiques, erreurs sûres, limites sans chiffres inventés, async, retries, idempotence, cohérence et révocation.
- Créé `R12_MODELE_DOMAINE.md` : vocabulaire, relations, invariants, axes d’état alignés sur R6, décisions humaines, modèle d’intégration candidate; aucune entité/run/modèle réel ou schéma physique créé.
- Aucun composant/repository n’a été recherché ou choisi; aucun système, provider, stockage, transport, identité ou intégration n’est présumé actif. Aucun code produit, service, API réelle, accès interne, compte, modèle physique, test ou déploiement.
- Ajouté DEC-052/053, SRC-199/200, Q-053–058, RSK-064–068; synchronisé plan R6–R16, status, index, README, gouvernance, registres et manifeste. R12 reste `IN PROGRESS — DOCUMENTATION CONCEPTUELLE LIVRÉE POUR REVUE`; aucune ADR, car aucun choix réel n’a été pris.
- QA documentaire finale : `PASS` sur 96 fichiers Markdown du workspace, 409 destinations locales/0 manquante, 231 blocs de tableaux/0 erreur de largeur; séquences continues SRC-001–200, DEC-001–053, Q-001–058, RSK-001–068 et BPL-001–110; 15 empreintes des ressources Markdown R12-modifiées synchronisées (0 mismatch; manifeste exclu de sa propre empreinte). 23 destinations externes et fragments d’ancre non retestés. Aucun artefact R5 non-Markdown ouvert, hashé ou parsé.

## 2026-10-28 — R13 UX/UI, rôles, accessibilité et parcours opérateurs

- Sous DEC-054/SRC-201, l’utilisateur ouvre R13 pour une spécification UX conceptuelle : tâches, acteurs, états, messages, confirmations, accessibilité, wireframes textuels et revue conditionnelle; aucun frontend, compte Figma ou service externe.
- Recherche read-only d’accessibilité limitée aux références officielles : SRC-202, WCAG 2.2 W3C Recommendation datée 12-12-2024; SRC-203, page WAI sur les versions; SRC-204, APG modal dialog consulté le 28-10-2026 comme guide non normatif. WCAG 2.2 est une référence candidate, pas une cible approuvée ni une déclaration de conformité.
- Aucun dépôt GitHub/design system consulté : aucune interface, stack ou dépendance choisie, donc une comparaison licence/maintenance n’était pas pertinente à cette étape. Aucun choix de design system ou de marque.
- Créé `09_UX_TESTS_ET_QUALITE/R13_SPECIFICATION_UX_PRELIMINAIRE.md`, `R13_PARCOURS_OPERATEURS_WIREFRAMES.md` et `R13_REGISTRE_OBSERVATIONS_REVUE.md` (BPL-111–113). Les parcours de rôle lient chaque tâche à une capacité explicitement non confirmée; les états simulé/réel/bloqué/non exécuté/inconnu/zéro/no-data sont séparés; les confirmations ne valent jamais autorisation.
- Aucune session utilisateur, observation, préférence, capture, UI, test clavier/AT, donnée ou action réelle n’a été générée. Le registre consigne `0` session et aucune observation; disponibilité, permission et consentement restent inconnus.
- Ajouté DEC-054, SRC-201–204, Q-059–064 et RSK-069–074; synchronisation du plan R6–R16, STATUS, INDEX, README, gouvernance, README UX et registres en cours. R13 reste `IN PROGRESS — DOCUMENTATION PRÉLIMINAIRE / REVIEW REQUIRED`; les parcours critiques demeurent non approuvés jusqu’à une revue permise ou une non-approbation explicite avant R14.
- QA documentaire bornée `PASS` sur les 15 Markdown modifiés et le manifeste : 134 destinations locales/0 manquante; 50 blocs de tableaux/0 erreur de largeur; séquences continues SRC-001–204, DEC-001–054, Q-001–064, RSK-001–074 et BPL-001–113; empreintes synchronisées pour les 15 ressources modifiées (0 mismatch; manifeste exclu de sa propre empreinte). 5 destinations externes et fragments d’ancre non retestés. Aucun fichier R5 non-Markdown ouvert, hashé ou parsé. Les critères WCAG restent `REVIEW REQUIRED / NOT RUN`.

## 2026-10-28 — R14 tests, critères d’acceptation et preuve de démonstration

- Enregistré l’instruction de portée SRC-205 et la décision DEC-055 : rédaction des deux livrables R14 et QA documentaire locale non destructive seulement. **Aucun test produit n’est autorisé ou exécuté.** Toute exécution future exige une autorisation distincte, spécifique à l’action, la cible, l’environnement et aux données.
- Vérifié le contexte R12 existant : aucune technologie, framework, test runner ou CI n’a été retenu (DEC-053/SRC-200). Aucune recherche Web/GitHub nouvelle ni repo d’exemple supplémentaire n’a été jugé pertinent; les sources officielles/versions antérieurement enregistrées sont réutilisées comme contexte, non comme choix ou preuve interne.
- Créé `09_UX_TESTS_ET_QUALITE/R14_STRATEGIE_TESTS_ET_RECETTE.md` et `R14_MATRICE_PREUVES_DEMO.md` (BPL-114–115). La matrice relie les exigences/gates connus aux critères, cas, owner/environnement, preuve et statut gouverné unique; préconditions/blocages sont séparés. Elle distingue un résultat documentaire, une simulation synthétique, une démonstration réelle non-production et la production.
- Ajouté DEC-055, SRC-205, Q-065–071 et RSK-075–080; synchronisé les statuts, plan, navigation et règles de gouvernance. R13 reste `REVIEW REQUIRED`; aucun parcours critique n’est implicitement approuvé par l’ouverture documentaire de R14.
- Aucun produit/code/service/API/runner, données ou nouveaux artefacts R5, cible, UI, session utilisateur, scan/pentest, backup/restore, test de charge, simulation ou démonstration réelle n’a été consulté/créé/exécuté. Aucun résultat produit n’est revendiqué.

- QA documentaire finale R14 (`PASS` pour le périmètre borné; aucun test produit) : 101 fichiers Markdown; 455 destinations locales, 0 manquante; 26 destinations externes/ancres non retestées; 255 blocs de tableaux, 0 erreur de largeur; séquences continues SRC-001–205, DEC-001–055, Q-001–071, RSK-001–080, BPL-001–115; 0 citation non enregistrée dans les livrables R14/navigation/plan; 100 empreintes Markdown consignées au manifeste, 0 mismatch (manifeste exclu de sa propre empreinte). La matrice contient 30 cas : 24 `BLOCKED`, 3 `NOT RUN`, 2 `REVIEW REQUIRED`, 1 `NOT APPLICABLE`; le seul `PASS` est DOC-001, QA documentaire. Aucun fichier R5 non-Markdown ouvert, hashé ou parsé.

## 2026-10-28 — R15 synthèse, exigences candidates et traçabilité

- Enregistré SRC-206/DEC-056 : revue documentaire croisée R1–R14 et QA non destructive uniquement; aucune approbation de baseline, test produit, expérience, accès interne ou consultation d’artefact R5 non-Markdown. Aucun trou externe critique n’a été démontré; aucune recherche Web/GitHub nouvelle ni source externe ajoutée. Les affirmations dynamiques déjà enregistrées restent des snapshots datés et seront à revalider avant un choix/une implémentation.
- Relu les bilans de phase existants R1–R6, les livrables principaux R1–R14, les registres et le plan. Aucun bilan R8–R14 distinct n’existait dans `14_RAPPORTS_ET_TRANSITIONS`; les documents et pilotages correspondants ont servi de preuves. Comparé les formulations répétées sur provenance, métriques/états, approbation humaine, sécurité, coûts et accessibilité sans fusionner ni supprimer les sources historiques.
- Créé BPL-116 `10_SYNTHESE_ET_TRACABILITE/R15_EXIGENCES_CONSOLIDEES.md` et BPL-117 `R15_MATRICE_TRACABILITE.md`. La matrice a 25 exigences candidates; chacune relie source/besoin, priorité motivée ou à confirmer, critère observable, risque, owner/fonction à désigner et état d’approbation. Elle contient 63 références cas/statut; les 30 cas produit R14 et DOC-001 sont tous représentés, chaque statut correspond à la matrice R14.
- Ajouté DEC-056, Q-072–073 et RSK-081–088; mis à jour les registres, gouvernance, STATUS, INDEX, plan R6–R16, README, navigation, manifeste et journaux. R15 demeure `IN PROGRESS` pour revue; exigences, priorités, budget, risques, environnement et owners formels restent réservés au directeur/owners.
- QA documentaire/traçabilité locale `PASS` : 103 fichiers Markdown, 512 destinations locales/0 manquante; 26 destinations externes/ancres non retestées; 205 blocs de tableaux/0 erreur de largeur; IDs continus SRC-001–206, DEC-001–056, Q-001–073, RSK-001–088 et BPL-001–117; 0 citation R15 non enregistrée; 25 lignes R15 valides; 63 correspondances de test/statut sans écart; tous les 31 enregistrements de test R14 reliés. R14 conserve 24 `BLOCKED`, 3 `NOT RUN`, 2 `REVIEW REQUIRED`, 1 `NOT APPLICABLE`; DOC-001 reste le seul `PASS` documentaire R14. 102 empreintes Markdown du manifeste vérifiées, 0 mismatch; le manifeste s’exclut de sa propre empreinte.
- Aucun code produit ou test produit exécuté; aucune expérience, installation, cible, service, accès interne, action R5 non-Markdown, scan, déploiement ou récupération externe n’a eu lieu.


## 2026-10-28 — R16 dossier documentaire final, revalidation et audit

- Enregistré SRC-207/DEC-057 : rédaction documentaire du cahier des charges, PRD, API, UX/UI, backend, domaine et annexes; recherche externe read-only ciblée sur les citations critiques existantes; audit du prompt maître et QA non destructive. Les comparateurs restent MLflow, DVC, FastAPI, BentoML et KServe seulement. Aucune approbation du directeur n’est présumée.
- Revalidation publique SRC-208–216 : versions/releases/licences (dont MLflow `LICENSE.txt`, Apache-2.0; le chemin `LICENSE` racine retourne 404); advisories sélectionnés; DVC #674/#675 ouverts; BentoML #5644/#5646 ouverts et #5699 fermé sans release corrigée confirmée; KServe fix de sécurité sur `master` post-v0.21.0, PR #6366 fusionnée pour tests seulement; Starlette CVE-2026-48710 listée KEV; Cloud Run Johannesburg Tier conflictuel; prix EC2 Cape Town non vérifié; tarifs Azure/SBEE partiels. Voir registre R16.
- Mis à jour la qualification BentoML dans R10 et ajouté l’addendum de revalidation au registre R11. Aucune version interne, installation, cible, service, compte, facture ou configuration EM n’a été consultée; aucun advisory ne conclut l’exposition EM.
- Relu intégralement le texte source du prompt maître en R16 (sections 0–17), ce qui vérifie les sections 0–3.4 et 11 auparavant signalées à contrôler. La mention du plan concernant une revue antérieure des sections 3.5–10 et 12–17 n’a pas été traitée comme preuve; le contrôle actuel repose sur la lecture complète. Le prompt source n’a pas été édité. Les tensions entre briefing historique, instruction ultérieure, GitHub, IDs et approbation sont consignées dans BPL-127.
- Créé BPL-118–127 : cahier des charges, PRD, API conceptuelle, UX/UI, architecture backend, modèle de domaine, matrice inter-documents, registre de revalidation, registre des décisions/gates et rapport QA/audit prompt. Les 25 IDs R15 restent des candidates; R14 conserve ses statuts exacts. Ajouté DEC-057, SRC-207–216, Q-074 et RSK-089.
- Aucune génération de code, expérience, test de produit, simulation, scan/SBOM, clone/installation, repo additionnel, accès interne/cible, opération sur artefact R5 non-Markdown, publication, service, compte, achat, DNS, exposition, transfert ou déploiement. À la date de cette entrée, le dossier portait le statut historique `READY WITH RESERVATIONS`, remplacé après harmonisation par le statut courant `PRÊT SOUS RÉSERVE`; ces statuts restent documentaires. Après présentation, point d’arrêt jusqu’à décision explicite du directeur.
- QA statique finale R16, portée documentaire : 113 Markdown; 553 références locales, 518 contrôlées après exclusion stricte de 35 cibles R5 non-Markdown (sans ouverture ni vérification d’existence), 0 destination manquante; 239 tables/0 erreur de largeur; IDs continus jusqu’à SRC-216, DEC-057, Q-074, RSK-089 et BPL-127; R15/R16 = 25 lignes et 63 paires exactement identiques par ligne; 31 cas R14 tous référencés au statut exact; 112 empreintes Markdown/0 mismatch, manifeste auto-exclu. 20 destinations externes inline distinctes détectées mais pas vérifiées en masse; JSON non contrôlé. QA `PASS` statique uniquement. Aucun statut de test produit ajouté.

## 2026-10-28 — R16 v1.1, recommandations documentaires et QA finale

- Sur SRC-217/DEC-058, étendu le dossier aux recommandations MVP/techniques quantitatives, sans adoption ou décision organisationnelle. Créé Q-075 et RSK-090; aucun owner ou risque résiduel n’est établi.
- Harmonisé BPL-118–127 v1.1 autour d’une tranche proposée local-first : un scope, une tâche et un candidat modèle; manifeste-first; noyau modulaire/runner isolé; revue humaine; batch/CLI local non-production soumis aux gates. C1 conditionnel à une autorisation propre au nouvel usage; C0 sert aux fixtures/repli seulement. CLI + rapport est la modalité de revue par défaut; UI locale conditionnelle. Pas d’API d’inférence réseau par défaut.
- Six matrices pondérées documentent MVP (77), topologie (89), manifeste (82), C1/C0 (76/74), batch (79) et revue CLI/rapport vs UI locale/web (84/66/58); formule et critères explicites, poids total 100 %, échelle 1–5. Les calculs ont été recalculés localement par script documentaire; les scores ne sont pas des benchmarks, seuils ou approbations. Historique des options différées conservé sans les présenter comme rejets formels.
- Ajouté la matrice de cohérence inter-documents; synchronisé les documents R16, registre des sources, décisions, questions, risques, gouvernance des statuts, manifest, index, statut, README, plan directeur et changelog. Audit complet du prompt maître sections 0–17; source non modifiée. Aucune source externe nouvelle ajoutée.
- QA statique après harmonisation : 113 Markdown; 558 références locales (523 contrôlées, 35 destinations R5 non-Markdown exclues sans vérification/lecture), 0 lien fichier manquant; 0 ancre locale manquante; 257 tableaux/0 erreur; séquences continues SRC-001–217, DEC-001–058, Q-001–075, RSK-001–090, BPL-001–127; 0 référence d’ID non enregistrée; 25 exigences R15/63 paires cas-statut alignées; 31 cas R14 préservés; six matrices pondérées recalculées, poids de 100 % et 0 erreur; 112 empreintes Markdown synchronisées, 0 mismatch. Les liens externes n’ont pas été vérifiés en masse.
- Aucun code, test produit, simulation, scan/SBOM, clone/installation, repo additionnel, accès interne, artefact R5 non-Markdown, service, compte, achat, DNS/exposition, transfert, publication ou déploiement. `PRÊT SOUS RÉSERVE` décrit la préparation documentaire seulement. Dossier présenté à l’utilisateur; non transmis au directeur; arrêt en attente de décision explicite.
