# Sprint 7-03 — Régression, clôture et décision
## Fiche documentaire — aucun code, test ou transfert

**État documentaire :** `READY_FOR_USER_REVIEW`.  
**État produit :** `BLOCKED` / `NOT RUN`; aucun test de régression ou décision de clôture n’est effectué.  
**Portée autorisée :** rédaction documentaire Sprint 7 seulement.

## 1. Tests de régression — plan futur conditionnel

Ce plan n’autorise pas de corriger le produit ni d’exécuter un test. Une future correction nécessiterait un mandat précis; l’oracle et les cas applicables devraient être écrits et approuvés avant toute modification de code.

| Étape documentaire future | Élément à définir avant code/test | État actuel |
|---|---|---|
| Identifier le défaut | Fait observé, version, scope, source autorisée. | Aucun défaut vérifié; `BLOCKED`. |
| Définir l’oracle | Résultat observable, méthode, préconditions et seuil approuvés. | Aucun oracle produit approuvé. |
| Préparer le cas | Étapes/reproduction autorisées, données permises, résultat attendu. | Aucun test créé/exécuté. |
| Préparer la régression | Cas directement lié et cas non-régression à considérer. | Plan prospectif, `NOT RUN`. |
| Autoriser la correction | Mandat séparé couvrant le fichier, le système et l’action. | Aucune correction autorisée. |
| Autoriser le test | Instruction séparée couvrant environnement, données et preuve. | Aucun test autorisé par ce dossier. |
| Rapport | Statut exact, versions, méthode, résultat, limites et preuve autorisée. | Aucun résultat produit. |

Ne pas convertir `BLOCKED`, `NOT RUN`, `REVIEW REQUIRED`, erreur, simulation, `UNKNOWN` ou absence de preuve en `PASS`. Une réussite future ne vaudrait que pour le test et le périmètre effectivement couverts.

## 2. Options de sortie à soumettre, sans choisir

| Option documentaire | Sens possible si l’autorité compétente la décide | Ce qu’elle n’autorise pas |
|---|---|---|
| Clôture limitée | Fermer un scope/version dont les critères et dispositions sont explicitement décidés. | Clôture de P1–P6, production, conformité générale ou transfert implicite. |
| Rework | Demander une analyse/correction sur un écart défini. | Modification du code sans autorisation distincte. |
| Report | Reporter une décision ou une revue jusqu’à condition explicite. | Toute action pendant le report. |
| No-go / arrêt | Ne pas poursuivre le scope en question. | Reprise sous une autre étiquette sans nouvelle décision. |
| Étude d’évolution / V2 | Préparer un cadrage séparé d’un besoin futur. | Backlog, budget, calendrier, donnée ou autorisation préapprouvés. |
| Revue incomplète | Laisser ouverts les critères, preuves et questions manquants. | Acceptation tacite ou `PASS` par absence d’échec. |

Une recommandation de cette fiche n’est pas la décision. La personne ou instance habilitée doit être confirmée par une instruction explicite; aucun signataire n’est inventé.

## 3. Conditions documentaires d’une future décision

Avant qu’une conclusion soit présentée à la décision, la synthèse devrait :

- nommer la version, le mode, le scope et les exclusions;
- séparer exigences approuvées, candidates et décisions absentes;
- présenter les statuts exacts des cas sans requalification;
- associer toute conclusion à une preuve autorisée et en énoncer les limites;
- distinguer constat, hypothèse, recommandation et décision;
- montrer écarts, inconnues, coûts inconnus, risques ouverts et prérequis non satisfaits;
- distinguer la revue documentaire de toute recette, test ou validation produit;
- expliciter si un élément relève déjà de P6 officielle plutôt que d’un Sprint 7 complémentaire.

Un dossier bien rédigé ne suffit pas à autoriser sa diffusion, sa signature, son stockage dans un service, un transfert ou une exécution.

## 4. Matrice de décision future

| Objet | Question de décision | État sans réponse explicite |
|---|---|---|
| Scope/version | Quel produit, quelle version et quel usage sont couverts? | `REVIEW REQUIRED`. |
| Critère | Quels critères ont été approuvés et par quelle autorité? | Candidat/ouvert; pas de `PASS`. |
| Écart | Est-il corrigé, accepté dans un scope limité, différé ou refusé? | Ouvert; aucun risque accepté. |
| Coût | Quelles pièces et quelle période fondent le montant? | `UNKNOWN`; ne pas assimiler à zéro. |
| Maintenance | Qui l’assure et selon quelle décision? | Pas de handoff ou de disponibilité supposée. |
| Conservation | Où et combien de temps les preuves sont-elles gardées? | Pas de collecte/transmission. |
| Sortie | Clôture limitée, rework, report, no-go, V2 ou revue incomplète? | `REVIEW REQUIRED`; aucun choix automatique. |

## 5. Scénarios locaux de cohérence (non exécutés)

| ID | Scénario de revue future | Contrôle documentaire | Statut produit actuel |
|---|---|---|---|
| S7-T13 | Plan futur confondu avec test exécuté | Le statut reste `NOT RUN` tant qu’aucune exécution autorisée n’existe. | `NOT RUN` |
| S7-T14 | Critère sans autorité ou décision | Laisser `REVIEW REQUIRED`; ne pas marquer accepté. | `BLOCKED` |
| S7-T15 | Cas `PASS` généralisé à une autre version | Borner le résultat à la version/mode réellement testés. | `BLOCKED` |
| S7-T16 | Écart ou risque présenté comme accepté par le rédacteur | Séparer recommandation et décision habilitée. | `BLOCKED` |
| S7-T17 | Coût manquant | Conserver `UNKNOWN`; aucun coût nul ou agrégé n’est fabriqué. | `BLOCKED` |
| S7-T18 | Décision de V2 interprétée comme lancement | Une étude de cadrage nécessiterait une instruction distincte. | `REVIEW REQUIRED` |

Ces scénarios sont des exemples du paquet documentaire; ils ne sont ni des cas R14 ni des tests produits exécutés.

## 6. Portes de sécurité et de périmètre

- La présente autorisation couvre la documentation Sprint 7 seulement.
- Ne pas exécuter de recette, correction, regression, test de sécurité, test d’accessibilité, charge, backup/restore ou action de déploiement.
- Ne pas accéder à des bases, comptes, services, machines, logs, données, modèles ou environnements.
- Ne pas publier, transférer, signer, accepter un risque, demander un achat ou annoncer un handoff.
- Respecter `RAW_CODE_ONLY` : aucun artefact R5 non-Markdown ouvert, lu, hashé ou parsé.
- Les phases officielles P1–P6 et leurs dépendances restent inchangées; le présent S7 n’ajoute pas P7.

## Références

- [Document maître Sprint 7](SPRINT_7.md).
- [Sprint 7-01 — Cadrage, critères et preuves](SPRINT_7-01_CADRAGE_CRITERES_PREUVES.md).
- [Sprint 7-02 — Écarts, coûts et rétrospective](SPRINT_7-02_ECARTS_COUTS_RETROSPECTIVE.md).
- [Registre officiel P1–P6](../REGISTRE_AVANCEMENT_P1-P6.md).
- [Ancienne fiche Sprint 7, préservée](../SPRINT_7_RECETTE_RETROSPECTIVE_CLOTURE.md).
