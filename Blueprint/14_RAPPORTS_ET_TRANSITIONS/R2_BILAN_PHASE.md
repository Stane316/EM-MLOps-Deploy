# Bilan de phase R2 — Gouvernance, données et confidentialité — EM MLOps Deploy

**Date de clôture documentaire :** 26 octobre 2026  
**Statut :** R2 livrée avec réserves explicites et points d’applicabilité ouverts.  
**Autorisation à la clôture R2 :** le feu vert alors reçu portait sur la recherche R2 uniquement ; R3, accès interne, données, code produit, publication et déploiement n’étaient pas autorisés à cette date. **Mise à jour ultérieure :** l’utilisateur a donné une autorisation distincte à la R3 documentaire (DEC-020) ; elle ne modifie pas le périmètre passé de R2 et n’autorise toujours pas les actions techniques.  
**Périmètre :** recherche documentaire et scénarios conditionnels ; ce bilan n’est ni un avis juridique ni une attestation de conformité.

## 1. Résumé de clôture

Les six lots de R2 ont fait l’objet d’une revue documentaire, d’une synthèse ou d’un cadrage, selon la portée permise par les sources accessibles. Le Code officiel du numérique et son amendement repéré ont été étudiés sur les dispositions pertinentes ; les guides APDP 2021/2022 ont été récupérés dans leurs trois chunks et lus ; les ressources et métadonnées actuelles de formulaires ont été consultées ; les licences et conditions de candidats/outils ont été examinées au niveau documentaire ; les flux possibles et contrôles ont été cartographiés.

**R2 ne démontre aucun fait technique interne ni aucune conformité d’EM MLOps Deploy.** Aucun flux, propriétaire, système, fournisseur, traitement ou contrôle de l’organisation n’a été confirmé. Aucun jeu de données n’a été téléchargé, aucun code exécuté, aucun formulaire déposé, aucun fournisseur sélectionné, aucun test de sécurité effectué et aucun déploiement réalisé.

L’analyse juridique est particulièrement limitée par l’absence d’une édition consolidée authentifiée, l’échec de recherche du Journal officiel, les incertitudes d’effet interne de Malabo, la révision CEDEAO 2026 non récupérée comme texte authentique, et l’absence de scénario interne. Les livrables formulent donc les obligations comme conditionnelles et identifient les avis requis.

### Objectifs initiaux et recherches effectivement réalisées

R2 visait (i) à cartographier flux et catégories d’actifs possibles, (ii) à rechercher le droit béninois et ses amendements pertinents, (iii) à distinguer les guides/formalités APDP de la loi, (iv) à vérifier licences, conditions d’utilisation et transferts pour les candidats, (v) à séparer obligations et contrôles/recommandations, puis (vi) à classer les conclusions, rédiger les actions et préparer R3 sans la démarrer.

Les travaux effectivement réalisés : téléchargement du PDF officiel SGG du Code (247 pages), extraction OCR ciblée du Livre V/définitions et vérification visuelle de pages choisies ; consultation de la loi 2020-35 et de catalogues SGG ; recherche sur statuts Malabo/CEDEAO, Constitution, décrets APDP et pages/formulaires ; lecture complète des trois chunks disponibles pour chaque guide APDP 2021/2022 ; relecture des conditions Kaggle, fiches UCI et licence CC BY ; consultation de repères NIST/OWASP. Les détails, les URLs, dates et limites sont au [`REGISTRE_SOURCES.md`](../02_RECHERCHE_ET_SOURCES/REGISTRE_SOURCES.md), sources R2 `SRC-046–SRC-066`.

## 2. État par lot et critères d’acceptation

