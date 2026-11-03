# R13 — Spécification UX préliminaire

**État au :** 28 octobre 2026  
**Statut :** `IN PROGRESS — DOCUMENTATION PRÉLIMINAIRE / REVIEW REQUIRED`; aucun parcours critique n’est approuvé.  
**Autorisation :** DEC-054 / SRC-201; recherche documentaire limitée aux sources officielles d’accessibilité SRC-202–204.  
**Dépendances :** R1, R3, R7–R8 et R12 restent partiellement ouvertes; utilisateurs, rôles effectifs, identité visuelle, langue de l’interface, priorités et cible restent inconnus.  
**Décisions :** aucune persona réelle, permission, design system, identité graphique, interaction, conformité légale ou interface finale choisie.

> Cette spécification transforme les objectifs R1/R3 et les garde-fous R7/R8/R12 en parcours et états d’interface **candidats**. Elle ne décrit pas un produit existant. Les rôles sont des capacités de R12, non des personnes ou droits confirmés. Les maquettes liées sont du texte, sans code ni service.

## 1. Portée et statut de preuve

### Ce que R13 produit

- Parcours opérateur prioritaires **à valider**, avec acteur confirmé ou explicitement inconnu, tâche, préconditions, état visible, action, erreurs et garde-fous.
- Règles d’affichage qui séparent `PROPOSÉ`, `BLOQUÉ`, `NON EXÉCUTÉ`, `SIMULÉ`, réel contrôlé non-production éventuel, production non approuvée, `INCONNU`, `AUCUNE DONNÉE`, erreur, état obsolète et zéro réellement mesuré.
- Principes de confirmation pour décisions/actions sensibles afin qu’aucun score, statut, test ou clic ne décide ou n’exécute automatiquement une promotion.
- Critères d’accessibilité observables fondés sur WCAG 2.2, avec résultat `REVIEW REQUIRED / NOT RUN` tant qu’aucune interface implémentée n’existe.
- Parcours et wireframes conceptuels, plus un registre prêt à recevoir des observations après autorisation.

### Ce que R13 ne produit pas

- Aucune interface, frontend, prototype exécutable, design token, logo, compte Figma, dépôt, service, endpoint, donnée, test d’accessibilité d’implémentation ou changement de système.
- Aucun entretien, recrutement, test avec utilisateur, enregistrement audio/vidéo, collecte de préférence ou constat d’usabilité. Les utilisateurs disponibles, leur rôle et la permission de les solliciter ne sont pas établis; revue utilisateur `NOT RUN`.
- Aucune décision d’approbation ou d’exécution réelle. R7 conserve ses gates; une intention, confirmation visuelle ou maquette n’autorise pas un déploiement.
- Aucune adoption d’un design system ni recherche de dépôt GitHub : à ce stade, aucun frontend, framework ou système visuel n’est sélectionné et une revue de licence/maintenance ne serait pas pertinente. Si un candidat devient nécessaire, une recherche read-only ciblée devra être autorisée et enregistrée avant toute adoption.

La langue française de cette documentation ne confirme pas la langue/locale du produit. R5 reste `RAW_CODE_ONLY`; `result=-1/1` demeure opaque. C1/C0 et les métriques R3 ne deviennent pas des exigences UX approuvées.

## 2. Base documentaire et règles d’interprétation

| Base existante | Conséquence UX candidate | Ce qu’elle ne valide pas |
|---|---|---|
| R1 — besoin général de traçabilité, démonstration simulée et déploiement contrôlé; utilisateurs internes non confirmés. | La première tâche est d’identifier le mode et l’état avant d’agir; montrer les éléments de preuve et l’autorité attendue. | Un persona, une audience, une tâche quotidienne ou une permission réelle. |
| R3 — `O-01` traçabilité et `O-04` séparation évaluation/promotion; C1/C0 ne sont que des candidats documentaires. | Afficher version, preuves et limites; séparer évaluation, revue et intention d’action. | Une classe métier, métrique cible, utilisateur du modèle ou seuil accepté. |
| R7 — simulation, démo réelle contrôlée et production sont distinctes; aucune action de cible n’est autorisée par les maquettes. | Le mode doit être visible et répété aux points de décision; l’intention de déploiement ne doit pas ressembler à un lancement. | Un environnement, endpoint, opérateur ou rollback réel. |
| R8 — mesure zéro, absence, retard, erreur et estimation sont des états différents. | Afficher valeur, dénominateur, fenêtre et état de couverture; ne jamais traduire `NO_DATA` en `0` ou « sain ». | Une télémétrie réelle, un seuil ou un owner. |
| R12 — rôles `Reader`, `Submitter`, `Reviewer`, `Approver`, `Operator`, administrateur et identité de service proposés seulement. | Chaque tâche ci-dessous utilise un rôle candidat explicitement noté **NON CONFIRMÉ**; l’identité et l’autorité doivent être vérifiées hors de l’écran. | Une organisation, un IdP/RBAC, des comptes ou des acteurs existants. |

