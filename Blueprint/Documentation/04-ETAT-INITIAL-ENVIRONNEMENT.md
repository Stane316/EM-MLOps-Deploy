# État initial de l’environnement — audit PARTIE I

**Date de l’audit :** 3 novembre 2026  
**Périmètre :** workspace agent et dépôt documentaire local `Blueprint/`; pas l’ordinateur de l’utilisateur, un dépôt distant ou un système interne.  
**Statut :** constat documenté, non audit de sécurité complet.  
**Mise à jour :** le rapport Windows de l’utilisateur a été reçu le 3 novembre 2026 après l’audit initial; ses limites sont consignées en §6. Le périmètre et les conclusions initiales ci-dessous restent un instantané du workspace agent à la date de la PARTIE I.  
**Référence officielle du projet :** [cahier des charges v3.0](CAHIER_DES_CHARGES_OFFICIEL_EM_MLOPS_DEPLOY.pdf).

## 1. Workspace et dépôt

- Répertoire courant observé : `/home/user`.
- Racine documentaire du projet : `/home/user/Blueprint`.
- Avant la création des documents de cette PARTIE I : **157 fichiers** sous `Blueprint/`, répartis entre dossiers fonctionnels et d’archives. Après ajout des cinq documents de cette Partie I (ce fichier, l’index Documentation et trois documents de synthèse), le total observé est **162 fichiers**; les pièces de `/home/user/uploads/` ne sont pas incluses.
- Inventaire initial par suffixe : 133 `.md`, 6 `.docx`, 4 `.csv`, 4 `.json`, 4 `.py`, 2 `.pdf`, 1 `.xlsx`, 1 `.png`, 1 `.txt` et 1 `.gitignore`.
- L’organisation est documentaire : `00_GOUVERNANCE/`, `01_CONTEXTE_PROJET/` à `14_RAPPORTS_ET_TRANSITIONS/`, `99_ARCHIVE/`, `ROADMAP/`, `ROADMAPS_ET_AUDIT/` et `Documentation/`.

### État Git

- L’exécutable Git est présent (`git version 2.47.3`), mais `git -C /home/user/Blueprint rev-parse --show-toplevel` n’a trouvé aucun dépôt Git dans `Blueprint/` ou ses parents.
- En conséquence : aucune branche active, aucun `git status` de dépôt, aucun remote, aucun historique/commit local ou état de modifications Git vérifiable.
- Il existe un `.gitignore`; son fonctionnement n’a pas été testé dans un dépôt. Il exclut notamment `.env`, `.env.*`, l’archive historique et certains artefacts R5.
- Aucun `.env`/`.env.example`, `.github/`, workflow CI, remote, `package.json`, `pyproject.toml`, `requirements*.txt`, `manage.py`, `Dockerfile`, fichier Compose, configuration pytest/ruff/mypy ou répertoire de tests n’a été trouvé lors de la recherche ciblée.
- Le connecteur GitHub d’Arena a répondu `unsupported`. Cela décrit ce connecteur dans cette session; cela ne prouve pas l’absence de tout accès GitHub par un autre canal. Aucun accès ou dépôt GitHub n’a été vérifié.

## 2. État d’implémentation observé

Aucun arbre applicatif (`src/`, `app/`, `backend/`, `frontend/`) ni fichier de dépendances/build/service n’a été trouvé. Les quatre scripts Python visibles sont :

1. `12_SCRIPTS_ET_OUTILS/R5_SCRIPT_EVALUATION_RAW_CODE.py` — script de recherche/évaluation R5, pas un composant applicatif démontré. Il n’a pas été ouvert ni exécuté pendant cette Partie I.
2. `ROADMAPS_ET_AUDIT/revision_part1.py`, `revision_part2.py`, `revision_part3.py` — scripts de révision documentaire du cahier Word antérieur; leurs premiers passages ont été consultés pour les classifier, mais ils n’ont pas été exécutés.

Des CSV/JSON de recherche, des documents Word, un workbook de coûts et des captures historiques existent. Leur présence ne prouve ni l’existence d’une plateforme, ni des services actifs, ni des tests du produit. Les artefacts R5 non-Markdown n’ont pas été ouverts, parsés ou hashés dans cette Partie I; ils ne sont pas requis pour consolider le cahier v3.0.

