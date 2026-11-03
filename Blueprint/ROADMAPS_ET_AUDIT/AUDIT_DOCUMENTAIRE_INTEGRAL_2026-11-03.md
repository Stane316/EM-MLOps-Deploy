# Audit documentaire consolidé — EM MLOps Deploy

**Date de référence :** 3 novembre 2026  
**Périmètre :** `Blueprint/`, `uploads/` et constat de six fichiers temporaires sous `.cache/pip/` (hors projet).  
**Référence active :** [`Documentation/CAHIER_DES_CHARGES_OFFICIEL_EM_MLOPS_DEPLOY.pdf`](../Documentation/CAHIER_DES_CHARGES_OFFICIEL_EM_MLOPS_DEPLOY.pdf), v3.0 du 1er novembre 2026, déclaration d’approbation attribuée à l’utilisateur.  
**Nature :** rapport d’audit documentaire, de comparaison et de consolidation; ce rapport ne modifie pas la référence officielle et ne constitue ni une approbation métier ni une autorisation produit.  
**État de mission :** Partie A — audit, consolidation, vérification et préparation du transfert effectuées. Partie B — développement non commencé. Purge : clôturée par décision utilisateur « Conserver tout » le 3 novembre 2026; aucune suppression, aucun déplacement.

## Synthèse exécutive

1. Le PDF officiel v3.0 reste la seule référence active du cahier des charges. La copie de `Blueprint/Documentation/` et le PDF v3.0 transmis dans `uploads/` sont identiques octet pour octet. L’approbation du Directeur est rapportée par l’utilisateur; aucun visa séparé n’a été inspecté.
2. Au snapshot précédant la création des livrables de cet audit, `Blueprint/` comptait 207 fichiers; `uploads/`, 9; et `.cache/pip/`, 6 fichiers temporaires hors périmètre. Les 184 chemins BPL présents dans le manifeste existaient tous; 23 autres fichiers de `Blueprint/` n’y étaient pas inscrits.
3. Les 186 fichiers Markdown du snapshot ont des empreintes SHA-256 distinctes : aucun doublon Markdown exact. Plusieurs versions du cahier sont proches entre formats, mais les similarités lexicales ne sont pas une redline sémantique et ne justifient pas, à elles seules, une purge.
4. La V3 de travail (Markdown/DOCX) est très différente du PDF officiel v3.0. Elle doit rester identifiée comme une version de travail historique, et non être présentée comme le cahier actif.
5. Aucun fichier n’a été supprimé ou déplacé. Aucun code produit, paquet produit, donnée, modèle, test, expérience, service, compte, achat, accès à la machine de l’utilisateur, transfert ou déploiement n’a été créé ou exécuté. Aucun artefact R5 non-Markdown n’a été ouvert, lu, hashé ou parsé.
6. Aucun dépôt Git local n’a été trouvé; le connecteur GitHub était `unsupported` et aucun URL de dépôt n’a été fourni. Aucune action Git/GitHub ni pull request n’a eu lieu.

## 1. Autorité, statut et hiérarchie des éléments

| Élément | Statut et preuve | Règle d’usage |
|---|---|---|
| PDF v3.0 actif | Fichier observé dans `Blueprint/Documentation/`, 18 pages, daté du 1er novembre 2026, 1 333 762 octets. L’utilisateur déclare qu’il est approuvé par le Directeur. | Référence fonctionnelle, technique et organisationnelle prioritaire. Ne pas reconstruire son contenu depuis un ancien cahier. Préserver ses octets. |
| Original transmis v3.0 | `uploads/CAHIER_DES_CHARGES_EM_MLOPS_DEPLOY_V3_FINAL.pdf`, même taille et même SHA-256 que la copie officielle. | Conserver comme provenance de la pièce reçue; la copie dans `Documentation/` sert de référence courante. |
| Notice permanente | `Documentation/00-REFERENCE-OFFICIELLE-CAHIER-DES-CHARGES.md`. | Règles de priorité, conservation et modification de la référence. |
| Synthèses `Documentation/01–05` | Documents locaux dérivés, certains mis à jour par addendum après cet audit. | Aides à la navigation et à la préparation; subordonnées au PDF. |
| R0–R16, anciennes roadmaps et cahiers v0.1/v1.1/v2/V3 de travail | Traces de recherche, propositions et décisions de phase, avec statuts propres à leurs dates. | Conserver la provenance; ne pas promouvoir une recommandation historique en exigence active si le PDF dit autre chose. |
| Déclarations utilisateur | Ex. approbation du PDF; rapports sur le poste Windows. | Les transmettre comme déclarations, non comme inspections indépendantes. |

