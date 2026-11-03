# Sprint 7-01 — Cadrage, critères et preuves
## Fiche documentaire — aucune recette produit

**État documentaire :** `READY_FOR_USER_REVIEW`.  
**État produit :** `BLOCKED` / `NOT RUN`; aucune exigence n’est acceptée ou évaluée par cette fiche.  
**Portée autorisée :** rédaction de documents Sprint 7 seulement. Sprint 6 documentaire a été validé par l’utilisateur; cette validation ne prouve pas l’exécution de P6.

## 1. Objet et règle de positionnement

Cette fiche propose les décisions et champs minimaux à établir avant toute future recette. La roadmap officielle demeure P1–P6; le PDF ne définit ni Sprint 7 officiel ni P7. P6 comprend déjà une démonstration et la préparation CI/CD/monitoring. Tout complément de recette reste une proposition conditionnelle et ne peut ni remplacer ni clôturer P6.

Aucun test, vérification de produit, collecte ou décision d’acceptation n’a été exécuté dans cette rédaction. L’autorité qui pourrait approuver un critère ou une recette doit être établie explicitement; les rôles nommés dans la fiche historique ne sont pas adoptés par cette fiche.

## 2. Portes d’entrée d’une future revue

| Porte | Information qui devrait être décidée | Défaut prudent |
|---|---|---|
| Besoin | Objet de la revue et relation avec les livrables P6 déjà prévus. | Besoin complémentaire `REVIEW REQUIRED`; ne pas créer P7. |
| Version et scope | Version exacte, usage, mode, exclusions, dates/fenêtre si pertinentes. | `UNKNOWN`; aucune conclusion généralisée. |
| Autorité | Décideur habilité et preuve de sa décision. | Ne pas présumer que le rédacteur, une revue documentaire ou un rôle historique peut approuver. |
| Exigences | Source, ID et statut d’approbation des exigences candidates. | Non approuvée = candidate, non imposable comme critère de recette. |
| Critère | Résultat observable, méthode, unité, support, seuil ou tolérance si applicable. | Critère non défini = `REVIEW REQUIRED` / `BLOCKED`. |
| Cas et preuve | Cas autorisé, preuve permise, provenance, date et limites. | Aucun test ou accès déduit du présent plan. |
| Décision de sortie | Options possibles et portée de la décision. | Aucun choix tacite; pas de clôture par défaut. |

Une réponse partielle couvre seulement l’élément explicitement nommé. Une modification de version, de mode, de cible, de donnée, de scope ou d’audience exige une nouvelle décision avant l’action concernée.

## 3. Matrice de traçabilité — modèle documentaire

| Champ | Contenu à renseigner si la source est autorisée | Contrôle de cohérence |
|---|---|---|
| ID/exigence | Référence stable et statut de décision de la source. | Distinguer `APPROVED` de candidat/ouvert; ne pas inventer un ID source. |
| Décision | Référence/date/portée de la décision autorisée. | Absence = aucune approbation tacite. |
| Version/scope | Produit/version/mode/usage et exclusions. | Toute preuve doit correspondre à cette portée. |
| Critère/oracle | Observation attendue et méthode approuvées. | Pas de seuil ou d’oracle inventé. |
| Cas de test | Référence d’un cas approuvé, si applicable. | Un cas de cette fiche n’est pas un cas R14 officiel. |
| Résultat/statut | Statut exact selon le registre autorisé. | `NOT RUN`, `BLOCKED`, `UNKNOWN` ou simulation ne deviennent pas `PASS`. |
| Preuve | Référence autorisée, date, méthode et contexte. | Aucune preuve non autorisée, aucun accès déduit. |
| Limites | Manques, incertitude, support, population, mode et version. | Limites visibles dans toute synthèse. |
| Disposition | Accepté, refusé, reporté ou toujours ouvert, par décision explicite. | Recommandation du rédacteur ≠ décision du décideur. |

