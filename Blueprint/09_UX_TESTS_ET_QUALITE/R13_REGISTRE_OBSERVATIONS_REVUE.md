# R13 — Registre d’observations et de revue UX

**État au :** 28 octobre 2026  
**Statut :** `PRÉPARÉ — AUCUNE REVUE UTILISATEUR EFFECTUÉE`.  
**Dépendance :** [spécification UX préliminaire R13](R13_SPECIFICATION_UX_PRELIMINAIRE.md).  
**Autorisation :** SRC-201 / DEC-054 permet la préparation documentaire; disponibilité, permission et consentement des participants ne sont pas établis.

## 1. État du registre

| Indicateur | État |
|---|---|
| Participants/utilisateurs confirmés | Aucun. |
| Rôles réels confirmés | Aucun; les capacités R12 restent candidates. |
| Permission de solliciter des utilisateurs | `UNKNOWN / NOT CONFIRMED`. |
| Consentement et procédure de notes/enregistrements | `NOT OBTAINED / NOT DEFINED`. |
| Sessions réalisées | **0 — aucune session n’a eu lieu.** |
| Observations de comportement | **Aucune.** |
| Résultats d’accessibilité observés sur une UI | **Aucun; aucun frontend n’existe dans R13.** |
| Validation des parcours critiques | `NOT REVIEWED / NOT APPROVED`. |

Le zéro de sessions ci-dessus est un compte administratif des sessions effectivement réalisées à la date du document; il ne constitue ni une mesure d’usage du produit ni une preuve de disponibilité d’utilisateurs. Aucune donnée personnelle, verbatim ou observation simulée n’est enregistrée.

## 2. Protocole minimal à approuver avant toute session future

Une session ne peut être planifiée que lorsque la personne autorisée, son rôle, sa disponibilité et la permission du commanditaire sont confirmés. Avant de commencer, documenter :

1. but précis (revue de contenu, parcours, clavier/technologie d’assistance ou autre); ce qui n’est pas testé;
2. tâche(s) et version exacte du document/wireframe; consigne neutre; critères de compréhension à observer sans suggérer la réponse;
3. rôle réel déclaré par le participant et statut de confirmation par un owner; pseudonyme ou code non identifiant;
4. information/consentement; type de notes autorisées; durée et suppression; aucun audio/vidéo sans autorisation séparée;
5. environnement/facilité d’accès et éventuelle technologie d’assistance; ne pas demander de diagnostic ni de données sensibles;
6. incidents ou inconfort; possibilité d’interrompre sans conséquence;
7. distinction nette entre prototype documentaire et service réel : aucun identifiant, endpoint, donnée, connexion ou action opérationnelle.

En l’absence d’une des conditions requises, inscrire `NOT RUN / BLOCKED` et ne pas solliciter de personne.

## 3. Table des revues et observations

Aucune ligne d’observation n’est encore créée. Ajouter une ligne seulement après une activité réellement réalisée et autorisée; ne pas compléter les champs par déduction.

| ID attribué après session | Date / version de support | Type de revue | Rôle déclaré / confirmation | Tâche | Observation factuelle non identifiante | Gravité / effet | Preuve autorisée | Décision / suivi | Permission/consentement / rétention | Statut |
|---|---|---|---|---|---|---|---|---|---|---|
| — | — | — | — | — | — | — | — | — | — | `TEMPLATE — NOT AN OBSERVATION` |

### Convention pour une observation réelle future

- Distinguer **fait observé**, **interprétation**, **hypothèse** et **décision** dans des champs séparés.
- Décrire la tâche et l’état visible, sans noter de nom, d’adresse, d’identifiant de compte ou de contenu personnel.
- Noter les erreurs de compréhension sur `SIMULÉ / RÉEL`, `BLOQUÉ`, `INCONNU`, `0 / AUCUNE DONNÉE`, `PROPOSÉ / APPROUVÉ` et sur les actions sensibles, si elles surviennent réellement.
- Ne qualifier aucune personne, capacité ou accessibilité à partir d’une seule session. La préférence d’un participant n’est pas une décision du commanditaire.
- Toute correction au wireframe conserve l’ancienne observation et la référence de version; aucune issue `PASS` n’est générée par une simple réaction positive.

## 4. Tâches de revue proposées — non exécutées

| ID de tâche | Consigne de revue à valider | Résultat observable recherché | État actuel |
|---|---|---|---|
| REV-T01 | Décrire si l’écran présente une simulation, un état réel mesuré ou une étape non exécutée. | La distinction est expliquée correctement sans s’appuyer sur une couleur. | `NOT RUN` — aucun participant. |
| REV-T02 | Indiquer ce que signifie une valeur `0` et ce qu’indique `AUCUNE DONNÉE/INCONNU`. | Zéro mesuré est distingué de l’absence d’observation. | `NOT RUN` — aucun participant. |
| REV-T03 | Repérer ce qui bloque une action et quelle est la prochaine étape sûre. | Le blocage et l’absence d’action réelle sont compris. | `NOT RUN` — aucun participant. |
| REV-T04 | Examiner le dossier d’une version et identifier preuve, limite et décision possible. | Le participant différencie évaluation, revue, approbation et production. | `NOT RUN` — aucun participant. |
| REV-T05 | Parcourir au clavier le wireframe/prototype si une UI autorisée existe plus tard. | Ordre de focus et annonces restent compréhensibles; blocages sont consignés. | `NOT RUN` — aucune UI; permission non établie. |

Ces tâches ne constituent ni un script d’entretien autorisé ni un protocole de recrutement. Toute revue requiert une instruction et un consentement adaptés à la situation.

## 5. Décision avant R14

Les parcours critiques sont actuellement **non approuvés**. Avant R14, il faut soit consigner une revue autorisée avec ses limites et décisions, soit consigner explicitement la non-approbation par l’autorité compétente. Le présent registre n’atteste pas l’une ou l’autre décision.
