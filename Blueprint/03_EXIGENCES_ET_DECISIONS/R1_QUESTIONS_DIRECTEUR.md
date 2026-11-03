# Guide de découverte — questions au directeur et aux référents

**Projet :** EM MLOps Deploy  
**Phase :** R1  
**Statut :** DRAFT — guide de collecte, aucune réponse du directeur n’a été reçue dans cette phase.  
**Usage historique :** la version R1 ci-dessous contenait une banque détaillée de questions. Après la recherche publique, ne pas l’envoyer en bloc et ne pas demander au directeur de résoudre les questions A déjà traitées par les sources. La section actualisée ci-dessous est le noyau court à utiliser si/au moment où une information interne est nécessaire. Aucune réponse interne n’a été reçue.

## Mise à jour pré-R2 — questions internes prioritaires seulement (26 octobre 2026)

La recherche publique a déjà clarifié le statut d’Aginity Workbench, la limite pertinente des conditions Kaggle et les fiches/licences affichées des datasets UCI. Ne pas reposer ces questions comme si elles étaient inconnues. L’applicabilité juridique, le besoin métier, les données internes et les autorisations restent à traiter séparément.

Si un entretien bref est possible, demander uniquement les éléments utiles à la décision concernée :

1. **Besoin et public :** quel problème concret et quel utilisateur sont prioritaires pour le MVP ? Usage interne seulement ou clients aussi ?
2. **Frontière du produit :** faut-il seulement entraîner et enregistrer une baseline de démonstration, ou la plateforme doit-elle aussi orchestrer les entraînements futurs ?
3. **Données et autorisations :** quelles catégories de données sont permises/interdites, qui en est propriétaire et qui autorise leur usage ? Les données publiques/synthétiques suffisent-elles ?
4. **Cible réelle :** qui possède la cible de démonstration, quelles opérations sont autorisées, et un sous-domaine d’entreprise est-il réellement nécessaire ?
5. **Systèmes et intégrations :** existe-t-il une contrainte technique obligatoire, une API ou un dépôt officiel à utiliser ? Ne demander que les informations et liens communicables par un canal autorisé.
6. **Rôles et exploitation :** qui approuve le modèle, administre/déploie le service et en répond après le stage ? Un référent données/vie privée/sécurité est-il désigné ?
7. **Limites et recette :** quelle échéance, budget, ressource matérielle et quels critères métier de réussite sont réellement convenus ?
8. **Code et dépôt personnel :** quelles règles de propriété intellectuelle, visibilité et publication s’appliquent au travail du stagiaire ? Ne rien pousser de confidentiel, privé ou propriétaire sans autorisation explicite.

Les sujets juridiques publics doivent être recherchés par l’équipe documentaire ; l’entreprise ne doit être sollicitée que pour ses faits internes (finalité, contrats, politiques, responsables, données et permissions). Les réponses peuvent rester « inconnu » : elles seront alors marquées `BLOCKED`. Ne jamais demander de mot de passe, secret, dataset privé ou pièce confidentielle via ce guide. Une autorisation de recherche R2 peut être donnée même si des faits internes restent inconnus ; elle ne vaut pas autorisation d’accéder aux systèmes ou données.

---

## Annexe historique — banque détaillée R1 (29 questions, non à envoyer en bloc)

Les sections A à F qui suivent sont conservées pour la traçabilité de toutes les questions antérieures. Elles ne constituent plus le questionnaire actif et ne doivent pas conduire à demander au directeur des réponses publiques ou techniques que la recherche peut fournir.

## Ouverture suggérée

> L’objectif est de comprendre le besoin et les contraintes avant de proposer une conception. Nous ne présumons pas qu’un outil, une donnée, un modèle ou un environnement existe. Les décisions techniques resteront ouvertes jusqu’à ce que les besoins et ressources soient vérifiés.

Pour chaque réponse, consigner : personne et rôle, date, formulation exacte si importante, pièce justificative éventuelle, statut (information fournie / confirmée / à vérifier / décision attendue) et responsable du suivi.

---

## A. Priorité métier — indispensable

1. Quel problème concret souhaitez-vous résoudre en priorité avec EM MLOps Deploy ? Quelle étape est aujourd’hui difficile ou lente ?
2. Que signifie pour vous « industrialiser l’ensemble du cycle de vie » : données, entraînement, évaluation, registre, déploiement, surveillance, gouvernance, ou une sélection de ces étapes ?
3. Qui utilisera le MVP : uniquement l’équipe interne, des clients, ou les deux ? Quels sont les utilisateurs et leurs tâches ?
4. Parmi détection d’anomalies, phishing et classification d’alertes, quel cas d’usage est prioritaire ? Y a-t-il un autre cas plus pertinent ?
5. Quels résultats observables vous feraient considérer le stage comme réussi ? Existe-t-il des critères de soutenance/recette et une échéance ?

