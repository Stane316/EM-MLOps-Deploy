# Continue in the same execution namespace as revision_part1.py.
def find_p(fragment):
    hits=[p for p in doc.paragraphs if fragment in p.text]
    if not hits: raise ValueError(f'Paragraph not found: {fragment!r}')
    return hits[0]

def add_after(el, text='', style='Normal'):
    x=OxmlElement('w:p'); el.addnext(x); p=Paragraph(x,doc._body); p.style=style
    if text: p.add_run(text)
    return p

def table_after(el, rows, cols):
    t=doc.add_table(rows=rows,cols=cols); t.style='Table Grid'; t.alignment=WD_TABLE_ALIGNMENT.CENTER; t.autofit=False
    x=t._tbl; x.getparent().remove(x); el.addnext(x); return t

# The R15 requirements remain candidates; R16 scores/recommendations are not decisions.
find_p('Décisions à obtenir avant la suite :').text
p=find_p('Décisions à obtenir avant la suite :')
set_p(p, 'Décisions à obtenir avant la suite : le Directeur confirme le besoin, la valeur, le périmètre et la disposition des exigences candidates; répond au questionnaire de stack/hébergement/coût; confirme données, permissions de transfert, machine et environnement; puis autorise séparément tout traitement, test, démonstration ou achat. Les 25 exigences R15 sont candidates; recommandations et scores R16 ne sont pas des décisions.')
for old,new in [
('Besoin et valeur. Un propriétaire métier confirme la tâche, le bénéficiaire, l’usage prévu et la méthode de mesure.','Besoin et valeur. Le Directeur — bénéficiaire de la solution — confirme tâche, usage, valeur et méthode de mesure; le stagiaire prépare les options.'),
('Données. L’owner confirme source, licence/droits, finalité, mapping du champ cible et périmètre de traitement.','Données. Le Directeur confirme source, licence/droits, finalité, mapping du champ cible et périmètre; le stagiaire prépare l’inventaire.'),
('Responsabilités. Les rôles d’exécution, de revue, d’approbation, de sécurité et de conservation sont attribués.','Responsabilités. Le Directeur décide/autorise et signe la recette; le stagiaire prépare et réalise sous mandat. Aucun autre rôle de projet n’est prévu.'),
('Environnement. Une machine, un opérateur, une capacité CPU/disque, les permissions et limites d’exécution sont confirmés.','Environnement. Le Directeur confirme machine, CPU/disque, disponibilité, permissions et limites; le mandat nomme un opérateur parmi le Directeur ou le stagiaire.'),
('Recette. Les critères, métriques pertinentes et le signataire sont approuvés avant un résultat produit.','Recette. Le Directeur approuve critères/métriques avant tout résultat produit et reste le signataire unique.'),
('Finances et exploitation. Toute option externe, service permanent, sauvegarde ou support est chiffré et décidé séparément.','Finances et exploitation. Le Directeur choisit le budget, l’hébergement, les sauvegardes et le support éventuel après comparaison préparée par le stagiaire.')]:
    replace_p(old,new)
replace_p('Une interface graphique ou web n’est justifiée que par des tâches et des utilisateurs confirmés.','Une interface graphique ou Web n’est étudiée que si le Directeur confirme un parcours nécessaire à ses propres décisions; aucun utilisateur tiers n’est inclus dans le MVP.')
replace_p('Le parcours décrit la cible. Les étapes d’exécution exigent une autorisation précise, un owner et un environnement confirmé.','Le parcours décrit la cible. Toute exécution exige une autorisation écrite du Directeur, un fichier/environnement exacts et un opérateur qu’il nomme (Directeur ou stagiaire).')

