# Workflow documentaire run → évaluation → artefact → revue — R6-E

**Statut :** workflow candidat R6, non exécuté comme système ni adopté. Le run R5 assistant-side (DEC-040/SRC-117) est une exécution réelle distincte, documentée hors registre R6; aucun run ou artefact n’est simulé.  
**Dépendances :** `SCHEMA_METADONNEES_R6.md`, `MANIFESTE_INTEGRITE_R6.md`, `REGISTRE_ETATS_R6.md`, `SECURITE_EXPLOITATION_R6.md`.

## 1. Vue d’ensemble

```text
Demande + autorisations exactes
          ↓
Source/version + droits/confidentialité + manifeste
          ↓
Code/commit + environnement + configuration reproductible
          ↓
Porte « exécution » — sinon BLOCKED / NOT_RUN, sans run factice
          ↓
Run autorisé → journaux minimisés → évaluation liée au split/source
          ↓
Paquet de preuves + empreinte d’artefact + chaîne de parents
          ↓
Revue humaine → décision limitée au scope → archivage/révocation
```

## 2. Étapes, entrées et portes

| Étape | Entrée et action documentaire/technique future | Porte de sortie / preuve attendue | État actuel |
|---|---|---|---|
| 0. Cadrer l’usage | Décrire tâche, population, type de démonstration, utilisateurs et actions interdites. | Scope signé/validé par l’owner ; distinguer preuve, recommandation, hypothèse et inconnue. | R6 documente uniquement ; usage de production non autorisé. |
| 1. Autoriser la source | Référence exacte, version/représentation, provenance, licence déclarée, permission et traitements couverts. | DEC / autorisation qui porte précisément sur ce fichier et la finalité. | Seul CSV UCI exact autorisé pour le run assistant-side raw-code-only sous DEC-040; l’utilisateur avait aussi autorisé le script PC. Droits amont restent à examiner; l’assistant n’accède pas au PC. |
| 2. Verrouiller l’artefact | Enregistrer format, taille, SHA-256 et référence logique ; confirmer source/parents ; vérifier copie uniquement si autorisé. | Manifest cohérent ; droits et sécurité examinés séparément du hash. | Un hash CSV R5 est référencé dans les preuves antérieures; la fiche `R6_MANIFESTE_PREUVE_RUN_R5.md` est un index documentaire manuel, mais aucun manifeste R6 technique/opérationnel n’est créé. |
| 3. Vérifier le target | Décrire la colonne, codes observés et statut de mapping ; pas d’étiquette métier si elle n’est pas prouvée. | Source primaire correspondante ou décision explicite de codes bruts. | L’utilisateur n’a pas de document exact ; `result` `-1/1`, mapping `UNKNOWN`. Il autorise `RAW_CODE_ONLY` ; les métriques sémantiques restent bloquées (SRC-112/DEC-036). |
| 4. Verrouiller code/env | Commit/version de script, configuration, versions disponibles et commande déclarée. | Revue du code ; dépendances déjà disponibles ; aucune installation sans permission distincte. | Script v0.1.1 inchangé, hash rattaché au preview; exécuté en preview puis en run assistant-side. NumPy assistant 2.3.5; environnement Python 3.13.16. NumPy PC reste déclaré/non vérifié. |
| 5. Porte d’exécution | Respecter la permission, la machine, le fichier, les dépendances et les limites exactement convenus. | Previews assistant-side et PC rapporté seed12000 concordent; split accepté (SRC-115/DEC-039); GO assistant-side distinct DEC-040 donné; validation CSV/preview/script `PASS`; métriques raw-code-only. | Run assistant-side réussi (SRC-117); aucun run PC par l’assistant, aucune installation ou accès distant. NumPy PC non vérifié. |
| 6. Enregistrer le run | Après autorisation, créer un ID et enregistrer source/hash, commit, environment, seed, split, preprocessing et start/end/exit. | Champs observés/mesurés ; non-déterminisme, échecs et répétitions également tracés. | Rapport R5 assistant-side réel sous `13_DATASETS_ET_RESULTATS/R5_RESULTATS_RUN_ASSISTANT_20261028T001740Z.json`; aucun ID/registre de run R6 n’est activé. |
| 7. Évaluer | Lier métriques brutes et supports au split exact, avec limites sémantiques explicites. | Calcul réel, test isolé, mapping connu ou mode raw-code-only explicitement autorisé, revue humaine. | Run assistant-side raw-code-only exécuté (SRC-117); rapport, supports et métriques sous `13_DATASETS_ET_RESULTATS/`. Revue utilisateur encore requise; mapping sémantique inconnu; l’essai PC antérieur a été bloqué. |
| 8. Paqueter l’artefact | Joindre model artifact, format, size/hash, source de code/dépendances, parent records, licence/permission et instructions de chargement. | Manifest vérifié ; aucun secret/log brut ; risque du format/loader évalué avant chargement. | Paramètres de régression logistique conservés en JSON sous `13_DATASETS_ET_RESULTATS/R5_PARAMETRES_MODELE_ASSISTANT_20261028T001740Z.json`; une fiche documentaire manuelle de références existe sous `R6_MANIFESTE_PREUVE_RUN_R5.md`, mais aucun manifeste technique/opérationnel R6, registry, sérialisation exécutable ou chargement n’existe. |
| 9. Revue et décision | Soumettre le dossier à des rôles d’owner/ML/sécurité/métier, selon policy future. | Décision datée, motivée, scope, restrictions, expiration, révocation/rollback. | Rôles internes inconnus ; Q-031 ouverte ; aucun statut de registry attribué. |
| 10. Rétention / retrait | Exécuter politique de backup, rétention, suppression, archivage et retrait de l’usage. | Preuve de suppression/restore/retirement quand ces actions sont autorisées. | Politique interne et owner inconnus ; aucun test. |

