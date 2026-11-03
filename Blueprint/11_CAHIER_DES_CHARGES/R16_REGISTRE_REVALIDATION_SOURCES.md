# R16 — Registre de revalidation et d’appui aux recommandations

**Version :** 1.1 · **Date de consultation :** 28 octobre 2026  
**Méthode :** pages publiques directes read-only; aucun dépôt cloné/installation/exécution, compte, réseau interne ou accès privé.  
**Statut :** snapshots ciblés, non exhaustifs; aucune installation EM n’est inventoriée. Les scores de recommandation sont des jugements documentaires, non des benchmarks.  
**Autorisation :** DEC-057/SRC-207 et extension de recommandations SRC-217/DEC-058. **IDs centraux :** SRC-208–216; instruction SRC-217.

> La revalidation R16 porte sur des sources critiques déjà citées dans R10/R11. Elle ne constitue pas un audit de toutes les vulnérabilités ou de tous les liens existants, ni une preuve de version/usage EM. Les cinq comparateurs existants restent les seuls dépôts examinés : MLflow, DVC, FastAPI, BentoML, KServe. Starlette/DiskCache apparaissent seulement comme dépendances/transitives évoquées par R10, non comme nouveaux candidats.

## 1. Synthèse des constats qui affectent la décision

| Sujet | État revalidé au 28-10-2026 | Portée / limite |
|---|---|---|
| MLflow licence | Tag `v3.17.2`: Apache-2.0 dans `LICENSE.txt`; la racine `LICENSE` renvoie 404. | Correction de chemin; pas de licence d’une installation EM, dépendances ou usages tiers. |
| DVC / SafeDisk | Issue dvc-data #674 ouverte; PR #675 ouvert, sans preuve de fusion/release. | Proposition de mitigation, pas de correctif livré. Aucun test du PR exécuté ici. |
| BentoML CGNAT | Issue #5644 ouverte; PR #5646 ouverte. La discussion a ajouté un traitement IPv4-mapped, mais la PR reste ouverte et un reviewer a relevé le bypass avant cette modification. PR #5699 fermée; aucune release contenant le correctif n’a été confirmée. | Le statut du candidat 1.4.40 reste non résolu; ne pas dire « vulnérable avec certitude » ni « corrigé ». Les tests décrits par les PR ne sont pas ceux de R16. |
| KServe SSRF | GHSA sans version corrigée; correctif `cf14d1f` postérieur à v0.21.0 dans `master`. PR #6366 a été fusionnée dans master le 8 octobre 2026 mais répare des tests, pas le code de sécurité; aucune release contenant le fix n’est établie. | Le release v0.21.0 du 25 septembre reste le dernier affiché; conditions/contextes de l’advisory à conserver. |
| Starlette / KEV | Starlette 1.10.0 release du 24 octobre, affichée Latest; CISA KEV liste CVE-2026-48710. | Ne prouve aucun package, OS, version résolue ou exposition EM. |
| Azure ACA | Prix de liste régionaux publics confirmés pour `southafricanorth` dans R11. | Unités/compteurs illustratifs; pas de devis, consommation, quota, budget ou service sélectionné. |
| Cloud Run | Divergence Tier 1/Tier 2 Johannesburg subsiste entre page Pricing et Locations. | Aucun prix Johannesburg retenu. Ne pas substituer le tarif Iowa. |
| AWS EC2 | Page tarification appelée avec `af-south-1` rend le tarif Ohio; aucune offre Cape Town/SKU vérifiable. | Le taux Ohio 0,0208 USD/h est exclu. |
| Backup / support / DNS / TLS | Pages publiques confirment structure/conditions et quelques tarifs listés R11, mais aucune combinaison région/profil/volume ne permet un TCO. | Coût inconnu ≠ 0; responsabilités et abonnement internes inconnus. |
| SBEE | Page professionnels présente un tarif BT postpayé cité par R11. | Catégorie/site/contrat et facture EM non confirmés; ce n’est pas un coût cloud. |

## 2. Versions, releases et licences des comparateurs

Les snapshots suivants sont des versions de recherche publique, non des versions internes, pinning, choix de stack ou recommandation d’adoption.

