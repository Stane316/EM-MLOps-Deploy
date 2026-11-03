# Fiche de préparation et de suivi R6 — Tracking, artefacts, registre et provenance

**Mise à jour :** 28 octobre 2026  
**Statut :** recherches documentaires R6-A–F et revalidation MLflow/DVC réalisées (DEC-042/SRC-119–126); contrôle local non destructif taille/SHA-256 ensuite autorisé séparément pour le rapport R5 et le JSON paramètres, résultat `MATCH` (DEC-043/SRC-127–128). Aucun test d’outil, installation, adoption ou configuration; la migration documentaire locale vers `Blueprint/` est exécutée (DEC-041/SRC-118). Voir le [`R6_BILAN_REMISE_EN_ORDRE.md`](R6_BILAN_REMISE_EN_ORDRE.md), [`R6_BILAN_PHASE.md`](R6_BILAN_PHASE.md) et la comparaison revalidée. La phase R6 globale demeure `IN PROGRESS`.  
**Précision de séquencement :** à la livraison initiale de R6, R5-D/E n’était pas exécutée et le mapping sémantique était inconnu. Après acceptation du split et GO distinct DEC-040, le run R5-D/E a réussi côté assistant (SRC-117); l’utilisateur accepte désormais les chiffres uniquement pour documentation `RAW_CODE_ONLY` (SRC-129/DEC-044). Aucun run sur le PC utilisateur. R6-A–F a été autorisée **documentaire seulement** (DEC-034); le run R5 est une décision distincte.

## 1. Point de contrôle

R6 relie conceptuellement une source/version à du code et un environnement, un run/une évaluation, un artefact et une revue humaine. Les livrables de conception sont rédigés et listés ci-dessous ; ils ne sont pas une policy interne, une implémentation ou un constat d’architecture.

- **R5 :** audit R5-B du seul CSV UCI ; `result` reste codes bruts `-1`/`1`, mapping métier `UNKNOWN`. Après le GO distinct DEC-040, le run assistant-side R5-D/E a réussi (SRC-117); métriques acceptées pour documentation `RAW_CODE_ONLY` seulement (SRC-129/DEC-044).
- **Split :** group-split exact et conflits préservés. Preview assistant-side et preview PC rapporté seed12000 concordent; l’utilisateur a accepté le split le 28-10 (SRC-115/DEC-039), puis celui-ci a été validé et utilisé dans le run assistant-side. Aucun run sur le PC.
- **Run/modèle/évaluation :** baseline logistique L2 et majoritaire exécutées côté assistant; rapport/paramètres JSON sous `13_DATASETS_ET_RESULTATS/`. `result` reste inconnu sémantiquement; R5 n’est pas clôturée tant que les résultats ne sont pas revus.
- **R6 :** le travail documentaire est expressément autorisé malgré le blocage R5. L’autorisation ne couvre aucune exécution, installation, test, adoption d’outil ou inspection d’un système interne.

## 2. Portée exécutée et documents