# Sprints S0–S7, preserving accepted effort/duration and excluding any trainee salary valuation.
roadmap_intro=find_p('Le plan est une estimation de travail conditionnelle')
set_p(roadmap_intro, 'Roadmap conditionnelle, sans dates calendaires et non démarrée. Estimation totale : 102–156 h, soit 17–26 journées de 6 h; à 6–10 h/semaine, environ 11–26 semaines (à 8 h/semaine : 13–20 semaines), hors attente du Directeur. Ces heures décrivent une charge de travail et ne sont pas converties en coût salarial; aucun prix du temps du stagiaire n’est inclus.')
add_after(roadmap_intro._p, '8.1 Roadmap conditionnelle S0–S7', 'Heading 2')
set_table(base_tables[19],[
['Sprint / effort / durée indicative','Tâches, livrables, tests à écrire avant le code futur et critère de sortie','Intervention du Directeur et coût direct'],
['S0 — Besoin et périmètre\n8–12 h · 1–2 semaines','Confirmer besoin, valeur, bénéficiaires (Directeur et stagiaire), scope, C1/C0, exclusions, exigences candidates et critères de recette. Livrable : décision de cadrage/questionnaire. Tests/validation avant code : checklist documentaire, BLOCKED si permission/mapping manquant. Sortie : décision datée et scope cohérent; aucun gate implicite.','Le Directeur répond au questionnaire, choisit critères et tranche les exigences candidates. Coût direct : 0 de service/achat prévu pour la phase documentaire; aucun salaire du stagiaire chiffré.'],
['S1 — Stack, versions, machine et coûts\n10–16 h · 1–3 semaines','Comparer CLI, base, Django, MLflow/DVC, Supabase/Render, région Bénin/Lagos et GPU; vérifier versions/licences et capacité HP sans accès non autorisé; écrire plan de tests futur. Livrables : spécification, option choisie/refusée, lockfile proposé, coût. Sortie : décision écrite du Directeur sur stack, machine, région, transfert et budget.','Le Directeur confirme autorisation d’usage du HP, CPU/OS/espace libre, stack, région et plafond; requiert devis/conditions. Coût direct avant autorisation : 0 de service prévu; prix publics section 12.'],
['S2 — Modèle de données et manifeste\n12–18 h · 2–3 semaines','Définir puis implémenter les objets scope/run/source/évaluation/artefact/décision et manifeste JSON. Tests avant code : champs absents, références/version, autorisations, états BLOCKED/NOT RUN/NO_DATA/SIMULATED/zéro mesuré, transitions interdites. Sortie : aucune sémantique inventée.','Le Directeur approuve champs, états, stockage local, rétention et fixtures. Coût direct : 0 de licence/service planifié; backup/énergie restent à vérifier.'],
['S3 — CLI, rapport et C0\n14–22 h · 2–4 semaines','Construire après autorisation une CLI/rapport et workflow C0 indépendant des données réelles. Tests avant code : aide/erreurs, fixture absente, statut simulé, absence de score ML, sorties sans données/secret. Sortie : simulation distinguée sans ambiguïté d’un résultat réel; aucun réseau.','Le Directeur autorise fixtures et valide messages/rapport. Coût direct : 0 de service; pas de licence additionnelle prévue.'],
['S4 — Baseline CPU et C1 conditionnel\n16–24 h · 2–4 semaines','Après autorisation distincte, évaluer baseline tabulaire CPU sur C1; sinon rester en C0. Tests avant code : blocage sans droits/finalité/mapping, codes bruts si mapping absent, split/métriques selon protocole, arrêt/timeout. Sortie : preuve réelle seulement si toutes gates passent; sinon simulation/NOT RUN explicite.','Le Directeur autorise fichier exact, nouvel usage, mapping, transfert éventuel, métriques et capacité CPU/disque. Coût direct local : aucun cloud/GPU prévu; tout service approuvé séparément.'],
['S5 — Provenance et revue humaine\n16–24 h · 2–4 semaines','Relier données/code/configuration/environnement/run/évaluation/artefact/décision; produire rapport de preuve versionné. Tests avant code : version modifiée invalide revue, acteur non autorisé refusé, décision liée au scope, hash ≠ preuve de droits. Sortie : décision sur bonnes références complètes.','Le Directeur approuve emplacement, accès, conservation et prend la décision; le stagiaire prépare revue. Coût direct : 0 de licence/cloud local; stockage distant uniquement si validé.'],
['S6 — Démonstration non-production et arrêt\n16–24 h · 2–4 semaines','Préparer démo batch local; borner entrées/temps/ressources; documenter arrêt, retour, erreurs, statut et preuve. Tests avant code/essai : pré-vol, timeout, NO_DATA/STALE/erreur vs zéro, arrêt, scope et retour. Sortie : démo réelle uniquement sous mandat; sinon BLOCKED/NOT RUN ou simulation.','Le Directeur autorise version, cible, fichier, fenêtre, opérateur et arrêt. Coût direct local : 0 de service; cible payante soumise à devis/décision séparée.'],
['S7 — Recette et transfert\n10–16 h · 1–3 semaines','Comparer chaque exigence approuvée à la preuve; documenter limites, défauts, dépenses constatées, runbook et rétention; rédiger suite/arrêt. Tests de régression écrits avant correction. Sortie : recette signée ou statut incomplet explicite; aucun service en exploitation par défaut.','Le Directeur signe/refuse, tranche correction/clôture/V2 et conservation. Coût direct : 0 de cloud prévu en local; support/backup/service éventuel soumis à décision.']], [1.55,3.35,1.7])
set_callout(base_tables[20], 'Règle d’arrêt / Si décision du Directeur, droit, permission de transfert, version, ressource, cible ou coût ne peut être confirmé, rester à la documentation ou à une simulation synthétique expressément autorisée. Aucun test n’est exécuté parce qu’il figure dans la roadmap.')

