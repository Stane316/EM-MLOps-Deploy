# R16 — Rapport de QA documentaire et audit du prompt maître

**Version :** 1.1 · **Date :** 28 octobre 2026  
**Portée :** QA statique et documentaire, non destructive; aucun test/code produit.  
**Statut du dossier :** `PRÊT SOUS RÉSERVE` — recommandation présentable en revue, sans approbation du directeur.  
**Autorisation :** DEC-057/SRC-207 et autorisation de recommandations/scoring documentaires SRC-217/DEC-058.  
**Revalidation externe ciblée :** SRC-208–216; détails et limites dans [`R16_REGISTRE_REVALIDATION_SOURCES.md`](R16_REGISTRE_REVALIDATION_SOURCES.md).

> **Conclusion de QA.** Les contrôles ci-dessous ne portent que sur les documents, leurs références locales, tableaux, IDs, traçabilité, cohérence et calculs pondérés déclarés. Ils ne démontrent ni comportement logiciel, sécurité, conformité, accessibilité, qualité ML ou acceptation métier. Les scores sont des jugements analytiques explicites, pas des benchmarks. Les 25 exigences R15 demeurent candidates non approuvées; aucune recommandation n’est une décision du directeur.

## 1. Décision de préparation du dossier

### Statut retenu : `PRÊT SOUS RÉSERVE`

Les trois statuts français de préparation documentaire utilisés pour la présentation R16 sont :

- **`PRÊT À SOUMETTRE`** — paquet documentaire cohérent pour revue sans réserve matérielle connue; ne signifie jamais approbation ou autorisation d’implémenter.
- **`PRÊT SOUS RÉSERVE`** — paquet cohérent pour une revue décisionnelle, avec gates/inconnues matériels qui empêchent une baseline approuvée ou une mise en œuvre; **statut retenu pour R16**.
- **`NON PRÊT`** — défauts documentaires, incohérences de traçabilité ou lacunes qui empêchent une revue éclairée; correction requise avant soumission.

**Pourquoi `PRÊT SOUS RÉSERVE` :** les spécifications et registres sont réunis et alignés sur une recommandation principale, des replis et des conditions d’évolution; les scores publiés ont été recalculés, leurs poids totalisent 100 %, la cohérence inter-documents et les statuts R14 ont été contrôlés. En revanche, le propriétaire métier n’a pas confirmé le problème/la valeur; utilisateurs, tâches et rôles restent hypothétiques; les 25 exigences R15 ne sont pas approuvées; droits/finalité/mapping des données, owners, ressources, critères/seuils, identité, stockage, target, budget/provider, exploitation, juridiction/accessibilité applicable et signataire restent ouverts. Plusieurs prix et avis restent partiels/ambigus.

**Pourquoi ce n’est pas `PRÊT À SOUMETTRE` sans réserve :** les inconnues énumérées sont des préconditions de décision ou de conception, pas des détails mineurs. Le dossier ne constitue pas une baseline ni un engagement produit.

**Pourquoi ce n’est pas `NON PRÊT` :** les six documents de spécification et les annexes de traçabilité, décisions, sources et QA sont présents; l’hypothèse métier, les réserves et l’autorité sont explicites; les alternatives et critères de changement sont documentés; la matrice recopie fidèlement les exigences R15 et les statuts R14; les contrôles documentaires n’ont pas relevé de liens locaux manquants, de tableau mal formé ou d’erreur arithmétique.

Ce statut est une évaluation documentaire seulement. Un avis favorable de l’utilisateur ou la présentation du dossier ne vaut ni décision du directeur, acceptation d’un risque, adoption des scores ou autorisation d’action. La transmission au directeur n’est pas effectuée par ce travail.

## 2. Portée et résultats de la QA statique

### Contrôles effectués