| Lot | Résultat livré | État de clôture | Limites / gate |
|---|---|---|---|
| **R2-A — Flux et actifs** | Matrice de 10 flux possibles du chargement à la publication/suppression ; inventaire S0 synthétique, S1/S2 UCI, S3 données internes, S4 services externes, S5 collecte Web en direct ; distinction contenu, caractéristiques/labels, modèle/artefacts, métadonnées, identifiants et journaux. | `LIVRÉ — SCÉNARIOS CONDITIONNELS` | Aucun flux interne n’est constaté. Propriétaire, personnes, lieu, durée, accès, export, destinataires, suppression et dépendances réels restent `INCONNU / BLOCKED`. |
| **R2-B — Droit béninois** | Registre article/exigence/scénario/preuve/incertitude/avis couvrant le champ, définitions, principes, bases, droits, formalités, sécurité, transferts, sanctions et exceptions repérées. Amendement 2020-35 et catalogue SGG examinés. | `LIVRÉ AVEC RÉSERVES DE SOURCES ET D’INTERPRÉTATION` | Le Code (247 pages) n’a pas été relu page par page ; OCR contrôlé sur pages sélectionnées. Pas de consolidation officielle exhaustive ni de confirmation du Journal officiel. Applicabilité et points d’interprétation à faire valider. |
| **R2-C — APDP** | Guides 2021/2022 lus sur les trois chunks chacun ; page procédures, page des droits et liste/API de 13 métadonnées de formulaires consultées ; divergences avec Code signalées. | `LIVRÉ — RESSOURCES PRATIQUES DISTINGUÉES DE LA LOI` | Les PDFs de formulaires/annexes n’ont pas été lus et aucune démarche n’a été soumise. Aucune réponse/validation de l’APDP reçue. |
| **R2-D — Licences, services et transferts** | Fiches UCI Phishing Websites et PhiUSIIL, CC BY 4.0, conditions/privacy Kaggle, licences déclarées de quelques outils candidats revalidées au niveau documentaire. | `LIVRÉ — CANDIDATS NON AUTORISÉS` | Aucun fichier de dataset téléchargé/audité. Aucune licence complète de dépendances, aucun contrat/DPA de service, transfert ou permission entreprise vérifié. Kaggle non retenu sans permission écrite/conditions applicables. |
| **R2-E — Gouvernance et sécurité** | Obligations légales conditionnelles séparées des recommandations ; mesures, responsable, preuve attendue et phase documentés dans une matrice. NIST/OWASP traités comme volontaires. | `LIVRÉ — CADRE DE CONTRÔLE, PAS D’AUDIT` | Rôles, propriétaires, identité, réseau, secrets, artefacts, logs, sauvegardes, rétention, incident et exploitation internes inconnus ; aucun contrôle testé ou certifié. |
| **R2-F — Conclusions et gate** | Conditions possibles MVP/V2, déclencheurs de revue, actions ouvertes et fiche de préparation R3 rédigés ; registres et index de projet mis à jour. | `LIVRÉ — ARRÊT APRÈS R2` | Aucun démarrage R3. La fiche R3 est un support de décision, pas une autorisation. Nouvelle instruction explicite requise. |

## 3. Conclusions et règles de prudence

1. **Définition large des données personnelles.** URL, identifiant en ligne, IP, contenu Web ou log peuvent être personnels dans leur contexte ; ils ne le sont pas automatiquement. Le contenu des fichiers UCI n’a pas été inspecté.
2. **Base juridique :** ne pas traiter le consentement comme base universelle. L’article 389, les mentions « intérêt légitime » relevées dans les références APDP/Code et les autres conditions doivent être rapprochés par un conseil qualifié du scénario réel.
3. **Formalités et transferts :** déterminer les exigences APDP pour le schéma exact ; les art. 391–392/407(6) rendent les transferts particulièrement sensibles. Ne pas s’appuyer uniquement sur la page « deux mois » de procédure APDP.
4. **Malabo/CEDEAO :** des indices de ratification/adoption existent, mais publication au JO, effet interne de Malabo et entrée en vigueur de l’acte CEDEAO révisé ne sont pas établis par les sources récupérées. Avis juridique requis.
5. **Données et outils :** CC BY 4.0 ne résout pas confidentialité/provenance/droits tiers ; les conditions Kaggle ne démontrent pas l’autorisation au bénéfice de l’entreprise. Aucun service tiers n’est approuvé.
6. **Sécurité :** les contrôles techniques et standards volontaires sont des recommandations ou obligations conditionnelles ; aucune preuve interne ne justifie le statut « en place ».
7. **Publication/dépôt :** aucun contenu privé, confidentiel ou propriétaire dans un dépôt GitHub personnel sans permission expresse ; aucun secret dans Git ; aucun compte personnel n’est réputé propriété de l’entreprise.
8. **Autorité du feu vert :** le feu vert R2 ne vaut pas approbation du directeur, autorisation d’accès aux systèmes internes, validation de conformité, permission de publier ou autorisation de déploiement. Pas de code produit avant cahier des charges validé par le directeur.

## 4. Points non résolus classés

### Résolus par recherche documentaire (dans les limites documentées)

- Les guides APDP 2021/2022 sont consultés sur l’ensemble des chunks disponibles et sont des documents pratiques, non le texte de loi.
- La loi 2017-20 et la modification 2020-35 sont les textes de base identifiés ; la recherche des pages 1–20 du catalogue SGG n’est pas une preuve d’exhaustivité.
- Les fiches UCI, conditions Kaggle affichées et licence CC BY ont été consultées au niveau des pages/clauses citées ; cela n’autorise aucun usage projet.
- Les pages APDP/procédures/métadonnées de formulaires et le décret 2026-422 ont été documentés.

### À confirmer à l’interne

- Cas d’usage, utilisateurs, responsable, propriétaire des données, catégories, finalité, décision aval, lieux, destinataires, sous-traitants, durées, services, systèmes et propriétaires de contrôles.
- Quelle donnée et quel dépôt sont autorisés, où, par qui et avec quelle approbation.
- Toute règle/contrainte interne, contrat client, politique de sécurité, architecture et processus d’exploitation : aucun n’a été fourni/consulté.

### Avis juridique/APDP requis

