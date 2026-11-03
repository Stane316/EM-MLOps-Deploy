# R16 — Matrice de traçabilité inter-documents

**Version :** 1.1 · **Date :** 28 octobre 2026  
**Statut :** matrice de traçabilité et de cohérence documentaire; les 25 exigences restent candidates non approuvées. Le MVP et les scores sont des recommandations, non des décisions.  
**Base :** R15 BPL-117, cas R14 BPL-115, R16 BPL-118–127; DEC-057/SRC-207 et SRC-217/DEC-058.

> Les IDs R15 et les statuts R14 ci-dessous sont repris, pas requalifiés. `DOC-001 PASS` est le résultat de QA documentaire R14 uniquement; il ne signifie pas que R15 ou R16 a passé cette QA, ni qu’un produit fonctionne. Aucun cas de test nouveau n’a été exécuté.

## 1. Légende

- `CDC` = cahier des charges R16; `PRD`, `API`, `UX`, `ARCH`, `DOM` renvoient aux spécifications R16.
- Les colonnes de documents indiquent où le sujet est développé; le texte normatif reste R15 et les réserves du CDC.
- Les statuts R14 sont exacts au 28-10-2026 et restent indépendants du statut d’approbation R15 (`NON APPROUVÉ / À EXAMINER`).
- La matrice principale couvre les 25 exigences et les 63 correspondances de cas/statut listées dans R15. La matrice ajoutée ci-dessous relie la recommandation MVP aux six documents associés, sans modifier les exigences ou les états R14.

## 2. Matrice principale

