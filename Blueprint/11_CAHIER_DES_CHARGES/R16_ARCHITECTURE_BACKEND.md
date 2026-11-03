# R16 — Architecture backend candidate (recommandation logique, non sélectionnée)

**Version :** 1.1 · **Date :** 28 octobre 2026  
**Statut :** modèle conceptuel avec pattern recommandé `RECOMMENDED / CONDITIONAL`; aucune architecture finale/ADR.  
**Base :** R12 BPL-108, R15-REQ-007–017, 020, 022, 025; DEC-057/SRC-207 et SRC-217/DEC-058.  
**Exclusions :** code, stack/version, provider, dépôt, runtime, store, IdP, cluster, endpoint, environnement ou service réel.

> Le schéma expose une topologie de travail recommandée pour un MVP étroit, mais reste logique et non approuvée. Les boîtes ne sont pas des composants présents ou sélectionnés; les liens sont des flux abstraits, non des connexions autorisées. Une architecture finale exige besoin, limites, owners, ressources et décisions internes.

## 1. Questions d’architecture ouvertes

| Sujet | État | Porte d’entrée |
|---|---|---|
| Utilisateurs, frontière et modèle d’organisation | `UNKNOWN`; aucune audience ni multi-tenant confirmé. | Q-005, Q-008, Q-059. |
| Exécution de travail | Recommandation : un runner local isolé pour une tâche batch; aucun runner/ressource réellement connu. | R5/R6, R15-REQ-005/007/008/016, Q-031–033/Q-047. |
| Identité/permissions | Aucun IdP, principal, rôle ou service account établi. | R15-REQ-009/012, Q-054/Q-060. |
| Stockage/artefacts/données | Aucun store, région, classification, rétention ou droit d’accès choisi. | R15-REQ-003/007/017/020, Q-032/033/069/071. |
| Hébergement et budget | Pas de provider, workload, région, budget, compte, SLA ou coût complet. | R11; R15-REQ-022; Q-046–052. |
| Observabilité et réponse | Aucun signal, source, seuil, canal ou owner confirmé. | R8; R15-REQ-013/016; Q-042. |
| Réseau/ingress/egress | Cible et exposition inconnues; aucune route réelle autorisée. | R9; Q-001/Q-066/Q-068. |

## 2. Diagramme de contexte logique

```mermaid
flowchart LR
    A[Acteurs candidats<br/>non confirmés] -->|consultation / demande| UI[Surface de revue locale candidate<br/>non implémentée]
    UI --> CTRL[Noyau modulaire de contrôle<br/>pattern recommandé, non choisi]
    CTRL --> AUTH[Décision d’identité et d’autorisation<br/>mécanisme non choisi]
    AUTH --> CTRL
    CTRL --> META[Manifeste versionné<br/>format recommandé, emplacement non choisi]
    CTRL -->|uniquement après mandat distinct| WORKER[Un runner batch local isolé<br/>runtime/sandbox non choisis]
    WORKER --> ART[Référence d’artefact<br/>store non choisi]
    CTRL --> REVIEW[Revue humaine / décision<br/>autorité non confirmée]
    REVIEW --> INTENT[Intention batch non-production<br/>aucune action déclenchée]
    CTRL --> OBS[Statuts, audit, erreurs<br/>source/rétention inconnues]
    INTENT -. mandat et gate distincts .-> TARGET[Cible future éventuelle<br/>owner/ressources non confirmés]
```

**Explication.** Les acteurs ne sont pas des comptes établis. Le noyau modulaire, le manifeste et le runner isolé sont des recommandations de pattern, pas des composants actuels; aucune queue n’est requise par défaut. Si une interface persistante existe plus tard, l’identité doit être vérifiée à sa frontière. Le calcul reste séparé de la revue humaine. L’intention batch n’est reliée à une cible que par un gate futur, en pointillés. Les stores, runtime, identité, observabilité et cible ne sont ni sélectionnés ni actifs.

## 3. Composants logiques et responsabilités possibles

