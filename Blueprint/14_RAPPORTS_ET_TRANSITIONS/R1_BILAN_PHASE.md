# Bilan de phase R1 — Découverte métier et inventaire des ressources

**Projet :** EM MLOps Deploy  
**Date :** 26 octobre 2026  
**Statut :** PARTIEL — BLOQUÉ POUR VALIDATION DU COMMANDITAIRE  
**Référence de plan :** [R0_PLAN_DIRECTEUR_RECHERCHE.md](R0_PLAN_DIRECTEUR_RECHERCHE.md)  
**Périmètre :** découverte documentaire et inventaire à partir des pièces fournies et des pages publiques ; aucun accès interne ou entretien n’a été réalisé.

---

## 1. Objectif et périmètre

R1 devait consolider le besoin métier, les parties prenantes, le processus existant et l’inventaire des ressources accessibles, sans présumer qu’un modèle, dataset, dépôt, compte, matériel ou fournisseur existe.

Le travail a couvert les informations des deux documents de cadrage, les pages publiques d’EM Consulting déjà consultées le même jour pendant R0, et une recherche Web ciblée visant à identifier un lien GitHub officiel. Il n’a pas couvert l’infrastructure privée, les systèmes internes, les entretiens avec le directeur, ni l’audit d’un dépôt.

## 2. Recherches réellement effectuées

