# Sprint 3-01 — Prérequis P3, traçabilité P4 et porte d’entrée

**Place :** Sprint 3 → premier sous-sprint documentaire  
**Mapping :** préparation documentaire de P4 — Inférence de référence (PDF v3.0, Tableau 9, p. 14).  
**État :** `VALIDATED_BY_USER` comme documentation Sprint 3; aucun travail P2/P3/P4 produit n’est attesté comme réalisé.  
**Décision utilisateur actuelle :** Sprint 0–6 sont `VALIDATED_BY_USER` comme documentation; l’utilisateur a autorisé Sprint 7 documentaire seulement, prêt pour revue (`READY_FOR_USER_REVIEW`) et hors P1–P6; cela ne crée pas P7. P1–P6 produit ne sont pas attestées, P5 reste bloquée par P4 et P6 par P5. Aucune validation documentaire n’autorise une action produit. Après revue de Sprint 7, attendre les corrections ou instructions avant tout autre sprint documentaire.
**Porte d’exécution :** P4 dépend de P3; P3 dépend de P2. Les dossiers validés ne valent pas réalisation de ces phases.

## 1. But et sources

Relier le livrable P3 réellement attendu aux activités P4 du PDF, préciser les preuves d’entrée nécessaires et établir la limite documentaire avant toute conception de modèle/adaptateur ou test. Sources prioritaires : PDF v3.0, Tableau 9 p. 14 (durées, dépendances, activités, livrables), Tableaux 7–8 pp. 11–13 (architecture/outils), Tableau 10 pp. 15–16 (cibles). Le [registre P1–P6](../REGISTRE_AVANCEMENT_P1-P6.md) conserve la roadmap officielle. Le dossier [Sprint 2](../SPRINT_2/README.md) est validé comme documentation seulement.

Utiliser les étiquettes `OFFICIEL PDF`, `VALIDÉ PAR L’UTILISATEUR`, `FAIT RAPPORTÉ`, `PROPOSITION`, `UNKNOWN/BLOCKED` et `NOT RUN`. La validation Sprint 2 ne prouve pas que P3 a été exécutée.

## 2. Porte d’entrée et état des preuves

- L’utilisateur a validé la documentation Sprint 6 et autorisé Sprint 7 documentaire seulement; aucune réalisation P3/P4/P5/P6 produit n’en découle.
- La phase produit P3 dépend officiellement de P2; aucun livrable produit P2 n’est attesté dans le dossier courant.
- P4 dépend officiellement de P3; le livrable P3 « Simulation de bout en bout, tests de scénarios » n’est pas attesté comme réalisé.
- P4 produit est donc `BLOCKED_FOR_EXECUTION`; cette fiche n’autorise ni modèle, ni accès, ni code, ni installation ou test.
- « Non attesté dans le dossier courant » n’est pas une affirmation qu’un artefact ne peut exister ailleurs; toute preuve ultérieure doit être examinée avec source/version/statut exacts.

## 3. Matrice P2 → P3 → P4

| Phase/prérequis | Attente officielle ou rôle futur | Preuve requise avant réalisation | État courant / règle |
|---|---|---|---|
| P1 — Cadrage et conception | 2 semaines; prérequis officiel de P2. | Spécification, maquettes, backlog réellement livrés si la réalisation P2 le requiert. | Exécution P1 non attestée; ne pas combler les manques de P2/P3 par supposition. |
| P2 — Socle applicatif | 4 semaines; dépend de P1. Services, SQLite, catalogue, états, rapports, CLI/dashboard de base. | Livrable produit « Socle Web + CLI avec catalogue et rapports » et contrats disponibles. | Sprint 1 validé documentairement seulement; P2 non attestée comme réalisée. |
| P3 — Simulation et workflows | 3 semaines; dépend de P2. Fixtures synthétiques, runner, erreurs/blocages, intégration MLflow. | Livrable produit P3 « Simulation de bout en bout, tests de scénarios », avec sorties/références effectives. | Sprint 2 validé documentairement seulement; P3 non attestée comme réalisée. |
| P4 — Inférence de référence | 2 semaines; dépend de P3. Vérification ONNX, adaptateur d’inférence, tests hors ligne. | Entrées P2/P3 et référence/version de modèle réellement disponibles; autorisation distincte de développement/tests. | Objet de Sprint 3 documentaire; réalisation P4 bloquée par la preuve P3 manquante. |
| P5/P6 | P5 (4 semaines) dépend de P4; P6 (4 semaines) dépend de P5. | Évaluation/audit/entraînement P5 puis extensions/CI/CD/monitoring/démo P6. | Hors de Sprint 3; ne pas anticiper métriques, entraînement ou extensions. |

