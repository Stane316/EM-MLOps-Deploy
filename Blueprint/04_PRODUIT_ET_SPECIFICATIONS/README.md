# 04_PRODUIT_ET_SPECIFICATIONS

## Fonction
Cas d’usage, objectifs, KPI et spécifications conceptuelles du produit, établis au niveau documentaire.

## Contenu principal
- `R3_CHOIX_CAS_USAGE_DEMO.md` — recommandation C1 avec C0 comme repli conditionnel; ne vaut pas exigence métier approuvée.
- `R3_OBJECTIFS_ET_KPI.md` — cadre de mesure sans seuils métier inventés.
- `R12_ARCHITECTURE_CANDIDATE.md` — architecture logique neutre, basée sur R1–R11; pas de stack ou composant sélectionné.
- `R12_API_CONCEPTUELLE.md` — opérations et contrats logiques, sans routes, URLs, endpoints ou transport choisi.
- `R12_MODELE_DOMAINE.md` — vocabulaire, relations et états génériques MLOps, sans modèle physique ni processus interne confirmé.

## Organisation et liens
- Les noms `R{PHASE}_...` désignent des livrables dont la phase de production est connue; les registres transversaux gardent un nom stable.
- L’index et l’état courants se trouvent à la racine de `Blueprint/` (`INDEX.md`, `STATUS.md`, `MANIFEST.md`).
- Les recommandations R3 ne valent ni approbation du directeur, ni sélection de dataset, ni autorisation de déploiement. R12 est documentaire seulement : architecture candidate non approuvée; aucun service, produit, code, API réelle, intégration ou ADR créé.
