# R9 — Modèle de menace et hypothèses de périmètre

**Mis à jour :** 28 octobre 2026  
**Statut :** `IN PROGRESS — DOCUMENTATION ONLY / REVIEW REQUIRED`  
**Autorisation :** DEC-048 / SRC-148 — recherche publique officielle et rédaction uniquement.  
**Portée :** analyse documentaire d’un système ML/MLOps futur et hypothétique; aucun système, composant, propriétaire, cible ou contrôle opérationnel n’est confirmé.

> **Conclusion de portée.** Ce document est un modèle de menace préliminaire à valider, pas un audit de l’organisation, un diagramme de l’architecture réelle, une déclaration de vulnérabilité ou une attestation de contrôle. Les frontières, flux, acteurs et scénarios ci-dessous sont des hypothèses conditionnelles. Les inconnues héritées de R8 restent `UNKNOWN/RESERVED`; l’autorisation documentaire R9 ne clôt pas R8 et ne permet aucun test, scan, accès à une cible, examen interne, implémentation ou déploiement.

## 1. But, périmètre et règles de preuve

L’objectif est d’identifier, de façon traçable, les actifs à protéger, les acteurs possibles, les frontières de confiance, les abus plausibles, les conséquences conditionnelles, les contrôles candidats, les preuves qui seraient nécessaires et les risques résiduels. Le modèle vise seulement le cycle de vie possible d’un système d’apprentissage automatique supervisé et de son exploitation éventuelle. Il ne présume pas d’un service web, d’une API, d’un registre, d’une infrastructure cloud, d’un orchestrateur, d’un LLM, d’un agent ou d’un fournisseur.

La recherche R9 a porté sur des sources publiques officielles NIST, OWASP et MITRE, ainsi que sur les documents Blueprint déjà disponibles. Aucune donnée, aucun log, dépôt privé, poste utilisateur, réseau, endpoint, compte, service ou système interne n’a été consulté. Aucun test, scan, exercice adversarial, prototype ou chargement d’artefact n’a été effectué.

Les étiquettes de preuve s’appliquent dans tout le dossier :

- **FAIT PROJET** : fait déjà confirmé dans le cadre du projet ou décision utilisateur citée.
- **HYPOTHÈSE DE MODÈLE** : composant, flux ou frontière possible, à confirmer avant tout usage réel.
- **SCÉNARIO HYPOTHÉTIQUE** : événement de menace plausible si ses préconditions se réalisent; ne signifie pas qu’il s’est produit.
- **INCONNU / RÉSERVÉ** : information interne non communiquée ou décision qui appartient au propriétaire habilité.
- **CONTRÔLE CANDIDAT** : exigence proposée, jamais preuve de mise en œuvre.

### Faits de projet retenus et limites

| Réf. | Fait confirmé | Limite à conserver |
|---|---|---|
| F-01 | L’utilisateur a explicitement autorisé R9 pour la recherche documentaire et la rédaction seulement (DEC-048 / SRC-148). | Cette autorisation ne lève aucun gate opérationnel ni n’autorise test, scan, accès cible/interne, implémentation ou déploiement. |
| F-02 | R8 a produit des documents de conception et un registre de signaux; R8 reste `IN PROGRESS / REVIEW REQUIRED`. | Les signaux ne sont pas mesurés; owners, canaux, seuils, capacité, rétention et validation restent ouverts sous Q-042. La simulation synthétique demeure `NOT RUN`. |
| F-03 | R7 a produit une comparaison et une shortlist conditionnelle; aucun composant n’est retenu. | Les options mentionnées dans des recherches précédentes ne sont ni sélectionnées ni installées. Aucun endpoint ou environnement EM MLOps n’est établi. |
| F-04 | R5 reste `RAW_CODE_ONLY`; la sémantique des codes `result=-1/1` demeure inconnue. | Ce document n’inspecte, ne re-hashe et ne requalifie aucun artefact R5. Il ne transforme pas ces codes en classes métier. |
| F-05 | R6 a documenté des contrôles candidats et des limites de preuve. | Aucun registre, système d’identité, stockage, processus ou contrôle interne n’a été vérifié par cette phase. |