**Conclusion bornée :** l’application EM MLOps Deploy n’a pas été trouvée comme implémentée dans le workspace audité. Cela ne permet pas d’affirmer ce qui pourrait exister ailleurs sur le poste de l’utilisateur, dans un espace privé ou dans un dépôt non connecté.

## 3. Environnement de l’agent — capacités observées et non observées

| Capacité | État observé | Preuve / limite |
|---|---|---|
| Lire/écrire des fichiers du workspace | Confirmé pour `/home/user`. | Audit et rédaction de documentation dans `Blueprint/`. |
| Exécuter des commandes et scripts ponctuels | Confirmé dans le sandbox Linux. | Bash, Python et Git disponibles; seules des commandes d’inventaire et des contrôles documentaires ont été exécutés. |
| Extraire le PDF officiel | Confirmé. | `pypdf` a été installé temporairement dans `/tmp/arena_pdf_tools` uniquement pour lire le PDF; l’extraction confirme 18 pages et leurs en-têtes numérotés. Aucune dépendance du projet n’a été ajoutée. |
| Intégrité de la copie PDF | Confirmé. | Comparaison binaire source/copie, taille 1 333 762 octets et SHA-256 concordants. |
| Contrôle documentaire | Confirmé dans la portée décrite. | Continuité des IDs du manifeste, hashes des ressources suivies et liens Markdown locaux des documents d’index/instructions mis à jour vérifiés. |
| Exécution/tests de l’application | Non disponible à vérifier. | Aucun code applicatif, environnement de dépendances, serveur, cible ou tests produit n’a été trouvé; aucun test produit n’a été exécuté. |
| Poste local/VS Code de l’utilisateur | Non accessible dans cette session. | Le workspace agent est un Linux x86_64 (kernel 6.1.158+) avec Python 3.13.16; ce ne sont pas les spécifications du poste cible. |
| Réseau/API externes | Non évalué de façon générale. | L’installation temporaire de `pypdf` a réussi; aucun accès API, service de l’entreprise ou test de connectivité applicatif n’a été réalisé. |
| GitHub | Non vérifié/non connecté via Arena. | Aucun dépôt local/remote; le connecteur Arena a répondu `unsupported`. Permissions et branches inconnues. |
| MCP / automatisation navigateur | Non évalués dans cette Partie I. | Aucun outil ou capacité MCP/browser n’a été mis en preuve dans le périmètre documentaire; le cahier v3.0 ne les mentionne pas. L’audit approfondi est réservé à la PARTIE III, si autorisée. |
| Secrets et comptes | Non audités hors workspace. | Aucun `.env` trouvé sous le projet; cela ne dit rien des secrets ou comptes du poste utilisateur ou des services externes. Aucun secret n’a été demandé ou copié. |

Un ancien rapport de l’utilitaire système `file` avait donné un nombre de pages incohérent. Pour le manifeste courant, le nombre retenu est celui de l’arbre du PDF et de l’extraction `pypdf` : **18 pages**. La correction ne modifie pas les octets du PDF.

## 4. Pièces et dossiers consultés pendant cet audit

**Consultés comme index/état :** `README.md`, `INDEX.md`, `STATUS.md`, `MANIFEST.md`, `CHANGELOG.md`, `ROADMAP/README.md`, `11_CAHIER_DES_CHARGES/README.md`, `00_GOUVERNANCE/README.md`, `00_GOUVERNANCE/GOUVERNANCE_STATUTS.md`.

**Consultés comme sources de phases :** `14_RAPPORTS_ET_TRANSITIONS/R0_PLAN_DIRECTEUR_RECHERCHE.md`, bilans R1–R6 et `R6_PLAN_DIRECTEUR_R6_A_R16.md`, registres de décisions/questions/risques, ainsi que les liens des livrables R7–R16 inscrits dans les index et le manifeste. La table R0–R16 de `STATUS.md` a servi de dernier relevé d’état (28-10-2026); les 157 ressources n’ont pas toutes fait l’objet d’une relecture intégrale.