| Composant logique | Responsabilité candidate | Limites/décisions à trancher |
|---|---|---|
| Interface / consommateur | Présenter états, preuves et commandes proposées. | Pas d’UI ou de frontend; R13/R16 UX. |
| Frontière API | Valider l’enveloppe, corréler la demande, présenter des réponses sûres. | Transport, version, auth, sérialisation et limites inconnus. |
| Service d’identité/policy | Résoudre principal, scope, action, données et décision d’autorisation. | IdP et modèle d’accès inconnus; aucune permission attestée. |
| Couche domaine / contrôle | Valider transitions, références et gates; séparer run/revue/intention. | Recommandation noyau modulaire; frontière physique/runtime non décidés. |
| Coordination / ordonnanceur | Éventuellement orchestrer une tâche longue si nécessaire. | Pas de queue dans le MVP recommandé; retry, idempotence et concurrence restent à définir si un besoin existe. |
| Runner batch local isolé | Exécuter une tâche permise avec privilèges/réseau/ressources limités. | Pattern recommandé seulement; aucune machine, image, sandbox, runtime ou ressource confirmée. |
| Référentiel de métadonnées | Porter un manifeste lisible/versionné de références, états et décisions minimisés. | Format recommandé; emplacement/stockage, version control, chiffrement, backup, rétention et région inconnus. |
| Stockage d’artefacts | Référence des objets binaires autorisés et leurs métadonnées. | Aucun stockage choisi; hash ne vaut pas provenance ou sécurité. |
| Adaptateurs d’intégration | Isoler un futur contrat vers un outil exact (VCS, CI, tracker, secrets, monitoring ou serving). | Aucun système ou lien actif; les cinq comparateurs R10 ne sont pas une sélection. |
| Audit/observabilité | Distinguer événements métier, exécution, couverture, mesures et erreurs. | Sources, champs, accès, destination, rétention et owners inconnus. |
| Adaptateur batch/déploiement éventuel | Préparer une intention et, si futur mandat, exécuter sur une cible non-production autorisée. | Pas d’endpoint, cible, opérateur, DNS ou action autorisée; API de service hors MVP par défaut. |

## 4. Flux candidats

### 4.1 Préparation et évaluation

Une demande logique référence source/version, code, configuration, environnement, workload batch, mode et autorisation. La policy vérifie les préconditions; si une référence ou un droit manque, aucun runner ne démarre. Si et seulement si une phase future est autorisée, un processus runner isolé peut créer une tentative observée, traiter les références et relier l’état final à l’évaluation/artefact. Le manifeste est le format de preuve proposé; son emplacement et la lecture des sorties exigent une autorisation distincte.

### 4.2 Revue et décision

Le contrôle du domaine assemble un dossier/version immuable et les éléments de preuve. Un reviewer peut examiner et demander changement; un approver ne peut décider que si son identité et son mandat sont vérifiés. L’approbation de démonstration, si elle existe, n’autorise pas la production.

### 4.3 Intention et opération

L’intention décrit un candidat, une cible batch locale future, un owner, une durée, un plan d’arrêt et un retour possible. Elle n’appelle aucun déploiement. Tout adaptateur d’action future exige une nouvelle autorisation couvrant cible, versions, fenêtre, limites, opérateur et preuve; le chemin reste inactif. Une API d’inférence permanente n’est pas recommandée sans preuve d’un besoin synchrone.

## 5. Comparaison des topologies et recommandation documentaire

La comparaison complète des critères, poids et notes est dans [`R16_DECISIONS_ET_PORTES.md`](R16_DECISIONS_ET_PORTES.md). Le score applique `somme(note / 5 × poids)`, poids total 100 %, avec une échelle qualitative et un plafond de 2 pour les prérequis non vérifiés.

| Option conceptuelle | Score | Trade-off principal | Statut / déclencheur |
|---|---:|---|---|
| **A1 — noyau modulaire + un runner isolé local** | **89/100** | Moins de services à opérer; garde une frontière de privilèges pour le calcul. | `RECOMMENDED / CONDITIONAL` pour un workflow unique; ressources/owner/gates à vérifier. |
| A2 — services distribués + queue/workers | 67/100 | Séparation plus forte et évolutivité; davantage de comptes, réseau, cohérence et capacité ops. | Réexaminer seulement si concurrence, équipe ou frontière de confiance est confirmée. |
| A4 — plateforme construite sur mesure | 54/100 | Liberté de domaine; coût d’évolution et sécurité portés intégralement par l’équipe. | Pas recommandé pour le MVP; pas d’équipe/capacité confirmée. |
| A3 — service managé | 52/100 | Peut réduire l’administration interne; transfert, contrat, région, coût et dépendance fournisseur. | Pas de provider choisi; reconsidérer après R11 et autorisation de due diligence. |

