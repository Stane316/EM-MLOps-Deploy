# Index documentaire consolidé — EM MLOps Deploy

**Mise à jour :** 3 novembre 2026  
**Rôle :** point d’entrée vers le cahier officiel, les traces R0–R16, les dossiers documentaires Sprint 0–7 et les livrables de l’audit/purge/transfert.  
**Règle de priorité :** cet index et toutes les synthèses restent subordonnés au [PDF officiel v3.0](../Documentation/CAHIER_DES_CHARGES_OFFICIEL_EM_MLOPS_DEPLOY.pdf) et à sa [notice permanente](../Documentation/00-REFERENCE-OFFICIELLE-CAHIER-DES-CHARGES.md).

## À lire en premier

1. [Cahier des charges officiel v3.0](../Documentation/CAHIER_DES_CHARGES_OFFICIEL_EM_MLOPS_DEPLOY.pdf) — référence active, P1–P6 seulement. Son approbation par le Directeur est rapportée par l’utilisateur; aucun visa distinct n’a été inspecté.
2. [Notice permanente de référence](../Documentation/00-REFERENCE-OFFICIELLE-CAHIER-DES-CHARGES.md) — conservation, hiérarchie, changement de version et instructions applicables aux agents.
3. [État des phases et portes](../STATUS.md) — statuts courants et snapshot historique R0–R16, toujours séparés de l’exécution produit.
4. [Manifeste](../MANIFEST.md) — IDs BPL, chemins inscrits, statuts et empreintes gérées; 23 fichiers de Blueprint au snapshot initial n’étaient pas inscrits.
5. [Rapport d’audit documentaire consolidé](AUDIT_DOCUMENTAIRE_INTEGRAL_2026-11-03.md) — méthode, inventaire, comparaison des versions, filiation, statut de purge et limites.
6. [Registre des conclusions et dispositions de purge](REGISTRE_DECISIONS_CONCLUSIONS_PURGE.md) — faits, déclarations, conclusions, recommandations et décisions encore en attente.
7. [Prompt autonome de transfert à l’agent de développement](PROMPT_TRANSFERT_AGENT_DEVELOPPEMENT_EM_MLOPS_DEPLOY.md) — inspection initiale read-only, restitution de compréhension et attente d’un feu vert explicite avant Sprint 1/P1.

## Livrables de l’audit du 3 novembre 2026

| Ressource | Contenu / statut |
|---|---|
| [`AUDIT_DOCUMENTAIRE_INTEGRAL_2026-11-03.md`](AUDIT_DOCUMENTAIRE_INTEGRAL_2026-11-03.md) | Rapport principal : inventaire, versions, R0–R16, hiérarchie et état réel; aucune purge. BPL-185. |
| [`INVENTAIRE_DOCUMENTAIRE_SNAPSHOT_INITIAL_2026-11-03.csv`](INVENTAIRE_DOCUMENTAIRE_SNAPSHOT_INITIAL_2026-11-03.csv) | Snapshot fichier-par-fichier de 222 chemins initiaux, extensions, tailles, ID BPL, portée d’inspection, empreintes autorisées et disposition. N’ouvre/hache pas les artefacts R5 non-Markdown. BPL-186. |
| [`REGISTRE_DECISIONS_CONCLUSIONS_PURGE.md`](REGISTRE_DECISIONS_CONCLUSIONS_PURGE.md) | Conclusions locales `AUD-*`; l’utilisateur a choisi « Conserver tout » et les quatre DOCX considérés restent en place. BPL-187. |
| [`INDEX_DOCUMENTAIRE_CONSOLIDE_2026-11-03.md`](INDEX_DOCUMENTAIRE_CONSOLIDE_2026-11-03.md) | Présent index de navigation consolidé. BPL-188. |
| [`PROMPT_TRANSFERT_AGENT_DEVELOPPEMENT_EM_MLOPS_DEPLOY.md`](PROMPT_TRANSFERT_AGENT_DEVELOPPEMENT_EM_MLOPS_DEPLOY.md) | Prompt copiable; aucun développement n’est démarré par sa création. BPL-189. |

Le fichier [`AUDIT_DOCUMENTAIRE_ET_JOURNAL_PURGE.md`](AUDIT_DOCUMENTAIRE_ET_JOURNAL_PURGE.md) est un **snapshot historique du 28 octobre 2026**. Il reste intact et n’est pas l’inventaire courant du 3 novembre.

## Sources et registres historiques du projet