Aucune source Web externe n’a été consultée pendant cet audit. Le journal `00_GOUVERNANCE/JOURNAL_RECHERCHE.md`, le registre `02_RECHERCHE_ET_SOURCES/REGISTRE_SOURCES.md`, les registres de décisions/questions/risques et les documents locaux sont les sources de traçabilité utilisées. Les références Web historiques n’ont pas été revalidées.

## 2. Couverture, méthode et limites

### Travaux effectués

- Inventaire par chemin, extension et taille de tous les fichiers alors présents dans `Blueprint/` et `uploads/`; inventaire de métadonnées seulement des six fichiers sous `.cache/pip/`.
- Comparaison des chemins de `Blueprint/` avec `MANIFEST.md`; constat de 184 chemins inscrits présents et de 23 fichiers présents mais non inscrits.
- Hachage SHA-256 des 186 Markdown du snapshot; balayage programmatique des titres, premières lignes de métadonnées et rubriques des Markdown sous `Blueprint/`. Les documents structurants (PDF officiel, notice, index, statuts, manifeste, journal, registres, rapports de filiation, synthèses et roadmap officielle) ont aussi été consultés pour leur portée et leurs statuts.
- Extraction de texte et comparaison lexicale des cahiers MLOps explicitement identifiés dans le tableau de versions ci-dessous. Les PDF/DOCX de version concernés ont été hashés; l’extraction ne constitue pas une vérification de mise en page ou une redline éditoriale complète.
- Comparaison des versions permise uniquement : les artefacts R5 non-Markdown n’ont pas été touchés. La liste détaillée des fichiers, des tailles, des empreintes autorisées et des restrictions est dans [`INVENTAIRE_DOCUMENTAIRE_SNAPSHOT_INITIAL_2026-11-03.csv`](INVENTAIRE_DOCUMENTAIRE_SNAPSHOT_INITIAL_2026-11-03.csv).

### Limites à conserver

- Il s’agit d’un audit documentaire avec couverture complète des chemins et métadonnées, d’un scan structuré des Markdown et d’une lecture approfondie des pièces centrales; ce n’est **pas** une relecture éditoriale manuelle ligne par ligne de chaque ancien Markdown ni un audit technique du produit.
- Les fichiers binaires non concernés par la comparaison des versions ont été recensés par métadonnées, pas ouverts. Les fichiers des autres projets sous `uploads/` sont classés hors périmètre MLOps, sans transfert de leurs exigences.
- Le rapport de diagnostic utilisateur reçu auparavant n’a pas été rouvert ni interprété comme une permission d’accès à la machine; l’audit n’a pas inspecté le PC.
- Un hash prouve l’identité des octets d’un fichier à un instant donné, pas sa validité, son origine légale, son approbation ni l’absence de données sensibles.
- Les liens et les listes de ressources présentes dans les documents ne prouvent pas qu’un service, un compte, un dépôt distant, un dataset ou un modèle existe ou est autorisé.

### Exception R5 obligatoire — `RAW_CODE_ONLY`

**Aucun artefact R5 non-Markdown n’a été ouvert, lu, hashé ou parsé dans cet audit.** Le relevé de ces fichiers est limité à leur chemin, extension et taille. L’inventaire CSV laisse leur empreinte vide et porte explicitement cette restriction. Cette règle s’applique même si un inventaire général ou une opération de comparaison semblerait utile. Les fichiers R5 Markdown peuvent servir à la lecture documentaire selon leur portée, mais ils ne lèvent pas la restriction sur les artefacts non-Markdown.

## 3. Inventaire du workspace

Le snapshot ci-dessous a été pris avant la création des cinq livrables de cet audit. Il est donc distinct de l’état final de `Blueprint/`.