# State rules, verification, deliverables and governance tables.
set_table(base_tables[8],[
['Axe','Valeurs fonctionnelles proposées','Règle'],
['Cycle de vie','Brouillon; bloqué; prêt à évaluer; évalué; en revue; autorisé pour une démo précise; refusé; retiré; archivé.','Production hors MVP. Toute transition sensible exige une décision écrite du Directeur et une preuve versionnée.'],
['Exécution','Non lancée; en cours; succès technique; échec; interrompue; simulation; issue inconnue.','Succès technique = fin du processus seulement, pas qualité ni approbation.'],
['Mode','Documentaire; simulation synthétique; réel non-production; production.','Mode affiché; jamais déduit du statut.'],
['Autorisation','Fichier/action, ressources, opérateur, scope, fenêtre et conditions.','Le Directeur autorise la tâche exacte; un statut ne crée pas d’autorisation.'],
['Mesure','Zéro observé; aucune donnée; inconnu; périmé; erreur; échantillon insuffisant.','Source, fenêtre, méthode et support; absence n’est pas zéro.']], [1.25,2.9,2.3])
p=find_p('Aucun seuil de performance, latence ou disponibilité')
set_p(p,'Aucun seuil métier de performance, latence ou disponibilité avant décision écrite du Directeur.')
set_table(base_tables[16],[
['Risque','Effet','Mesure requise'],
['Données/labels mal compris','Mesures trompeuses ou usage non autorisé.','Le Directeur valide source, droits, mapping, qualité, doublons et protocole; codes bruts si mapping inconnu.'],
['Fichier/modèle non fiable','Compromission du runner ou du poste.','Format de confiance, provenance, isolation, privilège minimum et réseau fermé par défaut.'],
['Mauvaise version/autorité','Usage hors scope.','Décision du Directeur liée à la version, usage, date et restrictions.'],
['Dépendance vulnérable/altérée','Exécution non voulue, fuite ou indisponibilité.','Le stagiaire documente versions/avis/licences; installation future seulement après approbation du Directeur.'],
['Journal trop riche','Divulgation de données/secrets/infrastructure.','Minimiser champs; le Directeur fixe accès et rétention.'],
['Absence de sauvegarde/retour','Perte d’artefacts ou reprise impossible.','Le Directeur choisit destination/politique; restauration uniquement après autorisation.'],
['Endpoint exposé','Accès non autorisé, abus ou fuite.','Aucun endpoint au MVP; nouvelle décision/analyse si besoin confirmé.']], [1.55,2.0,3.05])
set_table(base_tables[17],[
['Niveau','Question / rôle des deux personnes','Preuve minimale'],
['Exigences/domaine','Le Directeur a-t-il approuvé critères, états et transitions?','Matrice relue, version et décision du Directeur.'],
['Unitaire','Les pré-vols refusent-ils permission manquante, référence invalide et état incohérent?','Cas positifs/négatifs écrits avant code; version/résultat autorisé.'],
['Contrat/intégration','Manifeste, runner, évaluation et rapport restent-ils corrélés?','Versions, fixtures autorisées et traces expurgées.'],
['End-to-end','Le flux s’arrête-t-il aux portes du Directeur?','Mode, versions, autorisation, opérateur et décision.'],
['ML/données','Le Directeur a-t-il validé fichier, mapping, split, métriques/support?','Source, permission, protocole, résultats et limites.'],
['Sécurité','Les contrôles respectent-ils le périmètre écrit du Directeur?','Cible/version, méthode, exclusions, résultats et revue.'],
['Exploitation','Arrêt/retour satisfont-ils critères du Directeur?','Machine/cible, procédure et preuve autorisée.'],
['Recette','Le Directeur comprend-il le rapport et signe-t-il les critères?','Résultats par critère, restrictions, signature datée.']], [1.3,3.2,2.1])
set_table(base_tables[18],[
['Cas','Résultat attendu','Preuve'],
['AC-01 — permission absente','Arrêt avant exécution; aucun faux run, métrique ou artefact.','Motif du refus et décision manquante du Directeur.'],
['AC-02 — mapping inconnu','Aucune classe métier; codes bruts et supports seulement.','Rapport indique l’incertitude.'],
['AC-03 — simulation','Sortie marquée synthétique; aucun résultat réel insinué.','Fixtures indépendantes et libellé SIMULATED.'],
['AC-04 — échec','État exact et erreur sûre; pas de métrique inventée.','Code de sortie, dates, log expurgé.'],
['AC-05 — complétude','Run accepté référence données, code, config, environnement, méthode, résultat et limites.','Contrôle de présence/résolution des références.'],
['AC-06 — mismatch','Divergence de version/hash autorisé bloque la revue.','Référence attendue et mesure observée.'],
['AC-07 — décision','Directeur décide sur version/usage; stagiaire ne s’auto-approuve pas.','Décision datée, scope, motif, restriction.'],
['AC-08 — réseau','Aucun listener public; batch local borné.','Configuration/contrôle autorisé.'],
['AC-09 — absence vs zéro','Zéro mesuré distinct de collecte absente, périmée ou en erreur.','Couverture, unité, source, fenêtre et dénominateur.'],
['AC-10 — timeout','Relire même référence; accord du Directeur avant nouvelle commande.','Corrélation, statut final, absence de doublon.'],
['AC-11 — données sensibles','Pas de secret, ligne brute ou identifiant inutile en sortie.','Revue des champs/exemples expurgés.'],
['AC-12 — recette','Directeur accepte critères ou signe écarts/risques dans son mandat.','Matrice finale et décision datée.']], [1.5,3.0,2.1])
set_table(base_tables[21],[
['Livrable futur','Contenu minimal','Critère de remise'],
['Cahier approuvé','Périmètre, exigences, critères, deux rôles, sécurité, budget/décisions.','Version datée et décision écrite du Directeur.'],
['Spécification technique','Architecture retenue, schéma, stack/version, dépendances/licences, stockage, flux, région, coût, transferts.','Références vérifiées; décisions explicites; revue du Directeur.'],
['CLI locale','Commandes, pré-vol, batch limité, statuts et rapport.','Tests autorisés; erreurs sûres; pas de réseau implicite.'],
['Manifeste','JSON versionné et règles de données minimales.','Champs validés; pas de donnée interdite ou DB distante non approuvée.'],
['Protocole ML','Version jeu, mapping, qualité, split, modèle, métriques, limites.','Source/seuils approuvés par le Directeur; supports documentés.'],
['Rapport/artefact','Références, méthode, mesures, parentage, format/hash si permis.','Traçabilité complète et revue du Directeur.'],
['Dossier de décision','Version exacte, preuves, limites, décision et restrictions.','Décision datée liée au scope.'],
['Démonstration/retrait','Script, mode, cible, mandat, résultats, arrêt/fermeture.','Simulation/réel distincts; aucun claim production.'],
['Plan de tests/recette','Cas unitaires, intégration, sécurité, ML, UX applicable, ops et décision.','Tests écrits avant code; preuve environnement exact; signature du Directeur.'],
['Transfert/exploitation','Usage, mise à jour, accès, archivage, support, rétention, arrêt.','Directeur décide si nécessaire et fixe lieu/conditions.']], [1.45,3.1,2.05])
set_table(base_tables[22],[
['Indicateur','Définition / calcul','Cible ou méthode'],
['Complétude de provenance','Runs acceptés avec références requises / runs acceptés.','100 % proposé; run incomplet non complet; cible à confirmer.'],
['Transitions autorisées','Démarrages/décisions/promotions hors scope.','0 proposé; aucune mesure actuelle.'],
['Séparation des modes','Rapports explicitant documentaire/simulation/réel non-production.','100 % proposé; preuve cohérente.'],
['Traçabilité des mesures','Méthode, source, version, support, fenêtre et limites.','100 % proposé; seuil métier non approuvé.'],
['Durée de cycle','Temps entre événements définis par le Directeur.','Baseline à établir avant promesse.'],
['Qualité modèle','Matrice confusion, précision/rappel/F1/support; PR si utile.','Mapping, classe positive, coûts d’erreur et seuils à approuver.'],
['Rejouabilité','Runs choisis reproductibles aux versions/paramètres établis.','Tolérance à définir; pas de rerun sans autorisation.'],
['Latence/disponibilité','Mesure d’un service en ligne.','Hors batch MVP; critères si service demandé.'],
['Coût total','Calcul, stockage, réseau, backup, support, taxes et change.','Devis/plafond approuvés; UNKNOWN n’est pas zéro.']], [1.55,2.75,2.3])
set_table(base_tables[23],[
['Risque','Conséquence','Mesure','Responsable (Directeur / stagiaire)'],
['Besoin non confirmé','Outil sans valeur prioritaire.','Le Directeur confirme tâche, bénéficiaires, baseline et alternative.','Directeur : décision; stagiaire : préparation.'],
['Droits/finalité/transfert','Traitement/transfert non autorisé.','Fichier exact, droits, nouvel usage, destination et durée validés avant run.','Directeur : autorise; stagiaire : documente.'],
['Codes cible mal interprétés','Métriques/seuil erronés.','Aucun label sans source primaire et décision; codes bruts sinon.','Directeur : mapping; stagiaire : applique.'],
['Doublons/fuite/split inadéquat','Évaluation optimiste/non reproductible.','Le stagiaire propose contrôles; Directeur approuve jeu/split/protocole.','Directeur et stagiaire.'],
['Démo prise pour production','Décision fondée sur preuve limitée.','Mode/source/support/méthode/seuils/limites visibles; décision du Directeur.','Directeur : audience/acceptation; stagiaire : rapport.'],
['Machine/capacité indisponible','Retard ou dépendance incompatible.','Directeur confirme affectation, espace, OS, autorisation; C0 si approuvé.','Directeur : disponibilité; stagiaire : pré-vol.'],
['Dépendance/format dangereux','Exécution de code, fuite ou indisponibilité.','Versions/licences et format revus; privilège minimum/isolation.','Stagiaire : analyse; Directeur : autorise.'],
['Arrêt/retour non défini','Run non surveillé/retrait impossible.','Aucun run sans fenêtre, opérateur, arrêt et retour définis.','Directeur : mandat; stagiaire : runbook.'],
['Coût incomplet/renouvellement','Dépassement ou coût récurrent caché.','Prix, devise, taxes, plafond, période, backup et annulation approuvés.','Directeur : décide; stagiaire : compare.'],
['Rétention excessive','Conservation sans finalité ou fuite.','Minimisation; Directeur fixe lieu, accès, durée, suppression.','Directeur : règle; stagiaire : applique mandat.']], [1.3,1.4,2.7,1.15])

