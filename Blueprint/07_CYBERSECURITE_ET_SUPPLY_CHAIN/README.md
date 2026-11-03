# 07_CYBERSECURITE_ET_SUPPLY_CHAIN

## Fonction
Gouvernance des données/confidentialité, sécurité des artefacts, menaces et chaîne d’approvisionnement.

## Contenu principal
- `R2_REGLES_DONNEES_ET_CONFIDENTIALITE.md` — analyse documentaire avec applicabilité réelle bloquée.
- `R6_SECURITE_EXPLOITATION.md` — contrôles candidats, non vérifiés en interne.
- `R9_MODELE_DE_MENACE.md`, `R9_CONTROLES_SECURITE_CANDIDATS.md`, `R9_MATRICE_MENACES_CONTROLES.md` — recherche/documentation seulement sous DEC-048; scénarios hypothétiques et contrôles non vérifiés.
- `R10_REGISTRE_COMPOSANTS_VULNERABILITES.md`, `R10_REVUE_DEPOTS_GITHUB.md` — revue publique datée des versions/advisories et des dépôts MLflow, DVC, FastAPI, BentoML et KServe; comparateurs seulement sous DEC-049.

## Organisation et liens
- Les noms `R{PHASE}_...` désignent des livrables dont la phase de production est connue; les registres transversaux gardent un nom stable.
- L’index et l’état courants se trouvent à la racine de `Blueprint/` (`INDEX.md`, `STATUS.md`, `MANIFEST.md`).
- R9 est documentaire seulement; ses gates R8 restent ouverts (`UNKNOWN/RESERVED`); aucune architecture/composante n’est présumée.
- R10 est limitée à une comparaison publique des cinq candidats comme comparateurs. Aucune adoption, SBOM/scan, résolution, installation, exécution, dépôt privé ou cible interne; toute future SBOM/scan exige une autorisation séparée sur des versions/artefacts exacts.