La matrice demeure vide de résultats produit tant qu’aucune source et aucun mandat distinct ne sont autorisés. L’absence d’une valeur ne signifie ni zéro, ni absence du phénomène, ni réussite.

## 4. Statuts et limites d’interprétation

| Valeur documentaire ou future | Usage prudent | Ce qu’elle ne signifie pas |
|---|---|---|
| `READY_FOR_USER_REVIEW` | Le présent paquet attend la revue utilisateur. | Aucun `PASS` produit ni acceptation de recette. |
| `REVIEW REQUIRED` | Une décision, une source ou un critère manque. | Accord tacite ou échec/succès mesuré. |
| `BLOCKED` | Une permission, un prérequis, un oracle ou une entrée indispensable manque. | Test exécuté ou résultat négatif. |
| `NOT RUN` | Aucune exécution n’a eu lieu. | `PASS`, `FAIL`, zéro ou conformité. |
| `UNKNOWN` | L’information n’est pas établie dans les sources autorisées. | Zéro, valeur estimée ou absence certaine. |
| `PASS` / `FAIL` | Statut réservé à un test futur réellement exécuté sous mandat et à son oracle. | Résultat général, conformité globale ou acceptation hors scope. |

Ne pas fusionner statut documentaire, statut de test, décision métier et statut d’une phase officielle. Une validation documentaire ne lève pas P5/P6 et n’autorise aucun test.

## 5. Preuves, références et confidentialité

La future revue peut seulement citer des documents déjà autorisés et pertinents pour la portée décidée. Avant toute collecte ou conservation, il faudrait une décision spécifique sur l’emplacement, l’accès, l’audience, la durée de rétention et la suppression. Aucune destination ou politique n’est présumée ici.

- Les plans, checklists et tableaux de QA documentaire ne sont pas des preuves de comportement produit.
- Une preuve future ne démontre que le critère, la version, le mode et le contexte effectivement couverts.
- Une simulation n’est pas un résultat réel; une absence de preuve n’est pas un `PASS` ni un `FAIL`.
- `RAW_CODE_ONLY` demeure strict : aucun artefact R5 non-Markdown ne doit être ouvert, lu, hashé ou parsé.
- Cette fiche n’autorise pas la consultation de données, modèles, code, logs, systèmes, comptes ou machines.

## 6. Questions locales

| ID | Question à décider | Défaut si sans réponse |
|---|---|---|
| S7-Q01 | Le besoin relève-t-il déjà de P6 ou d’un besoin complémentaire distinct? | Clarifier P6 avant tout nouveau périmètre. |
| S7-Q02 | Quelle version, quelle portée et quel mode seraient couverts? | `UNKNOWN`; aucune recette produit. |
| S7-Q03 | Qui est habilité à approuver les critères et la décision de sortie? | Ne pas déduire l’autorité d’une fiche historique. |
| S7-Q04 | Quelles exigences sont décidées et quelles preuves sont autorisées? | Conserver candidates/ouvertes; aucune collecte. |
| S7-Q05 | Quels oracles, unités et seuils ont été explicitement approuvés? | `REVIEW REQUIRED`; pas de valeurs inventées. |
| S7-Q06 | Où les preuves seraient-elles conservées, avec quels accès et limites? | Aucune écriture ni transmission. |

Ces identifiants sont locaux à Sprint 7; ils n’ajoutent ni exigences officielles ni décisions centrales.

## Références

- [Document maître Sprint 7](SPRINT_7.md).
- [Sprint 7-02 — Écarts, coûts et rétrospective](SPRINT_7-02_ECARTS_COUTS_RETROSPECTIVE.md).
- [Sprint 7-03 — Régression, clôture et décision](SPRINT_7-03_REGRESSION_CLOTURE_DECISION.md).
- [Registre officiel P1–P6](../REGISTRE_AVANCEMENT_P1-P6.md).
- [PDF officiel v3.0](../../Documentation/CAHIER_DES_CHARGES_OFFICIEL_EM_MLOPS_DEPLOY.pdf).