L’usage prévu du futur modèle, la criticité métier, les classes de données, les droits de traitement, la juridiction applicable, l’exposition réseau, les propriétaires, la tolérance au risque et l’autorité d’acceptation sont **INCONNUS**. Q-043 les enregistre comme décisions à obtenir, sans les combler par inférence.

## 2. Système hypothétique et frontière de l’analyse

Le schéma suivant est une **décomposition conceptuelle** à confirmer. Il ne décrit pas des composants existants et ne fixe aucune technologie :

```text
      Source(s) de données / labels / droits : INCONNU(S)
                              |
                              v
               [Import et zone de préparation]
                              |
                              v
 [Code + dépendances] -> [Entraînement / évaluation]
                              |
                              v
              [Artefacts / versions / registre]
                              |
                     revue / promotion humaine
                              v
 [Environnement d’inférence / API éventuelle] -> [Consommateur éventuel]

 Plan de contrôle transversal (hypothétique) : identités, secrets, changements,
 approbations et responsabilités — tous à définir.

 Télémétrie/audit (hypothétiques, minimisés) <- import, build, artefacts,
 service éventuel; destination, accès et conservation — INCONNUS.

 Dépendances externes possibles : dépôt de paquets, images, fournisseur de
 stockage/hébergement, données ou modèle tiers — aucun fournisseur sélectionné.
```

**Frontière d’évaluation R9 :** uniquement les menaces documentaires associées aux actifs et flux hypothétiques ci-dessus. Les postes personnels, réseaux et systèmes de l’entreprise, environnements de production, comptes fournisseurs et toute cible réelle sont hors de portée. Le modèle ne propose pas de sondage de ces éléments.

### Actifs à confirmer

| ID | Actif candidat | Propriétés à protéger | État de connaissance |
|---|---|---|---|
| A-01 | Données d’entraînement, validation, test, labels et métadonnées de provenance | Confidentialité, intégrité, disponibilité, droits et sens | Existence d’un dataset de projet connu; classification, droits, copie et usages futurs non établis. Labels `result` opaques. |
| A-02 | Code, transformations, configuration, dépendances et recettes de build | Intégrité, authenticité, reproductibilité, confidentialité des secrets | Aucun dépôt/build futur retenu ou vérifié dans R9. |
| A-03 | Modèle, poids, fichiers sérialisés, métriques et rapports d’évaluation | Intégrité, provenance, confidentialité, version correcte | Aucun artefact de modèle prêt à servir ou format de chargement établi. |
| A-04 | Registre, stockage d’artefacts, approbations et alias de version | Contrôle d’accès, historique, intégrité, séparation des environnements | Candidat conceptuel; aucun service/registre confirmé. |
| A-05 | Identités humaines/de service, secrets, clés de signature et tokens | Confidentialité, authenticité, moindre privilège, révocation | Aucun fournisseur IAM, compte ou secret examiné. Aucun secret collecté. |
| A-06 | Entrées, sorties, décisions aval et disponibilité d’un service éventuel | Authentification, intégrité, disponibilité, limites d’usage et recours | Aucun endpoint, consommateur ni effet métier établi. |
| A-07 | Journaux d’accès, événements, alertes et preuves d’incident | Intégrité, minimisation, disponibilité, confidentialité et attribution | R8 est documentaire; aucune télémétrie ni destination interne vérifiée. |
| A-08 | Copies temporaires, caches, sauvegardes et état de restauration | Confidentialité, intégrité, disponibilité, suppression contrôlée | Emplacements, propriétaire, rétention, sauvegarde et restauration inconnus. |
| A-09 | Paramètres de risque, décisions d’usage, propriétaires et approbations | Autorité, traçabilité, exactitude et contestabilité | Tolérance au risque et autorité d’acceptation non attribuées. |

### Acteurs hypothétiques

Les termes ci-dessous décrivent des archétypes de menace ou des fonctions de conception, pas des personnes ou rôles réels confirmés :