| Lot | Livrable | Résultat / statut |
|---|---|---|
| **R6-A — dictionnaire et schéma** | [R6_SCHEMA_METADATA.md](../05_ML_TRACKING_ET_ARTEFACTS/R6_SCHEMA_METADATA.md) ; [R6_SCHEMA_METADATA.json](../05_ML_TRACKING_ET_ARTEFACTS/R6_SCHEMA_METADATA.json) | Contrat proposé pour source/version/hash, tâche/labels, code/commit, environnement, seed/split, preprocessing, évaluation, artefact, lineage, revue et rétention. Proposition non adoptée. JSON syntaxique à vérifier en QA standard library seulement. |
| **R6-B — manifeste/intégrité** | [R6_SPECIFICATION_MANIFESTE_INTEGRITE.md](../05_ML_TRACKING_ET_ARTEFACTS/R6_SPECIFICATION_MANIFESTE_INTEGRITE.md) ; [R6_MANIFESTE_PREUVE_RUN_R5.md](../05_ML_TRACKING_ET_ARTEFACTS/R6_MANIFESTE_PREUVE_RUN_R5.md) | Spécification documentaire; contrôle taille/SHA-256 du rapport R5 et des paramètres `MATCH` (DEC-043/SRC-128) seulement. Pas un manifeste opérationnel, un test d’outil ou une preuve de provenance/licence/permission/sûreté. |
| **R6-C — cycle de vie** | [R6_MODELE_ETATS_CYCLE_VIE.md](../05_ML_TRACKING_ET_ARTEFACTS/R6_MODELE_ETATS_CYCLE_VIE.md) | États/transitions candidates, distinction cycle/run/autorisation, décisions humaines. Aucun état réel ni transition activée. |
| **R6-D — options outils** | [R6_COMPARAISON_OUTILS_TRACKING.md](../05_ML_TRACKING_ET_ARTEFACTS/R6_COMPARAISON_OUTILS_TRACKING.md) | Sources officielles releases/licence/sécurité/CI/tests/formats revalidées le 28-10 (SRC-120–126); comparaison complète. DVC Studio/GTO registry et CI #18190 annotés avec limites/Q-040. Aucune option sélectionnée/testée. |
| **R6-E — workflow** | [R6_WORKFLOW_TRACKING_ARTEFACTS.md](../05_ML_TRACKING_ET_ARTEFACTS/R6_WORKFLOW_TRACKING_ARTEFACTS.md) | Étapes source → run → évaluation → artefact → revue ; arrêts/blockers explicites. Aucun run R6; le run R5 assistant-side existant est distinct et non enregistré dans un outil R6. |
| **R6-F — sécurité/exploitation** | [R6_SECURITE_EXPLOITATION.md](../07_CYBERSECURITE_ET_SUPPLY_CHAIN/R6_SECURITE_EXPLOITATION.md) | Contrôles candidats, source updates MLflow/DVC et preuves attendues pour accès, stockage, secrets, logs, formats, rétention, backup, révocation. Aucune preuve de contrôle interne. |
| **Bilan de phase** | [`R6_BILAN_PHASE.md`](R6_BILAN_PHASE.md) | Synthèse des livrables et limites ; à synchroniser avec la QA finale. |

## 3. Garde-fous permanents

- EM-AUTH et EM MLOps sont des périmètres distincts. Ne pas transférer automatiquement actifs, utilisateurs, propriétés, risques, exigences ou contrôles internes.
- Séparer **faits confirmés**, **principes transférables**, **hypothèses MLOps** et **inconnues internes** ; pages publiques ne prouvent pas les ressources ou contrôles de l’organisation.
- Séparer constat documentaire, recommandation et décision approuvée par l’utilisateur/directeur. Aucune recommandation R6 n’est une décision d’adoption.
- Conserver `UNKNOWN` lorsqu’une information manque, `NOT_RUN` pour une tâche non exécutée et `BLOCKED` pour une porte non satisfaite. Aucun score, ID de run, hash de modèle ou statut d’approbation imaginé.
- Pas d’exemple fictif de run sans autorisation explicite ; pas de données personnelles, chemins privés, secret, ligne brute ou valeur de run inventée.
- Les lots R6-A–F restent sans installation, test d’outil, exécution, accès dépôt privé, configuration de service ou déploiement. Le run R5 assistant-side sous DEC-040 est une exception distincte, limitée au CSV UCI exact et aux codes bruts; aucun transfert, installation ou accès PC.
- La permission initiale d’audit R5-B ne valait pas entraînement. Après split accepté, DEC-040 a autorisé le run assistant-side raw-code-only; il a réussi (SRC-117). L’exécution PC reste sous le contrôle de l’utilisateur; aucun accès distant, installation ou transfert. Les résultats bruts attendent sa revue.
- Aucun usage de source secondaire pour inférer le mapping de `result`; aucun artefact supplémentaire ne doit être consulté sans permission précise.
- SRC-130/DEC-045 autorise les spécifications documentaires R7; SRC-131/DEC-046 autorise la recherche publique read-only et la shortlist conditionnelle. La première shortlist publique R7 est produite et attend validation utilisateur; aucun composant n’est choisi et aucun prototype, test, endpoint, service ou déploiement EM MLOps n’a été exécuté. Toute démonstration réelle reste soumise à une autorisation distincte. `APPROVED_FOR_DEMO` ne vaut pas `APPROVED_FOR_PRODUCTION`.

## 4. Questions et portes non résolues

