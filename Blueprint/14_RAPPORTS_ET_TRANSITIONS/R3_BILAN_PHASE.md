# Bilan de phase R3 — Cas d’usage, objectifs et indicateurs — EM MLOps Deploy

**Date :** 26 octobre 2026  
**Statut :** R3 documentaire réalisée et clôturée avec réserves d’approbation métier.  
**Autorisation :** l’utilisateur a explicitement autorisé R3 et validé les recommandations de cadrage (DEC-020/021). Cela ne vaut pas approbation du directeur ni autorisation de données, code, expérimentation ou déploiement.  
**Dépendances :** R1 reste partielle pour validation interne ; R2 est clôturée documentairement avec réserves.  
**Sources R3 nouvellement consultées :** SRC-079–080 ; réutilisation des sources techniques SRC-074–078 et des fiches antérieures SRC-025–027/SRC-062.

## 1. Objectif et portée

Selon le Plan directeur, R3 devait recommander un cas principal de démonstration, identifier tâche/utilisateur/décision aval/conséquences d’erreur et définir des KPI de plateforme distincts des métriques de modèle. La phase devait éviter qu’un dataset populaire, un résultat de benchmark ou un cas cyber générique soit pris pour un besoin réel.

R3 a été exécutée en **recherche et documentation seulement**. Les réponses EM-AUTH ont été prises exclusivement comme contexte organisationnel, sans transfert automatique de besoins ou de fonctions vers EM MLOps. Les questions ouvertes non résolues restent visibles et n’ont pas été closées par inférence.

## 2. Travaux accomplis

1. Relecture du brief MLOps, de l’état des lieux R1, du plan directeur, du bilan et des matrices R2, de la fiche de préparation et du registre Q-001–Q-025.
2. Consultation actuelle des pages UCI officielles Phishing Websites et PhiUSIIL ; enregistrement de SRC-079–080. Seules les métadonnées ont été consultées, aucun fichier téléchargé.
3. Relecture ciblée des guides scikit-learn sur les métriques, la précision-rappel, le rapport par classe, les fuites et la séparation des données (SRC-076–078), ainsi que Rules of ML et ML Test Score (SRC-074–075).
4. Comparaison des familles de cas citées dans le brief (phishing, anomalies, alertes), des sources de données C0–C3 et des modes d’entraînement (simulation seule, réel limité, hybride).
5. Rédaction de `CHOIX_CAS_USAGE_DEMO.md` et `OBJECTIFS_ET_KPI.md`, puis mise à jour des registres, de l’index et de la fiche de préparation.

**Non effectué :** aucun contact du directeur, entretien, accès interne, téléchargement ou traitement de dataset, code, entraînement, benchmark, expérience, sélection de fournisseur, compte, publication, endpoint ou déploiement.

## 3. Résultats et décision documentaire

### Cas de démonstration

- **C1 — classification tabulaire de sites de phishing avec UCI Phishing Websites (2015)** est retenu comme candidat principal pour le travail ultérieur de démonstration. La justification est son lien explicite au brief et le format tabulaire pré-calculé déclaré par UCI (11 055 instances, 30 caractéristiques entières, dépôt 2015, fiche CC BY 4.0). La page UCI souligne elle-même les limites de la fiabilité/du caractère définitif des jeux de données du domaine.
- C1 est un support de preuve de cycle MLOps, **pas une preuve de détection actuelle**. La distribution des classes, le mapping détaillé des labels, les doublons, la provenance au niveau fichier, les fuites et la présence éventuelle d’éléments protégés n’ont pas été audités.
- **C0 — données synthétiques indépendantes** est le repli si C1 ne passe pas les gates de données, de droit, de pertinence ou de ressources. Il ne permet pas d’affirmer la qualité métier d’un modèle.
- C2/PhiUSIIL, plus récent mais contenant URLs/pages Web selon les métadonnées, est écarté du MVP faute de besoin Web confirmé et en raison de l’audit plus complexe. C3, alertes/logs internes, demeure bloqué. La détection d’anomalies est différée faute de définition opérationnelle, données et labels documentés.

### Méthode d’entraînement

L’approche **hybride** est recommandée et validée par l’utilisateur comme direction documentaire : fixtures synthétiques pour éprouver le workflow et ses erreurs, puis un run réel petit et reproductible sur C1 uniquement après audit et autorisation distincte. En cas de blocage, revenir à la simulation seule et l’étiqueter clairement. Cela ne signifie pas que l’entraînement, le téléchargement ou le traitement sont autorisés maintenant.

### Objectifs et indicateurs

La matrice KPI distingue :

- **qualité modèle :** matrice de confusion, précision/rappel/F1/support par classe, courbe précision-rappel/average precision si des scores sont disponibles ; accuracy seulement comme mesure secondaire ;
- **performance MLOps :** complétude de provenance, rejouabilité documentée, respect des approbations, étapes complétées avec statut explicite ;
- **valeur opérationnelle :** durée de cycle à mesurer uniquement si une baseline actuelle existe ; aucun gain, SLA ou seuil de performance chiffré n’est inventé.