Références officielles consultées : WCAG 2.2, W3C Recommendation datée du **12 décembre 2024** (SRC-202, version stable); présentation WAI des versions et mises à jour WCAG, consultée le 28 octobre 2026 (SRC-203); WAI-ARIA Authoring Practices Guide, modèle de dialogue modal, page consultée le 28 octobre 2026 (SRC-204). L’APG est un guide de conception supplémentaire, non une norme de conformité. Le W3C décrit les critères WCAG comme testables et encourage l’usage de la version la plus récente; cela ne détermine ni une obligation locale ni le niveau contractuel du projet. [WCAG 2.2 — version datée](https://www.w3.org/TR/2024/REC-WCAG22-20241212/) · [Vue WAI des versions](https://www.w3.org/WAI/standards-guidelines/wcag/) · [APG — dialogue modal](https://www.w3.org/WAI/ARIA/apg/patterns/dialog-modal/).

**Position R13 :** WCAG 2.2 niveaux A/AA est une **référence candidate de vérification**, pas une cible de conformité approuvée et pas une déclaration de conformité. Juridiction, obligations applicables, utilisateurs et niveau cible restent à confirmer. Les critères ci-dessous sont transformés en contrôles testables ou explicitement `REVIEW REQUIRED`.

## 3. Acteurs et attribution des rôles

Aucun acteur opérationnel n’est confirmé (R1/Q-008, R12/Q-054). Une capacité logique n’accorde ni accès ni pouvoir de décision. Avant toute conception exécutable, il faudra nommer le répondant de chaque action, le scope d’accès, la séparation des fonctions et la procédure de délégation.

| Capacité candidate | Tâches UX auxquelles elle pourrait être associée | Statut de confirmation |
|---|---|---|
| `Reader` | Consulter un résumé, une fiche de run, les événements visibles et les erreurs sûres. | **NON CONFIRMÉE** — aucun utilisateur, scope ou droit objet identifié. |
| `Submitter` | Préparer une demande, enregistrer une référence ou demander une revue. | **NON CONFIRMÉE** — aucun auteur/habilitation métier identifié. |
| `Reviewer` | Examiner les preuves et relever les éléments manquants. | **NON CONFIRMÉE** — existence, indépendance et accès aux preuves inconnus. |
| `Approver` | Enregistrer une décision limitée à une version et à un usage explicitement autorisés. | **NON CONFIRMÉE** — autorité/mandat inconnus; un score ou rôle affiché ne prouve pas le pouvoir. |
| `Operator` | Suivre un travail, demander une annulation/arrêt ou préparer une intention conditionnelle. | **NON CONFIRMÉE** — personne, disponibilité, environnement et procédures inconnus. |
| `Administrator` / identité de service | Administrer une configuration ou effectuer une tâche automatisée si ces fonctions sont retenues. | **NON CONFIRMÉE** — aucun admin, service, identifiant ou accès confirmé; ne pas créer en R13. |

Une même personne pourrait éventuellement porter plusieurs rôles dans un scénario restreint, mais aucun cumul ou remplacement de séparation n’est supposé. Les titres « ingénieur MLOps », « analyste », « client » ou « approbateur sécurité » restent des hypothèses R1, pas des personas validés.

## 4. Parcours candidats et priorité provisoire

Les priorités `P0/P1` ci-dessous expriment seulement l’ordre de travail documentaire pour réduire les confusions et erreurs. Elles ne représentent ni fréquence observée, ni priorité métier approuvée.

| Priorité documentaire | Acteur associé à la tâche | Tâche / état de départ | Action candidate | Erreur/état à rendre visible | Garde-fou | Trace et statut |
|---|---|---|---|---|---|---|
| P0 | `Reader` ou `Operator` — rôle **NON CONFIRMÉ** | Vérifier ce qui est proposé, bloqué, non exécuté, simulé ou réellement observé. | Ouvrir le résumé de cycle et la fiche d’état. | `UNKNOWN`, `NOT RUN`, `BLOCKED`, `SIMULATED`, `NO_DATA`, `STALE`, `QUERY_ERROR`, zéro mesuré. | Mode/état textuels toujours visibles; pas de couleur seule; mesure = unité + fenêtre + dénominateur. | R1, R7, R8, R12; candidat à revue. |
| P0 | `Submitter` — rôle **NON CONFIRMÉ** | Préparer une demande liée à des références/versions exactes; état initial `DRAFT/NOT SUBMITTED`. | Vérifier scope, mode, références, limites et autorisation; soumettre seulement une demande documentaire/simulée si autorisée ultérieurement. | Validation, conflit de version, permission refusée, précondition absente, résultat de soumission inconnu après timeout. | Résumé avant envoi; même demande/idempotency key en cas d’issue inconnue; aucun lancement automatique. | R3 `O-01/O-02`, R12 API; aucun run demandé en R13. |
| P0 | `Reader` / `Operator` — rôles **NON CONFIRMÉS** | Comprendre le statut d’une tâche et ses preuves sans inférer un succès métier. | Consulter une fiche de run avec mode, sources/version, heure réellement mesurée, preuve et limites. | `SUCCEEDED` technique distinct d’approbation; métrique absente distincte de zéro; donnée périmée distincte d’absence. | Chaque valeur a source, période/support, statut de couverture et limitations; résultats R5 sémantiquement opaques. | R3 `O-01`, R8, R12; contenu synthétique non ajouté. |
| P0 | `Reviewer` / `Approver` — rôles **NON CONFIRMÉS** | Examiner une version exacte, preuve, limites et scope de revue; état `PENDING_REVIEW` seulement si adopté. | Comparer dossier/conditions puis demander correction, refuser ou enregistrer une décision si l’autorité est vérifiée. | Preuve absente, rôle non autorisé, version modifiée, conflit, critère non satisfait. | Aucun choix pré-sélectionné; approbation séparée de l’évaluation et de la production; aucune décision auto par score/test/tag. | R3 `O-04`, R7, R12; décision métier non reçue. |
| P0 | `Operator` / `Submitter` — rôles **NON CONFIRMÉS** | Préparer une intention conditionnelle; mode de départ et cible connus seulement si l’owner les fournit. | Consulter une revue récapitulative et, au maximum, enregistrer une intention documentaire. | Cible/owner/mode/autorisation manquant → `BLOCKED`; production → `NOT APPROVED`; issue d’enregistrement inconnue → ne pas redoubler. | « Enregistrer une intention » n’est jamais « déployer »; aucune action réelle n’est disponible dans le concept R13. | R7 gates, R12 `DeploymentIntent`; aucune cible choisie. |
| P1 | `Operator` — rôle **NON CONFIRMÉ** | Une tâche est active ou son issue est inconnue. | Demander une annulation si cette capacité est finalement retenue; relire l’état avec le même identifiant. | `CANCEL_REQUESTED`, déjà terminal, non interruptible, timeout à issue inconnue. | Indiquer que l’annulation est une demande et non une garantie d’arrêt; ne pas soumettre une deuxième commande aveuglément. | R6/R12; états d’annulation non adoptés. |
| P1 | `Reader` ou `Submitter` — rôle **NON CONFIRMÉ** | Page vide, filtre sans résultat, accès refusé ou dépendance indisponible. | Réduire/retirer un filtre autorisé, consulter un identifiant visible, réessayer seulement si le contrat le permet. | `EMPTY`, `NOT_FOUND_OR_NOT_VISIBLE`, `FORBIDDEN`, `DEPENDENCY_UNAVAILABLE`. | Ne pas divulguer l’existence d’objets hors scope; rendre la prochaine action compréhensible et sûre. | R12 erreurs; aucune ressource ou permission réelle. |

### 4.1 Parcours P0-A — vérifier mode, état et preuve

1. **Acteur :** `Reader` ou `Operator` candidat, titulaire inconnu.
2. **Tâche :** savoir ce qui est réellement arrivé, ce qui est simulé et ce qui n’a pas été exécuté.
3. **Entrée :** résumé de cycle ou référence d’opération visible dans le scope autorisé; la source de cet état doit être explicitement indiquée.
4. **Écran/ordre d’information :** bandeau de mode/état; objet/version; horodatage mesuré ou absence de mesure; preuve; limites/erreurs; action possible.
5. **États/erreurs :** aucun historique = « Aucun enregistrement dans ce périmètre », pas « aucun run n’existe »; `UNKNOWN` ne devient jamais zéro; simulation porte la mention « SIMULÉ — AUCUNE EXÉCUTION RÉELLE ».
6. **Action :** lire la preuve ou demander clarification; aucune action de déploiement depuis le résumé.
7. **Critère de compréhension à valider :** l’utilisateur peut distinguer la nature simulée, bloquée, réelle ou inconnue sans s’appuyer sur la couleur.
8. **Statut :** parcours candidat; aucune revue utilisateur exécutée.

### 4.2 Parcours P0-B — soumettre ou suivre une demande

1. **Acteur :** `Submitter` candidat, non confirmé.
2. **Tâche :** préparer une demande sur des versions explicites et comprendre ce qui arrivera après validation.
3. **Avant l’action :** afficher les références exactes, mode, scope, effet prévu, autorisation référencée et préconditions manquantes.
4. **Confirmer :** résumé des effets; bouton d’envoi libellé par l’action (« Soumettre la demande »), non « Exécuter » si l’effet n’est pas l’exécution. Si `BLOCKED`, aucune soumission trompeuse n’est présentée comme acceptée.
5. **Après :** reçu distinct de run démarré; état `ACCEPTED` n’est pas réussite. En cas de timeout, montrer « État de la demande non confirmé — relire la même demande avant de réessayer ».
6. **Accessibilité :** erreurs associées aux champs, instructions visibles avant envoi, message de statut annoncé sans déplacer le focus de façon inattendue.
7. **Statut :** aucune demande/run R13; opération future soumise aux gates R5/R6/R7/R12.

### 4.3 Parcours P0-C — examiner une version et enregistrer une décision

1. **Acteur :** `Reviewer` pour l’examen; `Approver` seulement si son autorité est vérifiée. Les deux sont inconnus.
2. **Tâche :** examiner une version précise, les preuves, la portée demandée, les limites et les éléments non exécutés.
3. **Information prioritaire :** référence immuable; mode; données/code/configuration/environnement référencés; résultats réellement calculés et leurs dénominateurs; preuve manquante; restrictions et cible envisagée.
4. **Erreurs :** version obsolète → recharger/relire; preuve insuffisante → `BLOCKED/NEEDS REVIEW`; rôle non autorisé → pas de commande de décision; un résultat simulé reste distinct de l’évaluation réelle.
5. **Décision :** options conceptuelles « Demander des informations », « Refuser », « Approuver pour [scope précis] »; aucun choix par défaut, aucun accord implicite. Les décisions production/démo sont séparées.
6. **Statut :** aucune décision ou approbation R13; ne pas créer une identité ou un justificatif factice.

### 4.4 Parcours P0-D — préparer une intention, sans lancer d’action réelle

1. **Acteur :** `Submitter`/`Operator` candidat, non confirmé; approbateur et propriétaire de cible inconnus.
2. **Tâche :** comprendre la différence entre une intention de déploiement et l’exécution réelle.
3. **Écran de revue :** version exacte; cible et environnement; mode; scope/traffic/données; owner/opérateur; autorisation; durée/expiration; arrêt/rollback; éléments manquants.
4. **État actuel de conception :** cible et autorités non connues → `BLOCKED / NOT AUTHORIZED`; production → `NOT APPROVED`. Le bouton d’action réelle n’est pas représenté comme disponible.
5. **Action autorisée par la maquette :** aucune; le wireframe peut montrer seulement une intention désactivée ou un lien vers les préconditions documentaires.
6. **Statut :** ni intention réelle ni opération créée; R7 gates inchangés.

## 5. Langage des états et microcopie candidate

Le texte doit nommer **ce qui est connu et sa source**, pas transformer une absence en verdict. Les chaînes ci-dessous sont exemples de langage, pas texte produit approuvé. L’interface doit toujours offrir un équivalent textuel; couleur ou icône seule est insuffisante.

| État logique | Libellé principal possible | Explication/action attendue | Ne pas afficher comme |
|---|---|---|---|
| Proposition non autorisée | `PROPOSÉ — NON APPROUVÉ` | « Cette étape est une proposition. Aucune action réelle n’a été exécutée. » | `Prêt`, `Validé`, badge vert. |
| Précondition/permission manquante | `BLOQUÉ` | « Une précondition ou une autorisation manque. Consultez le détail autorisé ou contactez le responsable. » | Une erreur technique réussie ou un état temporaire à contourner. |
| Pas de tentative | `NON EXÉCUTÉ` | « Aucun run n’a été exécuté pour cette référence. Aucun résultat n’est disponible. » | `0`, `Échec`, ou une fiche de run fictive. |
| Travail synthétique | `SIMULÉ — PAS UN RÉSULTAT RÉEL` | « Sortie produite dans un scénario simulé; elle ne prouve pas un run, une qualité ou un déploiement réel. » | `Réussi`, « sain » ou « déployé ». |
| Exécution réelle contrôlée éventuelle | `RÉEL — NON-PRODUCTION` + identifiant de preuve | Afficher mode, cible/owner et horodatage réellement mesurés; seulement après permission et preuves. | Simulation, production, ou actif dans l’état actuel du projet. |
| Production | `NON APPROUVÉ` tant que la décision n’est pas prouvée | Aucun bouton d’exécution; rappeler qu’un gate distinct est requis. | `Prêt pour la production` par inférence d’un score. |
| Valeur inconnue | `INCONNU` | « Aucun fait ou résultat vérifié pour cette donnée. » | `0`, `Non`, `Échec`, `Conforme`. |
| Mesure nulle observée | `0` + unité, dénominateur, fenêtre et source | Exemple de forme seulement : `0 erreurs / N requêtes pendant [fenêtre mesurée]`. | `Aucune donnée` ou zéro sans couverture/dénominateur. |
| Aucune donnée | `AUCUNE DONNÉE` | « La source n’a fourni aucune mesure pour [période]. L’état du service n’est pas déduit. » | `0` ou `Sain`. |
| Mesure ancienne | `OBSOLET / NON ACTUALISÉ` | Montrer l’âge réel de la dernière mesure et l’action de vérification autorisée. | Un état courant/vert. |
| Erreur de collecte | `ERREUR DE MESURE` | Dire que l’observation n’a pas abouti; garder le résultat séparé de l’état métier. | `0`, `NO DATA` ou `FAILED` du run, si ces faits ne sont pas prouvés. |
| Échec technique mesuré | `ÉCHEC` + catégorie sûre | Afficher opération, référence, moment et prochaine étape permise; garder l’erreur brute protégée. | Rejet de modèle ou décision métier, sauf si elle existe séparément. |

Éviter une couleur d’état isolée, un spinner qui suggère une exécution réelle, un badge `PASS` pour une simulation ou des verbes ambigus (« lancer », « publier », « valider »). Les contenus doivent distinguer le statut de l’opération, l’autorisation, l’approbation humaine et le résultat mesuré.

## 6. États vides, erreurs et récupération sûre

| Situation | Message conceptuel | Action sûre | Risque à éviter |
|---|---|---|---|
| Aucun résultat dans le filtre | « Aucun enregistrement visible pour ces filtres. Cela ne permet pas de conclure qu’il n’existe rien hors de ce périmètre. » | Ajuster les filtres autorisés ou vérifier scope/période. | Affirmer « aucun run n’a eu lieu ». |
| État non vérifié | « État inconnu — aucune mesure ou preuve vérifiée n’est disponible. » | Voir la source attendue ou contacter le rôle responsable, s’il est désigné. | Remplacer par zéro, succès ou échec. |
| Non exécuté | « Non exécuté — aucun résultat de travail n’est disponible. » | Revenir à la demande ou à ses préconditions. | Afficher un score vide comme 0. |
| Bloqué par une précondition | « Bloqué — action indisponible tant qu’une autorisation ou une précondition n’est pas satisfaite. » | Montrer les étapes manquantes non sensibles; escalade vers un rôle confirmé. | Conseiller de changer de rôle, ignorer le contrôle ou réessayer. |
| Accès interdit / objet non visible | « Ressource introuvable ou non visible dans votre scope. » si une réponse indifférenciée est requise. | Vérifier la référence et demander les droits par le processus approuvé. | Confirmer l’existence d’un objet caché. |
| Version conflictuelle | « L’état a changé depuis son affichage. Rechargez avant toute nouvelle décision. » | Relire l’état et comparer les versions; décider explicitement. | Écraser ou fusionner automatiquement. |
| Timeout avec issue inconnue | « Réponse non reçue; l’issue de la même demande n’est pas confirmée. » | Rechercher le même identifiant/clé avant toute nouvelle soumission. | Créer une seconde action à l’aveugle. |
| Dépendance indisponible | « Une dépendance n’a pas répondu; l’état affiché peut être incomplet. » | Indiquer si le retry est permis par contrat; sinon escalade documentée. | Répéter une action non idempotente ou déclarer la tâche réussie. |
| Mesure `0` observée | Afficher `0`, le dénominateur, la fenêtre et la source mesurée. | Permettre d’examiner le support et la fraîcheur. | Confondre zéro mesuré, absence de trafic et panne de collecte. |

Les messages doivent être concis mais inclure un repère de support (titre, champ, période, référence) et une prochaine étape raisonnable. Les détails techniques sensibles, valeurs d’entrée, traces complètes, secrets et objets non visibles ne sont jamais un message de récupération.

## 7. Confirmations et actions sensibles

Les confirmations proposées sont des garde-fous d’interface en plus d’une autorisation côté service. Un bouton ou une case ne constitue jamais une permission, une approbation ou une trace suffisante.

| Action candidate | Confirmation UX requise si la capacité est autorisée | Informations à résumer avant confirmation | État R13 |
|---|---|---|---|
| Soumettre une demande de travail | Oui, résumé explicite avant soumission; distinguer demande, acceptation et exécution. | Références/version, scope, mode, effet attendu, limites, autorisation. | Seulement conceptuel; aucun run demandé. |
| Enregistrer une décision de revue | Oui, confirmation de version exacte et de portée; afficher les options sans préselection. | Version, preuves/limites, usage approuvé, autorité et date. | Aucun pouvoir/acteur confirmé. |
| Enregistrer une intention de déploiement | Oui, confirmation qui nomme explicitement « intention seulement ». | Version, cible envisagée, mode, owner, conditions, expiration, arrêt/rollback. | Cible inconnue; intention désactivée dans le wireframe. |
| Exécuter un déploiement réel / production | Confirmation ne suffit pas; gate de permission, owner et procédure distincte. | Opération, cible, scope, données/traffic, fenêtre, approbation, plan d’arrêt. | **Non autorisé, hors R13; aucune commande représentée comme active.** |
| Annuler/interrompre un travail | Demander confirmation seulement après explication des effets; afficher que l’arrêt peut être best-effort. | Référence de travail, état courant, conséquences/effets non annulés. | Capacité non validée; pas d’annulation réelle. |
| Retirer/rollback/supprimer | Porte distincte, confirmation et pouvoir spécifique; non accessible par simple lien de statut. | Version source/cible, impact, réversibilité, owner, preuve de retour. | R7 gate distinct; non exécuté. |

Principes de confirmation : aucune valeur présélectionnée; intitulés spécifiques (`Refuser cette version`, `Demander des changements`, `Enregistrer une intention`); action non réversible précédée d’un résumé; possibilité accessible d’annuler/revenir avant confirmation; texte qui distingue conséquence et portée; journaliser uniquement si un système autorisé le permet. Un modal n’est pas automatique : privilégier une page récapitulative/étape explicite si le contenu est complexe. Si un dialogue modal est retenu, vérifier le modèle APG et le comportement réel au clavier/lecteur d’écran.

## 8. Critères d’accessibilité candidats et vérifications

Les contrôles sont formulés pour être testés sur une future interface. La colonne `résultat actuel` reste `REVIEW REQUIRED / NOT RUN` puisqu’aucun frontend ni composant testable n’existe. L’APG est complémentaire aux critères WCAG; elle ne remplace pas une évaluation d’accessibilité.

| ID de revue | Référence et contrôle testable proposé | Test ultérieur | Résultat R13 |
|---|---|---|---|
| A11Y-01 | WCAG 1.3.1 et 2.4.6 : titres, sections, tableaux et formulaires ont une structure/étiquette informative; l’ordre visuel reflète l’ordre de lecture. | Inspecter les parcours au clavier et avec lecteur d’écran; vérifier l’association labels/champs et les noms de table/colonnes. | `REVIEW REQUIRED / NOT RUN`. |
| A11Y-02 | WCAG 1.4.1 : aucun statut, erreur, mode ou priorité n’est communiqué par la couleur seule; texte explicite et indicateur secondaire cohérent. | Parcourir les états en niveaux de gris et en lecteur d’écran; vérifier les libellés `SIMULÉ`, `BLOQUÉ`, `INCONNU`, `0 mesuré`. | `REVIEW REQUIRED / NOT RUN`. |
| A11Y-03 | WCAG 1.4.3 niveau AA : contraste texte/fond d’au moins 4,5:1 pour le texte normal et 3:1 pour le grand texte, selon définitions/exceptions normatives. | Mesure automatique puis revue visuelle des écrans/états, y compris focus, erreurs et badges. | `REVIEW REQUIRED / NOT RUN`; palette inconnue. |
| A11Y-04 | WCAG 1.4.11 niveau AA : contraste des composants d’interface/indicateurs visuels non textuels pertinents contre les couleurs adjacentes. | Mesurer les éléments qui identifient contrôles, focus, sélection et états; appliquer les exceptions WCAG pertinentes. | `REVIEW REQUIRED / NOT RUN`. |
| A11Y-05 | WCAG 2.1.1 et 2.1.2 : tâches, menus, filtres, confirmation et annulation opérables au clavier; aucune impasse clavier. | Effectuer chaque parcours P0 sans souris; vérifier entrée/sortie de chaque dialogue/contrôle. | `REVIEW REQUIRED / NOT RUN`. |
| A11Y-06 | WCAG 2.4.3, 2.4.7 et 2.4.11 niveau AA : focus dans un ordre logique, toujours visible et non masqué par un bandeau/élément créé. | Parcours complet avec Tab/Shift+Tab, agrandissement et éléments fixes; relever focus perdu/masqué. | `REVIEW REQUIRED / NOT RUN`. |
| A11Y-07 | WCAG 2.5.8 niveau AA : cibles au moins 24 × 24 pixels CSS, sauf exceptions du critère. | Mesurer les contrôles tactile/pointeur et vérifier exceptions; aucun contrôle critique trop rapproché dans les wireframes finaux. | `REVIEW REQUIRED / NOT RUN`; aucune plateforme choisie. |
| A11Y-08 | WCAG 2.5.7 niveau AA : si une tâche utilise le glisser-déposer, fournir une alternative simple au pointeur; aucune tâche critique ne doit dépendre du drag seul. | Réaliser l’action sans mouvement de glissement. | Pas de drag proposé; résultat d’implémentation `REVIEW REQUIRED`. |
| A11Y-09 | WCAG 3.3.1/3.3.2/3.3.3 : erreur identifiée en texte, champs étiquetés avant saisie, correction/suggestion sûre lorsqu’elle est connue; l’erreur ne dépend pas d’une couleur. | Soumettre chaque état de formulaire invalide au clavier/lecteur d’écran; vérifier association et conservation des valeurs. | `REVIEW REQUIRED / NOT RUN`. |
| A11Y-10 | WCAG 4.1.3 niveau AA : les messages de statut asynchrones/erreurs peuvent être déterminés programmatiquement et annoncés sans prise de focus inutile. | Vérifier annonces de mise à jour, changement d’état, absence/retard et résultat de commande avec lecteurs d’écran. | `REVIEW REQUIRED / NOT RUN`. |
| A11Y-11 | WCAG 3.3.7/3.3.8, si formulaire d’authentification ou répétition de données entre dans le scope : éviter re-saisie non nécessaire; vérifier les solutions accessibles d’authentification. | Seulement après décision sur identité/login; tester l’authentification et le parcours complet. | Hors maquette actuelle; **REVIEW REQUIRED** si le scope change. |
| A11Y-12 | APG dialogue modal, si modal retenu : nom/titre accessible, focus entrant et maintenu, `Tab`/`Shift+Tab`, sortie (`Escape` ou bouton visible) et retour logique du focus; action la moins destructive prioritaire quand adaptée. | Test manuel clavier + lecteur d’écran; valider que la modal se comporte réellement comme telle pour tous. | Aucun modal sélectionné; **REVIEW REQUIRED**. |
| A11Y-13 | Lisibilité et charge cognitive : phrases courtes, termes cohérents, tableaux non surchargés, unités/dénominateurs proches des mesures, absence de jargon inexpliqué. | Revue cognitive avec opérateurs représentatifs et permission; comparer les confusions et reformulations. | Aucun utilisateur consulté; `NOT RUN`. |

WCAG n’est pas la seule preuve d’accessibilité : la revue automatisée seule ne suffit pas. Il faudra combiner contrôles automatisés, inspection manuelle, clavier, technologies d’assistance et retour de personnes concernées si disponibles et avec consentement/permission. Aucun résultat n’est déclaré `PASS` en R13.

## 9. Architecture d’information et principes d’interface

1. **Mode en premier :** rendre le mode et l’environnement visibles dans le bandeau de page, les pages de détail, les étapes de confirmation et le résultat; ne pas les cacher dans une infobulle.
2. **État avec preuve :** nommer l’état, sa source, son heure/fraîcheur et les champs inconnus; l’état visuel ne remplace pas l’événement ou la preuve.
3. **Distinguer couches :** demande reçue, run en cours/terminé, résultat mesuré, revue humaine, approbation, intention et action réelle sont des états/événements distincts.
4. **Une tâche principale à la fois :** regrouper actions par finalité; afficher le détail technique secondaire à la demande sans cacher les préconditions critiques.
5. **Récupération sûre :** toute erreur critique propose une prochaine étape non destructive; pas d’action automatique sur statut, métrique ou échec de télémétrie.
6. **Réversibilité et confirmation :** faire apparaître impact et scope avant action; séparer enregistrer une intention de l’exécuter; annuler/revenir à une étape précédente doit rester compréhensible.
7. **Pas de cible implicite :** ne pas proposer « latest », environnement par défaut, destinataire précoché ou mode de production implicite.
8. **Accessibilité et adaptation :** contenu en texte, mise en page réactive à confirmer selon device, langue/locale/timezone et préférences utilisateur inconnus; ne pas dépendre de hover, couleur, glissement ou mémoire seule.

## 10. Wireframes, observation et revue

- Les [parcours et wireframes textuels](R13_PARCOURS_OPERATEURS_WIREFRAMES.md) illustrent la hiérarchie et les garde-fous; ils n’engagent aucun design visuel ou frontend.
- Le [registre d’observations/revue](R13_REGISTRE_OBSERVATIONS_REVUE.md) est préparé mais ne contient aucun résultat d’utilisateur. Sessions, consentement, disponibilité et permission sont `NOT CONFIRMED`; aucun contact ni test n’a eu lieu.
- Avant une revue humaine future, il faudra définir le participant/rôle, les tâches, la permission de sollicitation, le consentement, la politique de notes/enregistrements, les données autorisées et la procédure d’arrêt. Par défaut, notes minimales anonymisées; aucun enregistrement audio/vidéo sans accord distinct.
- Scénarios de revue candidats : expliquer le mode simulé/réel; différencier `0` de `NO_DATA/UNKNOWN`; identifier une action bloquée et la prochaine étape sûre; retrouver la preuve d’une version; distinguer une décision de revue d’une intention de déploiement. Réussite/échec de compréhension ne sera pas inventé; observations et limites seront consignées.

## 11. Traçabilité, questions et risques

| Élément UX | Base existante / risque | Conséquence pour R13 |
|---|---|---|
| Modes simulé/réel/production et confirmations | R1, R7; RSK-051–053 et RSK-070/071. | Étiquetage textuel répété; blocage explicite; aucun bouton d’action réelle dans les wireframes. |
| Preuves, états mesurés, erreurs et absence de données | R3 `O-01/O-04`, R8, R12; RSK-054 et RSK-070/073. | Valeur, support, fenêtre, statut et limites affichés séparément; zero != no data/unknown. |
| Attribution de la tâche et autorité | R1/Q-008, R12/Q-054, RSK-064/066 et RSK-069. | Chaque acteur/tâche est indiqué `NON CONFIRMÉ`; ne pas créer de persona ou permission. |
| Tâches d’approbation et actions sensibles | R3 `O-04`, R7 gates, R12 `ReviewDecision/DeploymentIntent`; RSK-071. | Action spécifique, résumé/confirmation, aucune décision automatique, production bloquée. |
| Accessibilité et compréhension | WCAG 2.2/SRC-202/203 et APG/SRC-204; RSK-072/073. | Critères testables fournis mais tous `NOT RUN/REVIEW REQUIRED`; pas de claim conformité. |
| Revue par de vrais utilisateurs | R1 indique absence d’entretiens et d’utilisateurs confirmés; RSK-074. | Aucune session ou observation simulée; revue future exige disponibilité, permission et consentement. |

Questions ouvertes ajoutées au registre : Q-059 à Q-064. Elles couvrent les priorités/personas, l’autorité des rôles, la disponibilité/permission de revue, langue/identité visuelle/localisation, cible d’accessibilité et plateformes, ainsi que les actions/modes nécessitant confirmation. Elles ne résolvent pas Q-001, Q-008, Q-031, Q-053–058 ni les dépendances R1/R3/R7/R8/R12.

### Critères de sortie R13 — état actuel

| Critère | État à la rédaction |
|---|---|
| Acteur, tâche, état, action, erreur et garde-fou explicités pour les parcours P0 | **DOCUMENTÉ COMME CANDIDAT; acteur réel non confirmé.** |
| Proposé, bloqué, simulé, réel, production, zéro et inconnu séparés | **DOCUMENTÉ; aucune interface implémentée/testée.** |
| Actions sensibles et approbations sans automatisme implicite | **Règles candidates documentées; autorité/permissions inconnues.** |
| Accessibilité : critères testables ou statut réservé | **Critères écrits; tous `REVIEW REQUIRED / NOT RUN`.** |
| Revue des parcours critiques par utilisateur autorisé | **NOT RUN — personne/disponibilité/permission non établies.** |
| Décision avant R14 | **NON APPROUVÉ À CE STADE; revue ou non-approbation explicite requise avant R14.** |

## 12. Questions réservées et absence de décisions finales

- Q-059–064 restent ouvertes; priorités de produit, utilisateurs, langue, plateforme, brand, accessibilité cible et niveaux d’autorisation ne sont pas décidés.
- R1/R3 n’établissent pas les tâches réelles; R7/R8/R12 fournissent uniquement des workflows/contrats candidats. Aucune méthode de login ou d’identité n’est sélectionnée.
- Aucun design system ou dépôt n’a été examiné. Aucune licence/maintenance n’est évaluée, car aucune dépendance/design system n’est nécessaire ou sélectionné en R13.
- Aucune ADR n’est créée; aucun choix réel de présentation, framework, composant, identité graphique, design token, modal, breakpoint ou conformité n’est pris.
- Aucun code/frontend, compte, service, partage externe, collecte utilisateur, donnée ou test n’est produit. R13 demeure `IN PROGRESS — DOCUMENTATION PRÉLIMINAIRE / REVIEW REQUIRED`.

## 13. Sources et références

- `SRC-201` : instruction utilisateur R13, portée et interdictions.
- `SRC-202` : W3C, *Web Content Accessibility Guidelines (WCAG) 2.2*, W3C Recommendation, 12 décembre 2024 (version datée et stable).
- `SRC-203` : W3C WAI, *WCAG 2 Overview*, page officielle consultée le 28 octobre 2026; récapitule publication/mise à jour WCAG 2.2 et encourage l’usage de la version la plus récente.
- `SRC-204` : W3C WAI, *WAI-ARIA Authoring Practices Guide — Dialog (Modal) Pattern*, consulté le 28 octobre 2026; guide d’interaction complémentaire, non norme de conformité.
- Documents Blueprint : R1 besoins, R3 objectifs/choix de démonstration, R7 workflow, R8 stratégie et registre de signaux, R12 architecture/API/modèle de domaine; voir `INDEX.md` et registres pour versions/statuts.
