# Fiche de préparation R3 — Cas d’usage, objectifs et indicateurs — EM MLOps Deploy

**Statut au moment de rédaction :** préparation documentaire ; R3 n’était pas encore autorisée. **Mise à jour : l’utilisateur a autorisé R3 le 26 octobre 2026 ; voir l’addendum de statut actuel en section 8.**  
**Préparée le :** 26 octobre 2026  
**Dépendances :** clôture documentaire R2 ; R1 demeure partielle pour validation interne ; validation préalable du cahier des charges par le directeur requise avant tout code produit.  
**Aucune donnée n’a été téléchargée/traitée et aucun code de produit n’a été écrit en R2 ou dans cette préparation pré-R3.**  
**Analyse complémentaire :** [PHASE_A_CONFIRMER_ANALYSE_PREPARATOIRE_R3_EM_AUTH.md](../99_ARCHIVE/SEPARATE_SCOPE_EM_AUTH/PHASE_A_CONFIRMER_ANALYSE_PREPARATOIRE_R3_EM_AUTH.md) reproduit et analyse les dix questions ci-dessous, croise les questions R1/R2, compare C0–C3 et les options de démonstration d’entraînement. Cette annexe ne remplace pas les livrables R3.

## 1. Objet possible de R3

La phase R3 pourrait déterminer et formaliser **un seul cas d’usage prioritaire**, ses utilisateurs, son résultat, ses critères d’acceptation et ses contraintes. Elle ne décidera pas automatiquement du dataset, du service d’hébergement, des données autorisées ou d’un déploiement : ces décisions nécessitent des gates distincts.

### Cas candidats — aucun n’est sélectionné

| Candidat | Description conditionnelle | Avantage pour la conception | Limites / gates données et sécurité | Statut |
|---|---|---|---|---|
| `C0` — démonstration de cycle MLOps sur données synthétiques | Générer un jeu artificiel indépendant puis illustrer versionnage, entraînement, suivi et promotion d’un modèle de démonstration. | Réduit la dépendance à des données personnelles/réelles si l’indépendance du jeu est vérifiée ; utile pour tester le cycle technique. | Données et métriques artificielles ne prouvent pas une performance réelle ; code/fabrication à autoriser ; les échantillons ne doivent pas être copiés/dérivés de vraies données. | Recommandation de repli possible ; pas approuvée, aucune génération réalisée. |
| `C1` — classification tabulaire d’un jeu public de phishing | Utiliser potentiellement le dataset UCI Phishing Websites (2015), 11 055 lignes/30 caractéristiques selon la fiche, pour illustrer le cycle. | Format statique, descriptif public de caractéristiques, démonstration reproductible potentielle. | Données vieilles, performance non représentative d’URL actuelles ; contenu réel, droits de tiers, provenance et identifiants non contrôlés ; licence CC BY impose attribution et ne règle pas les données personnelles. | Candidat uniquement ; aucun fichier téléchargé/audité ; usage bloqué jusqu’à autorisation. |
| `C2` — classification de données URL/pages Web | Utiliser potentiellement UCI PhiUSIIL (fiche : URL/attributs Web) ou un équivalent. | Plus proche d’une analyse de contenu/URL que d’un simple jeu de caractéristiques. | Fichiers et provenance non inspectés ; URL, HTML et ressources peuvent porter identifiants/contenu tiers/secrets ; collecte Web en direct, service tiers et transfert non autorisés par défaut. | Candidat à risque plus élevé ; aucun fichier téléchargé ; ne pas choisir sans audit et approbation. |
| `C3` — triage d’alertes ou télémétrie réelle | Classer des alertes/logs d’une organisation ou d’un client. | Peut correspondre à un besoin opérationnel réel s’il existe et est approuvé. | Aucune source/propriété/durée/personne/permission connue ; données internes/confidentielles ou personnelles possibles ; exigences d’APDP/contrat et de sécurité à déterminer. | `BLOCKED` ; ne pas copier, importer ni entraîner. |

La source publique d’une page n’établit ni l’existence d’un cas d’usage interne ni l’autorisation d’utiliser ses données. Références données : `SRC-025`, `SRC-026`, `SRC-062` et matrice flux R2.

## 2. Décisions requises du directeur/commanditaire

À recueillir avant de rédiger un cahier des charges R3 :