Durées de phases inchangées : P1 2 semaines; P2 4; P3 3; P4 2; P5 4; P6 4 — 19 semaines indicatives au total selon le PDF, sans date de démarrage. Aucune charge propre à Sprint 3 n’est inventée.

## 4. Tâches documentaires

1. Extraire le libellé officiel, les activités, le livrable, la durée et la dépendance P4 du Tableau 9.
2. Distinguer la validation documentaire de Sprint 2 de l’exécution P3 et exiger la preuve du livrable P3 avant toute réalisation P4.
3. Lister les entrées P2/P3, leurs contrats et leurs références/version requises sans inventer champs ou IDs.
4. Marquer le modèle, sa provenance, sa version, ses droits, les entrées et le dénominateur des tests `UNKNOWN` tant qu’ils ne sont pas fournis/validés.
5. Tracer les activités P4 vers Sprint 3-02 (ONNX/adaptateur) et 3-03 (tests hors ligne/traçabilité).
6. Maintenir les anciennes fiches S3/S4/S5 en historique; ne pas importer CLI/C0, runner/C1 ou estimation.

## 5. Livrables documentaires et critères

### Livrables

- matrice des preuves P2/P3 et de leur dépendance vers P4;
- registre des entrées, modèles, versions, accès et responsabilités inconnus;
- table de correspondance activité/livrable P4 → fiche → preuve/test futur;
- gate `BLOCKED_FOR_P4_EXECUTION` tant que P3 produit n’est pas attestée et que les autorisations ne sont pas accordées.

### Critères documentaires

- [x] P4 est reliée au Tableau 9 p. 14, avec durée 2 semaines et dépendance P3.
- [x] P2→P3→P4 et leurs livrables officiels sont explicités sans traiter la validation Sprint 2 comme exécution P3.
- [x] Les tâches ONNX, adaptateur et tests hors ligne sont attribuées à Sprint 3-02/03.
- [x] Les preuves P3, modèle, entrées, version et autorisations absentes sont `UNKNOWN/BLOCKED`.
- [x] Les durées et dépendances P1–P6 sont préservées; aucune durée Sprint 3/estimation historique n’est adoptée.
- [x] Aucun code, modèle, donnée, fixture, accès, installation, test, inférence ou action produit n’est effectué.

## 6. Responsabilités, risques et arrêt

- **Agent documentaire :** tracer les exigences et les preuves attendues, maintenir le blocage, exécuter la QA documentaire seulement.
- **Utilisateur/porteur :** revue du document Sprint 3 et éventuelles corrections.
- **Directeur :** seules les décisions produit qui lui seront explicitement soumises; aucune approbation ne lui est imputée.

| Risque | Traitement |
|---|---|
| Sprint 2 documentaire confondu avec P3 exécutée | Exiger le livrable produit P3 et ses références; maintenir P4 bloquée. |
| Modèle ou entrée choisi pour remplir la fiche | Ne rien sélectionner/télécharger; demander un artefact/protocole autorisé au moment approprié. |
| P5 anticipée en P4 | Garder évaluation, entraînement, métriques et comparaison en P5. |
| Anciennes fiches C0/C1 prises pour baseline | Utiliser le crosswalk du document maître; le PDF prévaut. |
| Cible p. 16 présentée comme résultat | Garder les tests `NOT RUN` et le dénominateur futur inconnu. |

**Porte d’arrêt :** Sprint 0–6 sont `VALIDATED_BY_USER` comme documentation; l’utilisateur a autorisé Sprint 7 documentaire seulement, prêt pour revue (`READY_FOR_USER_REVIEW`) et hors P1–P6; cela ne crée pas P7. P1–P6 produit ne sont pas attestées, P5 reste bloquée par P4 et P6 par P5. Aucune validation documentaire n’autorise une action produit. Après revue de Sprint 7, attendre les corrections ou instructions avant tout autre sprint documentaire.
