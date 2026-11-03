# Inventaire initial des ressources — EM MLOps Deploy

**Phase :** R1  
**Date :** 26 octobre 2026  
**Statut :** DRAFT — inventaire basé sur les documents et pages publiques consultés ; validation interne manquante.

## Légende de statut

- **FOURNI** : explicitement mentionné dans le briefing ou le blueprint.
- **OBSERVÉ PUBLIC** : visible dans une source publique ; ne prouve pas une capacité interne.
- **INCONNU / NON COMMUNIQUÉ** : information non fournie ; ne signifie pas que la ressource est absente.
- **À CONFIRMER** : élément à vérifier avec le responsable ou la documentation officielle.
- **BLOQUÉ** : ne peut pas être vérifié sans autorisation, accès ou réponse d’un responsable.

## 1. Ressources et actifs

| Domaine | État observé | Statut | Informations manquantes / contrôle requis |
|---|---|---|---|
| Dépôt de code du projet | Aucun dépôt ni URL transmis dans les pièces | INCONNU / NON COMMUNIQUÉ | URL, propriétaire, visibilité, branches, accès et droits ; ne pas créer de dépôt ni pousser du contenu sans instruction |
| GitHub officiel de l’entreprise | Les pages publiques consultées ne fournissent pas de lien confirmé ; la recherche ciblée a renvoyé un profil « EMSCompany » sans lien vérifiable à EM Consulting Benin | NON CONFIRMÉ | Demander un lien officiel ; ne pas attribuer ce profil ni auditer ses dépôts comme appartenant à l’entreprise |
| Code produit existant | Non renseigné | INCONNU / NON COMMUNIQUÉ | Langages, frameworks, versions, CI/CD, tests et responsable |
| Modèles existants | Aucun modèle interne préexistant ni artefact communiqué dans les sources projet. Depuis, un run exploratoire R5 assistant-side a produit des paramètres JSON sous `13_DATASETS_ET_RESULTATS/` (SRC-117); ce n’est pas un actif interne, modèle promu ou artefact déployable. L’utilisateur accepte les chiffres uniquement pour documentation raw-code-only (SRC-129/DEC-044). | INCONNU / NON COMMUNIQUÉ pour les ressources internes | Usage, format, framework, provenance, propriétaire et licence des actifs internes; droits/provenance amont et tout statut d’approbation restent à confirmer |
| Données et labels | Aucun jeu de données, échantillon ou schéma communiqué | INCONNU / NON COMMUNIQUÉ | Source, droits, sensibilité, juridiction, qualité, labels et règles d’accès |
| Kaggle | Mentionné comme outil connu du stagiaire | FOURNI comme mention uniquement | Compte, environnement, produits utilisés, limites/conditions actuelles et rôle dans le workflow |
| « Aginity » | Mentionné sans nom de produit détaillé | À CONFIRMER | Produit exact, version, éditeur, licence, fonction et usage réel ; ne pas deviner |
| CPU / GPU / RAM / stockage | Aucune configuration communiquée | INCONNU / NON COMMUNIQUÉ | Matériel local ou distant, quotas, accès GPU, limites de durée et stockage |
| Environnement d’entraînement | Aucun environnement indiqué | INCONNU / NON COMMUNIQUÉ | Local, notebook, serveur ou service autorisé ; comptes et politiques |
| Environnement de déploiement | Le prompt demande un déploiement réel contrôlé, mais aucune cible n’est identifiée | EXIGENCE FOURNIE / RESSOURCE INCONNUE | Propriétaire, isolation, permissions, réseau, URL, supervision et procédure de retrait |
| Sous-domaine | Un sous-domaine de l’entreprise est envisagé | FOURNI comme intention | Nom, DNS, certificat TLS, propriétaire, reverse proxy, exposition et approbation inconnus |
| Cloud / hébergement / serveur | Aucun fournisseur ou contrat communiqué | INCONNU / NON COMMUNIQUÉ | Fournisseur, localisation, budget, limites, accès admin, sauvegardes et responsabilité |
| Identité / SSO / RBAC | Aucune solution ni annuaire indiqué | INCONNU / NON COMMUNIQUÉ | Fournisseur, MFA, rôles, comptes techniques, gestion des sessions et révocation |
| Base de données | Aucun moteur ni schéma indiqué | INCONNU / NON COMMUNIQUÉ | Métadonnées, sauvegardes, migration, contrôle d’accès, rétention |
| Stockage d’artefacts | Aucun service indiqué | INCONNU / NON COMMUNIQUÉ | Volume, taille maximale, chiffrement, droits, versionnement et suppression |
| Registre / tracking | Aucun outil existant communiqué | INCONNU / NON COMMUNIQUÉ | Si un registre ou outil d’expériences existe, propriétaire et interface |
| CI/CD / registry de conteneurs | Non renseigné | INCONNU / NON COMMUNIQUÉ | Fournisseur, politiques, approbations, permissions et scans de dépendances |
| Monitoring / logs / alertes | Aucun outil ou processus communiqué | INCONNU / NON COMMUNIQUÉ | Sources de métriques, destinataires, seuils, conservation, accès et réponse |
| Sauvegarde / restauration | Non renseigné | INCONNU / NON COMMUNIQUÉ | Fréquence, rétention, chiffrement, tests de restauration et propriétaire |
| Intégrations internes | Le site public cite EM-CYBERSENTINEL AI et EM-DEVPILOT AI | OBSERVÉ PUBLIC seulement | Aucune interface, documentation ni demande d’intégration confirmée |
| Personnel / responsables | Directeur et stagiaire cités ; autres profils seulement hypothétiques | PARTIEL | Référents IT, données, sécurité, utilisateurs, approbateurs et exploitation à nommer |
| Budget / calendrier | Non communiqué | INCONNU / NON COMMUNIQUÉ | Plafond, date de soutenance/livraison, ressources et marges de manœuvre |

