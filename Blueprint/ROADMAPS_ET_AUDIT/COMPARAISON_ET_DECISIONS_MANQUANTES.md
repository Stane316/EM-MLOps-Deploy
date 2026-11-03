# Comparaison des périmètres, décisions manquantes et limites

**Date :** 28 octobre 2026  
**Statut :** synthèse documentaire à valider; aucune sélection de solution, approbation ou autorisation d’implémentation n’en découle.

> Les projets EM-AUTH et EM MLOps Deploy sont distincts. Cette comparaison ne transpose pas les utilisateurs, besoins, fonctionnalités, risques, données, exigences, architecture, fournisseurs, marchés ou budgets de l’un à l’autre.

## 1. Comparaison des deux feuilles de route

| Dimension | EM MLOps Deploy | EM-AUTH |
|---|---|---|
| **Maturité documentaire** | Dossier plus étoffé, R0–R16; les spécifications R16 existent et R15 comporte 25 exigences candidates. | Une analyse préparatoire pré-R3 archivée; pas de brief/PRD actuel ni de spécification complète retrouvée. |
| **Niveau de préparation** | `PRÊT SOUS RÉSERVE` documentaire seulement; l’approbation du directeur et les décisions produit/architecture manquent. | `BLOCKED / découverte`; aucune définition de produit suffisamment actuelle pour une roadmap d’implémentation. |
| **Valeur et périmètre** | Une tranche verticale local-first d’un scope/tâche/candidat, CLI/rapport, runner isolé et revue humaine est recommandée R16; non adoptée. | Problème, utilisateurs, valeur, parcours, fonctionnalités et exclusions `UNKNOWN`; à établir avec un brief et un sponsor. |
| **Décisions/approbations** | R15 reste candidat; avis R16 analytiques, non empiriques; aucun GO ou test produit autorisé/documenté. | Aucune approbation de produit ou d’architecture; il faut d’abord décider si la découverte doit continuer. |
| **Architecture/stack** | Orientation candidate vers un noyau modulaire local, manifeste-first, un runner et batch; aucune stack exacte ou ADR n’est adopté. | Architecture, langage, interfaces, stockage, identité, système et dépendances `UNKNOWN`; options impossibles à comparer avant le besoin. |
| **Données** | C1/UCI reste conditionnel à l’autorisation d’un nouvel usage; C0 est un repli de fixtures seulement. R5 reste `RAW_CODE_ONLY`, `result=-1/1` opaque. | Données, sources, propriétaires, droits, finalité, volume et rétention `UNKNOWN`; R5/C1 n’est pas transféré. |
| **IA/modèle** | Baseline tabulaire CPU candidate uniquement après autorisations et protocole; aucune performance produit démontrée. | Aucun besoin IA ou modèle établi; l’option « sans IA » doit aussi être comparée si un besoin est confirmé. |
| **Utilisateurs et opérateurs** | Rôles, reviewers, owners, opérateur, approbateur et signataire restent à désigner. | Utilisateurs, sponsor, owners, opérateur et signataire restent à identifier. |
| **Infrastructure** | Local-first non-production recommandé; machine reportée non vérifiée; aucun fournisseur/région/service sélectionné. | Machine, cible, hébergement, région, comptes et support `UNKNOWN`; aucune option n’est sélectionnée. |
| **Coûts** | R11/R16 contiennent des prix publics partiels, datés et illustratifs; ce ne sont ni devis, ni budget, ni TCO. Scénarios locaux prévus et sensibilité ACA illustrative. | Coût du futur produit indéterminable; découverte seule n’active aucun service. Prix à rechercher après le brief, la charge et les régions. |
| **Tests** | Aucun test produit R14 documenté comme exécuté. Chaque futur test doit être défini avant le code et permis séparément. | Pas de test produit défini/exécuté; le plan et les critères dériveront du brief validé et précéderont tout code. |
| **Première étape possible** | Décision formelle sur R16/R15, owners, machine, données et autorisations; aucune implémentation avant les gates. | Recevoir un brief actuel, identifier le sponsor et confirmer qu’il faut poursuivre la découverte. |
| **Estimation de travail** | Roadmap future conditionnelle : 102–156 h (17–26 jours de 6 h); environ 11–26 semaines à 6–10 h/semaine, attentes exclues. | Phase de découverte : 40–68 h (≈ 7–12 jours de 6 h); environ 4–12 semaines à 6–10 h/semaine, attentes exclues. |

### Interprétation des scores de R16

Les scores (MVP 77/100; topologie modulaire + runner isolé 89/100; manifeste-first 82/100; C1 76/C0 74; batch local 79; CLI + rapport 84, UI locale 66, UI web 58) sont des comparaisons analytiques du dossier MLOps. Ils ne sont ni tests utilisateur, mesures de performance, votes d’autorité ou décisions adoptées. Ils n’ont pas de portée sur EM-AUTH.