Le pattern recommandé ne désigne pas un framework, une base, un store, un repo, une identité, un fournisseur, un endpoint ou un environnement. Aucune ADR n’est créée sans décision réelle. Les notes et conditions sont des recommandations R16, pas des décisions d’entreprise.

## 6. Frontières de confiance et menaces à considérer

1. **Acteur → interface/API :** falsification d’identité, contournement de scope, énumération d’objets, CSRF/abuse selon le transport futur.
2. **Entrées → contrôle :** référence malformée, URI externe, SSRF, chemin dangereux, archive/fichier malveillant ou confusion de version.
3. **Contrôle → worker :** exécution de code ou de modèle non fiable, fuite de secrets, surcharge, sortie réseau ou isolation insuffisante.
4. **Worker → artefact/métadonnées :** écriture hors scope, altération, mauvais parentage, confusion de hash/provenance.
5. **Décision → intention/action :** rôle inadéquat, approbation d’une autre version, répétition après timeout, autorisation expirée.
6. **Télémétrie/audit :** journal manquant, sensible ou altéré; absence prise pour zéro/santé.
7. **Dépendances/intégrations :** package/endpoint malveillant, credentials trop larges, état tiers ambigu.

Ces scénarios découlent des risques R9 hypothétiques et des cas comparateurs R10, pas de findings sur un système EM. Aucun threat test, audit, scan ou contrôle interne n’a été réalisé. Toute analyse technique nécessite un mandat précis.

## 7. Sécurité, identité et secrets — critères de conception conditionnels

- refus par défaut et droits au niveau opération/scope/objet;
- identité humaine/service fiable, authentification et révocation à décider;
- secrets hors payloads, logs et images; mécanisme de gestion non choisi;
- séparer le plan de contrôle, le traitement potentiellement non fiable et l’approbation;
- allowlist de références et de flux, contrôle d’egress et restrictions de réseau à étudier après topologie;
- quota, limites de taille/temps/concurrence et isolation par tâche basés sur une capacité mesurée;
- audit minimal, horodatage/source, accès, rétention et intégrité explicités, sans surpromesse d’immutabilité;
- dépendances et images documentées par versions exactes avant analyse autorisée; R10 n’autorise pas de SBOM/scan.

## 8. Résilience, exploitation et données

Un futur design devra décider comportement de timeout/issue inconnue, idempotence, retry, annulation, interruption, reprise, santé, mise à jour, rollback et retrait. Toute promesse de disponibilité, latence, capacité, RTO/RPO ou astreinte nécessite un owner et un objectif mesurable. R8 et R11 restent ouverts.

La classification, le lieu, la rétention, les sauvegardes, le chiffrement, la suppression, le volume, la copie et les chemins d’export ne sont pas définis. Un store conceptuel ne justifie pas une collecte. Les preuves et logs doivent être minimisés et avoir des owners/politiques avant leur création.

## 9. Coûts et faisabilité

La recommandation locale réduit les engagements cloud et transferts dans le scénario de démonstration, mais ne prouve pas qu’un poste ou une capacité soit disponible ou gratuit. Les tarifs publics revalidés en SRC-213–216 sont des unités de référence illustratives, pas un profil de déploiement, un devis ou un TCO. Cloud Run Johannesburg et AWS EC2 Cape Town ne disposent pas d’un tarif régional concluant dans les pages consultées; backups et ressources associées restent non chiffrés. Aucun provider, domaine, support, réseau, compte ou région n’est choisi. La charge attendue, le GPU, les volumes et la capacité d’exploitation sont inconnus.

## 10. Décisions requises avant d’établir une architecture

- besoin, utilisateurs, périmètre et mode d’usage validés (Q-005, Q-008, Q-059);
- modèle de données/droits/mapping et owner (Q-004, Q-021, Q-067);
- identité, rôle, séparation et autorité (Q-054/Q-060/Q-072);
- charge, budget, région, service/support et opérations (Q-046–052);
- nature de l’exécution, réseau, cible et mandat (Q-001/Q-066/Q-068);
- politique de preuve, rétention, backups/RPO/RTO (Q-032/Q-033/Q-069/Q-071);
- stratégie d’accessibilité et utilisateurs (Q-061–064);
- contraintes de capacité, disponibilité, performance, continuité et owner.

**Conclusion :** A1 est la topologie recommandée pour la décision MVP, sous réserves; ce n’est ni une architecture approuvée, ni un ADR, ni un schéma de déploiement ou une autorisation d’action.