- **X-01 — utilisateur externe ou abusif**, uniquement si un service ou une interface devient accessible depuis un réseau concerné;
- **X-02 — détenteur d’un compte compromis**, si une identité ou un secret est ensuite configuré;
- **X-03 — développeur/opérateur malveillant ou compromis**, si ces fonctions et accès existent;
- **X-04 — administrateur privilégié**, rôle de scénario, non attribué;
- **X-05 — fournisseur ou mainteneur de dépendance compromis**, si une dépendance est retenue;
- **X-06 — source ou contributeur de données non fiable**, si des données externes ou contributives sont acceptées;
- **X-07 — requérant cherchant à sonder ou extraire un modèle**, uniquement si une interface d’inférence existe;
- **X-08 — automatisation/build identity compromise**, uniquement si une chaîne CI/CD est retenue.

La présence, la capacité, les motivations, les accès, les mesures de sécurité et la probabilité d’un acteur ne sont pas évalués faute de contexte interne.

### Frontières de confiance candidates

| ID | Passage hypothétique | Questions de validation avant conception/exécution |
|---|---|---|
| TB-01 | Source de données → import/préparation | Source autorisée? Provenance, droits, schéma, label mapping, contrôle d’intégrité et classification? |
| TB-02 | Espace de développement/build → entraînement/évaluation | Identités, dépendances, données accessibles, isolation, secrets et réseau permis? |
| TB-03 | Entraînement → stockage/registre d’artefacts | Provenance liée au code/données, intégrité, approbation, ACL, immutabilité et formats? |
| TB-04 | Registre/revue → déploiement ou inférence | Qui peut promouvoir? Quelle version est servie? Environnements, rollback et exposition? |
| TB-05 | Client → endpoint éventuel | Endpoint public/privé? Authentification, autorisation, limites, validation et conséquences de sortie? |
| TB-06 | Composant → logs/monitoring | Champs collectés, secrets/PII, accès, intégrité, états de données manquantes et durée? |
| TB-07 | Système → fournisseur tiers / sauvegarde | Modèle de responsabilité, région, identité, contrat/droits, copies, restauration et sortie? |

Aucune frontière n’est déclarée « sécurisée », « segmentée » ou « observée ». Les valeurs manquantes ne sont pas interprétées comme absence de menace ou comme contrôle défaillant constaté.

## 3. Méthode de menace et priorité provisoire

Le cadrage reprend les questions structurantes OWASP — système, échecs possibles, réponses et validation — puis adapte les prompts STRIDE aux actifs, flux et frontières effectivement confirmés ultérieurement (SRC-153). NIST CSF 2.0, AI RMF 1.0, OWASP Secure AI/ML Model Ops et MITRE ATLAS servent de références de couverture, pas de listes de conformité ni de preuve de menace locale (SRC-149–155). MITRE ATT&CK v20 peut compléter l’analyse générale d’un environnement informatique seulement si un tel environnement est retenu (SRC-156).

Faute de système cible, d’historique d’incident, d’exposition, de criticité, de vraisemblance et de critères métier, **aucun score de risque numérique, probabilité ou sévérité absolue n’est attribué**. Les étiquettes de priorité suivantes sont un ordre de travail documentaire :

- **P0 — gate de connaissance :** établir usage, frontières réelles, données, exposition, propriétaires et autorité de risque avant de prétendre à un modèle approuvé;
- **P1 — prérequis avant toute importation de données ou tout service réel, si applicable :** identité/autorisation, provenance, intégrité, chaîne d’approvisionnement, chargement sûr et exposition réseau;
- **P2 — conditionnel au système retenu :** extraction, adversarialité, disponibilité, restauration et effets aval, à confirmer selon l’exposition et la conséquence.

P1/P2 ne sont ni un niveau de risque accepté ni un jugement sur l’organisation. Toutes les lignes ci-après restent `HYPOTHÉTIQUE / NON ÉVALUÉ`; les réponses proposées sont dans [`R9_CONTROLES_SECURITE_CANDIDATS.md`](R9_CONTROLES_SECURITE_CANDIDATS.md) et la traçabilité dans [`R9_MATRICE_MENACES_CONTROLES.md`](R9_MATRICE_MENACES_CONTROLES.md).