| Zone | Fichiers | Répartition par extension | Total en octets | Traitement |
|---|---:|---|---:|---|
| `Blueprint/` | 207 | 182 `.md`, 6 `.docx`, 4 `.json`, 4 `.csv`, 4 `.py`, 2 `.pdf`, 1 `.png`, 1 `.ps1`, 1 `.txt`, 1 `.xlsx`, 1 sans extension | 59 499 894 | Chemins, extensions, tailles; contenu examiné dans les limites de la section 2. |
| `uploads/` | 9 | 4 `.md`, 4 `.pdf`, 1 `.json` | 3 686 584 | Pièces sources/mélangées; pièces MLOps distinguées des autres projets. Le JSON de diagnostic est resté métadonnées seulement. |
| `.cache/pip/` | 6 | 3 sans extension, 3 `.body` | 454 348 | Hors du projet; chemin/extension/taille seulement, aucune action. |
| **Total snapshot initial** | **222** |  | **63 640 826** |  |

**Contrôle du manifeste au snapshot initial :** 184 IDs continus `BPL-001`–`BPL-184`; 184/184 chemins correspondants existaient. Vingt-trois fichiers présents dans `Blueprint/` n’étaient pas inscrits. Ils comprennent un DOCX racine historique, des versions/rapports de reconstruction, quatre anciennes fiches Sprint racine distinctes, des rapports/inventaires historiques et trois scripts de révision. Leur absence du manifeste ne prouve pas qu’ils sont inutiles. Le CSV donne les chemins et marque le statut « non inscrit » au snapshot.

**État après consolidation de cet audit :** cinq livrables documentaires ont été ajoutés (ce rapport, l’inventaire CSV, le registre de décisions/conclusions, l’index consolidé et le prompt de transfert). `Blueprint/` compte donc 212 fichiers, le manifeste `BPL-001`–`BPL-189`; les 23 fichiers antérieurs hors manifeste restent identifiés comme tels. `uploads/` et `.cache/pip/` n’ont pas changé. Aucun fichier n’a été supprimé.

### Doublons exacts

Les 186 Markdown du snapshot initial ont 186 SHA-256 distincts : **zéro groupe de doublons binaires exacts**. La copie de référence du PDF officiel et son original dans `uploads/` sont le seul doublon exact notable identifié parmi les cahiers : même taille et même SHA-256, conservés pour distinguer référence courante et pièce reçue. La copie n’est pas supprimée, car elle porte une valeur de provenance.

## 4. Référence officielle v3.0 et cadre produit actif

L’empreinte SHA-256 du PDF officiel et de l’original transmis est `f86430536b8aa13e55e336c4561f9e688637247bda913025030b9fdae517e74b` (1 333 762 octets). Les PDF v1.1 et v2.0 reçus sont des propositions antérieures non approuvées selon leur page de titre; ils ne remplacent pas le PDF v3.0.

Le PDF v3.0 prévoit **P1–P6 uniquement**, avec durées indicatives de 2/4/3/2/4/4 semaines (19 semaines au total) et dépendances séquentielles. Les documents `ROADMAP/SPRINT_0/` à `SPRINT_7/` sont des dossiers documentaires; ils ne prouvent pas l’exécution de P1–P6 et ne créent pas de P7. Les anciennes fiches S0–S7 à la racine de `ROADMAP/` sont distinctes et restent préservées.

Le cadre décrit un dashboard Web local et une CLI s’appuyant sur des services communs; stack consignée : Django 5.2 LTS, `argparse`, SQLite, MLflow OSS, ONNX Runtime CPU, scikit-learn, pandas/NumPy, pytest, Git/ruff/mypy et rapports Markdown/JSON. Les versions effectives sont à revalider avant intégration. Le cahier exclut notamment le crawling, les requêtes DNS/HTTP sur les URL analysées, les données internes/clients, l’API publique, la promotion/déploiement automatiques, la remédiation, Kubernetes et le cloud payant dans le périmètre courant.

Les cibles du cahier sont **prévisionnelles**, pas des résultats obtenus. Les ressources citées (modèle Hugging Face/ONNX, PhiUSIIL UCI-967, RT-IoT2022, AIT-ADS, SALAD-SOC, Microsoft GUIDE) ne sont pas réputées téléchargées, auditées, licenciées pour l’usage ou exécutées du seul fait d’être citées. Ne pas confondre l’ancien R5 UCI ID 327 (`result=-1/1`, sens toujours inconnu) avec PhiUSIIL ID 967 et le mapping du cahier v3.0.

## 5. Comparaison des versions du cahier

### Méthode des scores

