# Cycle d’états du registre modèle — R6-C

**Statut :** modèle de gouvernance proposé ; aucune transition réelle, adoption ou approbation n’a été effectuée.  
**Règle centrale :** les états expriment une décision humaine et un périmètre d’usage, pas une propriété technique automatique.

## 1. Séparer trois axes

| Axe | Valeurs proposées | Ce que l’axe ne signifie pas |
|---|---|---|
| **État de cycle de vie** | `DRAFT`, `BLOCKED`, `READY_FOR_EVALUATION`, `EVALUATED`, `PENDING_REVIEW`, `APPROVED_FOR_DEMO`, `APPROVED_FOR_PRODUCTION`, `REJECTED`, `DEPRECATED`, `ARCHIVED` | N’indique pas que le code a tourné ou que l’artefact est sûr. |
| **État d’exécution** | `NOT_RUN`, `RUNNING`, `SUCCEEDED`, `FAILED`, `BLOCKED`, `SIMULATED` | `SUCCEEDED` ne veut pas dire approuvé ; `SIMULATED` n’est pas un résultat réel. |
| **État d’autorisation** | référence d’autorisation + portée + expiration/condition si applicable | Le statut du registre ne crée pas une permission sur machine, donnée, transfert ou usage. |

Un modèle ou un run inexistant ne doit pas recevoir d’ID de candidate/run « pour faire complet ». Le statut « pas créé » reste dans le suivi de phase, pas comme fausse inscription au registre.

## 2. Définitions proposées

| État | Signification minimale | Conditions d’entrée proposées | Interdictions / sortie |
|---|---|---|---|
| `DRAFT` | Brouillon de métadonnées candidat ; source ou dossier encore en construction. | Création explicite d’un enregistrement autorisé et identifiant unique. | Pas d’accès ou de transfert automatique ; pas de métriques sans preuve. |
| `BLOCKED` | Porte non satisfaite ou incertitude qui interdit de continuer. | Motif codifié, owner à contacter, preuve requise. | Ne peut pas être « promu » par délai, hash, score ou action de l’outil. |
| `READY_FOR_EVALUATION` | Le candidat respecte les préconditions de l’évaluation visée. | Source/version/permissions, target, split, code/environnement et run autorisés sont vérifiables. | Autorise uniquement l’étape d’évaluation explicitement approuvée, pas une promotion. |
| `EVALUATED` | Évaluation effectivement exécutée et dossier de preuve lié. | Run réel et autorisé, métriques réellement calculées, limites/supports consignés. | Pas d’approbation implicite ; score seul ne déclenche aucune transition. |
| `PENDING_REVIEW` | Dossier soumis à une revue humaine. | Évidence complète, réviseur/owner désigné, scope demandé explicite. | Aucun trafic/déploiement ni action automatique. |
| `APPROVED_FOR_DEMO` | Autorisation humaine limitée à une démonstration définie. | Décisionnaire compétent, date, usage/conditions, modèle/version/hash et restrictions enregistrés. | N’équivaut jamais à `APPROVED_FOR_PRODUCTION`; ne vaut pas autorisation de données supplémentaires ou de sécurité globale. |
| `APPROVED_FOR_PRODUCTION` | Décision future spécifique pour un déploiement de production. | Hors R6 : architecture, risques, contrôles, critères métier et validation formelle distincte (notamment R7/R10/R11 selon le plan). | Jamais dérivé automatiquement d’une approbation de démo, d’un statut de registry ou d’un test technique. |
| `REJECTED` | Candidat refusé pour le scope examiné. | Motif, réviseur, date et décision conservés. | Une version corrigée doit être un nouvel objet/version lié, pas un effacement silencieux du refus. |
| `DEPRECATED` | Version qui ne doit plus être utilisée pour de nouveaux usages. | Motif, remplacement éventuel, date et plan de retrait. | Retrait opérationnel reste à confirmer et tracer. |
| `ARCHIVED` | Entrée conservée à des fins de preuve/traçabilité, non active. | Retention et suppression vérifiables selon policy. | Terminal proposé ; réactivation = nouvelle version/entrée et revue nouvelle. |

## 3. Graphe de transition candidat