## 4. Scénarios de menace préliminaires

| ID | Scénario hypothétique — que pourrait-il arriver? | Actifs / frontières | Prompt STRIDE | Précondition / conséquence conditionnelle | Priorité de travail |
|---|---|---|---|---|---|
| TM-01 | Données, annotations, labels ou provenance sont altérés avant/après entraînement; le modèle apprend un comportement non voulu. | A-01/A-03; TB-01/TB-02/TB-03 | Tampering | Une source ou un rôle peut modifier les données/labels sans provenance ou revue suffisante. La qualité, l’intégrité ou le sens des sorties pourrait être compromis. ATLAS AML.T0020 fournit un motif général, pas un constat sur ce dataset. | P1 |
| TM-02 | Accès non autorisé à des données, labels, métadonnées ou journaux stockés, puis divulgation ou export. | A-01/A-07/A-08; TB-01/TB-06/TB-07 | Information Disclosure / Elevation | Données ou logs classifiés/sensibles et accessibles au-delà du besoin; classification et contrôle d’accès inconnus. | P1 |
| TM-03 | Secret, jeton ou session est compromis et sert à usurper un utilisateur ou un service. | A-05 et autres actifs accessibles; TB-02–TB-07 | Spoofing / Elevation | Identités/credentials existent et leurs portées, stockage, durée ou révocation sont inadéquats. Aucun secret ni IAM n’a été examiné. | P1 |
| TM-04 | Paquet, image, modèle ou dataset tiers malveillant/altéré est introduit dans la chaîne de fourniture. | A-01–A-04/A-08; TB-01–TB-03/TB-07 | Tampering / Elevation | Une dépendance ou source externe est adoptée sans provenance, intégrité, revue ou gestion de version. ATLAS AML.T0010 décrit des surfaces AI-supply-chain génériques. | P1 |
| TM-05 | Chargement d’un fichier modèle ou paquet non fiable déclenche du code ou modifie l’environnement d’exécution. | A-02/A-03; TB-02/TB-03 | Tampering / Elevation | Un format/loader dangereux est retenu et l’artefact n’est pas isolé/validé. Aucun fichier modèle n’est chargé en R9. | P1 si un chargement sérialisé est retenu |
| TM-06 | Un pipeline de build ou son identité est compromis; des artefacts ou configurations non approuvés sont produits/poussés. | A-02–A-05; TB-02/TB-03/TB-04 | Tampering / Spoofing | Une chaîne de build/CI existe, a des privilèges ou secrets, et peut écrire vers un registre ou un environnement. Aucun CI n’est confirmé. | P1 avant adoption d’un pipeline |
| TM-07 | Une interface d’inférence ou un service est exposé ou mal configuré; un acteur non autorisé l’utilise. | A-05/A-06; TB-04/TB-05 | Spoofing / Elevation | Un endpoint existe ou devient réseau-accessible sans protection appropriée. ATLAS AML.T0040 et AML.T0132 sont des références conditionnelles; aucun service n’est confirmé. | P1 avant toute exposition |
| TM-08 | Des requêtes répétées ou des sorties détaillées permettent d’inférer des propriétés du modèle ou de données d’entraînement. | A-01/A-03/A-06; TB-03/TB-05 | Information Disclosure | API accessible et modèle/données dont la confidentialité ou la valeur est établie. Membership inference/extraction n’est pas présumée applicable. | P2 — si modèle/données sensibles et API |
| TM-09 | Des entrées conçues ou hors distribution provoquent une mauvaise classification ou déclenchent un traitement aval non prévu. | A-01/A-03/A-06; TB-05 | Tampering / Integrity | Modèle prédictif consommé dans un contexte où ses erreurs ont un effet; usage, seuils et effets métier inconnus. ATLAS AML.T0043 vise des modèles prédictifs; aucune évaluation adversariale n’a été faite. | P2 — selon usage et impact |
| TM-10 | Requêtes, jobs ou artefacts volumineux épuisent capacité, disponibilité ou budget d’un service/pipeline futur. | A-02/A-04/A-06/A-08; TB-02/TB-05/TB-07 | Denial of Service | Service/job accessible, ressources partagées ou quotas/limites non définis. Aucun budget, SLA ou dispositif 24/7 n’est confirmé. | P2 — si système exécutable |
| TM-11 | Une personne ou identité privilégiée modifie/promut une version ou approuve sa propre modification sans séparation adéquate. | A-03/A-04/A-05/A-09; TB-02–TB-04 | Elevation / Repudiation | Rôles, permissions ou approbations existent sans séparation/revue/trace vérifiable. Aucun owner n’est nommé. | P1 avant approbation/promotion réelle |
| TM-12 | Événement manquant, collecte en panne, alerte non attribuée ou log altéré est interprété comme état sain ou absence d’incident. | A-07/A-09; TB-06 | Repudiation / Information Disclosure | Un opérateur s’appuie sur la télémétrie sans connaître la couverture, l’intégrité, la fraîcheur et l’état `NO_DATA`/`STALE`. Lié à RSK-054; aucun signal R8 réel n’existe. | P1 avant dépendance à la surveillance |
| TM-13 | Sauvegarde, retour à une version antérieure ou retrait est indisponible, corrompu, non autorisé ou ne restaure pas le bon état. | A-03/A-04/A-08; TB-03/TB-04/TB-07 | Denial of Service / Tampering | Aucun owner, version de retour, rétention ou procédure restaurable n’est établi. | P2 — avant service réel |
| TM-14 | Sortie du modèle est interprétée comme une vérité métier ou provoque une décision sensible sans validation/recours humains. | A-01/A-03/A-06/A-09; TB-01/TB-05 | Integrity / Abuse case | Modèle connecté à une décision ou à une action à conséquence; usage et conséquence sont inconnus. Le mapping R5 `result` reste opaque. | P2 — si un usage aval est envisagé |