Les textes extraits ont été normalisés en mots minuscules sans accents. Les quatre colonnes donnent : ratio de séquence (comparaison ordonnée), Jaccard des mots distincts, couverture des mots distincts A→B et couverture B→A. Les scores servent uniquement à repérer une proximité lexicale; extraction, mise en page, tableaux, révisions sémantiques, statut d’approbation et valeur historique exigent un jugement séparé.

| A ↔ B | Ratio de séquence | Jaccard | Couverture A→B | Couverture B→A | Lecture limitée |
|---|---:|---:|---:|---:|---|
| V0.1 Markdown ↔ V0.1 DOCX | 0,975 | 0,976 | 0,995 | 0,981 | Contenu très proche; format DOCX non prouvé superflu. |
| DOCX pré-révision ↔ DOCX racine v1.1 | 0,494 | 0,595 | 0,823 | 0,683 | Variantes substantielles; préserver les deux. |
| DOCX racine v1.1 ↔ PDF v1.1 transmis | 0,934 | 0,978 | 0,995 | 0,983 | Très proches lexicalement, non identiques; garder PDF source et DOCX tant qu’aucun choix de format n’est reçu. |
| V2 Markdown ↔ V2 DOCX | 0,978 | 0,976 | 0,980 | 0,996 | Formats très proches; conserver l’historique et demander le format canonique avant toute purge. |
| V2 Markdown ↔ PDF v2.0 transmis | 0,912 | 0,949 | 0,965 | 0,983 | Proximité élevée, pas une identité sémantique démontrée. |
| V2 DOCX ↔ PDF v2.0 transmis | 0,929 | 0,969 | 0,983 | 0,985 | Proximité élevée, mais les versions restent des pièces distinctes. |
| V3 de travail Markdown ↔ V3 de travail DOCX | 0,992 | 0,984 | 0,999 | 0,985 | Paire de travail très proche. |
| V3 de travail Markdown ↔ PDF officiel v3.0 | 0,103 | 0,394 | 0,522 | 0,615 | Très forte divergence; ne jamais confondre les deux « V3 ». |
| V3 de travail DOCX ↔ PDF officiel v3.0 | 0,098 | 0,391 | 0,516 | 0,617 | Très forte divergence; la V3 de travail ne vaut pas cahier officiel. |
| PDF v1.1 ↔ PDF v2.0 | 0,124 | 0,368 | 0,534 | 0,542 | Versions de contenu distinctes. |
| PDF v2.0 ↔ PDF officiel v3.0 | 0,138 | 0,407 | 0,469 | 0,754 | Versions distinctes; la v3.0 prévaut. |
| PDF v1.1 ↔ PDF officiel v3.0 | 0,060 | 0,281 | 0,354 | 0,577 | Versions distinctes; la v3.0 prévaut. |

### Empreintes binaires des PDF reçus

| Fichier | Taille | SHA-256 | Statut documentaire |
|---|---:|---|---|
| `uploads/CAHIER_DES_CHARGES_EM_MLOPS_DEPLOY_ANIAMBOSSOU_Stane.pdf` | 1 027 647 | `12ff6dd2989e4782f23a3e51bed3929185f8eb1e66f1872525e2f7cbfac2a592` | Proposition v1.1, historique. |
| `uploads/CAHIER_DES_CHARGES_EM_MLOPS_DEPLOY_v2.0_ANIAMBOSSOU_Sane.pdf` | 639 039 | `e7007d1f7e279ef241b6192ffd930fde75ae9cd0d50c11bbe88687bd92668380` | Proposition v2.0, historique. |
| PDF officiel dans `Blueprint/Documentation/` et original v3.0 dans `uploads/` | 1 333 762 chacun | `f86430536b8aa13e55e336c4561f9e688637247bda913025030b9fdae517e74b` | Identiques; copie officielle active et original transmis conservés. |

Les tailles/empreintes des autres versions Markdown/DOCX sont dans l’inventaire CSV. Aucun fichier n’a été supprimé sur la base d’un score lexical. La comparaison n’établit ni l’intention de l’auteur, ni le fichier éditable de référence, ni l’absence de contenu de mise en page, de notes ou de valeur de provenance.

## 6. Filiation de recherche et des phases R0–R16

Les statuts du tableau décrivent les travaux documentaires selon leur historique et ne se substituent pas aux phases P1–P6 du cahier v3.0.