## 3. Chemin d’échec/arrêt

- Toute source, permission, hash ou environnement incertain entraîne `BLOCKED`; ne pas combler un champ avec une valeur supposée.
- Si le mapping reste inconnu, conserver les codes bruts; ne jamais qualifier la confusion matrix/métrique de « phishing/légitime ». Le run R5 assistant-side a produit des métriques raw-code-only; le workflow R6 lui-même n’exécute rien et ne valide pas ces résultats.
- Un split impossible ou rendu non défendable par les groupes conflictuels entraîne arrêt et demande de décision, pas de déduplication ou résolution silencieuse (R5-C).
- Un run absent demeure `NOT_RUN`; un essai échoué est `FAILED`; une simulation future, si distinctement autorisée, est `SIMULATED`. Aucun de ces états n’est `PASS`.
- Une intégrité binaire identique ne corrige pas un problème de licence, de provenance, de vie privée ou d’approbation.
- Un rôle approbateur, un stockage, un endpoint ou un contrôle interne ne peut pas être supposé présent en se basant sur docs publiques.

## 4. Paquet de preuve minimal à terme

Chaque enregistrement réel devrait relier :

1. source primaire et représentation exacte + portée de permission ;
2. SHA-256, taille et parentage ;
3. mapping du target ou déclaration `RAW_CODE_ONLY` ;
4. code/version/commit, configuration et dépendances ;
5. environnement, commande et seed ;
6. stratégie, supports, groupement et digest du split sans publier les IDs de ligne ;
7. preprocessing et preuve de fit uniquement sur train ;
8. statut réel du run, outputs, logs minimisés et limites ;
9. model artifact/format/hash ;
10. revue humaine, décision, scope, rétention et révocation.

## 5. État de la chaîne actuelle

- **R5** : CSV UCI exact; mapping sémantique inconnu; `RAW_CODE_ONLY`; previews assistant-side/PC rapporté concordants; split accepté (SRC-115/DEC-039). Après GO DEC-040, run assistant-side réussi (SRC-117); l’utilisateur accepte les chiffres uniquement pour documentation `RAW_CODE_ONLY` (SRC-129/DEC-044). Essai PC antérieur bloqué par `--preview-report=12000`; aucun run sur le PC par l’assistant.
- **R6** : conception documentaire A–F autorisée (DEC-034), puis recherches officielles restantes et mise à jour documentaire autorisées séparément (DEC-042/SRC-119); aucune implémentation ou expérience d’outil.
- **R6 :** aucun run, model record, artefact d’évaluation, alias d’outil ou approbation n’est enregistré dans un système R6. Les JSON R5 réels sont désormais sous `13_DATASETS_ET_RESULTATS/` après migration locale; `R6_MANIFESTE_PREUVE_RUN_R5.md` ne fait que rassembler les références/hashes historiques. Aucun outil/registry R6 n’est adopté.

Voir [R6_BILAN_PHASE.md](../14_RAPPORTS_ET_TRANSITIONS/R6_BILAN_PHASE.md) pour les livrables et portes encore non résolues.

## 6. Addendum de revalidation documentaire — 28 octobre 2026

L’utilisateur a levé le point d’arrêt uniquement pour la recherche et la documentation R6 (SRC-119/DEC-042), puis a autorisé séparément le contrôle local sur deux fichiers R5 (SRC-127/DEC-043). La comparaison officielle MLflow/DVC est actualisée sous SRC-120–126; voir [`R6_COMPARAISON_OUTILS_TRACKING.md`](R6_COMPARAISON_OUTILS_TRACKING.md). Une fiche manuelle [`R6_MANIFESTE_PREUVE_RUN_R5.md`](R6_MANIFESTE_PREUVE_RUN_R5.md) rassemble les références/hashes déjà consignés; le rapport et le JSON paramètres ont `MATCH` taille/SHA-256 (SRC-128). Cette vérification ne crée pas un manifeste technique, un ID de run ou un enregistrement dans un tracker, et ne couvre aucun autre fichier R5.

Les chemins courants du rapport et du JSON de paramètres sont sous `Blueprint/13_DATASETS_ET_RESULTATS/`, et non dans l’ancien `results/`. Les valeurs de `result` demeurent opaques `-1`/`1`; Q-038 est résolue uniquement pour l’acceptation documentaire `RAW_CODE_ONLY` (SRC-129/DEC-044), tandis que Q-031–033 et les droits/provenance restent `BLOCKED/UNKNOWN` ou `REVIEW REQUIRED`. L’utilisateur autorise la préparation d’une recommandation de test R6, mais aucun périmètre précis n’est défini et aucun test nouveau n’a eu lieu. Aucun nouveau run R5/R6, chargement de modèle, installation, service, transfert, remote ou publication n’a été effectué pendant cette reprise documentaire. La recherche publique R7 a depuis été autorisée séparément sous DEC-046 et est décrite dans le mémo R7; elle n’a impliqué aucune opération R7 sur une cible.
