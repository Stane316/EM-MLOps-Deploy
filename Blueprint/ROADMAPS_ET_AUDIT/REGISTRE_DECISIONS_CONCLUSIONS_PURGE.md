# Registre des décisions, conclusions et dispositions de purge

**Date de référence :** 3 novembre 2026  
**Portée :** audit documentaire et consolidation d’EM MLOps Deploy seulement.  
**Important :** les identifiants `AUD-*` sont locaux à ce registre et ne remplacent pas/ n’ajoutent pas de décision `DEC-*` aux registres historiques du projet. Aucune décision produit, validation métier ou autorisation d’exécution n’est créée ici.

## 1. Étiquettes de preuve

- **FAIT OBSERVÉ** — constat direct dans le workspace ou empreinte calculée sur un fichier autorisé.
- **DÉCLARATION UTILISATEUR** — renseignement donné par l’utilisateur; non présenté comme vérifié indépendamment.
- **CONCLUSION** — interprétation limitée aux preuves citées.
- **RECOMMANDATION** — option proposée; non adoptée tant que l’utilisateur ne l’a pas décidée.
- **EN ATTENTE** — décision réservée à l’utilisateur/autorité compétente; aucune action ne peut être déduite de son absence.
- **GARDE-FOU** — contrainte active qui continue de borner l’audit ou tout transfert.

## 2. Registre consolidé

| ID local | Type | Énoncé | Preuve / source | Statut et conséquence |
|---|---|---|---|---|
| AUD-001 | FAIT OBSERVÉ + DÉCLARATION UTILISATEUR | Le PDF actif est `Blueprint/Documentation/CAHIER_DES_CHARGES_OFFICIEL_EM_MLOPS_DEPLOY.pdf`, v3.0 du 1er novembre 2026. L’utilisateur déclare qu’il a été approuvé par le Directeur. | PDF de 18 pages; notice permanente; déclaration utilisateur; SHA-256 calculé. Aucun visa ou procès-verbal séparé inspecté. | **ACTIF.** Priorité absolue sur les propositions et versions antérieures; ne pas modifier le PDF. |
| AUD-002 | FAIT OBSERVÉ | L’original `uploads/CAHIER_DES_CHARGES_EM_MLOPS_DEPLOY_V3_FINAL.pdf` est identique octet pour octet à la copie officielle. Taille 1 333 762 octets; SHA-256 `f86430536b8aa13e55e336c4561f9e688637247bda913025030b9fdae517e74b`. | Comparaison binaire et hash des deux PDF autorisés. | **CONSERVATION RECOMMANDÉE** des deux emplacements pour préserver à la fois la référence courante et la provenance du fichier transmis. Pas de suppression automatique. |
| AUD-003 | FAIT OBSERVÉ | Le snapshot initial dénombre 207 fichiers sous `Blueprint/`, 9 sous `uploads/`, et 6 fichiers `.cache/pip/` hors projet. | Inventaire métadonnées par chemin, extension et taille. | Snapshot enregistré dans le CSV et le rapport. `.cache/pip/` reste hors du projet; aucun nettoyage de cache effectué. |
| AUD-004 | FAIT OBSERVÉ | Les 184 chemins `BPL-001`–`BPL-184` existaient au snapshot; 23 fichiers supplémentaires de `Blueprint/` n’étaient pas inscrits. | Comparaison chemins physiques/`MANIFEST.md`. | L’absence du manifeste ne signifie ni doublon ni inutilité. Ne pas supprimer ou ignorer sans examiner le rôle historique. |
| AUD-005 | FAIT OBSERVÉ | Les 186 Markdown du snapshot ont des SHA-256 distincts. | Hachage des seuls fichiers Markdown. | Aucun doublon Markdown exact constaté à ce snapshot. Similarité de contenu différente d’une identité binaire. |
| AUD-006 | CONCLUSION | Aucune des versions historiques ne peut être déclarée « superflue prouvée » sur la seule base des ressemblances lexicales disponibles. | Tableau de comparaison dans `AUDIT_DOCUMENTAIRE_INTEGRAL_2026-11-03.md`; méthodes et limites explicitées. | **PAS DE PURGE À CE STADE.** Les fichiers restent aux chemins actuels jusqu’à décision explicite. |
| AUD-007 | CONCLUSION | Les documents DOCX/MD V3 de reconstruction sont proches entre eux mais très différents du PDF officiel v3.0. | Similarité lexicale : MD↔DOCX de travail 0,992; MD de travail↔PDF officiel 0,103 (ratio de séquence). | Nommer le couple « V3 de travail historique »; ne pas l’utiliser comme source active ni le supprimer comme si c’était une copie du PDF officiel. |
| AUD-008 | GARDE-FOU | `RAW_CODE_ONLY` s’applique aux artefacts R5 non-Markdown : ne pas ouvrir, lire, hasher ou parser. | Instruction utilisateur permanente. L’inventaire de cette mission ne contient que chemins, extensions et tailles pour ces fichiers. | Interdiction active, y compris pour un agent de transfert. Aucune conclusion de contenu, licence, performance ou redondance tirée de ces fichiers. |
| AUD-009 | FAIT OBSERVÉ | Le PDF officiel définit P1–P6 uniquement; les dossiers Sprint 0–7 présents sont des documents de préparation, pas la preuve d’exécution produit et pas une phase P7. | PDF officiel, registre `ROADMAP/REGISTRE_AVANCEMENT_P1-P6.md`, dossiers Sprint 0–7. | Conserver les anciens S0–S7 racine; ne pas promouvoir leurs propositions au rang d’exigences actives. |
| AUD-010 | FAIT OBSERVÉ | Aucune implémentation produit, installation de dépendance, exécution de test ou expérience n’a eu lieu dans cette mission. | Journal de la mission et portée des actions effectuées. | Partie B/développement non commencée. Toute action produit requiert une autorisation distincte. |
| AUD-011 | FAIT OBSERVÉ | Aucun dépôt `.git` n’a été trouvé dans le workspace de cette conversation; le connecteur GitHub a répondu `unsupported`; aucun URL de dépôt n’a été fourni. | Inventaires précédents de `/home/user`; résultat du connecteur; conversation. | **INCONNU** pour tout dépôt distant ou autre poste. Ne pas prétendre à un accès GitHub; le futur agent doit le vérifier lui-même. |
| AUD-012 | GARDE-FOU | Aucune pull request ne doit être créée. Aucun push vers `main`/branche principale ni fusion sans permission explicite; travail en branche dédiée uniquement si dépôt, droits et instructions sont établis. | Instruction utilisateur permanente. | Interdiction absolue de PR, même si un agent dispose d’un outil GitHub. |
| AUD-013 | DÉCLARATION UTILISATEUR | Windows 11, PC HP, processeur i5 de 8e génération, 24 Go RAM, Python 3.11.9, VS Code et PowerShell sont des éléments rapportés pour le poste utilisateur. | Rapport et informations transmis antérieurement. | Non vérifiés indépendamment dans la présente mission; ne pas confondre le PC avec le sandbox ou exécuter des commandes dessus. |
| AUD-014 | DÉCISION UTILISATEUR | L’utilisateur a choisi « Conserver tout » après la présentation de l’audit et de la liste des candidats. | Réponse explicite au 3 novembre 2026 : option `keep_all` de la question de purge. | **RÉSOLU — CONSERVATION INTÉGRALE.** Aucun fichier ne doit être supprimé, déplacé ou archivé dans le cadre de cette purge. Toute modification future de ce choix exige une nouvelle instruction explicite. |
| AUD-015 | RECOMMANDATION ACCEPTÉE | Recommandation initiale de conserver par défaut les documents historiques, y compris les quatre DOCX conditionnels. | Aucun fichier supprimé; valeur éditable/provenance des DOCX non tranchée. L’utilisateur choisit de conserver tout. | Appliquée comme disposition de conservation, sans affirmer que les formats sont sémantiquement identiques. Les PDF reçus, la référence active, les rapports, les fichiers distincts et les anciennes fiches racine restent conservés. |