- Références de fichiers Markdown locaux et fragments/ancres sur l’ensemble des documents Blueprint; les destinations R5 non-Markdown ont été exclues sans les ouvrir, lire, interpréter, hasher, parser ou tester.
- Largeur des tableaux Markdown (séparateur, en-tête et lignes), hors blocs de code.
- Continuité, doublons et trous des IDs source, décision, question, risque et ressource du manifeste.
- Référence d’ID enregistrée pour les familles `SRC`, `DEC`, `Q`, `RSK` et `BPL` dans les Markdown.
- Présence des 25 exigences et comparaison, par exigence, des 63 paires cas/statut dans R15 et R16.
- Recalcul indépendant des six matrices de comparaison; validation de l’échelle 1–5, des poids totalisant 100 % et des scores inscrits par la formule `somme(note / 5 × poids)`.
- Relecture croisée de la cohérence recommandation/gates entre CDC, PRD, API, UX/UI, backend, domaine, décisions et traçabilité.
- Audit du prompt maître complet, sections 0–17; synchronisation des empreintes documentaires dans le manifeste après les modifications R16.

### Résultats quantitatifs finaux

| Contrôle | Résultat | Portée et limites |
|---|---|---|
| Fichiers Markdown sous `Blueprint/` | 113 | Analyse des Markdown seulement; aucun autre artefact R5 non-Markdown ouvert. |
| Références locales | 558 au total; 523 contrôlées; 35 références vers R5 non-Markdown exclues; 0 fichier cible manquant. | Les 35 cibles sont exclues sans vérification de leur existence ou de leur contenu. |
| Fragments/ancres Markdown locaux | 0 ancre manquante détectée. | Vérification documentaire des headings/IDs; ne valide pas les liens externes. |
| Destinations externes | 26 occurrences détectées; aucune vérification en masse. | Revalidation ciblée seulement; voir SRC-208–216. |
| Tableaux Markdown | 257 blocs; 0 erreur de largeur. | Contrôle structurel; le sens métier ou la validité juridique n’est pas évalué par ce test. |
| Séquences `SRC` / `DEC` / `Q` / `RSK` | Continues sans doublon ni trou : `SRC-001–217`, `DEC-001–058`, `Q-001–075`, `RSK-001–090`. | IDs de registre, sans effet d’approbation. |
| Ressources `BPL` | `BPL-001–127` sans trou ni doublon; 112 empreintes Markdown vérifiées/synchronisées, 0 mismatch; manifeste auto-exclu. | Les empreintes ne prouvent ni droits, sécurité ni provenance juridique. Aucun checksum R5 non-Markdown n’a été calculé. |
| Matrice R15/R16 | 25 lignes dans chaque matrice; 63 paires cas/statut identiques par exigence; 0 écart de traçabilité. | Les exigences R15 restent candidates; aucun test R14 n’a été réexécuté. |
| Cas R14 reliés | 31 identifiants distincts : 30 cas produit + `DOC-001`. | Les 30 cas produit conservent 24 `BLOCKED`, 3 `NOT RUN`, 2 `REVIEW REQUIRED`, 1 `NOT APPLICABLE`; seul `DOC-001` est `PASS` documentaire R14. |
| Comparaisons pondérées | 6 matrices; chaque somme de poids = 100 %; notes dans l’échelle 1–5; 0 écart entre recalcul et total inscrit. | Recalcul documentaire via script local temporaire; ces jugements ne sont ni tests comparatifs de composants ni benchmarks. |
| Scores de recommandation | MVP M1 77; topologie A1 89; suivi T1 82; C1 76 vs C0 74; batch E1 79; interface I1 CLI+rapport 84 vs I2 UI locale 66 / I3 web 58. | Les critères, notes, poids, raisons, alternatives et sensibilité sont dans `R16_DECISIONS_ET_PORTES.md`; aucun score n’est un seuil `PASS`. |
| Citations internes R16 | SRC-217, DEC-058, Q-075 et RSK-090 présentes; 0 référence d’ID non enregistrée détectée dans les Markdown. | Contrôle d’IDs/syntaxe, pas réévaluation exhaustive de chaque affirmation source. |
| JSON / schéma machine-readable | `NOT CHECKED` — aucune API/OpenAPI/JSON Schema produit en R16. | Aucun artefact R5 non-Markdown JSON n’a été ouvert ou parsé. |