# Budget hardware, software, cloud and regional options. No trainee-time money is included.
p=find_p('Les tarifs publics Microsoft consultés le 28 octobre 2026')
set_p(p, 'Les tarifs publics Microsoft ACA de R11/R16 donnent, à titre comparatif, 4,32 USD pour 1 vCPU + 2 GiB actifs pendant 40 h, ou 78,84 USD pour 730 h en `southafricanorth` (Johannesburg), calcul seul. Stockage, réseau, requêtes, logs, backup, support, domaine, taxes, change et opérations exclus. Cette région n’est pas en Afrique de l’Ouest; ce n’est ni un devis ni un choix de fournisseur. Render/Supabase, VPS Lagos et offre béninoise sont comparés plus bas.')
p=find_p('Pour le poste local, l’énergie se calcule')
set_p(p, 'Pour le poste HP, le coût d’énergie se calcule avec puissance réellement mesurée (W × heures ÷ 1 000) et tarif applicable au compteur. La page SBEE citée dans la roadmap publie un repère professionnel de 125 XOF/kWh + 500 XOF/kVA souscrit; catégorie, contrat et facture de ce poste restent à confirmer. Ce n’est pas automatiquement le tarif applicable au stagiaire ou au projet.')
set_table(base_tables[25],[
['Ressource / option','Prix/licence ou configuration publiée','Conditions, coûts omis et décision du Directeur'],
['Poste local','HP ProBook 450 G5, Intel i5-8250U, ~24 Go RAM selon information communiquée; CPU-only.','Pas d’achat inclus si le Directeur autorise le poste existant. CPU/OS exact, état, espace libre, disponibilité, affectation et permission à confirmer.'],
['GPU local','Aucun GPU dédié/NVIDIA confirmé; aucun GPU requis pour baseline tabulaire.','Aucun achat proposé sans benchmark et devis.'],
['Python / scikit-learn','Python 3.14.10; scikit-learn 1.9.1 et dépendances open-source candidates.','Frais de licence : 0 selon licences publiées; revue transitives/version et lockfile avant installation.'],
['CLI / stockage local','argparse, csv, json, sqlite3 de la bibliothèque standard; JSON/SQLite local.','0 de service/licence; énergie, espace, backup local à confirmer.'],
['PostgreSQL','PostgreSQL 18.6, moteur relationnel open source; licence sans frais.','Hébergement, sauvegarde, administration, sécurité, mise à jour et support restent à opérer/payer.'],
['GPU cloud NVIDIA — facultatif','RunPod : page officielle consultée affiche L4 0,59 USD/h; calcul brut 10 h = 5,90 USD, 40 h = 23,60 USD. Un résultat de recherche antérieur distinguait Community 0,44 USD/h et Secure 0,59 USD/h.','Divergence de SKU/Cloud type à revalider avant chiffrage; stockage affiché à partir de 0,05 USD/GB/mois; disponibilité/région/transfert/taxes/contrat en plus. Aucun GPU/compte/run autorisé.'],
['VPS régional Lagos — option','Melbicom annonce Lagos : 1 vCore/2 Go/20 Go à 5,70 EUR/mois; 2 vCore/4 Go/40 Go à 11,40 EUR/mois.','Prix public 28-10-2026; auto-administration, backup, surveillance, Postgres, support, taxes/FX/contrat à vérifier. Option, non sélectionnée.'],
['VPS commercial Bénin — à vérifier','Benin Hosting affiche Standard : 2 CPU/2 Go/30 Go/1 To à 25 000 XOF/mois.','La page affiche « Cotonou, Bénin » et « New York, USA » sans prouver le lieu physique de ce VPS; demander confirmation écrite, backup, SLA, facture, TVA, renouvellement/sortie.'],
['Supabase — plateforme managée Postgres','Free : 0 USD, 500 MB DB, 500 MB RAM partagée, 5 GB egress; pause possible après 7 jours d’inactivité. Pro : dès 25 USD/mois, 8 GB disque, crédits compute inclus et backup quotidien 7 jours.','Snapshot 28-10-2026; Free a limites et backups non téléchargeables, pas production persistante. Aucune région Afrique listée; compute/excès/egress/taxe/FX/contrat à vérifier.'],
['Render — hébergement + Postgres managé','Free : Postgres expire à 30 jours; Web Service dort après 15 min et filesystem éphémère. Payant : Web dès 7 USD + Postgres dès 6 = ~13 USD/mois; profil plus confortable 25 + 19 = ~44 USD/mois.','Régions listées : Oregon, Ohio, Virginia, Frankfurt, Singapore; aucune Afrique. Stockage, egress, backup, logs, taxes/change et migration à confirmer; Free non production.'],
['Azure ACA — comparaison cloud','South Africa North : 4,32 USD/40 h actives ou 78,84 USD/730 h pour 1 vCPU/2 GiB, calcul illustratif.','Pas en Afrique de l’Ouest; calcul seul. GCP Johannesburg reste contradictoire dans R16; AWS Cape Town prix non concluants; aucun provider choisi.']], [1.4,2.65,2.5])
set_table(base_tables[26],[
['Scénario budgétaire','Prix direct indicatif au 28-10-2026','Interprétation / coûts non inclus'],
['1 — MVP local recommandé : HP CPU + Python/CLI + C0; C1 après permission','Licences candidates : 0 USD; cloud/DB/GPU : 0 USD par architecture locale. Aucun matériel neuf budgété.','TCO non nul : énergie, poste, disque, backup, support à confirmer. Aucun traitement distant.'],
['2 — Hébergement régional si requis : VPS Lagos','Melbicom 2 vCore/4 Go/40 Go : 11,40 EUR/mois ≈ 7 478 XOF au cours BCEAO du 27-10-2026. Option affichée au Bénin : 25 000 XOF/mois, région physique à clarifier.','Prix public, non devis; administration, PostgreSQL, backups, sécurité, support, taxes, change et transfert exclus. Le Directeur vérifie localisation/contrat.'],
['3 — Managé hors Afrique si transfert/résidence acceptés','Supabase Pro : 25 USD/mois ≈ 14 708 XOF; Render mini Web+PG : 13 USD/mois ≈ 7 648 XOF; profil 44 USD/mois ≈ 25 885 XOF.','Supabase/Render n’affichent pas de région Afrique; Free limité/non persistant. Egress, storage, taxes, change et contrat à confirmer. Décision de transfert du Directeur nécessaire.']], [1.65,2.4,2.55])