## 3. Matrice de disposition documentaire

| Famille / chemin(s) | Classement | Recommandation actuelle | Condition éventuelle de purge |
|---|---|---|---|
| `Documentation/CAHIER_DES_CHARGES_OFFICIEL_EM_MLOPS_DEPLOY.pdf` | Référence active. | **GARDER / NE PAS MODIFIER.** | Aucune purge dans cette mission. Nouvelle version seulement selon la notice et une approbation distincte. |
| `uploads/CAHIER_DES_CHARGES_EM_MLOPS_DEPLOY_V3_FINAL.pdf` | Original transmis, byte-identique à la copie active. | **GARDER** pour la provenance. | Ne serait envisagé qu’à la demande explicite de l’utilisateur; non candidat par défaut. |
| PDF v1.1 et v2.0 sous `uploads/` | Propositions antérieures, non actives. | **GARDER** comme pièces reçues et preuves de filiation. | Pas de suppression sur la seule ancienneté; demande explicite requise. |
| `Blueprint/CAHIER_DES_CHARGES_EM_MLOPS_DEPLOY.docx` | DOCX racine historique, lexicalement proche du PDF v1.1 mais non identique. | **GARDER — décision utilisateur « Conserver tout ».** Peut porter une valeur éditable. | Aucun retrait prévu dans cette mission; une éventuelle modification exigerait une nouvelle instruction explicite. |
| `Blueprint/ROADMAP/EM_MLOPS_DEPLOY_AUDIT_RECONSTRUCTION/CAHIER_DES_CHARGES_EM_MLOPS_DEPLOY_V0.1.docx` | DOCX de V0.1, proche du Markdown V0.1. | **GARDER — décision utilisateur « Conserver tout ».** | Aucun retrait prévu dans cette mission; une éventuelle modification exigerait une nouvelle instruction explicite. |
| `Blueprint/ROADMAP/EM_MLOPS_DEPLOY_AUDIT_RECONSTRUCTION/CAHIER_DES_CHARGES_EM_MLOPS_DEPLOY_V2.docx` | DOCX de V2, proche du Markdown V2 et du PDF v2.0. | **GARDER — décision utilisateur « Conserver tout ».** | Aucun retrait prévu dans cette mission; une éventuelle modification exigerait une nouvelle instruction explicite. |
| `Blueprint/ROADMAP/EM_MLOPS_DEPLOY_AUDIT_RECONSTRUCTION/CAHIER_DES_CHARGES_EM_MLOPS_DEPLOY_V3.docx` | DOCX de V3 de travail; proche du Markdown de travail, non du PDF officiel. | **GARDER — décision utilisateur « Conserver tout ».** | Aucun retrait prévu dans cette mission; ne pas le confondre avec le PDF officiel. Toute modification future exige une nouvelle instruction explicite. |
| `Blueprint/ROADMAPS_ET_AUDIT/CAHIER_DES_CHARGES_EM_MLOPS_DEPLOY_PRE_REVISION_2026-10-28.docx` | Variante pré-révision sensiblement différente du DOCX racine v1.1. | **GARDER.** Pas un candidat de doublon. | Aucune recommandation de purge sur les preuves actuelles. |
| Rapports de comparaison/révision, analyse stratégique, historique R0–R16, fichiers de migration et snapshots | Provenance et contenu historique distincts. | **GARDER.** | Pas de purge par ancienneté ou absence du manifeste. |
| Anciennes fiches `ROADMAP/SPRINT_0_...` et S5–S7 racine; tous les S0–S7 racine | Fiches historiques distinctes des dossiers actifs; préservation explicitement demandée. | **GARDER.** | Aucune suppression sans nouvelle instruction explicite; la fiche racine S7 est particulièrement préservée. |
| R5 non-Markdown (`.docx`, `.py`, `.csv`, `.json`, `.png`) | Périmètre `RAW_CODE_ONLY`. | **NE PAS INSPECTER / NE PAS SUPPRIMER.** | Une autorisation de suppression ne vaudrait jamais autorisation de lecture; demander une instruction spécifique si une action est envisagée. |
| `uploads/` EM-AUTH, EM-Cloud, Cybermarché et références génériques | Projets/pièces distincts ou génériques. | **GARDER HORS PÉRIMÈTRE; NE PAS IMPORTER.** | Aucun déplacement ou effacement demandé. |
| Six fichiers `.cache/pip/` | Cache temporaire hors projet. | **AUCUNE ACTION.** | En dehors de la purge documentaire Blueprint/uploads. |