## B. Entraînement et frontière du produit — indispensable

6. L’entraînement attendu doit-il seulement produire un modèle de démonstration, ou la plateforme doit-elle aussi orchestrer et enregistrer des entraînements ?
7. La plateforme doit-elle servir les prédictions, ou seulement gérer et déployer le modèle vers un service séparé ?
8. Existe-t-il déjà un modèle, un jeu de données, des labels ou un pipeline que le stagiaire peut examiner ? Qui en est propriétaire ?
9. Des modèles préentraînés ou datasets publics sont-ils acceptables pour la démonstration si leur licence est vérifiée ?

## C. Déploiement réel contrôlé — indispensable avant toute exécution

10. Quel type de déploiement réel est attendu : endpoint d’inférence, tâche batch, ou autre ?
11. Quelle cible isolée peut être utilisée pour la démonstration ? Est-elle distincte de la production ?
12. Le sous-domaine de l’entreprise est-il requis pour la démonstration, ou seulement envisagé pour une éventuelle exploitation ultérieure ?
13. Qui est le propriétaire de l’environnement, qui approuve l’accès, et quelles opérations sont interdites ?
14. Quelles données, comptes, ports, secrets, quotas, logs et sauvegardes sont autorisés dans cet environnement ?
15. Quelle procédure d’arrêt, de retrait ou de rollback doit être démontrée ?

## D. Ressources et systèmes existants

16. Existe-t-il un dépôt de code, un compte/organisation GitHub ou une convention de branches à utiliser ? Merci de fournir les URLs officielles et les permissions adaptées.
17. Quels langages, services, fournisseurs d’hébergement, bases de données, outils CI/CD, registres ou solutions de monitoring sont déjà utilisés ou imposés ?
18. Quel matériel est accessible (CPU, RAM, disque, GPU) et avec quelles limites ? Des comptes cloud ou notebooks existent-ils et sont-ils autorisés ?
19. Quel produit exact désigne « Aginity » (nom, version, éditeur) et quel usage en est fait ? Kaggle est-il effectivement disponible pour le stage, avec quelles limites ?
20. Existe-t-il une documentation d’API, un environnement de test ou un contact technique pour EM-CYBERSENTINEL AI, EM-DEVPILOT AI ou un autre système ? Une intégration est-elle réellement demandée ?

## E. Gouvernance, sécurité et exploitation

21. Quelles catégories de données peuvent être utilisées ? Y a-t-il une politique de confidentialité, une classification, une durée de conservation ou une restriction de résidence/transfert ?
22. Qui approuve l’utilisation d’un dataset et la mise en service d’un modèle ? Une séparation de rôles ou une double approbation est-elle exigée ?
23. Qui surveillera les modèles et traitera les alertes après la démonstration ? Y a-t-il un objectif de disponibilité ou seulement une démonstration ponctuelle ?
24. Quels journaux doivent être conservés, qui peut les consulter et pendant combien de temps ?
25. Quelles obligations contractuelles, juridictions ou politiques internes doivent être prises en compte ? Qui peut confirmer leur applicabilité ?

## F. Budget, délai et arbitrages

26. Quel est le délai prévu et quelles sont les dates clés ?
27. Existe-t-il un budget maximal pour calcul, stockage, domaine, services managés ou licences ?
28. Quelles fonctions sont indispensables pour la démo et lesquelles peuvent rester simulées ou être reportées ?
29. Quelles contraintes de maintenance après le stage doivent être respectées ? Qui deviendrait responsable du système ?

---

## Pièces ou accès à demander seulement si autorisés

- documentation du processus existant et des critères de recette ;
- URLs des dépôts et outils déjà approuvés ;
- inventaire anonymisé des modèles/formats et ressources ;
- documentation d’API ou contrats d’interface pertinents ;
- exigences du stage, calendrier et budget, si communicables ;
- règles de données et de sécurité applicables.

Ne pas transmettre par ce questionnaire de mots de passe, secrets, données nominatives ou artefacts confidentiels. Préférer un contact et un canal approuvés par l’entreprise.

## Résumé de réponses

| Question / ID | Réponse | Statut | Preuve / source | Action / responsable |
|---|---|---|---|---|
| À compléter après entretien |  |  |  |  |