| Phase | Résultat et statut documentaire retenu | Décision de lecture face au cahier officiel |
|---|---|---|
| R0 | Audit de cadrage, plan de recherche, limites de preuve; pas de dépôt interne confirmé. | Conserver comme historique; ne pas assimiler recherche publique à preuve interne. |
| R1 | Besoins, rôles et ressources recensés avec de nombreuses inconnues; validation métier/directeur non établie. | Le PDF v3.0 définit le périmètre, pas les faits internes manquants. |
| R2 | Recherche documentaire droit/données/confidentialité et matrices; aucun avis juridique ni constat de conformité. | Réserves à transmettre aux responsables; pas de conclusion de conformité. |
| R3 | Phishing et KPI étudiés; UCI ID 327/C0 étaient des propositions historiques; aucun seuil métier issu de terrain. | Le cahier v3.0 prévaut sur les anciens candidats et leurs labels. |
| R4 | Comparaison MLOps/outils et options conditionnelles; aucune adoption d’outil. | N’ajouter aucun composant historique absent du cahier sans arbitrage. |
| R5 | Données/expérience liées à UCI 327; données `-1/1` opaques; un run assistant-side limité est documenté, pas un run PC. | Ne pas transposer ces métriques/labels au modèle ou aux données v3.0. Restriction `RAW_CODE_ONLY` maintenue. |
| R6 | Tracking, artefacts, provenance et comparaison MLflow/DVC documentés; pas de registre technique opérationnel ni de chaîne end-to-end prouvée. | Le cahier v3.0 fixe le socle de travail; les propositions R6 restent à vérifier et ne prouvent pas une configuration. |
| R7 | Recherche de serving/déploiement et shortlist conditionnelle; aucune cible, installation, API, service ou opération réelle. | Le déploiement contrôlé est hors du planning courant v3.0; ne pas choisir un candidat par défaut. |
| R8 | Stratégie et registre de 16 signaux; aucun owner, seuil, outil ou flux de logs interne confirmé. | Aucun stack de monitoring n’est adopté. |
| R9 | Modèle de menace et contrôles candidats documentaires seulement; pas de contrôle interne ni de test effectué. | Ne pas présenter les hypothèses comme une revue sécurité. |
| R10 | Comparaison publique de cinq composants/dépôts, sans scan, SBOM, clone, installation ou adoption. | N’établit pas les versions installées ou présentes dans un dépôt EM. |
| R11 | Scénarios de prix publics illustratifs et inventaire vierge; aucun fournisseur/budget/coût réel retenu. | Le cloud payant est exclu du périmètre actuel; les estimations historiques ne sont pas un budget. |
| R12 | Architecture/API/modèle de domaine génériques, sans recherche composant-spécifique ni choix final. | La vue et la stack du PDF v3.0 priment. |
| R13 | UX préliminaire, wireframes textuels, accessibilité candidate; aucun utilisateur, UI ou test utilisateur. | Les détails restent à concevoir dans la phase autorisée; aucune conformité WCAG revendiquée. |
| R14 | Plans, matrice de tests et preuves documentaires; aucun test produit exécuté. | Les critères du cahier sont des cibles; la matrice n’est pas un résultat. |
| R15 | 25 exigences candidates et 63 relations de traçabilité; aucune baseline métier/directeur approuvée. | Le cahier officiel est la baseline; les IDs R15 restent historiques. |
| R16 | Cahier de travail v1.1, scores et recommandations; `PRÊT SOUS RÉSERVE` au relevé du 28 octobre, non officiel. | Le PDF v3.0 déclaré approuvé prévaut; les décisions/estimations R16 ne sont pas réactivées. |

Les chemins, sources et statuts détaillés restent dans `JOURNAL_RECHERCHE.md`, `STATUS.md`, `REGISTRE_SOURCES.md`, `REGISTRE_DECISIONS.md`, `REGISTRE_QUESTIONS_OUVERTES.md` et `REGISTRE_RISQUES.md`; ce rapport n’écrase pas leurs historiques.

## 7. Classement des familles de documents