# Director-facing comparison of database engine vs managed platform vs hosting.
stack_tail=base_tables[15]
h=add_after(stack_tail._tbl,'5.5 Base de données et hébergement : distinguer les couches','Heading 2')
intro=add_after(h._p,'PostgreSQL est un moteur de base de données; Supabase est une plateforme managée bâtie autour de PostgreSQL; Render est une plateforme d’hébergement qui propose séparément des services Web et PostgreSQL managé. Leurs prix et responsabilités ne sont donc pas directement équivalents. La comparaison ci-dessous ne constitue pas une sélection.','Normal')
t=table_after(intro._p,5,3)
set_table(t,[
['Option / couche','Avantages et limites','Coût, région et porte du Directeur'],
['SQLite — fichier local','Très simple pour un index mono-machine; bibliothèque Python standard. Fichier à sauvegarder de manière cohérente; accès concurrent limité.','0 de frais de service/licence. Reste local; Directeur fixe chemin contrôlé, backup, accès et rétention.'],
['PostgreSQL — moteur DB','Moteur relationnel open source; utilisable localement ou sur un serveur. Nécessite installation, identité, mises à jour, ACL et backup.','Licence sans frais; coût d’hébergement/administration à part. Version 18.6 candidate; n’impose ni Supabase ni Render.'],
['Supabase — plateforme autour de Postgres','DB Postgres managée + fonctions/services de plateforme. Réduit une partie des opérations, mais dépend de régions/contrats et d’un fournisseur.','Free/Pro selon table 12; aucune région Afrique publiée. Toute externalisation/résidence et conditions à approuver par le Directeur.'],
['Render — plateforme d’hébergement','Héberge Web Service et offre Postgres distincte; application et base peuvent engendrer deux lignes de facture.','Dès 7 USD Web + 6 USD PG; régions publiées sans Afrique. Free ne garantit pas persistance/production; migration peut exiger une nouvelle ressource.']], [1.55,2.65,2.4])

