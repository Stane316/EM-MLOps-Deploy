# Sprint 7 — Document maître
## Recette, rétrospective et décision d’évolution — proposition documentaire complémentaire

**État documentaire :** `READY_FOR_USER_REVIEW`.  
**État produit :** `BLOCKED` / `NOT RUN`; aucune recette ou décision d’acceptation n’est attestée.  
**Décision utilisateur :** documentation Sprint 6 validée; documentation Sprint 7 autorisée seulement, le 3 novembre 2026.  
**Référence officielle :** PDF v3.0, inchangé; roadmap officielle P1–P6 seulement.

> Ce dossier prépare des documents qui pourraient, après décision et autorisations distinctes, soutenir une future revue limitée d’exigences, preuves, écarts et options de sortie. Il ne crée **ni P7 ni une phase officielle Sprint 7**, ne clôture pas la roadmap et ne réalise aucune recette. L’ancienne fiche racine [SPRINT_7_RECETTE_RETROSPECTIVE_CLOTURE.md](../SPRINT_7_RECETTE_RETROSPECTIVE_CLOTURE.md) demeure intacte et historique; le présent paquet est distinct.

## 1. Position dans le projet et statut courant

| Repère | Ce qui est établi | Ce qui ne l’est pas |
|---|---|---|
| Roadmap officielle | Le PDF définit P1–P6; P6 dure 4 semaines indicatives et dépend de P5. P6 inclut déjà documentation, préparation CI/CD/monitoring et démonstration (Tableau 9, p. 14). | Le PDF ne définit ni Sprint 7 ni P7. Le déploiement contrôlé est ultérieur au planning (p. 15). |
| Documentation Sprint 0–6 | Dossiers documentaires validés par l’utilisateur; Sprint 5 prépare P6; Sprint 6 reste un complément hors P1–P6. | Leur validation ne prouve aucune livraison, recette ou phase produit accomplie. |
| Exécution officielle | P1–P6 produit ne sont pas attestées comme réalisées; P5 dépend de P4 et P6 de P5. | Aucun prérequis de recette produit, système livré, preuve de test ou décision d’acceptation n’est déclaré disponible par ce dossier. |
| Sprint 7 documentaire | L’utilisateur a autorisé la rédaction de ce paquet seulement. | Aucun mandat de recette, correction, test, collecte, décision, transfert ou déploiement n’en découle. |

**Conséquence :** le présent paquet est une proposition de gouvernance documentaire; il ne doit pas être présenté comme la phase de clôture officielle de P1–P6. Si le besoin est simplement d’achever un élément déjà inclus dans P6, la voie pertinente peut être de clarifier la documentation de P6 plutôt que de créer une phase supplémentaire.

## 2. But et résultats documentaires visés

Préparer un cadre qui permette, si une revue future est explicitement mandatée, de :

1. séparer les exigences approuvées des propositions ou critères encore candidats;
2. relier une exigence approuvée à son critère, son cas autorisé, sa preuve, sa limite et sa disposition;
3. consigner les constats, inconnues, écarts et risques sans les accepter ni les classer à la place de l’autorité compétente;
4. distinguer faits, hypothèses, recommandations et décisions humaines;
5. préparer les cas de régression et leurs oracles avant toute correction future;
6. présenter des options de clôture, report, correction, arrêt ou étude future sans choisir à la place du décideur;
7. conserver `UNKNOWN`, `BLOCKED`, `NOT RUN` et `REVIEW REQUIRED` sans les convertir en réussite.

Ces résultats sont des **documents candidats**. Aucun livrable de recette produit n’est créé par la présente rédaction.

## 3. Périmètre documentaire et exclusions

| Dans le périmètre de cette rédaction | Hors périmètre, non autorisé et non réalisé |
|---|---|
| Cadrage des décisions et critères à obtenir; modèle de matrice; distinction des statuts; inventaire des preuves uniquement à partir de documents déjà autorisés; gabarits de constats et de rétrospective; options de décision. | Exécution de tests, recette métier/ML/sécurité/accessibilité, inspection de code ou machine, collecte de résultats, correction, mesure, achat, installation, transfert, publication, production ou déploiement. |
| Reprise critique des thèmes de la fiche S7 historique, en les marquant comme propositions non adoptées. | Réutilisation d’estimations historiques comme charges actuelles; adoption automatique de rôles, seuils, critères, coûts ou dispositions de la fiche historique. |
| Scénarios documentaires locaux `S7-Qxx` et `S7-Txx`, explicitement non officiels et non exécutés. | Modification ou création de cas/états dans des registres centraux R14/R15; mapping ou inspection d’artefacts R5 non-Markdown. |

`RAW_CODE_ONLY` demeure strict. Aucun artefact R5 non-Markdown ne doit être ouvert, lu, hashé ou parsé. Une référence ou un plan de test n’autorise ni accès aux données/modèles, ni action technique.

## 4. Décisions et portes nécessaires avant toute revue produit future