| Dépôt/package existant | Version/tag consulté | Release/état publié | Licence au tag / vérification | Conclusion de portée |
|---|---|---|---|---|
| `mlflow/mlflow` (`pip/mlflow`) | `v3.17.2` | Tag consulté; snapshot R10. | Apache-2.0 dans `LICENSE.txt`; l’URL `LICENSE` à la racine retourne 404. | Chemin licence corrigé; aucun serveur/package EM vérifié. |
| `treeverse/dvc` (`pip/dvc`) | `3.67.1` | Tag consulté. | Apache-2.0, fichier licence au tag. | Aucune résolution de dépendances EM; DVC non adopté. |
| `fastapi/fastapi` (`pip/fastapi`) | `0.162.0` | Tag consulté. | MIT, fichier licence au tag. | Aucun framework sélectionné; Starlette est une dépendance transitive conditionnelle. |
| `bentoml/BentoML` (`pip/bentoml`) | `v1.4.40` | Tag consulté. | Apache-2.0, fichier licence au tag. | Advisory CGNAT et statut des PR exigent prudence; aucune installation. |
| `kserve/kserve` (`Go` module) | `v0.21.0` | Release datée 25-09-2026, marquée Latest au contrôle. | Apache-2.0, fichier licence au tag. | Le correctif vu sur `master` postdate le tag; pas de version corrigée confirmée. |
| `Kludex/starlette` (`pip/starlette`, transitive seulement) | `1.10.0` | Release datée 24-10-2026, marquée Latest au contrôle. | BSD-3-Clause selon le tag/métadonnées déjà consignés en R10. | Dépend de Python/runtime/contrainte/résolution; aucun lockfile EM consulté. |

**Source directe MLflow :** `https://raw.githubusercontent.com/mlflow/mlflow/v3.17.2/LICENSE` a répondu 404; `https://raw.githubusercontent.com/mlflow/mlflow/v3.17.2/LICENSE.txt` a fourni le texte Apache License 2.0. Ne pas répéter `LICENSE` comme chemin valide.

## 3. Advisories et états de correctifs revalidés

### 3.1 MLflow, DVC, FastAPI et Starlette

- **MLflow** : les GHSA déjà inscrits sous SRC-159–163 ont été reconsultés. Les plages publiées et préconditions du R10 restent inchangées. `CVE-2026-53995` / `GHSA-wqmh-qccw-pqwf` indique `<=3.17.1`, correctif `3.17.2`; plusieurs autres avis affichent des corrections antérieures. Deux fiches `npm/mlflow` conservent une ambiguïté d’écosystème et ne sont pas converties en avis PyPI confirmé. Source : SRC-209.
- **DVC / DiskCache** : `GHSA-w8v5-vhqr-4h9v` / `CVE-2025-69872` couvre DiskCache jusqu’à 5.6.3, sans version corrigée listée dans les fiches consultées. L’exposition décrite suppose écriture par tiers et relecture du cache; la résolution interne est inconnue. Issue `treeverse/dvc-data#674` et PR #675 restent ouverts; SafeDisk/diskcache-community est une proposition seulement. Sources SRC-209/210.
- **FastAPI** : `CVE-2021-32677` / `GHSA-8h2j-cgx8-6xv7` fixe la version antérieure à 0.65.2, sous conditions de cookie/CORS/JSON. Le snapshot 0.162.0 dépasse ce correctif; aucune version résolue ou application EM connue. Source SRC-209.
- **Starlette** : les GHSA/CVE décrits en R10 ont été reconsultés; les correctifs listés précèdent le snapshot Starlette 1.10.0. L’applicabilité dépend du chemin de code, runtime, OS, version résolue et proxy. `CVE-2026-48710` est dans CISA KEV, ajoutée le 2 septembre, échéance 16 septembre; l’usage ransomware est `Unknown`. KEV établit la liste CISA, pas l’exposition EM. Source SRC-209.

### 3.2 BentoML — point de vigilance actualisé

Les avis `GHSA-jfjg-vc52-wqvf`, `GHSA-fgv4-6jr3-jgfw`, `GHSA-v959-cwq9-7hr6`, `GHSA-mcfx-4vc6-qgxv` et `GHSA-x8r7-g3fv-cf37`, ainsi que NVD CVE-2026-78205, ont été reconsultés (SRC-211). Les correctifs de plusieurs avis d’injection de commandes/template et traversal sont antérieurs au tag 1.4.40. L’avis CGNAT demeure ambigu : NVD attribue 1.4.19–1.4.39; GHSA est non vérifié et ne donne pas de plage/package corrigé; le garde observé dans le tag 1.4.40 n’exclut pas explicitement `100.64.0.0/10`.

- Issue #5644 est ouverte; PR #5646 est ouverte. La PR propose de bloquer CGNAT et ajoute des tests selon sa description. Un commentaire/revue sur #5646 a identifié que le contrôle IPv4 explicite pouvait laisser passer `::ffff:100.64.1.1`; l’auteur a déclaré pousser une normalisation IPv4-mapped sur la branche le 19 juillet, mais la PR reste ouverte et attend une approbation code-owner au contrôle du 28 octobre.
- PR #5699 a été fermée le 28 août. Sa description propose une protection CGNAT/reserved et les formes IPv4-mapped; la page consultée n’établit pas qu’elle a été fusionnée ou publiée.
- Aucun tag/release 1.4.40+ contenant un correctif mainteneur complet n’a été établi. Les résultats/tests écrits dans les PR sont des déclarations de contributeurs, pas des tests exécutés par R16.