- Relecture des informations métier et des contraintes contenues dans les fichiers fournis.
- Reprise des pages publiques du registre SRC-003 à SRC-006 (Accueil, Cybersécurité & Recherche, À propos, Prestations), consultées le 26 octobre 2026.
- Requête Web `site:emconsultingbenin.com GitHub EM Consulting Benin dépôt code`.
- Requête Web `EM Consulting Benin GitHub organization repository official`.
- Les résultats n’ont pas permis de vérifier un compte ou dépôt officiel de l’entreprise. Un profil portant le nom EMSCompany est apparu [1](https://github.com/EMSCompany), mais aucun lien vérifiable ne l’associe à EM Consulting Benin ; il n’a donc pas été attribué à l’entreprise ni audité.
- Création de l’état des lieux, de l’inventaire et du questionnaire au directeur.

## 3. Résultats établis

### INFORMATION FOURNIE

Le projet vise l’industrialisation du cycle de vie de modèles de cybersécurité. Le prompt maître exprime une attente de démonstration comprenant un cycle simulé et un déploiement réel contrôlé, ainsi qu’un entraînement de modèle à préparer/démontrer. Les ressources internes sont explicitement inconnues du stagiaire.

### OBSERVATION PUBLIQUE

Les pages publiques présentent EM Consulting dans les domaines du conseil, de la formation, de la transformation numérique et de la cybersécurité. La page cybersécurité liste des initiatives liées à l’IA, notamment EM-CYBERSENTINEL AI et EM-DEVPILOT AI. Ces éléments n’établissent ni leur fonctionnement opérationnel ni des contrats d’interface.

### INFÉRENCE / PROPOSITION

Un scénario de plateforme pourrait relier versions, évaluations, approbations, déploiements et traces. Les rôles et le parcours proposés dans le blueprint sont des hypothèses de travail. Un repli documentaire raisonnable, si les actifs internes ne sont pas disponibles, consiste à étudier des données publiques sous licence vérifiée ou des données synthétiques et un environnement isolé autorisé ; aucun dataset, modèle ou outil précis n’a encore été choisi.

### INCONNU / BLOQUÉ

Processus métier actuel, douleur précise, rôles réels, code, données, modèles, outils exacts, matériel, hébergement, identité, CI/CD, monitoring, budget, calendrier, critères d’acceptation, cible de déploiement et autorisations.

## 4. Alternatives comparées et recommandations

Aucun outil ou workflow technique n’a été comparé pendant R1. Les seules voies de découverte considérées sont :

1. **Inventaire interne confirmé** par le directeur/référent, voie privilégiée pour établir les contraintes réelles ; non accessible pendant cette phase.
2. **Recherche documentaire avec inconnues bloquées** et scénario de repli public/synthétique, voie possible pour les phases de recherche si l’utilisateur l’autorise ; ne prouve pas la faisabilité de production.

**Recommandation :** ne pas transformer les inconnues en absence, ni en exigences. Compléter R1 par un entretien/réponse écrite si possible ; sinon, faire approuver explicitement le maintien des inconnues comme BLOQUÉES avant R2.

## 5. Décisions possibles et approbations nécessaires

- Le nom **EM MLOps Deploy** est utilisé dans les nouveaux livrables conformément au prompt maître ; l’ancien blueprint n’a pas été réécrit.
- L’entraînement de démonstration doit être distingué d’une fonctionnalité d’entraînement intégrée au produit.
- Toute démonstration réelle doit rester dans un environnement contrôlé et explicitement autorisé.
- Aucun produit public mentionné par l’entreprise n’est intégré par hypothèse.

Ces orientations structurent le travail documentaire ; elles ne valent pas validation du directeur. Une autorisation distincte est requise avant usage de données internes, accès aux systèmes, test intrusif ou déploiement.

## 6. Risques, contradictions et dépendances

- Le blueprint et le prompt maître diffèrent sur la place de l’entraînement intégré ; arbitrage métier requis.
- Le prompt maître exige une démo réelle contrôlée, mais aucune cible ni autorisation n’est connue.
- L’absence de dépôt ou d’organisation GitHub confirmés empêche tout examen du code interne ; les recherches Web ne prouvent pas qu’il n’en existe pas.
- « Aginity » est non identifié ; l’utilisation de Kaggle n’est pas confirmée.
- L’absence d’entretien bloque la validation du problème, des utilisateurs, du processus et des critères de réussite.

Les risques restent inscrits dans `../01-pilotage/REGISTRE_RISQUES.md`. Les questions sont inscrites dans `../01-pilotage/REGISTRE_QUESTIONS_OUVERTES.md`.

## 7. Livrables créés ou mis à jour

- [R1_ETAT_DES_LIEUX_BESOINS.md](../01_CONTEXTE_PROJET/R1_ETAT_DES_LIEUX_BESOINS.md)
- [R1_INVENTAIRE_RESSOURCES.md](../01_CONTEXTE_PROJET/R1_INVENTAIRE_RESSOURCES.md)
- [R1_QUESTIONS_DIRECTEUR.md](../03_EXIGENCES_ET_DECISIONS/R1_QUESTIONS_DIRECTEUR.md)
- `../01-pilotage/REGISTRE_SOURCES.md`
- `../01-pilotage/REGISTRE_QUESTIONS_OUVERTES.md`
- `../01-pilotage/REGISTRE_RISQUES.md`
- `../01-pilotage/REGISTRE_DECISIONS.md`
- `../01-pilotage/JOURNAL_RECHERCHE.md`
- `../01-pilotage/INDEX.md`

## 8. Critères d’acceptation R1

| Critère | Statut | Détail |
|---|---|---|
| Besoin initial résumé sans l’affirmer comme problème interne vérifié | SATISFAIT | Sources et limites distinguées |
| Profils utilisateurs différenciés entre fournis et hypothétiques | SATISFAIT | Tableau dans l’état des lieux |
| Ressources inventoriées avec état explicite | SATISFAIT PARTIELLEMENT | Tableau complet, majorité d’entrées inconnues |
| Pages publiques utilisées comme contexte uniquement | SATISFAIT | Limites marketing explicitées |
| Recherche GitHub de découverte documentée | SATISFAIT PARTIELLEMENT | Recherche exécutée ; aucune affiliation vérifiée ; audit de dépôt non exécuté |
| Processus métier et exigences validés par le commanditaire | BLOQUÉ | Entretien/document interne non reçu |
| Questions de découverte préparées | SATISFAIT | Guide disponible |
| Décisions inconnues clairement séparées des faits | SATISFAIT | Statuts employés dans les livrables |

## 9. Tests et preuves

- **Recherche documentaire :** exécutée ; pièces et URLs répertoriées.
- **Recherche GitHub :** tentative de découverte exécutée ; aucun dépôt officiellement attribué ; revue de dépôt `NOT RUN`.
- **Entretien avec le directeur / référent :** `NOT RUN` (aucun accès ou réponse reçu).
- **Audit système/code/données privé :** `NOT RUN` et non autorisé.
- **Tests de code, modèle, sécurité, performance ou déploiement :** `NOT RUN`.
- **Recherche juridique, de licences détaillées, de versions ou de vulnérabilités :** `NOT RUN` ; prévue dans des phases ultérieures.

## 10. Questions ouvertes et dépendances pour la suite

Les questions critiques sont Q-001 à Q-004 dans le registre : environnement de démo, portée de l’entraînement, disponibilité des répondants, autorisation des données. Les questions importantes concernent le cas d’usage, les utilisateurs, ressources, budget, délais, règles applicables et critères de recette.

Pour finir R1 avec des preuves internes, il faut les réponses ou documents autorisés du directeur/référent. Si ces éléments ne sont pas disponibles, l’utilisateur doit accepter que les inconnues restent BLOQUÉES et la recherche suivante doit adopter les limites du scénario de repli.

## 11. Phase suivante recommandée et point d’arrêt

**Phase suivante recommandée dans le plan : R2 — Gouvernance, confidentialité, données et périmètre juridique.** Elle n’est pas commencée. La directive utilisateur du 26 octobre 2026 a intercalé une consolidation de recherche pré-R2, désormais remise ; elle n’a pas autorisé R2.

**Point de contrôle actualisé :** la consolidation et la fiche R2 sont livrées pour revue. Attendre une autorisation explicite de l’utilisateur avant de commencer R2. La validation interne R1 reste partielle ; les questions de catégorie C pourront être conservées comme BLOQUÉES et analysées par scénarios, sans imposer au directeur de répondre aux questions déjà résolues par recherche. Le cahier des charges doit toujours être validé par le directeur avant tout développement.

---

## Addendum — consolidation de recherche avant R2 (26 octobre 2026)

Après la rédaction de ce bilan, l’utilisateur a demandé une consolidation recherche-led des questions R1 avant toute Phase 2. La recherche publique ciblée a donc été poursuivie et les résultats sont consignés dans `../03-recherche-gouvernance/CONSOLIDATION_PRE_R2.md`, avec une fiche de préparation `../03-recherche-gouvernance/FICHE_PREPARATION_R2.md` et les mises à jour des registres.

**Cette mise à jour ne ferme pas la validation R1.** Aucun entretien, inventaire interne, réponse du directeur, autorisation de données ou approbation de cible n’a été reçu ; le statut R1 reste **PARTIEL — BLOQUÉ POUR VALIDATION DU COMMANDITAIRE**. Le statut historique « non réalisé en R1 » demeure exact pour les recherches détaillées de droit, licences, versions et vulnérabilités ; la reconnaissance documentaire ultérieure est datée au journal et ne constitue pas l’analyse R2.

**État au 26-10-2026, date de cet addendum :** R2 n’était pas encore commencée. Les recherches préliminaires sur le Code du numérique/APDP, les licences de datasets, Kaggle, Coginiti et les outils MLOps servaient alors à résoudre des questions publiques et préparer la phase suivante. Le texte consolidé et son application au traitement concret n’avaient pas été vérifiés entièrement. À cette date, aucun code du projet ou dépôt tiers n’avait été exécuté, aucun dataset téléchargé/entraîné, et aucun test produit, audit de dépôt ou déploiement effectué. Des scripts ponctuels servaient à maintenir les documents et contrôler les liens/identifiants. R2 a ensuite été explicitement autorisée et clôturée documentairement avec réserves; voir `BILAN_R2.md`. Un run R5 assistant-side ultérieur (DEC-040/SRC-117) est distinct et ne change pas le statut R1.

**Point d’arrêt à la date de l’addendum :** la consolidation pré-R2 était remise pour revue et l’autorisation explicite de l’utilisateur restait requise avant le démarrage de R2. La validation du cahier des charges par le directeur reste requise avant tout développement.