| Porte | Élément à décider ou prouver séparément | Règle prudente actuelle |
|---|---|---|
| Nécessité post-P6 | Pourquoi un complément serait nécessaire alors que P6 comprend déjà une démonstration et la préparation CI/CD/monitoring. | Besoin `REVIEW REQUIRED`; pas de double comptage d’un livrable P6. |
| Prérequis | État effectivement attesté de P1–P6, version, portée et dépendances. | P5/P6 produit non attestées et bloquées; pas de conclusion de clôture produit. |
| Autorité | Qui décide des critères, de la recette, des écarts, risques et de la sortie, avec quelle preuve de mandat. | L’autorité n’est pas réattribuée par le document; la fiche historique n’est pas une décision courante. |
| Critères | Exigence approuvée, oracle observable, méthode, unité, support et seuil si applicable. | Critère non approuvé ou non défini : `CANDIDATE`, `REVIEW REQUIRED` ou `BLOCKED`. |
| Preuves et accès | Documents/pièces autorisés, destination, audience, rétention et limites. | Pas de recherche, collecte, stockage ou partage produit par défaut. |
| Test et correction | Mandat distinct pour chaque test/correction; cas et oracles écrits avant code. | Tous les tests produit restent `NOT RUN` ou `BLOCKED`. |
| Sortie | Décision datée, bornée à une version et un scope précis. | Silence, document complet ou résultat technique ne vaut pas approbation. |

Toute permission future ne couvre que l’action nommée. Changement de version, données, cible, mode, audience, portée ou finalité : nouvelle décision requise avant activité.

## 5. Livrables documentaires candidats

| ID local | Document | État attendu si la revue documentaire l’accepte | Ce qui n’est pas fourni |
|---|---|---|---|
| S7-D01 | Cadre, critères et preuves | Liste des décisions manquantes et matrice de traçabilité candidate. | Critères approuvés, preuve produit ou `PASS`. |
| S7-D02 | Écarts, coûts et rétrospective | Gabarits de constats, inconnues, limites et questions. | Incidents vérifiés, coûts réels ou risques acceptés. |
| S7-D03 | Régression, clôture et décision | Plans futurs conditionnels et options de sortie. | Code, test, signature, transfert, clôture ou mandat d’exécution. |

Les noms d’états dans ce tableau qualifient seulement la documentation. Les identifiants S7-D/Q/T n’ajoutent pas de ressources officielles de test/recette.

## 6. Matrice de traçabilité proposée

| Champ candidat | Information à consigner si autorisée | Règle si absente |
|---|---|---|
| Référence d’exigence | ID et état de décision de la source applicable. | Une exigence candidate n’est pas un critère obligatoire. |
| Décision et autorité | Référence, date et portée de la décision. | Aucune approbation tacite ni rôle inventé. |
| Version et scope | Version exacte, mode, usage et exclusions. | Conclusion bloquée ou limitée; aucun transfert à une autre version. |
| Critère / oracle | Résultat observable et méthode approuvés. | `REVIEW REQUIRED`; ne pas inventer de seuil. |
| Cas autorisé | Référence d’un cas approuvé, si applicable. | Aucun nouveau test créé par ce paquet. |
| Preuve et résultat | Référence autorisée, date, statut exact, limites. | Absence de preuve ne vaut pas `PASS`, zéro ou conformité. |
| Disposition | Accepté, refusé, reporté ou ouvert, si décision explicite. | Garder ouvert/inconnu; ne pas choisir à la place du décideur. |
| Suite | Question, correction ou mandat à envisager. | Proposition seulement; aucune action automatique. |

Les valeurs doivent permettre de distinguer au minimum `PASS`, `FAIL`, `BLOCKED`, `NOT RUN`, `NOT APPLICABLE`, `REVIEW REQUIRED` et `UNKNOWN`, si ces statuts sont approuvés pour la source concernée. Les statuts documentaires restent séparés de tout statut de test produit.

## 7. Crosswalk avec la fiche historique

| Thème de l’ancienne fiche S7 | Paquet actif proposé | Reprise et limite |
|---|---|---|
| S7.1 — gate, scope et critères | S7-01 | Questions et matrice uniquement; pas de critères de recette adoptés. |
| S7.2 — inventaire des preuves | S7-01 | Références autorisées seulement; aucune ouverture d’artefact non-Markdown R5. |
| S7.3 — revue par discipline | S7-01 | Domaines candidats, à déclarer applicables par décision explicite. |
| S7.4 — écarts, défauts et risques | S7-02 | Gabarits documentaires; aucun incident ou risque accepté. |
| S7.5 — coûts et maintenance | S7-02 | Valeurs inconnues conservées; pas d’accès à compte/facture ou de handoff supposé. |
| S7.6 — régression et oracle | S7-03 | Plan futur seulement; aucun code ou test exécuté. |
| S7.7 — rétro, clôture et V2 | S7-02 / S7-03 | Options présentées; aucune décision de clôture/V2 prise. |

L’ancienne fiche `SPRINT_7_RECETTE_RETROSPECTIVE_CLOTURE.md` est préservée comme historique. Sa charge indicative de 10–16 h / 1–3 semaines, ses rôles, ses exemples de critères et ses références ne sont pas promus en faits, mandats ou décisions actuels.

