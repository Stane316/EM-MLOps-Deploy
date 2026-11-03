# R13 — Parcours opérateurs et wireframes textuels

**Statut :** `CONCEPTUEL — REVIEW REQUIRED`; exemples de structure, pas des écrans approuvés.  
**Dépendance :** [spécification UX préliminaire R13](R13_SPECIFICATION_UX_PRELIMINAIRE.md).  
**Acteurs :** tous les rôles affichés sont candidats et **non confirmés**.  
**Non réalisé :** aucun frontend, prototype, service, test, enregistrement, utilisateur ou donnée réelle.

> Les exemples `[…]` sont des emplacements vides à compléter après validation, pas des valeurs inventées. Une action réelle, une cible ou un résultat ne doit jamais être déduit de la présence de ce wireframe.

## 1. Règles communes à tous les écrans

- Le bandeau de mode/état est visible en haut et persiste dans les détails et les confirmations.
- Chaque badge a un libellé textuel; aucune distinction ne dépend uniquement de rouge/vert, d’une icône ou d’un spinner.
- Les références, timestamps, mesures, dénominateurs, états, limites et erreurs restent séparés.
- « Demander », « enregistrer une intention », « décider », « exécuter » et « déployer » ne sont pas des synonymes.
- Une action réelle/production n’est pas présentée comme disponible dans ces maquettes. Cible, rôle et permission actuels sont inconnus.
- Ordre des sections, modalité, langue/localisation, clavier, mobile et identité visuelle restent à valider.

## 2. WF-01 — Résumé opérateur : mode et état d’abord

```text
┌──────────────────────────────────────────────────────────────────┐
│ [MODE : DOCUMENTATION / AUCUNE EXÉCUTION]                         │
│ Environnement : [INCONNU]       Dernière mesure : [AUCUNE]        │
├──────────────────────────────────────────────────────────────────┤
│ Vue du cycle                                                     │
│ Scope visible : [référence autorisée ou INCONNU]                  │
│                                                                      │
│ État global : [INCONNU / NON EXÉCUTÉ / BLOQUÉ]                    │
│ Source de l’état : [référence]       Mis à jour : [date ou INCONNU]│
│                                                                      │
│ Étapes                                                            │
│ 1. Références : [INCONNU]                                         │
│ 2. Run : [NON EXÉCUTÉ]                                            │
│ 3. Évaluation : [AUCUNE DONNÉE]                                   │
│ 4. Revue : [NON COMMENCÉE]                                        │
│ 5. Intention : [NON CRÉÉE]                                        │
│                                                                      │
│ Limites / éléments non confirmés : [liste courte, si connue]      │
│ [Ouvrir le détail]  [Voir les préconditions]                      │
└──────────────────────────────────────────────────────────────────┘
```

**Acteur candidat :** `Reader` / `Operator`, non confirmé.  
**Garde-fou :** aucune carte verte ou barre de progression n’indique un succès sans preuve; la vue n’affirme pas qu’un enregistrement inexistant ailleurs n’existe pas.  
**Erreur/état vide :** « Aucun enregistrement visible dans ce scope » et « État inconnu » sont deux messages distincts.  
**Revue à effectuer :** un opérateur peut-il identifier mode, preuve disponible, étape bloquée et prochaine action sûre sans interpréter la couleur? `NOT RUN`.

## 3. WF-02 — Détail d’une demande/run

```text
┌──────────────────────────────────────────────────────────────────┐
│ [SIMULÉ — PAS UN RÉSULTAT RÉEL]  Référence : [opaque / inconnue] │
├──────────────────────────────────────────────────────────────────┤
│ Statut : [SIMULÉ / NON EXÉCUTÉ / BLOQUÉ / INCONNU]                │
│ Effet réel : AUCUN / [preuve factuelle uniquement]                │
│                                                                      │
│ Demande                                                            │
│ • Scope : [référence]                                             │
│ • Mode demandé : [SIMULÉ / INCONNU]                               │
│ • Sources/version : [refs exactes ou INCONNU]                     │
│ • Autorisation : [référence / MANQUANTE / INCONNUE]               │
│                                                                      │
│ Mesures                                                            │
│ • Valeur : [valeur + unité ou AUCUNE DONNÉE]                       │
│ • Support/dénominateur : [N ou INCONNU]                            │
│ • Fenêtre/source : [date et source ou INCONNU]                     │
│ • Méthode/limites : [résumé]                                       │
│                                                                      │
│ Erreur / précondition : [message sûr / AUCUNE / INCONNUE]           │
│ Prochaine étape non destructive : [consulter / demander clarification]│
│ [Relire le même état]  [Retour]                                    │
└──────────────────────────────────────────────────────────────────┘
```

**Rôle candidat :** `Reader` / `Operator`; `Submitter` pour une demande. Aucun titulaire confirmé.  
**Interprétation :** `SUCCEEDED` technique, s’il apparaît dans un futur système, ne signifie pas qualité métier, approbation ou déploiement. `0` n’est affiché qu’avec support, unité, période et source; sinon `NO_DATA`, `UNKNOWN` ou `NOT RUN`.  
**Erreur de timeout :** garder la référence de la même demande visible; afficher « Issue non confirmée — relire avant de soumettre à nouveau ».  
**Revue à effectuer :** l’utilisateur comprend-il quand la tâche n’a pas démarré, a été simulée, ou a réellement produit une mesure? `NOT RUN`.

## 4. WF-03 — Dossier de revue d’une version exacte