1. **Objectif métier :** quel problème EM MLOps Deploy doit-il résoudre ? Qui est le commanditaire et le propriétaire opérationnel ?
2. **Utilisateur :** qui utilise le système et dans quel environnement (équipe interne, client, analyste, administrateur) ?
3. **Sortie et action :** score, classe, alerte, explication, registre de modèle ou automatisation ? Qui décide après le résultat ? Quel impact peut avoir une erreur ?
4. **Périmètre produit :** plateforme MLOps générique, pipeline de modèle précis, API de prédiction, tableau de bord ou démonstrateur pédagogique ? Qu’est-ce qui est explicitement hors périmètre ?
5. **Données :** synthétiques, jeu public statique, ou données propres ? Qui peut autoriser leur usage ? URL brute, HTML, IP, email, logs, identifiants, secrets ou données client sont-ils exclus ?
6. **Environnement :** exécution locale, réseau d’entreprise, cloud, région/pays, services autorisés, exigences d’accès/support et budgets. Aucun fournisseur n’est présumé.
7. **Qualité/acceptation :** quelles métriques, seuils, sous-groupes, coût de faux positifs/faux négatifs, tolérance aux erreurs, seuil d’arrêt et exigences de reproductibilité ?
8. **Sécurité/gouvernance :** rôles, approbation humaine, séparation dev/test/prod, rétention/suppression, logs, sauvegardes, incidents et responsable d’exploitation ?
9. **Contraintes :** calendrier, performance/latence, calcul disponible, langues, coûts, licences, maintenance et critères de sortie du MVP.
10. **Décision d’autorisation :** la présente fiche ne vaut pas instruction. Le directeur doit confirmer explicitement le démarrage de R3 et les limites de son périmètre.

## 3. Canevas de fiche cas d’usage (à remplir après autorisation)

| Champ | Décision à documenter |
|---|---|
| Nom / version du cas d’usage | `À DÉFINIR` |
| Problème et preuve du besoin | `À CONFIRMER` par le propriétaire métier |
| Utilisateurs et personnes potentiellement affectées | `À CONFIRMER` |
| Entrées/sorties et décision aval | `À DÉFINIR` ; aucune entrée réelle n’est autorisée par cette fiche |
| Finalité et résultat attendu | `À APPROUVER` |
| Type de tâche et hypothèse de valeur | Classification / ranking / anomalie / autre : `À CHOISIR` |
| Source, propriétaire, licence et autorisation des données | `INCONNU / BLOCKED` jusqu’à accord écrit et audit |
| Catégories de données/personnes et rôles juridiques | `À ÉVALUER` avec registre R2 et avis si requis |
| Environnement, régions et fournisseurs | `À APPROUVER` séparément |
| Métriques et seuils d’acceptation | `À DÉFINIR` avec impact des erreurs |
| Intervention humaine et contestation | `À DÉFINIR` ; nécessairement analysée si une décision touche une personne |
| Sécurité, rétention et effacement | `À DÉFINIR` avant tout essai avec données réelles |
| Propriétaire technique/exploitation | `À NOMMER` ; absent des informations R2 |
| Risques résiduels et critères d’arrêt | `À APPROUVER` |
| Décision de démarrage R3 et date | `NON ACCORDÉE` |

## 4. Proposition de démarche R3 (non exécutée)

Si et seulement si une autorisation explicite est donnée :

1. entretien/cadrage avec le directeur et le propriétaire métier ;
2. formalisation d’un cas d’usage unique et de ce que le système ne fera pas ;
3. cartographie du point de décision, des personnes affectées et des coûts d’erreur ;
4. inventaire des exigences fonctionnelles/non fonctionnelles et des critères d’acceptation ;
5. revue de données à partir d’un schéma et d’une permission — sans importer de contenu à cette étape si cela n’est pas autorisé ;
6. proposition de métriques adaptées (par exemple précision/rappel, faux positifs/faux négatifs, PR-AUC, latence et coût), seuils fixés par le commanditaire et méthode d’évaluation ;
7. analyse des limites de données, biais, fuite, dérive, sécurité et recours humain ;
8. remise du cahier des charges à la validation du directeur. L’approbation de ce cahier ne vaut pas automatiquement autorisation de données, de publication ou de déploiement.

**Aucun entraînement ni benchmark ne fait partie de cette fiche.** Les métriques ci-dessus sont des exemples à sélectionner ultérieurement, pas des exigences déjà décidées.

## 5. Gates indépendants à respecter

