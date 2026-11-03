# 05_ML_TRACKING_ET_ARTEFACTS

## Fonction
Méthodologie ML et conception du tracking, métadonnées, cycle de vie, packaging et provenance.

## Contenu principal
- Livrables R5: plan d’évaluation raw-code-only et preuves d’expérience.
- Livrables R6: schéma JSON, spécification d’intégrité, modèle d’états, comparaison et workflow; fiche documentaire manuelle des références/hashes R5.

## Organisation et liens
- Les noms `R{PHASE}_...` désignent des livrables dont la phase de production est connue; les registres transversaux gardent un nom stable.
- L’index et l’état courants se trouvent à la racine de `Blueprint/` (`INDEX.md`, `STATUS.md`, `MANIFEST.md`).
- La comparaison officielle MLflow/DVC a été revalidée le 28-10-2026 (SRC-120–126); R6 reste documentaire. Aucun outil de tracking/registry n’a été installé, testé, adopté ou configuré. Contrôle local distinct : taille/SHA-256 du rapport et des paramètres R5 `MATCH` (SRC-128), sans couverture des autres fichiers.