### Exclusions et limites

- Aucun fichier R5 non-Markdown n’a été ouvert, lu, interprété, hashé, parsé, vérifié par contenu, taille ou valeur, ni testé. Aucune commande de calcul ou produit n’a été exécutée.
- Les 35 liens pointant vers des artefacts R5 non-Markdown sont exclus du contrôle de cible; leur existence n’a pas été vérifiée. Aucune permission d’accès n’est inférée.
- La QA des tableaux mesure l’alignement structurel, pas la justesse de chaque exigence, la conformité juridique ou la qualité de l’architecture.
- Les 26 occurrences d’URL externes ne sont pas toutes vérifiées en masse. Les snapshots critiques SRC-208–216 sont ciblés, datés et limités; les autres pages/ancres peuvent changer.
- Le manifeste prouve au plus l’identité de la représentation Markdown contrôlée. Il ne prouve pas une signature, l’auteur, la permission, l’absence de malware, l’exhaustivité, la qualité ou l’approbation.
- Les cas R14 gardent leurs statuts exacts; la QA documentaire R16 ne crée ni nouveau cas ni `PASS` produit.
- Le script temporaire ne constitue ni test produit ni code livré; il a seulement vérifié les documents et matrices.

## 3. Cohérence documentaire et recommandations

| Sujet | Résultat du contrôle croisé | Réserve maintenue |
|---|---|---|
| Hypothèse métier | CDC/PRD présentent la traçabilité et la revue contrôlée comme problème à confirmer, non un constat organisationnel. | Owner métier, problème, fréquence, valeur et baseline inconnus. |
| MVP vertical | Un scope, une tâche, un candidat; manifeste-first, runner local isolé, revue humaine et batch non-production conditionnel sont alignés dans les livrables. | M1 est `RECOMMENDED / CONDITIONAL`, pas adopté; ressources/owner/gates inconnus. |
| Données | C1 est seulement conditionnel au nouvel usage; C0 est fixture/repli de workflow, pas preuve de qualité ML; `result=-1/1` reste opaque. | Aucun usage élargi, accès ou droit R5 créé. |
| Topologie / suivi | Noyau modulaire + runner isolé (89); manifeste versionné (82), MLflow (78) comme fallback crédible selon les besoins. | Aucun composant, store, identité, fournisseur, environnement ou ADR sélectionné. |
| Exécution et API | Batch/CLI local non-production sans listener réseau (79); API/serving uniquement si un besoin interactif est confirmé. | Aucun target/runner/service/endpoint, test socket ou autorisation réelle. |
| Revue humaine | CLI + rapport par défaut (84); UI locale (66) et web interne (58) restent des alternatives conditionnelles/différées. | Aucun utilisateur ou reviewer contacté; aucune UI, accessibilité ou préférence testée. |
| Succès/recette | Les cibles structurelles candidates `100 %` de références requises et `0` transition non autorisée sont définies comme oracles proposés. | Non approuvées/non mesurées; aucun seuil de performance ML, SLO ou coût inventé. |
| R15/R14 | La matrice conserve 25 exigences candidates et 63 paires statut exactes, 31 cas R14. | Aucune exigence basculée à approuvée; aucun cas R14 exécuté/modifié. |
| Risques et autorités | RSK-089/090, Q-074/075 et DA-15/16 distinguent revue, recommandation, score, approbation et mandat d’action. | Aucun owner nominatif, contrôle interne ou risque résiduel accepté. |
| Prix/licences/advisories | Les snapshots ciblés sont référencés par version/date/source et accompagnés de limites. | Aucun prix = TCO; aucun fournisseur, budget ou applicabilité EM présumée. |