| Exigence R15 candidate | Besoin abrégé | Points d’ancrage R16 | Cas R14 et statut exact | Décision/gate principal | Statut d’approbation |
|---|---|---|---|---|---|
| R15-REQ-001 | Gouvernance/traçabilité des exigences | CDC §2, §7, §15; PRD §8–10; QA report | `REQ-001` — `REVIEW REQUIRED`; `DOC-001` — `PASS` **QA R14 seulement** | Q-072; baseline et change control, directeur | Candidate, non approuvée |
| R15-REQ-002 | Besoin, valeur, baseline et succès | CDC §3.2–3.3; PRD §2, §4 | `REC-001` — `BLOCKED`; `REQ-001` — `REVIEW REQUIRED` | Q-005/Q-010/Q-065; owner métier et signataire | Candidate, non approuvée |
| R15-REQ-003 | Provenance, droits et autorisation de données | CDC §9–10; PRD §6; API §5; DOM §2/4 | `DATA-001` — `BLOCKED`; `SEC-003` — `BLOCKED` | Q-004/Q-020–022/Q-067 | Candidate, non approuvée |
| R15-REQ-004 | C1/C0, portée R5 et labels opaques | CDC §3.1/§9; PRD §6; DOM §4/§7 | `DATA-001` — `BLOCKED`; `ML-001` — `BLOCKED`; `DEMO-001` — `NOT RUN`; `DEMO-002` — `BLOCKED` | Q-002/Q-005/Q-021/Q-034; maintenir `RAW_CODE_ONLY` | Candidate, non approuvée |
| R15-REQ-005 | Protocole/split/validité d’évaluation | CDC §9/§13; PRD §4/§8; DOM §4/§7 | `ML-001` — `BLOCKED`; `ML-002` — `BLOCKED` | Q-021/Q-034–035/Q-067; data/ML owners | Candidate, non approuvée |
| R15-REQ-006 | Métriques, seuils et recette | CDC §3.3/§7/§13; PRD §4/§10 | `ML-003` — `BLOCKED`; `REC-001` — `BLOCKED` | Q-010/Q-065; oracle métier | Candidate, non approuvée |
| R15-REQ-007 | Provenance de bout en bout | CDC §4/§6/§9; PRD §5/§8; API §4–5; ARCH §3–4; DOM §3–4 | `INT-001` — `BLOCKED`; `ML-004` — `BLOCKED` | Q-031–033/Q-053/Q-055/Q-057 | Candidate, non approuvée |
| R15-REQ-008 | Reproductibilité/re-run autorisé | CDC §9/§13; PRD §4; API §5–7; DOM §5–7 | `ML-004` — `BLOCKED`; `INT-001` — `BLOCKED` | Q-031–033/Q-039; aucun rerun implicite | Candidate, non approuvée |
| R15-REQ-009 | Rôles et transitions sensibles | CDC §5/§10–11; PRD §7–8; API §3–4; UX §2/§6; ARCH §3/§7; DOM §5/§8 | `UNIT-002` — `BLOCKED`; `DOM-001` — `REVIEW REQUIRED`; `E2E-001` — `BLOCKED`; `REC-001` — `BLOCKED` | Q-054/Q-060/Q-065/Q-072; autorité à nommer | Candidate, non approuvée |
| R15-REQ-010 | Modes et preuves séparés | CDC §2.3/§6/§13; PRD §7; API §4/§6; UX §5–6; DOM §5 | `DEMO-001` — `NOT RUN`; `DEMO-002` — `BLOCKED`; `DEMO-003` — `NOT APPLICABLE`; `E2E-001` — `BLOCKED` | Q-001/Q-036/Q-066/Q-070; mandat séparé | Candidate, non approuvée |
| R15-REQ-011 | API conditionnelle versionnée | CDC §11; PRD §8; API §1–8; ARCH §2–4 | `API-001` — `BLOCKED`; `API-002` — `BLOCKED`; `INT-002` — `BLOCKED` | Q-053/Q-055–058; transport/owner non choisis | Candidate, non approuvée |
| R15-REQ-012 | Identité, autorisation, scopes | CDC §5/§10; PRD §8; API §2–3/§7; UX §2/§6; ARCH §3/§6–7; DOM §2/§8 | `SEC-002` — `BLOCKED`; `UNIT-002` — `BLOCKED` | Q-054/Q-060; IdP/roles à confirmer | Candidate, non approuvée |
| R15-REQ-013 | États, mesures et signaux | CDC §2.3/§8/§10; PRD §7–8; API §6; UX §6–8; ARCH §4/§8; DOM §5/§7 | `UNIT-001` — `BLOCKED`; `ML-005` — `BLOCKED`; `OPS-001` — `BLOCKED` | Q-042/Q-067; R8 reste ouvert | Candidate, non approuvée |
| R15-REQ-014 | Mandat sécurité | CDC §10/§13; PRD §8; ARCH §6–7; QA §4 | `SEC-001` — `BLOCKED`; `SEC-005` — `BLOCKED`; `SEC-003` — `BLOCKED` | Q-066/Q-068; mandat par cible/action | Candidate, non approuvée |
| R15-REQ-015 | Supply chain, versions et advisories | CDC §10/§12/§14; PRD §8; ARCH §6–7; sources SRC-208–212 | `SEC-004` — `BLOCKED`; `REQ-001` — `REVIEW REQUIRED` | Q-040/Q-044–045; pas de SBOM/scan sans mandat | Candidate, non approuvée |
| R15-REQ-016 | Exploitation, réponse et rollback | CDC §8/§12–13; PRD §5/§8; API §4/§7; UX §4/§6; ARCH §4/§8; DOM §5/§7 | `OPS-001` — `BLOCKED`; `OPS-003` — `BLOCKED` | Q-001/Q-042/Q-051/Q-066; service/owner manquants | Candidate, non approuvée |
| R15-REQ-017 | Backup/restore, rétention et objectifs | CDC §8/§12–13; PRD §8; ARCH §8–9; DOM §4/§7 | `OPS-002` — `BLOCKED` | Q-032/Q-050/Q-071; restore uniquement avec mandat distinct | Candidate, non approuvée |
| R15-REQ-018 | Accessibilité applicable | CDC §8/§11/§14; PRD §8; UX §7/§9–10 | `ACC-001` — `NOT RUN`; `ACC-002` — `NOT RUN`; `ACC-003` — `BLOCKED` | Q-063–064; juridiction/niveau/owner | Candidate, non approuvée |
| R15-REQ-019 | Parcours/participants/acceptation UX | CDC §5–6/§13; PRD §3/§7/§10; UX §2/§4/§10 | `ACC-003` — `BLOCKED`; `E2E-001` — `BLOCKED`; `REQ-001` — `REVIEW REQUIRED` | Q-059–064; parcours non approuvé, aucune session | Candidate, non approuvée |
| R15-REQ-020 | Gouvernance des preuves | CDC §2.2/§13; PRD §10; API §5–7; ARCH §3/§7–8; DOM §3–7 | `REQ-001` — `REVIEW REQUIRED`; `REC-001` — `BLOCKED`; `DOC-001` — `PASS` **QA R14 seulement** | Q-033/Q-069; classification/dépôt/rétention | Candidate, non approuvée |
| R15-REQ-021 | Recette et acceptation produit | CDC §13/§15; PRD §10; UX §10; QA report | `REC-001` — `BLOCKED`; `REQ-001` — `REVIEW REQUIRED` | Q-010/Q-065/Q-072/Q-074; directeur/signataire | Candidate, non approuvée |
| R15-REQ-022 | Environnement, coût et responsabilités | CDC §12/§14; PRD §2/§9; ARCH §1/§5/§9–10 | `DEMO-002` — `BLOCKED`; `REC-001` — `BLOCKED` | Q-046–052; budget/provider/owner non établis | Candidate, non approuvée |
| R15-REQ-023 | Revalidation des sources | CDC §12/§14; PRD §8–9; sources SRC-208–216; QA §5 | `REQ-001` — `REVIEW REQUIRED`; `DOC-001` — `PASS` **QA R14 seulement**; aucun test R16 | Q-074; revalider avant tout choix réel | Candidate, non approuvée |
| R15-REQ-024 | Baseline et change control | CDC §7/§14–15; PRD §8–9; décisions D-01/D-02/D-14 | `REQ-001` — `REVIEW REQUIRED`; `REC-001` — `BLOCKED` | Q-072/Q-073/Q-074; version/autorité à confirmer | Candidate, non approuvée |
| R15-REQ-025 | Limites de portée et nouvelle autorisation | CDC §4.3/§13/§15; PRD §5/§9; API §1/§7; ARCH §1/§10; QA §3 | `DATA-001` — `BLOCKED`; `DEMO-003` — `NOT APPLICABLE`; `SEC-003` — `BLOCKED`; `DOC-001` — `PASS` **QA R14 seulement** | DEC-057, Q-074; aucune extension implicite | Candidate, non approuvée |