## 2. Décisions à prendre — registre de présentation, non encore approuvé

### A. Décisions concernant EM MLOps Deploy

| ID proposé | Décision demandée | Autorité / informations nécessaires | Si aucune décision |
|---|---|---|---|
| M-01 | Approuver, corriger, reporter ou refuser la recommandation R16 et répondre à Q-074/Q-075. | Directeur/owner compétent; version et portée exacte de la décision. | Aucun GO d’implémentation; R16 reste un avis conditionnel. |
| M-02 | Disposition explicite, une par une, des 25 exigences R15 : adoptée, modifiée, différée ou rejetée. | Autorité produit/métier; justification, priorité et critères d’acceptation. | Elles restent toutes candidates. |
| M-03 | Confirmer le bénéfice, les utilisateurs, l’opérateur, le reviewer, le signataire et les propriétaires des fonctions/data/security/IT. | Sponsor et responsables nommés; responsabilités et disponibilité. | Cas d’usage et exploitation restent indéterminés; pas de recette valide. |
| M-04 | Confirmer C1, C0 ou autre décision, finalité/nouvel usage, droits, mapping primaire et preuve acceptable; décider expressément si C1 est bloqué ou autorisé. | Data owner, sécurité/juridique si requis, autorité de données et utilisateur habilité; document de provenance/licence pertinent. | Aucun nouveau traitement C1; repli seulement vers C0 si autorisé et clairement simulé. |
| M-05 | Vérifier la machine/environnement, ressources, stockage, identité, isolation, contraintes réseau et cible de démonstration. | Inventaire par accès spécifiquement autorisé et revue IT/sécurité. | Aucun sizing confirmé; rester documentaire ou simulation approuvée. |
| M-06 | Adopter/refuser la stack minimale, les versions, le dépôt de preuves, le contrôle d’accès, la rétention et les dépendances. | Décision architecture + sécurité + exploitation; version/licence/prix revalidés. | Aucun framework/service ni ADR adopté. |
| M-07 | Décider budget, monnaie, seuil d’approbation et scénario local/cloud; aucun fournisseur/région n’est présélectionné. | Autorité financière/achat; charge, volume, durée, stockage, réseau et support. | Scénarios R11 restent illustration; aucun compte/essai/achat/service. |
| M-08 | Autoriser distinctement les futurs tests, entraînements, démos et accès cible; définir leur périmètre, opérateur, oracle et preuve. | Autorité habilitée et plan R14 approuvé. | Cas `NOT RUN/BLOCKED`; aucun test produit ni démonstration réelle. |
| M-09 | Décider si le cahier des charges DOCX existant doit être ajouté au manifeste comme référence. | Owner documentaire; décision de gouvernance séparée. | DOCX conservé tel quel et hors des 127 lignes BPL; aucune modification. |

### B. Décisions concernant EM-AUTH

| ID proposé | Décision demandée | Autorité / informations nécessaires | Si aucune décision |
|---|---|---|---|
| A-01 | Fournir/identifier un brief actuel et confirmer sponsor, owner et version. | Demandeur/sponsor. | La découverte reste `BLOCKED`; l’analyse pré-R3 reste une archive seulement. |
| A-02 | Confirmer problème, utilisateurs, valeur, processus, contexte et exclusions. | Sponsor et utilisateurs/participants autorisés. | Pas de PRD, de backlog ou de roadmap technique. |
| A-03 | Identifier quelles exigences, données et obligations existent réellement; attribuer propriétaires et sources. | Data owner, sécurité, juridique/conformité, IT selon le contexte. | Aucune hypothèse d’identité, de données sensibles, d’intégration ou de réglementation. |
| A-04 | Confirmer interfaces, systèmes intégrés, ressources matérielles et contraintes opérationnelles. | Owners techniques et opérateurs concernés. | Architecture/stack/hébergement restent `UNKNOWN`. |
| A-05 | Décider s’il existe un besoin d’IA, de type modèle, et comment évaluer une solution sans IA. | Product owner et parties compétentes, uniquement si le brief le justifie. | Aucune IA/donnée/modèle proposée. |
| A-06 | Confirmer disponibilité étudiant, calendrier, budget plafond, monnaie, coûts d’équipe et autorité d’achat. | Sponsor, étudiant, finance/achat. | Les charges de découverte restent des estimations; coût de réalisation `UNKNOWN`. |
| A-07 | Après la découverte, décider `GO / REWORK / NO-GO` et signer le brief, les tests, le budget et les propriétaires avant code. | Autorité de décision clairement nommée. | Aucun développement, compte, achat ou déploiement. |

## 3. Dépendances et portes communes

Les contrôles de méthode (préserver les sources, qualifier les inconnues, écrire les tests avant le code futur, définir propriétaires et recette, ne pas démarrer sans autorisation) peuvent être appliqués aux deux projets. Cela ne rend pas communs leurs exigences produit, menaces, données ou architectures.