La matrice de cohérence inter-documents est également dans [`R16_MATRICE_TRACEABILITE.md`](R16_MATRICE_TRACEABILITE.md). Les alternatives non retenues comme recommandation principale et leurs triggers sont conservés dans [`R16_DECISIONS_ET_PORTES.md`](R16_DECISIONS_ET_PORTES.md); « différée » n’est pas un rejet organisationnel.

## 4. Audit du prompt maître

### Lecture et portée

Le fichier source `PHASE_A_CONFIRMER_PROMPT_RECHERCHE_EM_MLOPS_DEPLOY_V1_0.md` a été relu intégralement, sections 0–17 incluses. Le prompt n’a pas été modifié. Cet audit distingue ses instructions générales des directives R16 plus récentes et plus précises.

### Points de vigilance et réconciliation

| Référence du prompt | Risque si lu isolément | Application dans R16 |
|---|---|---|
| §1.2, briefing historique | Cas cyber, utilisateurs, démonstration, sous-domaine, Kaggle/Aginity ou plateforme peuvent être pris pour des faits actuels. | Traiter comme contexte fourni/historique; séparer fait, hypothèse, preuve, recommandation et décision; appliquer les corrections R1–R15. |
| §3.4–3.5, recherche et dépôts | Une recherche exhaustive ou un dépôt neuf pourrait dépasser le mandat R10/R16. | Réutiliser la comparaison bornée MLflow/DVC/FastAPI/BentoML/KServe et les revalidations SRC-208–216; aucun repository supplémentaire, clone, installation, scan ou SBOM. |
| §3.6, comparaisons techniques | Le prompt interdit les scores artificiels sans critères explicites, mais pourrait aussi être lu comme interdisant tout score. | SRC-217 autorise expressément les comparaisons documentaires pondérées. Les six matrices publient besoin, options, critères, poids (100 %), échelle 1–5, formule, notes, justification, limites et sensibilité. Les scores sont des jugements et ne remplacent pas les gates. |
| §4, portée disciplinaire / §9, démo réelle | La liste de domaines ou l’invitation à démontrer peut être interprétée comme autorisation d’action. | Cadrage du dossier seulement; C1/C0 restent conditionnels; aucune donnée, exécution réelle, cible ou test produit n’est autorisée par R16. |
| §11, catégories/statuts | `VALIDATED_BY_USER` peut être confondu avec une approbation du directeur ou d’un owner. | Maintenir les statuts distincts; aucune approbation n’est attribuée sans preuve. |
| §12.1, taxonomie FR/NFR/SEC/DATA/OPS | L’exemple peut créer de nouvelles exigences produit ou une baseline artificielle. | Réutiliser uniquement les 25 IDs R15, toujours candidates; aucune nouvelle ID d’exigence produit R16. |
| §12.3–12.6, API/UX/architecture/domaine | Des routes, schémas, modèles ou diagrammes peuvent sembler déjà implémentables/approuvés. | Garder les documents conceptuels; aucun endpoint, service, schéma physique, outil, UI, store, identity provider ou ADR sélectionné. Expliquer les diagrammes. |
| §13, critères qualité | Une checklist documentaire peut être prise pour preuve de fonctionnalité, conformité ou recette. | Appliquer à la QA des documents et préciser ses limites; aucun test produit, UI, conformité ou sécurité n’est effectué. |
| §14 et §17, instruction de première réponse | « Plan seulement puis attendre » peut être mal appliqué à la consolidation R16 déjà autorisée. | La directive R16 courante autorise la consolidation documentaire; cette tâche est achevée et le travail s’arrête maintenant. |
| §15, progression et approbation | L’autorisation utilisateur de travail documentaire pourrait être assimilée à un GO d’implémentation. | DEC-057/058 bornent l’action à la documentation/recommandation; approbation et prochaine phase restent réservées à l’autorité compétente. |
| §16, statuts de clôture | Les statuts généraux du prompt peuvent différer du format demandé pour la présentation finale actuelle. | Utiliser les labels français `PRÊT À SOUMETTRE`, `PRÊT SOUS RÉSERVE`, `NON PRÊT` selon l’instruction R16; ne jamais les assimiler à une approbation. |
| §1.3, locator du blueprint historique | La référence historique `BLUEPRINT_EM_MNOPS_DEPLOY.md` peut différer de l’arborescence workspace actuelle. | Signaler la dérive de chemin; ne pas modifier rétroactivement le prompt source. La migration et l’index Blueprint restent la référence courante. |