- Version consolidée/exhaustivité des modifications du Code et textes connexes applicables au 26-10-2026.
- Portée de l’article 381(2)(3), bases de l’article 389 et mentions « intérêt légitime », transfert art. 391–392/407(6).
- Publication et effet interne de Malabo ; texte authentique/statut de la révision CEDEAO 2026.
- Formalité APDP, délai de demande, transferts, AIPD/consultation/DPO et éventuelles exceptions appliqués au scénario réel ; interprétation des délais de demandes de droits (art. 420 et 437) à confirmer.

### Bloqué/non exécuté

- Choix ou téléchargement d’un dataset ; collecte de données internes/personnelles ; usage Kaggle ou autre service ; export vers cloud ; dépôt de code/donnée ; test de contrôle ; soumission de formulaire ; implémentation et déploiement.

## 5. Livrables R2

1. [R2_REGLES_DONNEES_ET_CONFIDENTIALITE.md](../07_CYBERSECURITE_ET_SUPPLY_CHAIN/R2_REGLES_DONNEES_ET_CONFIDENTIALITE.md) — synthèse, règles, conclusions et conditions proposées.
2. [R2_REGISTRE_EXIGENCES_JURIDIQUES.md](../03_EXIGENCES_ET_DECISIONS/R2_REGISTRE_EXIGENCES_JURIDIQUES.md) — articles, règle, scénario, preuve, incertitude et avis requis.
3. [R2_MATRICE_FLUX_DONNEES_AUTORISATIONS.md](../03_EXIGENCES_ET_DECISIONS/R2_MATRICE_FLUX_DONNEES_AUTORISATIONS.md) — flux conditionnels et inventaire par scénario.
4. [R2_MATRICE_EXIGENCES_CONTROLES.md](../03_EXIGENCES_ET_DECISIONS/R2_MATRICE_EXIGENCES_CONTROLES.md) — obligations conditionnelles/recommandations et preuves.
5. [R2_MATRICE_ACTIONS_ET_GATES.md](../03_EXIGENCES_ET_DECISIONS/R2_MATRICE_ACTIONS_ET_GATES.md) — classement des décisions et gates ouvertes.
6. [R3_PREPARATION_PHASE.md](R3_PREPARATION_PHASE.md) — préparation seulement, aucune phase R3 démarrée.
7. `../01-pilotage/REGISTRE_SOURCES.md` — les sources ayant soutenu R2 sont `SRC-046` à `SRC-066`. Après la clôture R2, l’analyse préparatoire pré-R3 a ajouté `SRC-067` à `SRC-078` (EM-AUTH, site public et repères techniques) ; prochain identifiant courant `SRC-079`.
8. Registres de décisions, questions, risques, index et journal mis à jour pour refléter l’état réel de fin R2, puis la préparation documentaire distincte.

## 6. Décision de phase, décisions et réserves

**R2 est terminée sur le plan documentaire. La clôture n’est pas une validation de conformité. Le travail R2 s’arrête ici. R3 n’est pas autorisée par le feu vert R2.**

### Décisions prises / autorisations certaines

- **DEC-013 :** l’utilisateur a autorisé uniquement les six lots documentaires R2 et les livrables associés.
- **DEC-014 :** clôture documentaire R2 avec réserves explicites ; aucune preuve interne ni conformité attestée.
- **DEC-015/016 :** juridiction béninoise comme point de départ, et inconnues internes conservées comme inconnues jusqu’à confirmation autorisée.
- Aucun dataset ou service n’a été approuvé pour usage de projet ; aucun accès, code, formulaire, publication ou déploiement n’a été autorisé.

### Recommandations documentaires non validées

- DEC-010 propose une architecture de référence à comparer, pas une stack approuvée.
- DEC-011 conserve UCI Phishing Websites comme premier candidat à auditer en phase ultérieure, pas comme dataset sélectionné.
- DEC-012 déconseille Kaggle pour l’usage projet dans les conditions recherchées, en l’absence d’exception applicable ; à revalider avant tout usage.
- La matrice d’actions et les registres juridiques contiennent les avis et validations nécessaires ; aucune recommandation n’autorise une exécution.

### Questions qui restent en attente

Cas d’usage et approbation métier, rôles/responsables, propriétaire et provenance des données, base et formalités, systèmes/lieux, ressources et budget, intégrations, critères métier et seuils, sécurité et exploitation restent à confirmer selon le scénario. Les questions de droit listées en section 4 nécessitent recherche authentique complémentaire ou avis APDP/juridique.

Pour continuer vers R3, une **nouvelle autorisation explicite de phase** était nécessaire. Cette condition a été satisfaite par l’instruction ultérieure de l’utilisateur consignée sous `DEC-020` ; la phase documentaire R3 a ensuite été menée, avec ses livrables sous `docs/02-recherche-metier/`. Cette autorisation n’équivaut pas à l’approbation du directeur du cas d’usage, à l’accès aux données/systèmes, à l’autorisation de publication, à un avis juridique ou à l’autorisation de déployer. Le présent bilan R2 garde son périmètre de clôture.