# Questionnaire: usage, interface, DB, hosting, CPU/GPU, model/source, data, recovery, budget, availability and evidence.
hq=add_after(t._tbl,'5.6 Questionnaire d’arbitrage adressé au Directeur','Heading 2')
qi=add_after(hq._p,'Directeur : coche une option par ligne ou précise une alternative. Les recommandations ne sont pas des décisions. Sans réponse écrite, la proposition locale reste non approuvée et aucun compte, service, transfert, installation, achat ou test ne commence.','Normal')
qt=table_after(qi._p,11,4)
set_table(qt,[
['ID','Question / recommandation','Options à arbitrer','Réponse / date du Directeur'],
['Q1 — Usage','Quel besoin doit être servi en premier?','□ Workflow/documentation + rapport\n□ Évaluation tabulaire batch\n□ Revue/traçabilité multi-runs\n□ UI de saisie/revue\n□ Autre : ____','Choix : ____\nCritère de succès : ____'],
['Q2 — Interface','Recommandation : CLI locale + rapport.','□ CLI locale/batch\n□ Web Django + templates\n□ API privée/service\n□ Autre : ____','Choix : ____\nMotif : ____'],
['Q3 — Persistance/DB','Recommandation : JSON; SQLite locale seulement si nécessaire.','□ JSON + SQLite locale\n□ PostgreSQL local/VPS\n□ Supabase Postgres managé\n□ Render Postgres managé','Choix : ____\nBesoin concurrent : ____'],
['Q4 — Hébergement/région','Recommandation : pas d’hébergement dans le MVP.','□ Local CPU-only\n□ Bénin (datacenter à confirmer)\n□ Lagos, VPS régional\n□ Frankfurt/Europe après accord transfert\n□ Autre : ____','Choix/région : ____\nDonnée autorisée : ____'],
['Q5 — Calcul','Recommandation : HP CPU-only pour première baseline.','□ CPU local\n□ L4 NVIDIA ponctuelle après benchmark\n□ Autre GPU/devis\n□ Achat GPU seulement si prouvé\n□ Aucun run réel','Choix : ____\nPlafond : ____'],
['Q6 — Modèle/source','Recommandation : LogisticRegression scikit-learn CPU; pas de LLM.','□ LogisticRegression\n□ RandomForest en comparaison autorisée\n□ Modèle ouvert à inventorier\n□ API hébergée/cloud\n□ Pas de modèle sans preuve','ID/source/version/licence : ____'],
['Q7 — Données/transfert','C1 et tout transfert exigent une autorisation précise distincte.','□ C0 synthétique seulement\n□ C1 exact en local après droits/mapping\n□ Transfert vers service/région nommés\n□ Refus de transfert externe','Fichier/finalité : ____\nDestination/durée : ____'],
['Q8 — Sauvegarde/récupération','Quel niveau et délai de restauration sont réellement nécessaires?','□ Pas de service; copie locale contrôlée\n□ Backup local chiffré\n□ Backup fournisseur + test restore autorisé\n□ RTO/RPO à définir\n□ Pas de backup choisi','Lieu/chiffrement/rétention : ____\nRTO/RPO : ____'],
['Q9 — Budget/taxes','Fixer plafonds ponctuel et récurrent, devise et traitement fiscal.','Plafond/mois : ____ XOF/USD/EUR\nPlafond ponctuel : ____\n□ HT □ TTC □ à confirmer','TVA/taxes/FX : ____\nDécision : ____'],
['Q10 — Disponibilité/preuves','La machine et les conditions de preuve sont à confirmer avant toute opération.','HP ProBook 450 G5 : confirmer CPU exact (i5-8250U rapporté), OS/RAM/disque libre ____\nUsage affecté/autorisé? ____\nDisponibilité/horaires ____','Preuves demandées : confirmation machine; devis officiel/localisation; contrat/backup; modèle+version+licence+format; autorisation fichier/transfert.\nDate : ____']], [0.9,1.65,2.8,1.25])

