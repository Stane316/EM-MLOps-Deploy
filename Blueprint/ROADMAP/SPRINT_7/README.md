# Sprint 7 — Recette, rétrospective et décision d’évolution
## Dossier documentaire complémentaire — hors roadmap officielle P1–P6

**État documentaire :** `READY_FOR_USER_REVIEW`.  
**État produit :** `BLOCKED` / `NOT RUN`; aucune recette, correction, rétro opérationnelle ou décision de clôture produit n’est attestée.  
**Décision utilisateur :** la documentation Sprint 6 a été validée; l’utilisateur a autorisé la documentation Sprint 7 seulement, le 3 novembre 2026.  
**Référence officielle :** PDF MLOps v3.0, conservé inchangé; les phases officielles sont P1–P6 seulement.

> **Positionnement :** le présent Sprint 7 est une proposition documentaire pour préparer, le cas échéant, une future revue de recette, d’écarts et de clôture. Il ne constitue pas une phase officielle, ne crée pas P7, ne clôture pas P1–P6 et ne vaut ni recette produit ni autorisation opérationnelle. P5 et P6 produit ne sont pas attestées; P5 reste bloquée par P4 et P6 par P5. P6 officielle inclut déjà la documentation, la préparation CI/CD/monitoring et une démonstration; le besoin d’un complément doit donc rester justifié et distinct.

## Documents du paquet

1. [Document maître Sprint 7](SPRINT_7.md) — portée, statut, dépendances, portes, livrables documentaires et crosswalk historique.
2. [Sprint 7-01 — Cadrage, critères et preuves](SPRINT_7-01_CADRAGE_CRITERES_PREUVES.md) — critères approuvés ou candidats, matrice de traçabilité et limites des preuves.
3. [Sprint 7-02 — Écarts, coûts et rétrospective](SPRINT_7-02_ECARTS_COUTS_RETROSPECTIVE.md) — constats, incidents/risques, coûts inconnus, maintenance et rétrospective conditionnelle.
4. [Sprint 7-03 — Régression, clôture et décision](SPRINT_7-03_REGRESSION_CLOTURE_DECISION.md) — plans futurs de régression, options de sortie et arbitrage distinct.

Les identifiants S7-Q et S7-T sont locaux à ce dossier; ils ne modifient aucun registre central R14/R15 et ne sont pas des tests approuvés.

## Portée et limites

- La seule action autorisée par l’instruction reçue est la **rédaction documentaire** de ce paquet.
- Aucune recette, inspection produit, correction de code, test, régression, mesure, rétro opérationnelle, acceptation de risque, décision de clôture, publication, transfert ou déploiement n’a été effectué ou autorisé.
- Aucun jeu de données, modèle, fixture, artefact non-Markdown, dépendance, compte, service, machine ou environnement n’a été ouvert ou utilisé. `RAW_CODE_ONLY` reste strict : aucun artefact R5 non-Markdown ne doit être ouvert, lu, hashé ou parsé.
- Les critères, l’autorité de décision, la version, le périmètre, les preuves, les coûts, la maintenance et les délais restent à établir par décisions explicites; aucun rôle ou seuil n’est inventé.
- L’ancienne estimation de 10–16 h / 1–3 semaines présente dans la fiche historique n’est pas adoptée comme charge actuelle. Effort et calendrier actuels : non établis.

## Références

- [PDF officiel v3.0](../../Documentation/CAHIER_DES_CHARGES_OFFICIEL_EM_MLOPS_DEPLOY.pdf) — P1–P6 seulement; P6 (Tableau 9, p. 14) comprend déjà une démonstration et la préparation CI/CD/monitoring.
- [Registre officiel P1–P6](../REGISTRE_AVANCEMENT_P1-P6.md) — durées, dépendances et exécution produit séparées.
- [Sprint 5 documentaire](../SPRINT_5/README.md) — dossier validé, préparation documentaire de P6 seulement.
- [Sprint 6 documentaire](../SPRINT_6/README.md) — dossier complémentaire validé; cela ne prouve pas l’exécution de P6 produit.
- [Ancienne fiche Sprint 7](../SPRINT_7_RECETTE_RETROSPECTIVE_CLOTURE.md) — proposition historique préservée, source de thèmes uniquement; ses estimations et rôles ne sont pas adoptés.

## QA documentaire

**QA locale non destructive du 3 novembre 2026 :** 5 fichiers Markdown; 26 liens locaux vers 8 cibles Markdown, aucune cible manquante; 3 références PDF non-Markdown exclues du contrôle d’existence; 0 lien externe; 21 tableaux/136 lignes de données sans erreur de largeur; aucun champ provisoire détecté. Les ancres/fragments n’ont pas été vérifiés. Aucun contenu produit ni artefact R5 non-Markdown n’a été consulté. Cette QA valide la cohérence documentaire seulement, pas le produit, les critères ou les décisions de recette.

Le statut `READY_FOR_USER_REVIEW` porte sur ces documents, pas sur la recette produit. Après cette revue, attendre les corrections ou instructions de l’utilisateur avant tout autre sprint documentaire. Toute action produit exige une autorisation distincte.