Le seuil du modèle, le coût des faux positifs/faux négatifs, la baseline, les critères de recette et les responsables requièrent encore une validation métier.

## 4. Livrables R3

1. [R3_CHOIX_CAS_USAGE_DEMO.md](../04_PRODUIT_ET_SPECIFICATIONS/R3_CHOIX_CAS_USAGE_DEMO.md) — cas principal, alternatives, limites, périmètre, repli et conditions.
2. [R3_OBJECTIFS_ET_KPI.md](../04_PRODUIT_ET_SPECIFICATIONS/R3_OBJECTIFS_ET_KPI.md) — objectifs, définitions de KPI, mesures candidates, preuves, méthodes et seuils en attente.
3. [PHASE_A_CONFIRMER_ANALYSE_PREPARATOIRE_R3_EM_AUTH.md](../99_ARCHIVE/SEPARATE_SCOPE_EM_AUTH/PHASE_A_CONFIRMER_ANALYSE_PREPARATOIRE_R3_EM_AUTH.md) — analyse de préparation et des dix questions, conservée comme annexe historique.
4. [R3_PREPARATION_PHASE.md](R3_PREPARATION_PHASE.md) — photographie de cadrage pré-R3 et addendum de statut.

## 5. Résultat des critères de sortie R3

| Critère du plan | État | Motif / réserve |
|---|---|---|
| Cas principal recommandé ou blocage et repli explicite | **ATTEINT documentairement** | C1 recommandé et validé par l’utilisateur pour le cadrage ; C0 repli. L’approbation métier/directeur du besoin réel reste à confirmer. |
| Population, tâche, labels, erreurs et métriques définis ou signalés comme bloqués | **PARTIEL — paramètres métier en attente** | La tâche candidate et les métriques sont définies ; mapping/volume de labels, population, coûts d’erreur et seuils dépendent de l’audit et du propriétaire métier. |
| Objectifs de plateforme séparés des métriques du modèle | **ATTEINT** | Définitions distinctes dans `OBJECTIFS_ET_KPI.md`. |
| Baseline, méthode et limites indiquées | **PARTIEL** | Mesures et protocole sont proposés ; aucune baseline technique, opérationnelle ou modèle n’a été mesurée. |
| Coût/effort et faisabilité sans chiffres inventés | **ATTEINT au niveau qualitatif** | Comparaison qualitative ; temps, budget, matériel et capacité d’exploitation inconnus. |
| Recommandation, validation utilisateur et autorité métier distinguées | **ATTEINT** | Validation de l’utilisateur consignée DEC-021 ; directeur/propriétaire et permissions séparées. |

## 6. Décisions, réserves et gates

### Validé par l’utilisateur pour le cadrage documentaire

- C1/UCI comme candidat principal de la démonstration ; C0 synthétique en repli.
- Approche hybride, conditionnée à l’audit/autorisation du dataset et aux ressources.
- Périmètre de démonstration mono-organisation et une tâche, avec revue humaine ; pas de données client, collecte live, multi-tenant ou décision cyber autonome.
- Familles de métriques et séparation modèle / plateforme présentées dans `OBJECTIFS_ET_KPI.md`.

### Non validé ou non autorisé

- Cas d’usage comme besoin métier officiel par le directeur/propriétaire ; utilisateurs et responsabilités.
- Jeu UCI comme dataset effectivement approuvé, fichier/téléchargement, attribution, propriété, contenu, données personnelles/tiers, ou licences applicables au projet.
- Entraînement ou toute expérience, accès à un dépôt, service ou environnement, cible/compte/sous-domaine, publication, code produit ou déploiement.
- Seuils métier, classe positive, coûts d’erreur, objectifs chiffrés, budget/calendrier, critères de recette.
- Une recommandation R3 ne vaut ni avis juridique ni validation de conformité ; les gates R2 s’appliquent au scénario réel.

## 7. Conclusion et point d’arrêt

**R3 est clôturée sur le plan documentaire avec réserves de validation métier et de données.** Les critères de sortie sont satisfaits pour produire une recommandation, mais les faits internes, les seuils d’acceptation, la permission du dataset et le cahier des charges restent ouverts.

Au moment de la clôture R3, la phase suivante était **R4 — Paysage MLOps et comparaison d’approches/outils**, et aucune autorisation n’était encore donnée. L’utilisateur a ensuite explicitement autorisé R4 documentairement (DEC-023) ; ses livrables sont dans `../05-recherche-mlops/BILAN_R4.md`. R4 est maintenant clôturée. À la date de rédaction de ce bilan, R5 n’était pas autorisée ; l’utilisateur l’a depuis explicitement autorisée (DEC-026), avec gates de fichier et d’exécution distincts (voir `../04-recherche-ml-et-donnees/BILAN_R5.md`). Les limites de la clôture R3 restent : aucun accès aux données/systèmes, téléchargement/traitement, code, entraînement, publication ou déploiement n’était alors autorisé.