| Famille | Traitement retenu | Pourquoi |
|---|---|---|
| PDF officiel v3.0 et sa notice | Référence active; préserver. | Autorité déclarée et preuve d’identité de la copie. |
| Synthèses `Documentation/01–05` et registres actuels | Maintenir comme documents dérivés; faire pointer vers le PDF. | Elles améliorent la navigation, mais ne sont pas des sources de nouvelles exigences. |
| R0–R16, versions du cahier, rapports d’audit/révision et roadmaps antérieures | Préserver comme historique et provenance; ne pas effacer sur l’ancienneté seule. | Plusieurs fichiers ne sont pas équivalents et documentent les décisions/recommandations de leur époque. |
| Anciennes fiches racine S0–S7 | Préserver explicitement, notamment la fiche racine S7. | Ces fiches restent distinctes des nouveaux dossiers Sprint 0–7. Elles ne créent pas de P7. |
| Fichiers R5 non-Markdown | Ne pas inspecter davantage; `RAW_CODE_ONLY` reste actif. | Pas de preuve de contenu accessible dans cette mission; pas de purge ni d’action fondée sur une supposition. |
| Rapports/pièces EM-AUTH, EM-Cloud et Cybermarché sous `uploads/` | Hors périmètre MLOps; préserver à leur emplacement, ne pas importer dans le projet/transfer. | Ce sont des sources de projets distincts ou génériques. |
| Six fichiers `.cache/pip/` | Hors périmètre documentaire; aucun changement. | Cache temporaire constaté par métadonnées seulement. |
| Scripts de révision historiques et scripts système Windows | Ne pas exécuter; aucune nécessité de les modifier dans cet audit. | Leur utilité actuelle n’a pas été établie; l’ancienne collecte Windows ne doit pas être relancée. |

### Fichiers examinés pour la purge — conservés par décision utilisateur

Aucun fichier ne répond actuellement au critère « superflu prouvé ». Les quatre DOCX suivants ont été examinés comme **candidats conditionnels** de format, puis l’utilisateur a choisi « Conserver tout » le 3 novembre 2026. Ils restent tous en place; aucune purge n’est autorisée dans cette mission :

- `Blueprint/CAHIER_DES_CHARGES_EM_MLOPS_DEPLOY.docx` (proche lexicalement du PDF historique v1.1, sans être identique);
- `Blueprint/ROADMAP/EM_MLOPS_DEPLOY_AUDIT_RECONSTRUCTION/CAHIER_DES_CHARGES_EM_MLOPS_DEPLOY_V0.1.docx` (proche de son Markdown V0.1);
- `Blueprint/ROADMAP/EM_MLOPS_DEPLOY_AUDIT_RECONSTRUCTION/CAHIER_DES_CHARGES_EM_MLOPS_DEPLOY_V2.docx` (proche du Markdown V2 et du PDF v2.0);
- `Blueprint/ROADMAP/EM_MLOPS_DEPLOY_AUDIT_RECONSTRUCTION/CAHIER_DES_CHARGES_EM_MLOPS_DEPLOY_V3.docx` (proche du Markdown V3 de travail, pas du PDF officiel).

Le DOCX pré-révision n’est pas inclus : il est sensiblement différent du DOCX racine v1.1. Les PDF reçus (v1.1, v2.0 et v3.0), le PDF officiel, les rapports de filiation et les fichiers Markdown restent conservés. Les originaux et copies du PDF officiel ne sont pas candidats à une purge automatique. L’utilisateur a choisi de conserver tous les fichiers; une suppression ultérieure exigerait une nouvelle instruction explicite indiquant les chemins exacts. Voir le registre de conclusions/purge.

## 8. État réel du produit et limites d’action

- Le PDF prévoit P1 à P6; leur exécution produit n’est pas attestée dans les preuves examinées. Les dossiers Sprint 0–7 sont documentaires. P5 dépend de P4 et P6 dépend de P5; P5/P6 restent donc bloquées par des phases non attestées.
- Aucun développement n’a commencé dans cette mission. Aucun code applicatif, dépendance produit, environnement, fixture, modèle, dataset v3.0, test, inférence, entraînement ou mesure n’a été créé/exécuté.
- Aucun système, dépôt distant, compte, service, DNS, cloud, achat, transfert, publication ou déploiement n’a été accédé/créé.
- Les métriques historiques R5 ne sont pas une preuve des cibles P4/P5 du PDF. Les cibles du PDF ne sont pas des résultats observés.

## 9. Dépôt, Git/GitHub et informations du poste utilisateur