## 3. Matrice de cohérence des recommandations R16

| Recommandation/sujet | CDC | PRD | API | UX/UI | Backend | Domaine | R15 / gate | Statut documentaire |
|---|---|---|---|---|---|---|---|---|
| Besoin métier — hypothèse de traçabilité/gouvernance | §3.2–3.3, §15 | §1–2, §11 | §1 | §1, §10 | §1, §10 | §1 | R15-REQ-002; Q-005/Q-010/Q-075 | Hypothèse à confirmer; pas de problème métier établi. |
| MVP vertical : un scope, une tâche, un candidat, revue humaine | §4.1/4.4, §6, §13 | §1, §5, §7–10 | §1.1, §4, §8 | §1, §3–5 | §2–5 | §1, §5–6 | R15-REQ-007/009/010/020/021; Q-075 | `RECOMMENDED / CONDITIONAL`; non adopté. |
| Données C1 conditionnel / C0 fixtures-repli; `RAW_CODE_ONLY` | §3.1, §9, §13 | §1, §5–6 | §5.2 | §4–6 | §4.1/§6 | §2/§4/§7 | R15-REQ-003–006; Q-021/Q-067 | C1 score 76, C0 74; nouveaux droits/usage non autorisés. |
| Topologie noyau modulaire + runner isolé | §11.1 | §5/§9 | §1.1, §4–7 | §3–5 | §2–5 | §3/§5–6 | R15-REQ-007/008/016/022; Q-031–033/Q-053–058 | Score 89; recommandation conditionnelle, aucun composant/ADR choisi. |
| Manifeste-first; MLflow fallback selon collaboration | §11.1 | §5/§8–9 | §4–5 | §3–5 | §3–4/§5 | §2–4/§7 | R15-REQ-007/008/020; Q-031–033/Q-058 | Scores 82/78; emplacement/store/owner à approuver. |
| Batch/CLI local non-production; pas de listener réseau | §4.1/4.4, §11/13 | §1/§5/§9–10 | §1.1/§4/§8 | §4–6 | §4–5 | §5.2/§6.2 | R15-REQ-010/016/022/025; Q-001/Q-066/Q-070/Q-075 | Score 79; `CONDITIONAL`; aucune cible/ressource/autorisation. |
| Revue humaine CLI + rapport vs UI locale/web | §4.1/§11.1 | §1/§5/§7 | §1.1/§4/§8 | §1/§3–5/§10 | §2–5 | §6 | R15-REQ-018/019/021; Q-059–064/Q-075 | Scores 84/66/58; CLI+rapport par défaut; UI conditionnelle; aucun test utilisateur. |
| API privée comme fallback si interaction validée | §11.1 | §5/§9 | §1.1/§4/§7 | §3–5 | §1/§6–7 | §6/§8 | R15-REQ-011/012/014/016; Q-053–058 | FastAPI 67; candidate seulement, Starlette/deps et ops à revoir. |
| Critères d’acceptation et indicateurs | §7.1/§8/§13 | §4/§10 | §8 | §10 | §5/§10 | §7 | R15-REQ-001–025; Q-065/Q-073/Q-075 | Cibles 100 %/0 proposées; non mesurées et non approuvées. |
| V2 / conditions de changement | §11.1/§14–15 | §9/§11 | §1.1/§8 | §3–4/§10 | §5/§9–10 | §5/§9 | R15-REQ-022–025; Q-075; DEC-058 | Déclencheurs documentés; aucune roadmap/décision adoptée. |