Conclusion étroite : le statut de `CVE-2026-78205` pour 1.4.40 et le correctif publié restent **non résolus**. Ne conclure ni « version certainement vulnérable » ni « patchée »; garder egress/références contrôlées comme sujets de mitigation conditionnels, pas comme contrôles existants.

### 3.3 KServe

`GHSA-9qqf-96g5-8234` décrit un SSRF via `storageUri`, plage `>=0.5.0`, aucune version corrigée indiquée et contexte incluant KServe v0.17.0; conserver les réserves de description/configuration (SRC-212). La release v0.21.0 du 25-09-2026 est postérieure à l’exemple de test mais antérieure au commit `cf14d1fa296f6b7c1bec25f3dbac58c2c16a68fe` sur `master` qui ajoute des contrôles de stockage HTTP.

Issue #6364 était ouverte au contrôle. PR #6366 a été fusionnée dans `master` le 8 octobre et modifie des tests/stubs/watcher; ce n’est pas le correctif SSRF et ne prouve pas sa présence dans une release. La page Releases montre v0.21.0 comme Latest; aucun tag de release contenant la correction de sécurité n’a été confirmé. Les notes/tests upstream ne sont pas des résultats de R16.

## 4. Prix, licences et sources publiques revalidés

### 4.1 Prix/conditions

| Source | Résultat revalidé / cité | Limitation à conserver |
|---|---|---|
| Azure ACA Retail Prices API, `southafricanorth` (SRC-213) | Calcul actif : 0,000024 USD/vCPU-s; 0,000003 USD/GiB-s; 0,40 USD/million de requêtes standard. | Prix de liste partiels; idle, crédits, environnement, réseau, egress, stockage, support, taxes et travail non inclus; crédits non constatés pour projet. |
| Google Cloud Run Pricing + Locations (SRC-214) | Tier Johannesburg toujours contradictoire (Pricing Tier 1 vs Locations Tier 2). | Aucun taux local retenu; les valeurs Iowa ne sont pas substituées. |
| AWS EC2 On-Demand, URL `region=af-south-1` + page régions (SRC-215) | Page prix renvoie Ohio; `af-south-1` correspond à Cape Town dans la page régionale. | Aucun prix Cape Town vérifiable; prix Ohio exclu. |
| Support Microsoft/Google/AWS (SRC-213–215) | Les minimums/plans publics de R11 sont des références de consultation, selon conditions et contrat. | Aucun plan choisi/abonnement, SLA applicatif ou owner. |
| DNS, LB, certificats TLS, backup (SRC-213–215) | Tarifs unitaires/conditions service-specific restent partiels; certaines pages backup dynamiques n’affichent pas de prix applicables sans paramètres. | Aucun domain, DNS, certificat, backup, restore ou réseau configuré; aucune estimation totale. `$-` n’est pas gratuit. |
| SBEE professionnels (SRC-216) | R11 cite 125 FCFA/kWh + 500 FCFA/kVA pour BT postpayé; sensibilité illustrative déjà consignée. | Applicabilité au site/compte inconnu; pas un coût cloud, devis ou facture. |

### 4.2 Références directes importantes

Les URLs sources et leur résultat sont aussi inscrits dans le registre central SRC-207–216. Les pages externes sont datées du 28-10-2026; des paramètres/prix peuvent changer. Points à consulter directement avant une nouvelle décision :

- MLflow advisory/CVE : `https://github.com/advisories/GHSA-wqmh-qccw-pqwf` et `https://nvd.nist.gov/vuln/detail/CVE-2026-53995`.
- DVC : `https://github.com/treeverse/dvc-data/issues/674`, `https://github.com/treeverse/dvc-data/pull/675`, `https://github.com/advisories/GHSA-w8v5-vhqr-4h9v`.
- BentoML : `https://github.com/bentoml/BentoML/issues/5644`, `https://github.com/bentoml/BentoML/pull/5646`, `https://github.com/bentoml/BentoML/pull/5699`, NVD `https://nvd.nist.gov/vuln/detail/CVE-2026-78205`.
- KServe : `https://github.com/kserve/kserve/security/advisories/GHSA-9qqf-96g5-8234`, commit `https://github.com/kserve/kserve/commit/cf14d1fa296f6b7c1bec25f3dbac58c2c16a68fe`, PR `https://github.com/kserve/kserve/pull/6366`, release `https://github.com/kserve/kserve/releases/tag/v0.21.0`.
- KEV : `https://www.cisa.gov/known-exploited-vulnerabilities-catalog?field_cve=CVE-2026-48710`.

## 5. Incertitudes et revalidation obligatoire avant décision