**Consulté en entier par extraction de texte :** PDF officiel v3.0 dans `Documentation/` (18 pages). Les sources externes référencées dans le cahier n’ont pas été revérifiées en ligne.

**Consultés partiellement / utilisés uniquement comme inventaire :** métadonnées et première page des PDFs antérieurs v1.1, v2.0 et EM-AUTH; titres, introduction ou sommaire des pièces jointes génériques et EM-Cloud Secure. Leur contenu intégral n’a pas été validé pour ce projet.

## 5. Actions non réalisées et garde-fous

- Aucune fonctionnalité, stack applicative, service, base de données, environnement virtuel ou dépendance de produit n’a été implémenté/installé.
- Aucun serveur, API, service cloud, base distante, CI, browser automation, MCP, test produit ou déploiement n’a été lancé.
- Aucun `git init`, branche, commit, push, merge, rebase ou pull request n’a été effectué; aucune modification n’a été envoyée vers un dépôt distant.
- Aucun fichier source ancien n’a été déplacé ni supprimé par cette Partie I.
- Le cahier officiel v3.0 et le PDF original transmis n’ont pas été modifiés. La lecture via parseur a été faite sans conversion ou réécriture du PDF.
- La présente inspection ne constitue pas l’audit de capacité agentique de la PARTIE III et ne permet aucun verdict de développement de bout en bout.

## 6. Complément — rapport système Windows reçu le 3 novembre 2026

Le rapport `EM_MLOPS_DIAGNOSTIC_20261103_111832.json` a été transmis par l’utilisateur après l’audit initial. Il reste hors du projet Blueprint; les faits ci-dessous sont une synthèse de ce que le rapport déclare, pas une vérification indépendante sur le PC.

| Champ | Valeur rapportée | Limite |
|---|---|---|
| Windows | Windows 11 Professionnel, 26H2 affiché, build `26300`, 64 bits | Canal de mise à jour/Insider non confirmé. |
| Machine / CPU | HP ProBook 450 G5; Intel Core i5-8250U; 4 cœurs / 8 processeurs logiques | Information déclarée par la collecte locale. |
| Mémoire | 23,86 GiB installés; 3,11 GiB disponibles lors de la collecte | Disponibilité instantanée seulement. |
| Graphique | Intel UHD Graphics 620 | Aucun GPU de calcul dédié rapporté; l’inférence officielle vise le CPU. |
| Volume | `C:` NTFS, 237,62 GiB au total, 17,5 GiB libres | Aucun disque externe n’apparaît dans le rapport; ne pas supposer qu’il est disponible. |
| Python | Lanceur `py` présent; entrées Python 3.11 et CPython 3.11.15/uv | Les sondes standards des interpréteurs sont indiquées indisponibles; aucun inventaire de paquets. |
| Outils | PowerShell 5.1 64 bits; Git 2.53.0 pour Windows; VS Code 1.143.1 x64 | Présence rapportée, sans preuve d’un dépôt ou d’une configuration de projet. |
| Confidentialité | Nom d’ordinateur, nom d’utilisateur, numéro de série, secrets, dépôt/config Git et paquets non collectés selon le rapport | Ce relevé ne constitue pas une revue indépendante de l’outil de collecte. |

Le JSON a été reçu et sa structure générale consultée. Des chaînes françaises y apparaissent mal encodées et les sondes Python sont incomplètes; la cause n’est pas confirmée. Le rapport est donc suffisant pour actualiser l’état rapporté, mais pas pour conclure à la version exacte de chaque interpréteur, au canal Windows, à la résolution de dépendances ou à la disponibilité d’un disque externe. Le rapport brut n’est pas recopié dans Blueprint.

**Conséquence pour les conclusions antérieures :** les formulations selon lesquelles aucun rapport PC n’avait été reçu sont désormais obsolètes. En revanche, l’absence d’accès direct du workspace agent au PC et les limites d’audit restent exactes. L’ancien script PowerShell n’est pas à relancer; une éventuelle nouvelle procédure devra être revue, fournir commande exacte, emplacement et portée, et rester en lecture seule.

**Aucune action sur le PC n’a été entreprise dans ce complément :** pas d’installation, de modification de configuration, de commande distante, de téléchargement, de création de dépôt ou de test produit.