Aucun scénario n’indique qu’une attaque a eu lieu, qu’une faiblesse existe dans un système réel ou qu’un contrôle est absent. L’applicabilité de chacun doit être revue avec les propriétaires compétents après confirmation du périmètre.

## 5. Couverture par type de contrôle et risque résiduel

Les contrôles préventifs, détectifs et de récupération sont détaillés dans le document des contrôles candidats. La matrice relie chaque scénario aux exigences candidates et aux preuves attendues. Ici, les principaux risques résiduels sont :

1. **Frontière inconnue (P0)** — la portée réelle, l’usage, les flux, les actifs et les expositions n’étant pas établis, le modèle peut omettre des composants ou inclure des composants non pertinents.
2. **Sémantique / droits des données inconnus (P1)** — classification, droits, labels, rétention et effets d’une erreur ne sont pas acceptés par les propriétaires; aucune conclusion métier ne peut être tirée.
3. **Responsabilité et décision inconnues (P0/P1)** — personne habilitée à sélectionner, mettre en œuvre, vérifier ou accepter le risque résiduel n’a été nommée.
4. **Contrôles non vérifiés** — les exigences candidates ne réduisent pas le risque tant qu’elles ne sont pas attribuées, décidées, mises en œuvre et vérifiées avec une preuve appropriée.
5. **R8 opérationnel toujours ouvert** — Q-042, seuils, owners, canaux, capacité, labels et rétention restent `UNKNOWN/RESERVED`; l’autorisation R9 ne constitue pas une clôture de ces points.
6. **Scénarios catalogue non contextualisés** — une technique ATLAS/ATT&CK ou recommandation NIST/OWASP décrit un motif général; elle n’établit ni acteur, probabilité, gravité, contrôle ou conformité locale.

**Acceptation du risque :** aucun risque résiduel n’est accepté ici. L’autorité d’acceptation, la tolérance, les critères et la date de révision restent à attribuer sous Q-043.

## 6. Exclusions explicites et conditions de révision