# Model selection and retrieval method; record the existing script as unverified and do not execute it.
hm=add_after(qt._tbl,'5.7 Choix, provenance et récupération d’un modèle','Heading 2')
mi=add_after(hm._p,'Méthode proposée : (1) le Directeur confirme tâche, critères d’erreur et données autorisées; (2) comparer un modèle classique local, un modèle ouvert récupéré et une API/modèle hébergé; (3) identifier la source canonique, l’auteur/éditeur, l’ID exact, version/commit, poids, format, date et empreinte fournie par la source; (4) examiner séparément les licences du code, des poids et des données, restrictions d’usage commercial/redistribution et obligations d’attribution; (5) évaluer format/risque avant chargement; (6) comparer coût total, accès, région, transfert, rétention et sortie; (7) écrire protocole/tests avant tout run; (8) obtenir l’autorisation écrite du Directeur pour le fichier, l’usage, la cible, la version et la fenêtre. Toute porte manquante = pas de récupération, chargement ou exécution.','Normal')
mt=table_after(mi._p,5,3)
set_table(mt,[
['Voie de récupération','Avantages et limites','Coûts et vérifications obligatoires'],
['Baseline tabulaire locale (scikit-learn)','Petite, CPU, facile à versionner; dépend des droits/mapping du dataset et n’est pas un modèle déjà autorisé.','Licence code et dépendances; version; format; temps CPU/disque; aucune métrique sans protocole. Candidat recommandé uniquement si le Directeur autorise.'],
['Modèle à poids ouverts, téléchargé depuis source canonique','Peut s’exécuter localement et éviter l’envoi des entrées à une API; poids parfois volumineux, GPU/dépendances/compatibilité requis.','Vérifier ID/commit, origine, licence du poids distincte du code, format sûr, hash/signature, stockage, coût de transfert/disque/compute.'],
['API ou modèle hébergé dans le cloud','Moins d’opérations d’inférence; modèle et capacité peuvent être gérés par fournisseur.','Tarif par requête/token/heure + stockage/egress; région, DPA/conditions, sous-traitants, rétention, données envoyées et sortie à vérifier. Pas de transfert sans permission.'],
['Script d’évaluation amont signalé par l’utilisateur','Peut être un artefact documentaire utile après inventaire; son existence ne valide ni modèle, ni résultat, ni licence.','Chemin/version/provenance/résultats non vérifiés ici; ne pas l’exécuter. R5 reste `RAW_CODE_ONLY`; ne pas ouvrir/lire/hasher/parser d’artefact R5 non-Markdown.']], [1.55,2.6,2.45])
mn=add_after(mt._tbl,'Format de confiance : ne pas charger un modèle sérialisé non fiable. Préférer un format non exécutable documenté pour le modèle exact; les formats Python pickle/joblib peuvent exécuter du code à la désérialisation et exigent une source explicitement approuvée, un environnement isolé et une revue de sécurité. Les alternatives « pickle-free » et leur niveau de maturité/version doivent être vérifiés dans les sources officielles avant usage. La licence du dépôt ne suffit pas à établir les droits sur les poids, le dataset ou les résultats. `result=-1/1` reste opaque; aucune conclusion métier n’en est déduite.','Normal')