```text
DRAFT ──préconditions prouvées──> READY_FOR_EVALUATION ──run réel autorisé──> EVALUATED
  │                                  │                                      │
  ├──incertitude──> BLOCKED <────────┘                                      └──dossier complet──> PENDING_REVIEW
  └──refus────────> REJECTED                                                            │
                                                                                       ├──scope démo approuvé──> APPROVED_FOR_DEMO
                                                                                       ├──refus───────────────> REJECTED
                                                                                       └──porte manquante─────> BLOCKED
```

Depuis `APPROVED_FOR_DEMO`, la suite normale est maintien limité, `DEPRECATED` ou `ARCHIVED`. Une transition vers la production n’est **pas dessinée comme une transition automatique** : elle exigerait un processus ultérieur distinct, une décision explicite, une nouvelle revue et des preuves propres au contexte de production.

## 4. Garde-fous de transition

1. Chaque changement est un événement append-only : ancien état, nouvel état, acteur/role, date UTC, motif, portée, référence aux preuves et version exacte du modèle.
2. Séparer la personne qui crée le candidat de celle qui l’approuve, si les capacités internes le permettent ; les rôles réels sont inconnus (Q-031).
3. Toute transition bloque si les permissions sur les données, le code, la machine, les logs ou le service ne couvrent pas la tâche.
4. Une cible à mapping `UNKNOWN` reste bloquée pour des métriques sémantiques ou une approbation de détecteur « phishing/légitime ».
5. Un hash, une signature, un scan, une métrique, un alias (`champion`) ou un tag d’outil ne valent pas une décision humaine.
6. Une modification de données, code, configuration, dépendances, preprocessing, environnement ou modèle crée une nouvelle version liée à ses parents, et peut exiger une nouvelle évaluation/revue.
7. `SIMULATED` n’entre jamais dans `EVALUATED` comme résultat réel ; si une simulation est autorisée ultérieurement, étiqueter chaque rapport et exclure toute affirmation de run réel.

## 5. Compatibilité avec un outil

Le schéma de cycle de vie est indépendant des conventions d’un outil. MLflow expose versions, tags et aliases; DVC Studio/GTO peut représenter des versions et étapes par Git tags (SRC-121, SRC-124). Ces mécanismes peuvent référencer un état proposé mais ne remplacent pas une décision humaine, une preuve de rôle habilité ou un journal append-only gouverné. Ne pas traduire un stage/tag/alias en approbation organisationnelle sans policy documentée. Un manifeste simple peut formaliser ces transitions, mais ne fournit pas par lui-même IAM, append-only, séparation des rôles ou audit inviolable.

## 6. État actuel du projet

- **Aucun candidat ou run n’est inscrit au registre de cycle de vie R6.** Le run R5 assistant-side est une preuve distincte et ne vaut ni versionnement ni transition de modèle dans un outil.
- Mapping sémantique de `result` inconnu ; `RAW_CODE_ONLY` autorisé. Previews assistant-side et PC rapporté seed12000 concordent; split accepté (SRC-115/DEC-039). Après GO DEC-040, le run assistant-side R5-D/E a réussi (SRC-117); l’utilisateur accepte les chiffres rapportés uniquement pour documentation raw-code-only (SRC-129/DEC-044). Aucun run sur le PC de l’utilisateur. L’essai PC antérieur a été bloqué par le chemin JSON invalide. R5 reste incomplète pour ses autres gates de droits/provenance et mapping.
- L’utilisateur a explicitement autorisé le travail documentaire R6-A–F (DEC-034), puis la recherche publique et la mise à jour documentaire résiduelles (DEC-042/SRC-119), sans test d’outil, installation, accès interne ou déploiement. Le run R5 assistant-side a été autorisé séparément par DEC-040; il n’active pas le cycle R6 ni ne permet une promotion.
- Une fiche documentaire manuelle de références/hashes R5 existe sous `R6_MANIFESTE_PREUVE_RUN_R5.md`; elle ne crée pas de `run_id`, `model_id` ou statut de registre, et ne vaut pas un manifeste opérationnel ou un nouveau test d’intégrité.
- Aucun rôle réel d’approbation démo/production n’est confirmé. Q-031 à Q-033 restent ouvertes.

**État R6-C :** cycle proposé et documenté, pas activé. Voir [R6_WORKFLOW_TRACKING_ARTEFACTS.md](R6_WORKFLOW_TRACKING_ARTEFACTS.md) et [R6_SECURITE_EXPLOITATION.md](../07_CYBERSECURITE_ET_SUPPLY_CHAIN/R6_SECURITE_EXPLOITATION.md).
