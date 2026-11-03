# Sprint 5 — Extensions et finalisation
## Préparation documentaire de P6, sans exécution produit

**État documentaire :** `VALIDATED_BY_USER` — validation utilisateur reçue le 3 novembre 2026.  
**État produit :** P5 n’est pas attestée comme réalisée et reste bloquée par P4 non attestée; P6 n’est pas commencée et reste bloquée par sa dépendance officielle à P5.  
**Décision utilisateur actuelle :** l’utilisateur a validé la documentation Sprint 6 et autorisé Sprint 7 documentaire seulement. Cette validation ne réalise pas P5/P6 et n’autorise aucune donnée, modèle, code, installation, test, CI, service, achat, transfert, publication ou déploiement.  
**Correspondance officielle :** Sprint 5 documentaire → préparation de **P6 — Extensions et finalisation**; les phases P1–P6 ne sont ni renommées ni réordonnées.  
**Source de vérité :** Cahier des charges officiel MLOps v3.0, déclaré approuvé par le Directeur par l’utilisateur; PDF conservé inchangé.  
**Date de préparation :** 3 novembre 2026.

> Les sprints actifs sont des lots de documentation. La validation documentaire Sprint 5 ne prouve ni l’exécution de P5 ni celle de P6; elle n’efface pas la dépendance P6→P5. Les nombres et cibles ci-dessous sont rapportés par le PDF et, lorsqu’il s’agit de cibles, restent prévisionnels. Aucun artefact de données, de modèle ou de produit n’a été consulté.

## 1. Mapping et périmètre

| Phase officielle | Durée et dépendance du PDF | Activités / livrables officiels | Statut produit attesté |
|---|---|---|---|
| P5 — Évaluation et entraînement | 4 semaines indicatives; dépend de P4 | Audit PhiUSIIL, découpage, baselines, entraînement et comparaison au modèle de référence; rapports d’évaluation et modèles entraînés versionnés (Tableau 9, p. 14). | Non attestée comme réalisée; bloquée par P4 non attestée. La validation de la documentation Sprint 4 ne satisfait pas cette porte. |
| P6 — Extensions et finalisation | 4 semaines indicatives; dépend de P5 | Adaptateurs d’anomalies (RT-IoT2022) et d’alertes (AIT-ADS), préparation CI/CD et monitoring, documentation, démonstration; livrables : extensions, pipeline CI-ready, documentation, démonstration (Tableau 9, p. 14). | Non commencée/attestée; bloquée jusqu’à preuve du prérequis P5 et mandat d’exécution distinct. |

Le PDF précise que le **déploiement contrôlé est une étape ultérieure** au planning (p. 15). Ce paquet prépare documentairement les extensions, la CI, le monitoring, les documents et la démonstration; il ne propose ni ne réalise un déploiement.

## 2. Documents du paquet

1. [Sprint 5 — document maître](SPRINT_5.md) — sources officielles, gates P5→P6, critères prospectifs, traçabilité, limites et crosswalk historique.
2. [Sprint 5-01 — Prérequis P5 et audit documentaire des sources P6](SPRINT_5-01_PREQUIS_P5_AUDIT_SOURCES.md) — dépendances, métadonnées citées par le PDF et contrôles préalables futurs; aucun dataset ouvert.
3. [Sprint 5-02 — Adaptateurs et évaluation anomalies/alertes](SPRINT_5-02_ADAPTATEURS_EVALUATION_ANOMALIES_ALERTES.md) — unités de prédiction, labels, découpages, preuves et rapports futurs; aucune évaluation exécutée.
4. [Sprint 5-03 — CI/CD, monitoring, documentation et démonstration](SPRINT_5-03_CICD_MONITORING_DOCUMENTATION_DEMO.md) — préparation conceptuelle et critères de sortie; aucune pipeline, surveillance ou démo produite.

## 3. Repères du PDF — informations rapportées, non vérifiées sur les données

| Source mentionnée pour P6 | Métadonnées telles que rapportées au Tableau 6, p. 10 | Précautions officielles | Limite actuelle |
|---|---|---|---|
| UCI RT-IoT2022, ID 942 | 123 117 lignes; 83 caractéristiques; licence indiquée CC BY 4.0. | Domaine IoT; cohérence des comptages par classe à vérifier avant évaluation. | Aucune version, copie, colonne, distribution ou licence applicable à un artefact précis n’a été vérifiée. |
| AIT Alert Data Set (AIT-ADS, Zenodo) | 2 655 821 alertes synthétiques issues de Suricata, Wazuh et AMiner; licence indiquée CC BY 4.0. | Labels par phase d’attaque; commencer par un scénario borné. | Aucune version, structure réelle, unité de label, copie ou droit applicable à un artefact précis n’a été vérifié. |

