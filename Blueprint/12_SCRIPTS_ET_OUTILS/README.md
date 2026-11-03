# 12_SCRIPTS_ET_OUTILS

## Fonction
Scripts historiques R5 et guides de diagnostic local. La présence d’un script ne signifie pas qu’il a été exécuté ni qu’une installation ou un test produit est autorisé.

## Contenu principal
- `R5_SCRIPT_EVALUATION_RAW_CODE.py` — script v0.1.1, inchangé; soumis aux limites `RAW_CODE_ONLY` et au gate historique R5.
- `R5_GUIDE_EXECUTION_LOCALE.md` et commandes R5 — historique d’exécution PC contrôlée par l’utilisateur; ne pas relancer sans instruction distincte.
- `EM_MLOPS_COLLECTE_SYSTEME_WINDOWS.ps1` — diagnostic Windows historique; l’utilisateur a transmis un rapport issu de son exécution locale. Le script n’a pas été vérifié indépendamment et son ancienne version ne doit pas être relancée.
- `EM_MLOPS_GUIDE_COLLECTE_SYSTEME_WINDOWS.md` — guide d’exécution retiré; consigne de non-réutilisation des anciennes commandes et modalités si une nouvelle mesure devient explicitement nécessaire.

## Organisation et liens
- Les noms `R{PHASE}_...` désignent des livrables dont la phase de production est connue; les outils transversaux gardent un nom stable.
- L’index et l’état courants se trouvent à la racine de `Blueprint/` (`INDEX.md`, `STATUS.md`, `MANIFEST.md`).
- Aucun code applicatif produit. Aucun accès distant au PC, installation produit, cloud, transfert ou exécution de l’application par l’assistant.