- [Journal de recherche R0–R16](../00_GOUVERNANCE/JOURNAL_RECHERCHE.md) — chronologie des autorisations, recherches, contrôles, limites et résultats historiques.
- [Registre des sources](../02_RECHERCHE_ET_SOURCES/REGISTRE_SOURCES.md) — sources et déclarations (consulter les dates et limites de chacune).
- [Registre de décisions](../03_EXIGENCES_ET_DECISIONS/REGISTRE_DECISIONS.md), [questions ouvertes](../03_EXIGENCES_ET_DECISIONS/REGISTRE_QUESTIONS_OUVERTES.md) et [risques](../03_EXIGENCES_ET_DECISIONS/REGISTRE_RISQUES.md) — séries existantes conservées; l’audit ajoute des identifiants locaux `AUD-*`, pas des `DEC-*` historiques.
- [Gouvernance des statuts et niveaux de preuve](../00_GOUVERNANCE/GOUVERNANCE_STATUTS.md) — distinguer `PASS`, `NOT RUN`, `BLOCKED`, `REVIEW REQUIRED`, faits, déclarations, hypothèses et recommandations.
- [Inventaire des phases et sources](../Documentation/02-INVENTAIRE-PHASES-ET-SOURCES.md) et [synthèse des décisions, écarts, questions et risques](../Documentation/03-DECISIONS-QUESTIONS-RISQUES.md) — synthèses dérivées, mises à jour par addendum après ce nouvel audit.

## Roadmap officielle et dossiers documentaires

- [Registre d’avancement officiel P1–P6](../ROADMAP/REGISTRE_AVANCEMENT_P1-P6.md) — phases, durées indicatives et dépendances.
- [Sprint 0](../ROADMAP/SPRINT_0/README.md) à [Sprint 5](../ROADMAP/SPRINT_5/README.md) — dossiers documentaires préparés en correspondance avec P1–P6; ils ne prouvent pas l’exécution du produit.
- [Sprint 6](../ROADMAP/SPRINT_6/README.md) et [Sprint 7](../ROADMAP/SPRINT_7/README.md) — compléments documentaires hors P1–P6; aucun P7 officiel n’existe.
- Les anciennes fiches S0–S7 à la racine de `ROADMAP/` restent conservées distinctement, notamment la fiche racine Sprint 7. Elles ne doivent être ni écrasées ni confondues avec les dossiers actuels.

## Versions du cahier et filiation

| Fichier / famille | Statut d’usage |
|---|---|
| [`Documentation/CAHIER_DES_CHARGES_OFFICIEL_EM_MLOPS_DEPLOY.pdf`](../Documentation/CAHIER_DES_CHARGES_OFFICIEL_EM_MLOPS_DEPLOY.pdf) | Seule référence active v3.0. SHA-256 `f86430536b8aa13e55e336c4561f9e688637247bda913025030b9fdae517e74b`. |
| PDF `V3_FINAL` dans `uploads/` | Original transmis, byte-identique à la copie officielle; conserver pour la provenance. |
| PDF v1.1 et v2.0 dans `uploads/` | Propositions reçues, historiques, non actives. |
| V0.1/V2/V3 de travail en Markdown/DOCX sous `ROADMAP/EM_MLOPS_DEPLOY_AUDIT_RECONSTRUCTION/` | Sources et sorties historiques; leurs versions par paire sont parfois proches, mais la V3 de travail ne correspond pas au PDF officiel v3.0. |
| `Blueprint/CAHIER_DES_CHARGES_EM_MLOPS_DEPLOY.docx` et DOCX pré-révision | Documents antérieurs à préserver; le pré-révision est sensiblement distinct du DOCX racine v1.1. |
| Rapports comparatifs, de révision et analyses stratégiques | Filiation et justification des choix; leur ancienneté ne rend pas ces pièces inutiles. |

Les ratios de similarité servent de signal lexical seulement. Le rapport principal fournit les mesures et interdit d’en déduire une équivalence sémantique ou une permission de supprimer.

## Frontières et inconnues à transmettre

- `RAW_CODE_ONLY` : aucun artefact R5 non-Markdown ne doit être ouvert, lu, hashé ou parsé. Les lignes correspondantes du CSV ne contiennent que chemin, extension et taille.
- `EM-AUTH`, `EM-Cloud Secure`, Cybermarché/EMShield et documents génériques sous `uploads/` ne sont pas des exigences MLOps; les conserver à part et ne pas les importer dans l’agent de développement.
- Le rapport du poste utilisateur (Windows 11/HP/i5 8e génération/24 Go/Python 3.11.9/VS Code/PowerShell) est rapporté, non vérifié indépendamment; le PC n’a pas été accédé ici.
- Aucun `.git`, remote, dépôt GitHub ou droit distant n’a été vérifié dans ce workspace; le connecteur GitHub était `unsupported`. Le futur agent doit constater ses propres accès et ne jamais revendiquer un accès sans preuve.
- Aucune pull request; aucune fusion ou action sur la branche principale sans permission. Une branche dédiée n’est envisageable qu’après instruction explicite et vérification des droits.
- Pour cette mission, l’utilisateur a choisi de conserver tous les fichiers; aucune suppression/destruction n’a eu lieu. Toute purge ultérieure nécessite une nouvelle instruction explicite et précisément bornée. Les actions produit restent non autorisées.

## Statut de sortie

Partie A (audit, consolidation, vérification et préparation de transfert) est remise. Partie B (développement) n’a pas commencé. La purge est clôturée par décision utilisateur « Conserver tout »; aucun document n’a été supprimé ou déplacé.