Les fiches de sources, la licence, la provenance, le schéma et le mapping des labels sont à vérifier avant tout usage autorisé. Aucun contenu ni exemple des jeux n’est repris ici. Le PDF liste d’autres sources d’alertes, mais le Tableau 9 nomme AIT-ADS pour P6; ce paquet n’adopte pas d’autre dataset.

## 4. Critères P6 prospectifs — jamais des résultats acquis

Le Tableau 10, p. 16, prévoit notamment :

- **Extensions :** au moins une évaluation documentée pour chaque famille — anomalies réseau et alertes — avec l’unité du label précisée.
- **Performances techniques :** consignation du démarrage, de la durée d’un run, de la mémoire, du CPU et du stockage sur une machine identifiée; les seuils ne sont fixés qu’après une première mesure.
- **Démonstration :** démonstration de bout en bout en une session, sans intervention en dehors des commandes prévues.
- **Préparation à l’exploitation :** dossier complet, revu documentairement, couvrant CI/CD, monitoring, rétention et retour arrière.

Ces critères sont prévisionnels. Aucun adaptateur, rapport, mesure de ressource, pipeline, monitoring, dossier opérationnel ou démonstration P6 n’existe à attester. La cible de « dossier complet » n’autorise pas un déploiement réel.

## 5. Fiches historiques conservées

Le nouveau dossier est un repère documentaire vers P6, **pas** une réécriture de la roadmap historique S0–S7. Les anciennes fiches racine restent préservées et ne sont pas promues en exigences P6 : [ancienne Sprint 5 — provenance/revue humaine](../SPRINT_5_PROVENANCE_REVUE_HUMAINE.md), [ancienne Sprint 6 — démo batch/observabilité/sécurité](../SPRINT_6_DEMO_BATCH_NON_PROD_SECURITE.md) et [ancienne Sprint 7 — recette/rétrospective/clôture](../SPRINT_7_RECETTE_RETROSPECTIVE_CLOTURE.md). Le contenu actif de P6 découle du PDF officiel, non d’une proposition historique. La fiche [Sprint 4 runner/C1 conditionnel](../SPRINT_4_RUNNER_ISOLE_C1_CONDITIONNEL.md) et les anciennes fiches S3/S4 restent distinctes et intactes.

## 6. Frontière et porte d’arrêt

Aucun artefact R5 non-Markdown, dataset ou modèle n’a été ouvert, lu, hashé ou parsé. Aucun code, dépendance, installation, test produit, exécution de CI, mesure machine, compte, service, transfert, achat, déploiement ou démonstration n’a été réalisé. `RAW_CODE_ONLY` demeure strict.

Sprint 0–6 sont `VALIDATED_BY_USER` comme documentation; l’utilisateur a autorisé Sprint 7 documentaire seulement, prêt pour revue (`READY_FOR_USER_REVIEW`) et hors P1–P6; cela ne crée pas P7. P1–P6 produit ne sont pas attestées, P5 reste bloquée par P4 et P6 par P5. Aucune validation documentaire n’autorise une action produit. Après revue de Sprint 7, attendre les corrections ou instructions avant tout autre sprint documentaire.

## 7. QA documentaire

**QA locale non destructive du paquet (3 novembre 2026) :** 5 fichiers Markdown contrôlés; 33 liens locaux vers des cibles Markdown/PDF et 13 cibles distinctes vérifiés, 0 cible manquante; 19 blocs de tableaux/126 lignes, 0 erreur de largeur; aucune URL externe et aucune référence non-Markdown dans le paquet; ancres/fragments non vérifiés. QA documentaire seulement : aucun contrôle produit, aucun jeu/modèle consulté et aucun artefact R5 non-Markdown ouvert, lu, hashé ou parsé.

## Références principales

- [PDF officiel v3.0](../../Documentation/CAHIER_DES_CHARGES_OFFICIEL_EM_MLOPS_DEPLOY.pdf) — Tableau 6 et méthode, p. 10; Tableau 8, pp. 12–13; Tableau 9, p. 14; sections 10 et Tableau 10, pp. 15–16.
- [Notice permanente de référence](../../Documentation/00-REFERENCE-OFFICIELLE-CAHIER-DES-CHARGES.md) — statut et priorité du PDF.
- [Dossier Sprint 4 validé comme documentation](../SPRINT_4/README.md) — validation documentaire seulement.
- [Registre P1–P6](../REGISTRE_AVANCEMENT_P1-P6.md) — à synchroniser après QA du présent paquet.