L’inventaire antérieur n’a trouvé aucun `.git` sous `/home/user`; aucun remote ou branche n’est vérifié. Le connecteur `github` a renvoyé `unsupported`; aucun URL de dépôt n’a été communiqué dans cette conversation. Cela signifie « non vérifié ici », pas « le dépôt n’existe pas ailleurs ». Aucun remote, branche, droit d’accès, dépôt GitHub ou règle de protection ne doit être supposé.

Les informations locales du poste (Windows 11, PC HP, processeur Intel i5 de 8e génération, 24 Go de RAM, Python 3.11.9, VS Code et PowerShell) sont des informations rapportées par l’utilisateur/son rapport et non des caractéristiques indépendamment vérifiées dans cette mission. Aucune commande n’a été exécutée sur ce poste. Le nouvel agent devra distinguer l’environnement dont il dispose réellement du poste de l’utilisateur.

## 10. Livrables consolidés et vérification

- [`INVENTAIRE_DOCUMENTAIRE_SNAPSHOT_INITIAL_2026-11-03.csv`](INVENTAIRE_DOCUMENTAIRE_SNAPSHOT_INITIAL_2026-11-03.csv) — 222 lignes de fichiers au snapshot initial; détails de statut, empreintes autorisées, familles et limites. Les 7 fichiers R5 non-Markdown ont une empreinte vide et portent `RAW_CODE_ONLY`.
- [`REGISTRE_DECISIONS_CONCLUSIONS_PURGE.md`](REGISTRE_DECISIONS_CONCLUSIONS_PURGE.md) — distingue faits, déclarations, conclusions, recommandations et décisions en attente; nomme les seuls candidats conditionnels et interdit toute suppression non approuvée.
- [`INDEX_DOCUMENTAIRE_CONSOLIDE_2026-11-03.md`](INDEX_DOCUMENTAIRE_CONSOLIDE_2026-11-03.md) — chemin de lecture et navigation vers les références actuelles/historiques.
- [`PROMPT_TRANSFERT_AGENT_DEVELOPPEMENT_EM_MLOPS_DEPLOY.md`](PROMPT_TRANSFERT_AGENT_DEVELOPPEMENT_EM_MLOPS_DEPLOY.md) — prompt autonome à copier; il impose à l’agent une inspection read-only de ses capacités et du dépôt, un rapport de compréhension et l’attente d’une instruction explicite avant tout travail Sprint 1.

**Vérification documentaire statique après consolidation :** sur les 190 Markdown (`Blueprint/` : 186; `uploads/` : 4), 1 129 liens/références locales vers 198 cibles ont été vérifiés, sans cible manquante. Trente-cinq références visant des artefacts R5 non-Markdown ont été exclues sans contrôle d’existence; 153 URL/liens à schéma externe n’ont pas été récupérés. Le contrôle de largeur a couvert 661 blocs de tableaux pipe et 6 786 lignes, avec zéro largeur incohérente. Les ancres/fragments ne sont pas vérifiés. Les empreintes SHA-256 des 190 Markdown sont toutes distinctes (zéro doublon exact); aucun artefact R5 non-Markdown n’a été hashé. Les ressources nouvelles sont inscrites sous BPL-185–189 avec tailles et SHA-256. Ces contrôles ne valident pas le produit. Aucun PDF officiel, fichier R5 non-Markdown, fichier de `uploads/` ou cache n’a été supprimé ou modifié.

## 11. Point d’arrêt / suite

1. La consolidation documentaire et le prompt de transfert sont prêts; Part B/développement n’a pas commencé.
2. **Purge :** clôturée pour cette mission par le choix explicite de l’utilisateur « Conserver tout » (3 novembre 2026). Aucun fichier n’a été supprimé, déplacé ou archivé. Toute purge ultérieure nécessitera une nouvelle instruction qui nomme les chemins exacts.
3. Le prompt de transfert doit être remis à l’agent séparément. Celui-ci commence par une inspection read-only de son propre environnement et du vrai dépôt, présente un état factuel et attend ensuite l’autorisation explicite de l’utilisateur avant Sprint 1/P1 (terme à clarifier).
4. Aucune autorisation de développement, d’installation, de test produit, d’accès machine/dépôt/service, de téléchargement, d’achat, de transfert ou de déploiement n’est donnée par ce rapport.