## 2. Garde-fous immédiats

1. Ne pas solliciter, télécharger ou intégrer une donnée interne sans autorisation explicite et règles de confidentialité.
2. Ne pas lancer de scan, test de pénétration, déploiement ou modification DNS sur les systèmes de l’entreprise sans périmètre écrit et autorisation du propriétaire.
3. Ne pas créer de comptes, sous-domaines, services payants ou dépôts au nom de l’entreprise sans validation.
4. Ne pas exécuter d’artefacts ou dépôts tiers non vérifiés.
5. Tout résultat synthétique ou simulé doit être étiqueté comme tel.

## 3. Scénario de repli minimal à étudier (non sélectionné)

Si l’inventaire interne reste indisponible, les phases ultérieures peuvent comparer un scénario de recherche autonome utilisant un dataset public dont les droits sont vérifiés ou des données synthétiques, une baseline d’entraînement peu coûteuse, un registre/tracking adapté au périmètre et un environnement isolé autorisé. Aucun outil, dataset ou fournisseur précis n’est retenu à ce stade ; l’exécution d’un prototype est soumise à l’approbation de la phase correspondante.

## 4. Source et prochaine mise à jour

Les statuts proviennent des fichiers de cadrage et des pages publiques listées dans `../01-pilotage/REGISTRE_SOURCES.md`. Compléter l’inventaire avec le directeur et les responsables compétents pendant R1 ; ne pas assimiler une cellule inconnue à une ressource absente.

---

## 5. Addendum — ressources publiques et contraintes pré-R2 (26 octobre 2026)

Cette section ajoute des résultats de recherche sans transformer les candidats publics en actifs internes ni sélectionner une ressource pour le projet.