| Gate | Condition | Preuve minimale avant d’avancer |
|---|---|---|
| `G0` — autorisation de phase | Démarrer R3. | Instruction explicite du commanditaire/directeur avec portée de phase. |
| `G1` — cas d’usage | Sélectionner et spécifier le besoin. | Fiche d’usage validée, utilisateurs, décision et critères d’acceptation. |
| `G2` — accès aux données | Obtenir un dataset ou des données internes. | Permission écrite du propriétaire, licence/provenance vérifiées, classification/risques et formalités juridiques/APDP déterminées si applicables. |
| `G3` — cahier des charges | Passer à du code produit. | Cahier des charges approuvé par le directeur, hors périmètre explicite et critères acceptés. |
| `G4` — environnement/service | Utiliser un cloud, API, dépôt ou notebook tiers. | Revue sécurité/contrat, pays, accès, sous-traitants, transfert, conservation/suppression, permission d’usage entreprise. |
| `G5` — déploiement | Exposer le produit/modèle. | Autorisation de déploiement distincte, tests, responsables d’exploitation, incident/rollback, accès et obligations de conformité complétés. |

## 6. État à la clôture de R2 — photographie historique

- R3 : **NON AUTORISÉE / NON DÉMARRÉE à la clôture de R2**.
- Cas d’usage : **NON CHOISI à cette date**.
- Dataset : **NON CHOISI, aucun fichier téléchargé**.
- Données internes/personnelles : **AUCUN ACCÈS / AUCUNE COPIE**.
- Code produit : **NON ÉCRIT**.
- Déploiement/service externe : **NON AUTORISÉ / NON SÉLECTIONNÉ**.
- Cette photographie historique a été supersédée par l’autorisation R3 de l’utilisateur (DEC-020), sans changement aux gates données/code/déploiement.

## 7. Résultat de la préparation complémentaire (26 octobre 2026)

L’annexe [PHASE_A_CONFIRMER_ANALYSE_PREPARATOIRE_R3_EM_AUTH.md](../99_ARCHIVE/SEPARATE_SCOPE_EM_AUTH/PHASE_A_CONFIRMER_ANALYSE_PREPARATOIRE_R3_EM_AUTH.md) fournit l’analyse détaillée sans démarrer R3. Elle sépare les faits confirmés, principes transférables, hypothèses EM MLOps et inconnues internes ; reproduit les dix questions de la section 2 ; croise Q-001–Q-025 ; compare C0–C3 et simulation seule / entraînement réel limité / hybride ; distingue recherche résolue, choix recommandés et vrais blocages humains.

**Orientation proposée au stade pré-R3 :** étudier C1 (UCI Phishing Websites, 2015) comme cas tabulaire unique, avec C0 synthétique comme repli, et une démo hybride (tests de flux synthétiques + entraînement réel borné seulement après audit et autorisation). À ce stade, aucune donnée n’avait été téléchargée ou auditée, aucun entraînement n’avait été lancé et aucun cas n’était sélectionné. L’utilisateur a ensuite validé cette orientation pour le cadrage R3 (DEC-021) ; voir les livrables R3. Le site public n’établit ni capacité d’intégration avec EM-CYBERSENTINEL/EM-DEVPILOT, ni matériel interne.

Le plan directeur intitule la phase **R3 — Cas d’usage, objectifs et indicateurs**. À la date de cette préparation, les livrables prévus — `docs/02-recherche-metier/CHOIX_CAS_USAGE_DEMO.md` et `docs/02-recherche-metier/OBJECTIFS_ET_KPI.md` — n’étaient pas créés. Leur création est maintenant autorisée par DEC-020 et leur contenu courant se trouve dans ces fichiers ; cette fiche reste une photographie de préparation.

## 8. Addendum — autorisation et résultat documentaire R3

L’utilisateur a autorisé explicitement R3 et validé les recommandations préparatoires le 26 octobre 2026. Les livrables R3 ont été produits ; C1 est retenu comme candidat principal de démonstration, C0 comme repli et l’approche hybride comme stratégie recommandée sous gates. L’approbation du directeur/propriétaire métier demeure à obtenir ; les seuils KPI ne sont pas fixés.

**R3 documentaire réalisée ; aucun accès, téléchargement/traitement de données, entraînement, code, expérimentation, contact du directeur, publication ou déploiement n’a été effectué dans R3.** Voir [R3_BILAN_PHASE.md](R3_BILAN_PHASE.md). L’utilisateur a ensuite autorisé R4 documentairement, désormais clôturée dans `../05-recherche-mlops/BILAN_R4.md`, puis autorisé le sprint R5 sous DEC-026. **R5 est en cours au niveau documentaire ; le fichier C1 et toute exécution restent bloqués par des gates distincts** ; voir `../02-recherche-metier/FICHE_PREPARATION_R5.md` et `../04-recherche-ml-et-donnees/BILAN_R5.md`.