**Conclusion d’audit :** le prompt demeure exploitable pour la finalité documentaire lorsqu’il est lu avec les instructions et décisions R1–R16 postérieures. Les tensions ci-dessus sont résolues selon la portée la plus récente et la gouvernance, non par une modification silencieuse du prompt. Aucune instruction n’autorise à transformer une proposition en décision.

## 5. Revalidation externe et points non résolus

Les conclusions détaillées et limites sont dans [`R16_REGISTRE_REVALIDATION_SOURCES.md`](R16_REGISTRE_REVALIDATION_SOURCES.md). Les principaux points ouverts sont :

- BentoML CGNAT : issue #5644 et PR #5646 ouvertes; un changement pour IPv4-mapped IPv6 est décrit sur la branche de la PR, mais aucune release corrigeant BentoML 1.4.40 n’est confirmée; PR #5699 fermée sans preuve de merge/release applicable.
- KServe SSRF : le commit de correction observé est post-v0.21.0; PR #6366 répare des tests, sans démontrer qu’un fix sécurité est livré dans une release.
- DVC SafeDisk : issue #674 et PR #675 ouvertes; la mitigation n’est pas confirmée comme livrée.
- CISA KEV recense CVE-2026-48710 (Starlette); cela ne prouve pas l’exposition d’EM.
- Cloud Run Johannesburg : niveaux Tier 1/Tier 2 divergent; aucun prix régional retenu.
- AWS EC2 Cape Town : l’URL régionale consultée renvoie le prix Ohio; taux Cape Town non vérifié.
- Azure/SBEE et autres prix : valeurs publiques illustratives/partielles; aucun devis, budget, TCO ou coût du travail confirmé.
- Licences : MLflow v3.17.2 `LICENSE.txt` confirme Apache-2.0 alors que le chemin racine `LICENSE` retourne 404; DVC/FastAPI/BentoML/KServe sont vérifiés aux tags cités dans le registre.

Aucune source externe nouvelle n’a été ajoutée pour construire les scores; ceux-ci utilisent les sources et limites déjà consignées. Les prix restent illustratifs et les résultats upstream ne sont ni des tests R16 ni des résultats produit.

## 6. Conclusion et point d’arrêt

**QA statique documentaire : `PASS` dans la portée définie**, sur la base des contrôles quantitatifs de la section 2 et de la relecture de cohérence. Ce statut ne vaut ni test produit, ni sécurité, ni conformité, ni acceptation métier.

**Dossier : `PRÊT SOUS RÉSERVE`.** Les 25 exigences R15 restent non approuvées. Les recommandations et scores restent à accepter, modifier ou rejeter par le directeur/owners; aucune architecture, technologie, provider ou option n’est formellement sélectionné. Aucun code, test produit, prototype, clone, installation, scan, SBOM, publication, achat, compte, service, transfert, DNS, exposition ou déploiement n’a été réalisé/autorisé par R16. Aucun autre artefact R5 non-Markdown n’a été consulté.

Le dossier est présenté ici à l’utilisateur. Il n’a pas été transmis au directeur. Aucune suite opérationnelle ne démarre; attendre une décision explicite et, si un travail futur est autorisé, un mandat distinct bornant précisément sa portée.