**Règle de cohérence :** un statut `RECOMMENDED` dans une spécification reprend la même recommandation et le même gate; aucune spécification ne doit présenter une option candidate comme sélectionnée. Les détails des notes/poids et raisons sont dans [`R16_DECISIONS_ET_PORTES.md`](R16_DECISIONS_ET_PORTES.md). Les références R15 et les statuts R14 de la matrice principale restent inchangés.

## 4. Contrôle de conservation des statuts R14

La matrice reprend, ligne par ligne, les **63** correspondances cas/statut de R15. Les 31 identifiants de cas R14 (30 cas produit + `DOC-001`) conservent leur unique statut gouverné : 24 `BLOCKED`, 3 `NOT RUN`, 2 `REVIEW REQUIRED`, 1 `NOT APPLICABLE` pour les 30 cas produit; `DOC-001` est le seul `PASS` dans R14 et reste limité à la QA R14 au 28-10-2026. Cette concordance est un report documentaire de R15, pas une réexécution ou un nouveau résultat R16.

Aucun autre test n’a été exécuté. La QA documentaire R16 a un résultat distinct et sera enregistrée dans [`R16_RAPPORT_QA_ET_AUDIT_PROMPT.md`](R16_RAPPORT_QA_ET_AUDIT_PROMPT.md); elle ne doit pas être ajoutée comme un statut de test produit dans la matrice R14.

## 5. Règles de changement

- Ne pas renommer, supprimer ou fusionner un ID R15 sans décision formelle, motif, auteur, date, version et références affectées.
- Une correction de formulation n’approuve pas l’exigence et ne modifie pas la priorité.
- Une question résolue par le directeur ne change que le statut de la décision concernée; les cas R14 gardent leur statut jusqu’à une nouvelle exécution autorisée et prouvée.
- Chaque nouveau test futur doit être autorisé et sa correspondance ne doit pas réécrire rétroactivement un statut historique.

Voir les registres R15 et le [`R16_REGISTRE_REVALIDATION_SOURCES.md`](R16_REGISTRE_REVALIDATION_SOURCES.md) pour les preuves de soutien.