- La date/heure de cette revalidation n’établit pas une vérification exhaustive ni la stabilité future des pages. Revalider les sources dynamiques au moment d’une vraie décision/implémentation.
- Aucun package, lockfile, image, digest, runtime, OS, configuration, route, tenant, compte ou service EM n’a été consulté. Aucune applicabilité EM des advisory n’est conclue.
- Aucun test upstream décrit dans une issue/PR n’a été exécuté ici; les statuts de PR/release sont des observations publiques datées.
- Aucune licence n’est analysée au-delà du fichier/tag de chaque projet, et aucune permission d’intégration/republication ou licence de dépendance complète n’est établie.
- Les tableaux R11 gardent les limites/hypothèses et valeurs illustratives; aucune valeur n’est un budget, contrat, TCO ou engagement.
- Aucun dépôt additionnel n’a été recherché. Aucune nouvelle source/comparateur n’est ajoutée à l’ensemble analysé.

**Décision soutenue par le registre :** aucune sélection/adoption. Revalidation pré-implémentation et autorisation distincte restent requises; voir Q-074 et `R16_DECISIONS_ET_PORTES.md`.

## 6. Fondement des comparaisons pondérées — aucune recherche externe nouvelle

Les matrices de `R16_DECISIONS_ET_PORTES.md` réutilisent les preuves déjà inscrites dans les registres R1–R15 et les revalidations SRC-208–216; elles ne reposent pas sur de nouveaux essais ou sur un comparateur additionnel.

| Recommandation comparée | Éléments internes/documentaires mobilisés | Limites qui influencent les notes |
|---|---|---|
| C1/C0 et les données de démo | R3 `CHOIX_CAS_USAGE_DEMO.md`, objectifs/KPI et DEC-018/021; SRC-079/080; R5 `RAW_CODE_ONLY`, Q-021/Q-067, DEC-029/036/040/044; limites de R15. | C1 a une bonne adéquation documentaire mais mapping `result` opaque, droits amont/finalité et nouvel usage à confirmer; C0 est sûr pour des fixtures, non une validation ML. Aucun artifact R5 non-Markdown revu ici. |
| Noyau modulaire + runner isolé vs alternatives | R4 matrice d’options; R6 workflow/comparaison MLflow-DVC, SRC-119–126; R7 workflow et candidats, SRC-132–140; architecture R12. | Aucun runner, queue, cluster, store, service ou capacité EM n’est connu; scores de charge/prérequis sont donc conservateurs. |
| Manifeste-first vs MLflow/DVC | R6 comparaison et critères Q-031–033; SRC-121/124; advisories et CI pertinents SRC-209/210. | Le manifeste ne choisit pas un store. MLflow requiert des dépendances opérationnelles décrites par la documentation; DVC peut impliquer Git remote, DVC remote et Studio; ni l’un ni l’autre n’est installé ou adopté. |
| Batch local vs serving | R7 workflow/candidats; SRC-132–140; sécurité versions SRC-208–212; limites Bento/KServe/Starlette dans les sections 3 et 4 de ce registre. | Aucune cible/ressource/modèle empaqueté n’est confirmé. `TestClient` FastAPI n’établit pas un socket/endpoint réel; les fonctions de rollback BentoCloud sont managées; KServe exige Kubernetes/Gateway API et release de fix confirmée. |
| Hébergement/coût | R11 registre/scénarios/inventaire vierge; SRC-213–216. | Aucun budget, provider, région, facture, quota, coût du travail/électricité, backup, DNS ou TCO n’est connu; le mode local n’est donc ni gratuit ni garanti. |
| Acceptation, succès et risques | R15 exigences et matrice; R14 matrice de preuves/statuts; Q-075 et RSK-090. | Les critères `100 %` de complétude et `0` transition non autorisée sont des invariants candidats, non des mesures ou exigences approuvées; les poids/notes peuvent être changés par les owners. |
| Revue CLI/rapport vs UI | R13, R15-REQ-018/019/021 et questions Q-059–064/Q-075; aucune observation ou entretien utilisateur. | Le score CLI+rapport 84 vs UI locale 66/web 58 compare seulement les prérequis documentaires pour un cas mono-scope. Il ne représente ni préférence utilisateur, conformité WCAG, accessibilité observée, productivité ou validation métier. |

Les calculs appliquent strictement `somme(note / 5 × poids)`, poids total de chaque matrice = 100 %. La documentation source ne donne pas de benchmark empirique pour les notes : ce sont des estimations structurées de fit, avec la sensibilité explicitée dans le document de décisions. Une note ne prouve ni conformité, ni sécurité, ni faisabilité réelle. La répétition des mêmes constats internes sous plusieurs recommandations ne constitue pas une source indépendante.

Aucune source externe n’a été ajoutée ou récupérée pour les matrices; aucune valeur de prix n’a été convertie en TCO et aucun test upstream/product n’a été exécuté pour valider les scores.

