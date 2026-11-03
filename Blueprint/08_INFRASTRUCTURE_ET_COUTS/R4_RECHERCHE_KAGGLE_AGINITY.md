# Kaggle et Aginity/Coginiti — pertinence pour EM MLOps Deploy

**Phase :** R4-E — licence, conditions, support et Aginity  
**Date de consultation :** 26 octobre 2026  
**Statut :** recherche documentaire seulement ; aucun compte, notebook, installation, achat, envoi de données ou demande de dérogation.

## 1. Conclusion rapide

- **Kaggle Services : non retenus pour l’exécution du projet au bénéfice d’EM Consulting sans permission/conditions écrites applicables.** Les conditions consultées (version affichée active au 22 juin 2025) restreignent l’usage des Services à un usage personnel, interne et non commercial propre, et excluent un usage « au nom ou au bénéfice d’un tiers » sans permission applicable (SRC-021, SRC-089).
- **Aginity Workbench : non retenu comme option MLOps.** L’éditeur indique que le Workbench n’est plus disponible au téléchargement ou à la licence. Le produit de transition, Coginiti Data Workbench, est présenté comme un IDE de développement analytique/code-first pour SQL/CoginitiScript et le développement de données, pas comme un registre de modèles ou une plateforme de cycle MLOps (SRC-023–024, SRC-090).
- **Coginiti Data Workbench affiche un prix individuel de 189 USD par utilisateur/an** sur la page de prix consultée ; la plateforme entreprise est sur devis/contact commercial. Ce prix ne mesure ni un coût MLOps ni un coût total projet, et ne constitue pas une offre applicable à EM Consulting (SRC-091).

## 2. Kaggle

### Faits consultés

- La page Terms indique comme version active le **22-06-2025**. Sa section 06 limite les Services à l’usage personnel/interne/non commercial propre et précise que l’usage ne doit pas se faire « on behalf of or for the benefit of any third party » (SRC-089).
- R2 avait déjà examiné la version affichée et noté cette restriction dans Q-016/DEC-012. La reconsultation en R4 confirme le statut documentaire au 26-10-2026 ; les Terms peuvent changer.
- Kaggle Notebooks est un environnement cloud décrit séparément des conditions d’utilisation (SRC-022). Le fait qu’un notebook soit disponible ne rend pas les Services autorisés pour un projet au bénéfice d’une entreprise.

### Décision R4

**Ne pas retenir Kaggle Notebooks, stockage ou Services comme environnement pour EM MLOps sans permission écrite de Kaggle ou conditions contractuelles expressément applicables à l’entreprise**, puis examen sécurité/juridique (région, accès, rétention, transferts, données/artefacts). Aucun compte ni workspace n’a été créé.

Cette conclusion porte sur les Services Kaggle. Elle ne détermine pas la licence d’un dataset particulier : la licence du jeu, la provenance, les droits de tiers, les données personnelles, l’autorisation de l’entreprise et les obligations APDP doivent être analysés séparément. C1 est une fiche UCI, pas un jeu Kaggle ; son usage reste soumis à son propre audit et aux autorisations en R5.

## 3. Aginity Workbench et Coginiti

### Faits publics

- La page officielle de transition dit qu’**Aginity Workbench n’est plus disponible au téléchargement ni à la licence** et oriente les utilisateurs vers Coginiti Data Workbench (SRC-090).
- Coginiti décrit Data Workbench comme un environnement de développement analytique pour écrire, tester et gouverner SQL/CoginitiScript, avec connecteurs data et fonctionnalités de collaboration; ce n’est pas l’équivalent d’un model registry, du tracking d’entraînement ou d’un workflow de promotion de modèle (SRC-090).
- La page de prix consultée affiche **189 USD/utilisateur/an** pour Data Workbench individuel et indique « Contact Sales » pour la plateforme d’entreprise. Date de publication non visible ; prix catalogue éditeur, à revalider auprès du fournisseur avant tout achat (SRC-091).

### Décision R4

**Aginity/Coginiti n’est pas dans la shortlist MLOps.** Le produit est pertinent uniquement si une utilisation d’IDE SQL/data est confirmée par l’utilisateur et si une intégration analytique est effectivement requise. Ne pas demander des accès ou installer le produit sur la base de la simple mention « Aginity ».

La question Q-012 est **résolue par recherche quant à l’identité publique et la disponibilité d’Aginity Workbench** ; l’usage éventuel d’une version héritée ou d’un autre produit local demeure inconnu et non bloquant pour R4. Les pages publiques consultées ne précisent pas le maintien, les mises à jour de sécurité ou le SLA d’une installation legacy ; ne pas présumer d’un support actif et demander une confirmation à l’éditeur uniquement si un usage local est confirmé. Le prix Coginiti n’est pas imputé au budget MLOps.

## 4. Actions et limites

| Point | Résultat R4 | Ce qui reste requis avant usage |
|---|---|---|
| Kaggle services/notebooks | Non retenus sans autorisation contractuelle au bénéfice de l’entreprise. | Revalider Terms, obtenir la permission/entente appropriée, examiner transferts, région, données et sécurité. |
| Dataset hébergé par Kaggle | Pas de dataset Kaggle choisi ; Services distincts de la licence du fichier. | Audit de licence, provenance, contenu, droits, données personnelles et autorisation interne du jeu spécifique. |
| Aginity Workbench | Retiré du téléchargement/licence selon l’éditeur ; pas plateforme MLOps. | Demander le nom/version local seulement si cela est nécessaire et autorisé. |
| Coginiti Data Workbench | IDE data/SQL, prix individuel public 189 USD/user/an ; entreprise sur devis. | Revalider prix, EULA, besoin, contrat et disponibilité avant achat ; aucun achat suggéré. |

**Sources :** SRC-021–024, SRC-089–091. Cette note n’est ni un conseil juridique, ni une autorisation de service externe ou d’achat.