Ordre suggéré :

1. recevoir les décisions propres à chaque projet, sans fusion de dossiers;
2. confirmer sponsor, besoin, scope, owners et ressources;
3. valider données, droits, finalités, risques, obligations et autorisations propres au produit concerné;
4. figer exigences et critères de recette;
5. comparer architecture, stack, capacité, hébergement et coûts depuis les exigences;
6. préparer le plan et les tests avant tout code;
7. obtenir un GO écrit et des mandats distincts pour développement, tests, données, accès et déploiement.

Un « oui » à une porte d’un projet ne vaut pas autorisation pour l’autre. Une approbation de la roadmap ne vaut pas consentement à un accès, à l’achat d’un service ou à une opération réelle.

## 4. Risques et limites de l’ensemble

1. **Base Git invérifiable :** aucun dépôt détecté; branche et état de travail inconnus. Aucun fichier n’a donc été supprimé, déplacé ou fusionné. Pas de commit/push/PR.
2. **Audit non destructif :** le snapshot initial comprend 129 fichiers; l’inventaire recense ces 129 chemins. Les présents nouveaux livrables sont hors de ce baseline. Il n’y a eu aucune suppression, aucun déplacement, aucune fusion et aucune modification du DOCX préexistant.
3. **Redondance limitée :** aucun doublon exact parmi les 114 Markdown. Ce résultat ne prouve pas l’absence de recouvrement sémantique ou de copie dans les formats non-Markdown; aucune purge n’est justifiée.
4. **Restriction R5 :** sept artefacts non-Markdown ont été identifiés par nom/extension seulement. Aucun n’a été ouvert, lu, haché ou parsé. `RAW_CODE_ONLY` reste actif; `result=-1/1` reste opaque.
5. **R15/R16 :** exigences R15 candidates; R16 recommandations analytiques, non empiriques et non approuvées. Pas de test produit R14 documenté comme exécuté; simulations et fixtures synthétiques ne prouvent pas la performance d’un modèle réel.
6. **Matériel et coûts :** les caractéristiques de poste antérieurement rapportées n’ont pas été vérifiées. Aucun tarif public n’est un devis/TCO; coût global, temps de travail et postes manquants demeurent `UNKNOWN`.
7. **Sources de prix MLOps :** registres officiels et URL consignés dans R11/R16, revalidation datée 28-10-2026; contradicteurs régionaux Google/AWS notés. La roadmap MLOps n’adopte aucun fournisseur. Aucune recherche de prix EM-AUTH n’a été menée faute de contexte de charge/région/architecture.
8. **EM-AUTH :** manque de brief actuel; tous les choix de produit/architecture/coûts doivent être revalidés à partir de sources propres à ce projet.
9. **Rendu documentaire :** aucun PDF/rendu paginé de ce nouveau paquet n’a été vérifié; le présent corpus est Markdown. L’ancien DOCX MLOps n’a pas été converti ou modifié.
10. **Accès et opérations :** aucune machine, ressource, compte, équipe, autorité ou service n’est présumé disponible. Pas d’accès interne, scan, transfert ou déploiement.

## 5. Livrables présentés

- [`AUDIT_DOCUMENTAIRE_ET_JOURNAL_PURGE.md`](AUDIT_DOCUMENTAIRE_ET_JOURNAL_PURGE.md) — méthode, inventaire exécutif, conservation, limites, journal des actions.
- [`INVENTAIRE_FICHIERS_BASELINE_2026-10-28.csv`](INVENTAIRE_FICHIERS_BASELINE_2026-10-28.csv) — inventaire à la ligne des 129 fichiers du baseline pré-création.
- [`ROADMAP_EM_MLOPS_DEPLOY.md`](ROADMAP_EM_MLOPS_DEPLOY.md) — architecture candidate, matériel, données/modèle, hébergement/coûts illustratifs et sprints conditionnels.
- [`ROADMAP_DECOUVERTE_EM_AUTH.md`](ROADMAP_DECOUVERTE_EM_AUTH.md) — feuille de découverte bloquée faute de brief actuel; aucun feature/stack/modèle supposé.
- [`COMPARAISON_ET_DECISIONS_MANQUANTES.md`](COMPARAISON_ET_DECISIONS_MANQUANTES.md) — présent document.

## 6. Étape suivante attendue

Aucune autre modification du workspace n’est en attente dans cette mission. Les décisions listées en section 2 et, en particulier, le brief EM-AUTH et l’autorisation/position du directeur pour R16 sont à présenter aux responsables. Jusqu’à réception d’une autorisation explicite, conserver ce paquet comme documentation de planification; ne pas modifier le cahier des charges existant, ne pas démarrer les sprints, ne pas rédiger de dossiers de sprint détaillés et ne pas supprimer d’élément.