- `Q-021` : mapping du target toujours inconnu. Ne pas attribuer une signification à `-1`/`1` ; aucun nouveau document exact n’est disponible selon l’utilisateur.
- `Q-030` : R5 incomplète malgré le run assistant-side; R6 documentaire livrée; le passage à R6 n’emporte pas clôture de R5.
- `Q-038` : résolue uniquement pour l’acceptation documentaire des métriques `RAW_CODE_ONLY` (SRC-129/DEC-044); aucun sens métier ou approbation de modèle n’en découle.
- `Q-031` : rôles/autorité de création, revue, approbation, révocation et ownership de modèle à confirmer.
- `Q-032` : emplacement autorisé, IAM, backend/artifact store, chiffrement, backup et région à confirmer.
- `Q-033` : classification des métadonnées, logs, retention, suppression et règles d’audit à confirmer.

Aucun propriétaire, service de stockage, registry, IAM ou procédure d’approbation interne n’a été inspecté. Toute future implémentation ou test exige une autorisation nouvelle et spécifique.

## 5. Critères de fin de travail documentaire R6

1. Les six lots ont leur livrable documentaire référencé et ne prétendent pas être adoptés.
2. La comparaison couvre une baseline sans produit, MLflow, et une alternative justifiée (DVC), avec limites, sécurité et coûts d’opération à vérifier.
3. États distincts pour cycle de vie, exécution et autorisation ; décisions humaines traçables ; aucune promotion automatique.
4. Workflow spécifie les blocages R5 et les preuves liées ; aucun run R6 fictif ou artefact modèle inventé; le preview R5 est distingué du run assistant-side réel et de ses métriques raw-code-only (SRC-117).
5. Sécurité décrit les contrôles candidats sans prétendre qu’ils existent en interne.
6. Index, journal, registres et documents R5/R6 sont synchronisés ; QA des liens, tableaux, identifiants et syntax JSON réalisée sans installation.

## 6. Suite

La migration locale de l’arborescence est `PASS` comme opération documentaire indépendante; voir [`R6_BILAN_REMISE_EN_ORDRE.md`](R6_BILAN_REMISE_EN_ORDRE.md), `INDEX.md`, `STATUS.md` et le journal. La demande de reprise SRC-119/DEC-042 a autorisé et permis la revalidation publique restante des options MLflow/DVC; ces recherches documentaires sont consignées SRC-120–126. R6-A–F reste documentaire; aucun registre ou manifeste technique/opérationnel, outil ou test end-to-end n’est en place. La fiche R5 manuelle cite les empreintes préexistantes et consigne le contrôle local taille/SHA-256 `MATCH` limité au rapport et au JSON de paramètres; les autres artefacts R5 ne sont pas couverts. Q-039 est résolue pour la portée documentaire; Q-038 est résolue uniquement pour l’acceptation `RAW_CODE_ONLY` documentaire. Q-031–033 et les droits/provenance amont restent `BLOCKED/UNKNOWN` ou `REVIEW REQUIRED`; Q-040 conserve une diligence CI DVC avant une éventuelle sélection. L’utilisateur autorise une recommandation de test, mais aucun périmètre précis n’est fourni ni exécuté. Pour R5, `result` reste sémantiquement inconnu et `RAW_CODE_ONLY` obligatoire; previews concordants et split accepté (SRC-114/115, DEC-039); run assistant-side autorisé et réussi (DEC-040/SRC-117). Aucun run sur le PC. SRC-130/DEC-045 autorise les spécifications documentaires R7; SRC-131/DEC-046 autorise maintenant la recherche publique read-only/shortlist conditionnelle, consignée dans `R7_RECHERCHE_CANDIDATS_TECHNIQUES.md`. R7 est `IN PROGRESS`; la première shortlist publique est produite et attend validation utilisateur. Aucun composant n’est retenu et aucun prototype/test/déploiement n’a été exécuté.


## 7. État post-migration — snapshot antérieur à la reprise

> Cette section décrit le point d’arrêt immédiatement après la directive SRC-118/DEC-041 et avant l’instruction distincte SRC-119/DEC-042. Elle n’est pas l’état courant.