## 4. Formats examinés — tous conservés par décision utilisateur

Cette liste n’affirme pas que les fichiers sont superflus. Les quatre DOCX ont été considérés comme candidats conditionnels à une décision de format; l’utilisateur a ensuite choisi « Conserver tout ». Ils restent donc en place, sans suppression ni déplacement :

1. `Blueprint/CAHIER_DES_CHARGES_EM_MLOPS_DEPLOY.docx`
2. `Blueprint/ROADMAP/EM_MLOPS_DEPLOY_AUDIT_RECONSTRUCTION/CAHIER_DES_CHARGES_EM_MLOPS_DEPLOY_V0.1.docx`
3. `Blueprint/ROADMAP/EM_MLOPS_DEPLOY_AUDIT_RECONSTRUCTION/CAHIER_DES_CHARGES_EM_MLOPS_DEPLOY_V2.docx`
4. `Blueprint/ROADMAP/EM_MLOPS_DEPLOY_AUDIT_RECONSTRUCTION/CAHIER_DES_CHARGES_EM_MLOPS_DEPLOY_V3.docx`

**État actuel :** les quatre fichiers sont conservés. L’utilisateur a choisi « Conserver tout » le 3 novembre 2026; aucune suppression, aucun déplacement et aucune archive n’ont été effectués. Sans dépôt Git local, toute suppression future pourrait être difficile à annuler; une nouvelle instruction explicite serait nécessaire.

### Enregistrement d’autorisation à compléter uniquement après réponse de l’utilisateur

| Date | Chemins exacts autorisés | Formats de remplacement conservés | Autorité / message | Action réalisée et vérification |
|---|---|---|---|---|
| 3 novembre 2026 | Aucun chemin de suppression autorisé; décision de conserver tous les fichiers existants. | Tous les fichiers, versions et formats restent à leur emplacement. | Réponse utilisateur explicite : « Conserver tout ». | Aucune suppression, aucun déplacement, aucune archive; les quatre DOCX conditionnels sont conservés. |

## 5. Disposition finale de la purge

La décision de purge pour cette mission est **CLOSED — RETAIN ALL / NO DELETION**. L’utilisateur a choisi de conserver tous les fichiers. Les candidats DOCX restent présents et ne sont pas considérés comme autorisés à supprimer. Toute demande future de suppression, déplacement ou archivage devra être nouvelle, explicite et préciser les chemins; les restrictions R5, la priorité du PDF officiel et l’absence de garantie de rollback local continuent de s’appliquer.