| Domaine | Observation publique / recherche | Statut | Limites / action requise |
|---|---|---|---|
| Formations de l’entreprise | La page publique présente notamment bases de données/SQL, programmation, réseaux, Linux/Unix et sécurité. | OBSERVÉ PUBLIC — SRC-011 | Ne prouve pas le programme effectivement dispensé, les compétences de l’équipe projet ou les besoins du stagiaire. |
| Formulaire de contact | La page expose des champs nom, courriel, téléphone optionnel, sujet et message, avec des liens légaux. | OBSERVÉ PUBLIC — SRC-012 | Aucun formulaire soumis, aucun backend ou stockage vérifié ; ne pas utiliser ces données pour la démo. |
| Catalogue matériel | Un catalogue public affiche des produits et prix. | OBSERVÉ PUBLIC — SRC-013 | Ne prouve ni le stock, ni la propriété, ni l’accès du stagiaire à du matériel. CPU/GPU/RAM restent inconnus. |
| Dataset UCI Phishing Websites (2015) | 11 055 lignes, 30 caractéristiques entières, CC BY 4.0 avec attribution selon la fiche UCI. | CANDIDAT PUBLIC — SRC-025 | Pas de téléchargement/évaluation ; caractéristiques pré-calculées, dataset ancien, pas d’entrée URL brute démontrée. Aucun choix final. |
| Dataset UCI PhiUSIIL (2024) | 235 795 lignes, 54 caractéristiques, CC BY 4.0 avec attribution ; certaines caractéristiques proviennent de pages web. | CANDIDAT PUBLIC CONDITIONNEL — SRC-026/027 | Pas de téléchargement/test ; vérifier la provenance et les risques de fuite signalés par SRC-045 avant R5. |
| Kaggle | Conditions actives consultées limitent les Services à l’usage personnel/interne/non commercial et excluent l’usage au bénéfice d’un tiers. | RECOMMANDATION : NE PAS UTILISER POUR LE BÉNÉFICE DE L’ENTREPRISE SANS EXCEPTION — SRC-021 | Revalider conditions/contrat ; aucun compte, quota GPU ou notebook vérifié. |
| Aginity/Coginiti | L’éditeur indique qu’Aginity Workbench n’est plus téléchargeable/licenciable ; Coginiti Data Workbench est un outil SQL/données. | RECHERCHE PUBLIQUE RÉSOLUE — SRC-023/024 | Produit réellement installé ou usage du stagiaire inconnus ; ce n’est pas une plateforme MLOps. |
| MLflow, Kubeflow Pipelines, BentoML, FastAPI | Documentations, dépôts, licences principales et releases publiques comparés. | CANDIDATS DOCUMENTAIRES — SRC-031 à SRC-043 | Aucun n’est confirmé dans l’organisation ; aucun code installé/testé ; pas d’audit de sécurité complet ; aucun choix de stack. |
| Projet GitHub étudiant / audit communautaire | Deux dépôts publics montrent un exemple pédagogique de pipeline et un signal de contrôle PhiUSIIL. | ÉLÉMENTS ILLUSTRATIFS / PISTE — SRC-044/045 | Pas clonés/exécutés ni audités ; ne pas réutiliser leur code ou traiter leurs conclusions comme vérifiées. |
| Dépôt personnel | Règle utilisateur : aucun secret, dataset privé, information confidentielle/propriétaire de l’entreprise sans autorisation explicite. | GARDE-FOU UTILISATEUR — DEC-009 | Ne prouve pas une propriété de dépôt par EM Consulting et n’autorise pas à y pousser du contenu d’entreprise. Aucun dépôt créé/modifié ici. |
| Droit et protection des données | Textes SGG 2017-20/2020-35, Code en version 2018 et ressources APDP repérés. | RECHERCHE PRÉLIMINAIRE — SRC-014 à SRC-020 | Version consolidée, articles applicables, formalités et obligations du scénario réel restent à analyser en R2 ; aucune conformité affirmée. |

Les actifs internes — modèles, jeux de données, dépôts d’entreprise, services, APIs, CI/CD, registry, stockage, IAM, serveurs, comptes, GPU, sauvegardes, budget, calendrier et propriétaires — restent **INCONNUS / NON COMMUNIQUÉS** sauf information expressément fournie. La recherche publique ne vaut pas inventaire interne.

La section 3 antérieure décrivait le scénario de repli sans candidat précis. Le présent addendum propose des candidats de recherche, mais **aucun dataset, outil, fournisseur, environnement ou architecture n’est sélectionné**. R2 n’est pas commencée ; l’inventaire reste partiel pour validation interne.