```text
┌──────────────────────────────────────────────────────────────────┐
│ REVUE — [PENDING / BLOCKED / NON COMMENCÉE]                       │
│ Usage demandé : [scope exact / INCONNU]                           │
│ Version examinée : [référence immuable / INCONNUE]                │
├──────────────────────────────────────────────────────────────────┤
│ Preuves disponibles                                               │
│ • Entrées / code / config / environnement : [refs / manquants]     │
│ • Évaluation : [mesurée / simulée / NON EXÉCUTÉE / inconnue]       │
│ • Dénominateur, méthode, période : [valeurs / inconnus]            │
│ • Limites et contrôles non exécutés : [liste explicite]            │
│                                                                      │
│ Préconditions                                                       │
│ • Autorité du réviseur : [NON CONFIRMÉE / vérifiée par système]    │
│ • Version inchangée : [état vérifié / inconnu]                     │
│ • Scope de décision : [démo / autre / INCONNU]                    │
│                                                                      │
│ [Demander des informations]  [Refuser cette version]               │
│ [Approuver pour le scope affiché] — indisponible si autorité absente│
│ Pas d’option présélectionnée; aucun résultat ne décide seul.       │
└──────────────────────────────────────────────────────────────────┘
```

**Rôles candidats :** `Reviewer` pour l’examen; `Approver` pour une décision si son mandat est vérifié. Tous deux inconnus.  
**Garde-fou :** une décision est liée à la version et au scope; la production est toujours un gate distinct. Un modal de confirmation n’est pas retenu par défaut : une page de revue permet de lire l’ensemble des preuves.  
**Revue à effectuer :** le réviseur peut-il trouver les limites/mesures manquantes et différencier revue, approbation de démo et production? `NOT RUN`.

## 5. WF-04 — Intention, préconditions et confirmation sans exécution

```text
┌──────────────────────────────────────────────────────────────────┐
│ INTENTION DE DÉPLOIEMENT — DOCUMENTATION SEULEMENT                 │
│ Ce formulaire ne lance pas de service ou de changement réseau.    │
├──────────────────────────────────────────────────────────────────┤
│ Version : [référence exacte / INCONNUE]                            │
│ Mode : [NON-PRODUCTION RÉEL / SIMULÉ / INCONNU]                    │
│ Cible / owner / opérateur : [INCONNUS]                             │
│ Autorisation écrite : [MANQUANTE / INCONNUE]                       │
│ Fenêtre / scope / traffic : [INCONNUS]                             │
│ Plan d’arrêt / rollback : [NON DÉFINI]                             │
│                                                                      │
│ État : BLOQUÉ / NOT AUTHORIZED                                    │
│ Action réelle : NON DISPONIBLE                                     │
│                                                                      │
│ [Retour aux préconditions]  [Quitter]                              │
└──────────────────────────────────────────────────────────────────┘
```

**Rôle candidat :** `Submitter` / `Operator`; propriétaire/approbateur de la cible requis et non identifié.  
**Garde-fou :** il n’y a pas de bouton `Déployer` ou `Confirmer et exécuter`. À l’avenir, l’enregistrement d’une intention et l’action de déploiement seront séparés; aucune confirmation UX ne se substitue à une permission.  
**Revue à effectuer :** l’utilisateur comprend-il que l’écran est bloqué et qu’aucune action réelle n’a lieu? `NOT RUN`.

## 6. WF-05 — Exemples de messages d’état

```text
NON EXÉCUTÉ
Aucun résultat n’est disponible car aucun run n’a été exécuté.
Action sûre : consulter la demande et ses préconditions.

SIMULÉ — PAS UN RÉSULTAT RÉEL
Cette sortie représente un scénario simulé. Elle ne prouve ni run réel,
ni qualité du modèle, ni déploiement.

BLOQUÉ
Une précondition ou une autorisation manque. L’action n’a pas été lancée.
Voir les étapes manquantes accessibles dans votre scope.

INCONNU
Aucune mesure ou preuve vérifiée ne permet d’afficher un état.
Ne pas interpréter comme zéro, succès ou échec.

0 mesuré / [N] / [fenêtre] / [source]
La source a fourni une valeur égale à zéro avec un dénominateur connu.

TIMEOUT — ISSUE NON CONFIRMÉE
Relisez la même référence avant tout nouvel envoi. Ne créez pas une seconde
commande tant que l’état de la première n’est pas clarifié.
```

Ces textes restent des exemples à relire par un propriétaire métier et un opérateur représentatif. Aucun résultat statistique ni valeur réelle n’est inclus.

## 7. Vérifications d’accessibilité prévues pour une future interface

- Parcours WF-01 à WF-05 complets au clavier, ordre logique, focus visible et non masqué.
- Chaque mode/état/erreur est transmis en texte et annoncé sans déplacer inutilement le focus; mesure/absence/zero restent compréhensibles au lecteur d’écran.
- Si une boîte de dialogue est finalement retenue, vérifier nom accessible, focus d’entrée, séquence `Tab`/`Shift+Tab`, sortie, retour du focus et action la moins destructive selon le contenu.
- Contrôler contrastes WCAG 2.2, taille des cibles applicables, structures/titres/formulaires, erreurs et messages de statut.
- Compléter par revue manuelle et utilisateurs/accessibilité si disponibilité, permission et consentement sont établis.

**Résultat :** toutes ces vérifications sont `REVIEW REQUIRED / NOT RUN`; la présente page est une maquette textuelle, non une UI conforme ou testée.