- Aucun LLM, agent, prompt, outil d’agent, service cloud ou composant nommément cité dans les sources n’est réputé présent. Les recommandations LLM/agent de l’OWASP sont hors applicabilité tant qu’un tel composant n’est pas choisi et confirmé.
- Aucun test d’intrusion, scan, test d’API, exécution de code, inspection interne, chargement de modèle, simulation d’attaque, red-team ou test d’adversarialité n’est autorisé ou effectué en R9.
- Un tabletop documentaire n’a pas été organisé; il nécessiterait l’autorisation spécifique des participants, du sujet, du scénario et du périmètre. Il ne pourrait pas simuler un résultat technique réel.
- Toute modification du système, des données, de l’exposition, du modèle ou de l’usage requiert de réviser le modèle avec les owners. Toute opération technique demandera une autorisation distincte et circonscrite.

## 7. Critères de revue / prochaine décision

Pour valider ce modèle sans prétendre à une évaluation technique, le propriétaire/commanditaire devra au minimum confirmer :

1. le cas d’usage, les personnes concernées, les usages interdits et l’impact d’une erreur;
2. la frontière réelle, les environnements, composants retenus, flux de données, dépendances et exposition réseau;
3. la classification, provenance, droits, sens des labels, rétention et destination des données;
4. les propriétaires des actifs, responsables de contrôle, approbateurs et autorité d’acceptation du risque;
5. l’applicabilité, la priorité et le traitement prévu de chaque scénario, les contrôles retenus et preuves exigées;
6. les dépendances R8 et les questions ouvertes, sans réinterpréter `UNKNOWN/RESERVED` comme « validé ».

Après cette revue, un tabletop ne peut être mené que sous autorisation distincte des participants et du périmètre. Un test, scan, accès cible, examen interne ou toute implémentation exigerait toujours une autorisation technique spécifique. R9 n’est pas clôturée par la rédaction seule; R8 reste `IN PROGRESS / REVIEW REQUIRED`.

## 8. Sources officielles et limites d’usage

- NIST CSF 2.0, page officielle et publication CSWP 29 — six fonctions de gestion du risque; cadre transversal, pas une certification du projet (SRC-149).
- NIST AI RMF 1.0 — cadre volontaire; la page NIST signale que la version 1.0 est en révision. Utilisé comme structure de gestion des risques, non comme obligation locale (SRC-150).
- NIST SP 800-53 Rev. 5 / Release 5.2.0 — catalogue de contrôles flexible; familles utilisées comme crosswalk candidat, sans baseline ni attestation de conformité (SRC-151).
- NIST SP 800-218 SSDF v1.1 — pratiques de développement logiciel sécurisées, seulement si un cycle de développement/build est retenu (SRC-152).
- OWASP Threat Modeling Cheat Sheet — décomposition, flux/frontières, identification/classement, réponses et revue (SRC-153).
- OWASP Secure AI/ML Model Ops Cheat Sheet — motifs classiques ML et lifecycle; les thèmes propres aux LLM/agents ne sont pas attribués au projet (SRC-154).
- MITRE ATLAS v2026.09 et pages des techniques/mitigations prédictives — catalogue évolutif de motifs adverses; ce n’est pas une évaluation de vraisemblance locale ni un mandat de red team (SRC-155).
- MITRE ATT&CK Enterprise v20, version annoncée courante au 28-10-2026 — référence complémentaire pour les menaces IT générales si l’architecture future le justifie (SRC-156).
- NIST IR 8596 iprd — document de travail préliminaire consulté, non final; il n’est pas utilisé comme base normative ou preuve de conformité (SRC-157).

Les dates de consultation et les limites précises figurent au [`REGISTRE_SOURCES.md`](../02_RECHERCHE_ET_SOURCES/REGISTRE_SOURCES.md). Pour les exigences candidates, voir [`R9_CONTROLES_SECURITE_CANDIDATS.md`](R9_CONTROLES_SECURITE_CANDIDATS.md); pour la chaîne de traçabilité, voir [`R9_MATRICE_MENACES_CONTROLES.md`](R9_MATRICE_MENACES_CONTROLES.md).