La directive maîtresse utilisateur du 28-10-2026 (SRC-118/DEC-041) autorise l’organisation documentaire locale sous `Blueprint/` et remplace l’ancien gate de migration. Le mapping et les preuves sont consignés dans `MANIFEST.md`, `CHANGELOG.md` et `R6_MATRICE_MIGRATION.csv`. La remise en ordre ne clôt pas R6. Le point d’arrêt sur la recherche restante a ensuite été levé uniquement pour les recherches et la documentation R6 par SRC-119/DEC-042; aucune autorisation R7 ou technique n’en découle.

## 8. Mise à jour de reprise documentaire — 28 octobre 2026

Les sources officielles de releases, licence, sécurité, CI/tests et formats MLflow/DVC ont été revalidées et inscrites SRC-120–126. La comparaison de DVC a été précisée pour le Model Registry DVC Studio/GTO et le run de CI #18190 (échec global, annotations de lint seulement; Q-040 ouverte). Aucun outil/candidat n’est sélectionné.

Le manifeste documentaire manuel R5 se trouve dans [`../05_ML_TRACKING_ET_ARTEFACTS/R6_MANIFESTE_PREUVE_RUN_R5.md`](../05_ML_TRACKING_ET_ARTEFACTS/R6_MANIFESTE_PREUVE_RUN_R5.md); le contrôle local taille/SHA-256 du rapport et du JSON paramètres a `MATCH` sous DEC-043/SRC-128, sans parsing ni chargement. Le chemin courant des JSON R5 est `13_DATASETS_ET_RESULTATS/`. Aucun rerun, installation, chargement/désérialisation, stockage distant, transfert, service ou activité R7 n’a eu lieu.

**État :** R6-D recherche documentaire complète; R6 global `IN PROGRESS`. R5 reste `RAW_CODE_ONLY`, `-1`/`1` opaques; Q-038 est résolue uniquement pour l’acceptation documentaire des chiffres bruts (SRC-129/DEC-044). Q-031–033 et droits/provenance amont restent `BLOCKED/REVIEW REQUIRED` ou inconnus. L’utilisateur autorise des recommandations de test, mais aucun système/environnement/périmètre précis n’est défini; aucun test opérationnel nouveau n’a eu lieu. R7 : shortlist publique conditionnelle produite sous DEC-046, validation utilisateur en attente; tests/prototype/déploiement `NOT STARTED`.

## 9. Recommandation de clôture R6 — à cadrer, non exécutée

Pour viser un `PASS` aux critères actuels sans requalifier la phase :

1. **Q-038 :** close uniquement la revue documentaire des métriques brutes (`RAW_CODE_ONLY`), désormais enregistrée SRC-129/DEC-044. Ne pas en déduire un mapping, une performance phishing/légitime ou une approbation du modèle.
2. **Gouvernance et droits :** obtenir une réponse vérifiable des autorités compétentes pour Q-031 (owners/approbateurs), Q-032 (emplacement, IAM, sauvegardes/région), Q-033 (classification, logs/rétention), ainsi qu’une revue distincte des droits/provenance amont. Jusqu’alors, garder ces portes `BLOCKED/UNKNOWN` ou `REVIEW REQUIRED`.
3. **Cible de preuve :** faire désigner par ces autorités un outil ou un processus local déjà approuvé, un environnement et un owner. Aucun système interne n’est connu à ce jour; ne pas choisir, installer ou connecter MLflow/DVC par supposition.
4. **Test à spécifier avant toute exécution :** fournir une fiche d’autorisation bornée qui nomme la source/version, le code/environnement, le run, l’artefact réel, les opérations permises/interdites, les preuves et le succès attendu. Le dossier actuel contient un rapport et des paramètres numériques, mais aucun modèle sérialisé ni record de registry; ne pas présenter le JSON de paramètres comme modèle déployable.
5. **Protection du scope :** le contrôle antérieur reste limité aux deux JSON nommés (DEC-043/SRC-127–128). Ne pas le répéter ou l’étendre aux autres artefacts R5; aucun parsing JSON, chargement de modèle, installation, accès distant ou transfert. La préparation documentaire R7 relève séparément de DEC-045; aucune action technique R7 n’est permise par cette phase.

**Décision pratique :** aucun nouveau test ne peut être exécuté utilement tant que l’outil/environnement/artefact et les réponses réservées ne sont pas désignés. Après réception de ces éléments, soumettre le protocole exact avant l’action; ensuite seulement réconcilier chaque critère et reconsidérer le statut. R6 reste `IN PROGRESS` pour l’instant.