# TCO gate appended after the existing single-cell formula table.
hc=add_after(base_tables[27]._tbl,'12.5 Préconditions avant hébergement, achat ou transfert','Heading 2')
add_after(hc._p,'Avant d’activer une offre gratuite ou payante, le Directeur vérifie et consigne : localisation physique réelle et sous-traitants; contrat/conditions de traitement; permission précise du fichier/nouvel usage/destination/durée; devis/facture, devise, TVA, frais de change/carte, renouvellement et plafond; compute/stockage/egress inclus et dépassements; sauvegardes et restauration; sécurité, accès, chiffrement, journaux et rétention; support/SLA; durée, annulation, export, suppression et sortie. La page explicative officielle DGI consultée présente 18 % comme taux standard de TVA, mais cette valeur est seulement une sensibilité : applicabilité 2026 aux services transfrontaliers, facturation, retenues, déductibilité et obligations doivent être vérifiées à partir du CGI 2026 selon la transaction. Ce document n’est pas un avis fiscal. Les licences et versions exactes des logiciels/dépendances sont revues avant toute installation. Aucun service, compte, essai payant, achat, contrat ou transfert n’est autorisé par ce document.','Normal')

# Two-person governance and approval tables.
set_p(find_p('13.2 Matrice de responsabilités à compléter'),'13.2 Matrice des responsabilités du projet')
set_table(base_tables[28],[
['Activité','Directeur — décision/autorisation','Stagiaire — préparation/réalisation','Preuve / limite'],
['Valider besoin/cahier','Confirme besoin, périmètre, priorité, budget et GO.','Prépare cahier, comparaison, questions.','Version et décision datée du Directeur.'],
['Données/simulations','Fournit/autorise fichier exact, nouvel usage, provenance, mapping, finalité, durée et transfert.','Prépare inventaire; traite le seul périmètre expressément autorisé.','Permission précise; aucune réutilisation/transmission implicite.'],
['Stack/ressources/fournisseur','Choisit stack, machine, région, service, coût, contrat et versions.','Recherche prix/sources, prépare architecture; vérifie après autorisation.','Version/licence/devis/taxes/FX et décision documentés.'],
['Tests/exécution','Approuve plan, cas, environnement, données, cible, fenêtre, opérateur et arrêt.','Écrit tests avant code futur; exécute uniquement sous mandat.','Aucun PASS sans preuve environnement exact.'],
['Évaluation/revue','Valide protocole, mapping, métriques, limites et décision finale.','Prépare rapport, supports et limites.','Directeur seul approbateur du projet.'],
['Démo/arrêt','Autorise version, audience, transfert, cible et fermeture.','Prépare runbook; opère seulement si désigné.','Aucun endpoint public; mandat distinct.'],
['Coûts/contrats','Autorise plafond, taxes, paiement, renouvellement, annulation et sortie.','Compare options; ne crée compte et n’achète pas.','Accord écrit avant service/achat.'],
['Conservation/transfert','Fixe lieu, accès, durée, sauvegarde et suppression.','Applique/documente seulement les instructions autorisées.','Aucune suppression déclarée sans preuve.']], [1.3,1.85,1.85,1.7])
set_p(find_p('Les fonctions sont à attribuer;'), 'Le Directeur est le décideur unique, responsable des données, référent métier/ML/technique, autorisateur des environnements et signataire de recette. Le stagiaire est le porteur technique; il prépare les décisions, écrit les tests avant le code futur et réalise uniquement les tâches autorisées. Aucun autre rôle interne n’est prévu. Toute demande d’information ou d’arbitrage est adressée au Directeur.')
set_table(base_tables[29],[
['Décision','Autorité dans le projet','Portée'],
['Approbation du cahier','Directeur d’EM Consulting Bénin','Version exacte, exigences, réserves, stack, budget et étape suivante.'],
['Autorisation données/transfert','Directeur','Fichier, finalité, droits, traitement, destination/région, durée et contrat éventuel.'],
['Autorisation test/exécution','Directeur','Machine, données, version, commande, opérateur, fenêtre, réseau, arrêt et preuve.'],
['Approbation démo/recette','Directeur','Version, audience, usage, critères et restrictions; ne vaut pas production.'],
['Approbation production','Hors MVP; nouvelle décision du Directeur','Nouvelle analyse de l’architecture, données, sécurité, exploitation et budget.']], [1.75,1.9,3.0])
set_table(base_tables[30],[
['Terme','Définition'],
['MLOps','Pratiques reliant développement ML, exécution, traçabilité, validation, livraison et exploitation.'],
['MVP','Première tranche produit, limitée ici à un workflow local conditionnel.'],
['Directeur','Décideur unique; point de référence métier/technique/ML, données, dépenses, autorisations et recette.'],
['Stagiaire','Porteur technique qui prépare et réalise uniquement le travail autorisé par le Directeur.'],
['Modèle candidat','Version dont références, preuves et décisions sont rassemblées pour revue.'],
['Run/exécution','Tentative réelle identifiée; demande/plan n’est pas un run.'],
['Runner','Processus séparé exécutant une tâche sous limites de droits/ressources.'],
['Manifeste','Enregistrement structuré des références, versions, résultats, limites et décisions.'],
['Artefact','Fichier utilisé/produit : modèle, rapport, configuration ou sortie.'],
['Lineage/parentage','Liens entre données, code, configuration, exécution, évaluation et artefact.'],
['Batch/lot','Exécution finie sur un ensemble d’entrées; distincte d’une API continue.'],
['TCO','Coût total de possession : matériel, énergie, services, réseau, stockage, backup, taxes, change et support.']], [1.65,4.95])