## 8. Scénarios documentaires locaux (non exécutés)

| ID | Question/scénario de revue future | Condition de sortie documentaire | Statut produit actuel |
|---|---|---|---|
| S7-T01 | Exigence candidate présentée comme baseline | Distinguer candidate et approuvée; demander une décision. | `BLOCKED` |
| S7-T02 | Critère sans oracle ou seuil décidé | Laisser ouvert; ne pas inventer un seuil. | `BLOCKED` |
| S7-T03 | Preuve absente ou non autorisée | Ne pas collecter; conserver `UNKNOWN` / `REVIEW REQUIRED`. | `BLOCKED` |
| S7-T04 | Test planifié ou non exécuté présenté comme `PASS` | Garder `NOT RUN` ou `BLOCKED`; aucun succès induit. | `NOT RUN` |
| S7-T05 | Résultat interprété hors version ou scope | Borner la conclusion à la preuve réellement couverte. | `BLOCKED` |
| S7-T06 | Correction envisagée sans régression préalable | Écrire cas et oracle avant tout code; mandat distinct requis. | `NOT RUN` |
| S7-T07 | Coût inconnu affiché comme zéro | Conserver `UNKNOWN`; distinguer facture, devis et estimation. | `BLOCKED` |
| S7-T08 | Risque résiduel réputé accepté sans décision | Le risque reste ouvert; aucun rôle n’accepte par inférence. | `BLOCKED` |
| S7-T09 | Critère déclaré non applicable sans motif | Garder ouvert jusqu’à justification et décision autorisée. | `REVIEW REQUIRED` |
| S7-T10 | Clôture proposée malgré critères bloqués | Présenter les limites et options sans marquer le produit clôturé. | `BLOCKED` |
| S7-T11 | V2 traitée comme suite automatique | Rester une proposition; cadrage et autorisation nouveaux requis. | `REVIEW REQUIRED` |
| S7-T12 | Demande de partage ou de transfert de preuve | Aucune transmission sans destination, audience et autorisation définies. | `BLOCKED` |

Ces scénarios ne constituent ni des tests approuvés ni des cas R14; ils n’ont pas été exécutés.

## 9. Questions à arbitrer

| ID local | Question | Défaut prudent |
|---|---|---|
| S7-Q01 | Le besoin est-il d’achever P6, ou existe-t-il un besoin véritablement complémentaire? | Revoir P6 d’abord; ne pas créer de phase. |
| S7-Q02 | Quel scope/version serait concerné par une future revue? | `UNKNOWN`; aucune conclusion produit. |
| S7-Q03 | Qui a autorité sur les critères et la décision finale? | Ne pas inférer à partir de la fiche historique. |
| S7-Q04 | Quelles exigences ont réellement été approuvées, avec quelle preuve? | Candidat/ouvert jusqu’à preuve. |
| S7-Q05 | Quelles catégories sont applicables au produit et au scope? | Aucun domaine déclaré `PASS` ou `NOT APPLICABLE` par défaut. |
| S7-Q06 | Quelles preuves sont autorisées, où et pour quelle durée? | Aucune collecte, conservation ou diffusion produit. |
| S7-Q07 | Quels coûts sont connus et sourcés? | `UNKNOWN`, jamais zéro par défaut. |
| S7-Q08 | Quelle disposition est souhaitée : correction, report, arrêt ou étude future? | Aucune action ou clôture automatique. |
| S7-Q09 | La maintenance et la conservation des preuves sont-elles décidées? | Pas de handoff/support supposé. |

Ces questions sont locales au dossier et ne ferment aucune question centrale. Toute réponse future doit être explicite et limitée à son objet.

## 10. Durée, charge et suite

Aucune durée, charge, date de démarrage, coût ou délai d’attente actuel n’est défini par le PDF pour ce Sprint 7 complémentaire. Les valeurs 10–16 h / 1–3 semaines de l’ancienne fiche restent **historiques et non adoptées**. Aucune estimation actuelle n’est avancée.

**Après revue de Sprint 7 :** attendre corrections ou instructions de l’utilisateur avant tout sprint documentaire ultérieur. Toute activité produit requiert une autorisation distincte, précise et applicable; la validation des documents Sprint 5/6 ou l’autorisation documentaire Sprint 7 n’y supplée pas.

## Références

- [PDF officiel v3.0](../../Documentation/CAHIER_DES_CHARGES_OFFICIEL_EM_MLOPS_DEPLOY.pdf), P1–P6 et Tableau 9 p. 14.
- [Sprint 5 — préparation documentaire de P6](../SPRINT_5/README.md).
- [Sprint 6 — proposition documentaire complémentaire validée](../SPRINT_6/README.md).
- [Registre officiel P1–P6](../REGISTRE_AVANCEMENT_P1-P6.md).
- [Fiche historique Sprint 7, préservée](../SPRINT_7_RECETTE_RETROSPECTIVE_CLOTURE.md).
