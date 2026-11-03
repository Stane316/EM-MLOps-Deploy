from pathlib import Path
from shutil import copy2
from docx import Document
from docx.shared import Pt, Inches
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_CELL_VERTICAL_ALIGNMENT
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.text.paragraph import Paragraph
from docx.opc.constants import RELATIONSHIP_TYPE as RT

path = Path('/home/user/Blueprint/CAHIER_DES_CHARGES_EM_MLOPS_DEPLOY.docx')
backup = Path('/home/user/Blueprint/ROADMAPS_ET_AUDIT/CAHIER_DES_CHARGES_EM_MLOPS_DEPLOY_PRE_REVISION_2026-10-28.docx')
if not backup.exists(): copy2(path, backup)
doc = Document(path)
base_tables = list(doc.tables)

# Helpers: preserve the existing document/table framework while replacing content.
def set_p(p, text):
    if p.runs:
        p.runs[0].text = text
        for r in list(p.runs)[1:]: r._element.getparent().remove(r._element)
    else: p.add_run(text)
    return p

def replace_p(fragment, text):
    hits = [p for p in doc.paragraphs if fragment in p.text]
    if not hits: raise ValueError(f'Paragraph not found: {fragment!r}')
    return set_p(hits[0], text)

def set_cell(cell, text):
    p = cell.paragraphs[0] if cell.paragraphs else cell.add_paragraph()
    set_p(p, text)
    for extra in list(cell.paragraphs)[1:]: extra._element.getparent().remove(extra._element)
    p.paragraph_format.space_before = Pt(0); p.paragraph_format.space_after = Pt(2); p.paragraph_format.line_spacing = 1.0
    return p

def set_table(table, rows, widths=None):
    n = len(table.columns)
    if any(len(row) != n for row in rows): raise ValueError(f'Expected {n} cells per row')
    while len(table.rows) > len(rows):
        tr = table.rows[-1]._tr; tr.getparent().remove(tr)
    while len(table.rows) < len(rows): table.add_row()
    table.alignment = WD_TABLE_ALIGNMENT.CENTER; table.autofit = False
    if widths:
        for i,w in enumerate(widths): table.columns[i].width = Inches(w)
        for row in table.rows:
            for i,w in enumerate(widths): row.cells[i].width = Inches(w)
    for ri,row in enumerate(rows):
        for ci,text in enumerate(row):
            cell=table.cell(ri,ci); cell.vertical_alignment=WD_CELL_VERTICAL_ALIGNMENT.TOP
            p=set_cell(cell,text)
            for r in p.runs:
                r.font.name='Aptos'; r.font.size=Pt(9.5)
                if ri==0: r.bold=True
    for cell in table.rows[0].cells:
        tcPr=cell._tc.get_or_add_tcPr(); shd=tcPr.find(qn('w:shd'))
        if shd is None: shd=OxmlElement('w:shd'); tcPr.append(shd)
        shd.set(qn('w:fill'),'DCEAF5'); shd.set(qn('w:val'),'clear')

def set_callout(table, text):
    if len(table.rows)!=1 or len(table.columns)!=1: raise ValueError('Expected 1x1 callout')
    p=set_cell(table.cell(0,0),text)
    for r in p.runs: r.font.name='Aptos'; r.font.size=Pt(10)

# Cover and version.
set_p(doc.paragraphs[3], 'Spécifications fonctionnelles et techniques\nRoadmap conditionnelle, stack détaillée et options de coûts')
set_p(doc.paragraphs[5], 'Version 1.1 enrichie pour arbitrage du Directeur. Ce document présente une cible, une roadmap, une stack candidate avec alternatives et des prix publics datés. Les choix restent à valider par le Directeur; le cahier ne vaut ni contrat, ni achat, ni autorisation de transfert, ni GO de développement ou d’exécution.')
set_table(base_tables[1], [['Version','1.1'],['Date','28 octobre 2026'],['Statut','Version détaillée pour décision du Directeur — non approuvée']], [1.6,5.0])
set_callout(base_tables[2], 'Recommandation principale / Après décision du Directeur, démarrer par un MVP local CPU-only : Python + CLI + manifeste JSON versionné, données locales autorisées, modèle tabulaire simple et rapport lisible. Aucun PostgreSQL, Supabase, Render, GPU, endpoint, cloud ou service n’est requis par défaut. Les options web/DB/hébergement/GPU sont comparées plus loin; le Directeur les choisit avant toute implémentation.')

# Executive summary, context and scope.
replace_p('Décisions à obtenir avant la suite :', 'Décisions à obtenir avant la suite : le Directeur confirme le problème, le périmètre, la valeur et la disposition des exigences candidates; répond au questionnaire de stack/hébergement/coût; confirme les données, permissions de transfert, machine et environnement; puis autorise séparément chaque traitement, test, démonstration ou achat éventuel.')
replace_p('Le projet est porté par un stagiaire sous la direction d’EM Consulting Bénin.', 'Le projet est porté par un stagiaire pour le Directeur d’EM Consulting Bénin. Le noyau comprend uniquement le Directeur et le stagiaire : le Directeur est décideur métier et technique, référent ML, autorise les données, valide les dépenses et signe la recette; le stagiaire prépare et réalise les tâches autorisées. Toute question doit être adressée au Directeur.')
replace_p('La vision est un plan de contrôle léger qui aide les acteurs habilités', 'La vision est un plan de contrôle léger pour le Directeur et le stagiaire, qui rend visibles ce qui a été demandé, sur quelles références, dans quel mode, avec quel résultat, quelles limites et quelle décision du Directeur.')
replace_p('Le périmètre de travail recommandé est interne à une seule organisation et limité à un workflow de démonstration.', 'Le périmètre recommandé est un projet interne porté par deux personnes seulement : le Directeur (décideur unique) et le stagiaire (porteur technique). La démonstration reste limitée à un workflow. Aucun public externe, client, troisième intervenant, multi-équipe, multi-tenant ou service disponible en continu n’est inclus.')
replace_p('Les fonctions suivantes décrivent les responsabilités nécessaires.', 'Les seules personnes du projet sont le Directeur et le stagiaire. Le Directeur est le point de référence unique pour les décisions métier, les données, la technique/ML, les coûts, les autorisations et la recette. Le stagiaire prépare les propositions et réalise uniquement les tâches autorisées.')
replace_p('Le plan est relatif, sans dates calendaires ni durée ferme.', 'Le plan est une estimation de travail conditionnelle, sans dates calendaires. Hypothèse : 6 à 10 heures de travail par semaine; charges par sprint indiquées. Les heures ne constituent pas un coût salarial et aucun prix du temps du stagiaire n’est porté au budget.')
replace_p('Un profil HP ProBook 450 G5 avec processeur Intel Core i5-8250U', 'Ressource communiquée par le stagiaire : HP ProBook 450 G5, Intel Core i5-8250U et environ 24 Go de RAM (configuration rapportée, non inspectée ici). Cela permet seulement de planifier une baseline CPU de petit jeu tabulaire; aucun GPU NVIDIA n’est présumé ou nécessaire au MVP. Avant tout run, le Directeur confirme le modèle et le CPU exacts (i5-8250U selon l’information communiquée), l’affectation, l’OS, la mémoire, l’espace disque libre, la disponibilité et l’autorisation d’exécution. Aucune propriété/affectation à EM Consulting n’est déduite.')
replace_p('Avant tout traitement réel de données personnelles, l’owner et un conseil compétent qualifient', 'Avant tout traitement réel de données personnelles, le Directeur documente finalité, catégories, droits, base applicable, formalités APDP, transferts, conservation, sécurité et toute AIPD/formalité requise. Le stagiaire prépare l’inventaire et n’utilise que le fichier exact et le périmètre autorisés par écrit par le Directeur. Si une consultation externe est légalement nécessaire, elle est décidée par le Directeur et ne crée pas un troisième rôle dans l’équipe. Cette recherche n’est ni un avis juridique ni une déclaration de conformité.')
replace_p('Aucun test produit n’a été exécuté pour ce cahier.', 'Aucun test produit n’a été exécuté pour ce cahier. Avant tout code futur, le stagiaire rédige les cas, fixtures, oracles, procédures et critères de sortie de chaque sprint; le Directeur les approuve. Un test produit ne sera exécuté qu’après autorisation écrite du Directeur, avec l’environnement, les données et le mode indiqués. Une simulation, une fixture ou un contrôle documentaire ne prouve pas une performance ML réelle.')
replace_p('À titre de comparaison seulement, les tarifs publics Microsoft consultés le 28 octobre 2026', 'Les tarifs publics Microsoft consultés le 28 octobre 2026')
replace_p('Pour un poste local, l’énergie exige une puissance mesurée', 'Pour le poste local, l’énergie se calcule à partir de la puissance réellement mesurée et du tarif applicable au compteur. Le tarif professionnel SBEE est un repère daté, pas un tarif personnel ou une facture projet. Licences gratuites ne signifient pas énergie, sauvegarde, matériel, support ou hébergement gratuits.')
replace_p('Les références ci-dessous fondent les éléments techniques, juridiques et de coût.', 'Les références ci-dessous fondent les éléments techniques, juridiques et de coût. Prix et versions sont des snapshots publics consultés le 28 octobre 2026; revalider avant décision, commande ou verrouillage de dépendances. Un prix public n’est ni devis ni TCO; crédits gratuits sont conditionnels et taxes/change peuvent être exclus.')

# Replace governance role bullets exactly; all decision paths lead to the Director.
role_map={
'Baseline. La direction confirme ou modifie le problème, le public, le périmètre et les exigences avant engagement de développement.':'Baseline. Le Directeur confirme ou modifie problème, bénéficiaires (Directeur et stagiaire), périmètre et exigences avant tout développement.',
'Données. L’owner et les fonctions juridiques/privacité/statistique valident source, droits, mapping et finalité.':'Données. Le Directeur fournit ou autorise les données, confirme droits, finalité, source et mapping; le stagiaire ne traite que le périmètre ainsi autorisé.',
'Architecture. Technique et sécurité valident environnement, permissions, dépendances, isolation et limites réseau.':'Architecture. Le Directeur valide environnement, permissions, stack, versions, isolation et limites réseau après étude préparée par le stagiaire.',
'Recette. L’approbateur métier/technique est nommé; les résultats sont examinés sur critères fixés.':'Recette. Le Directeur est l’unique approbateur; il examine les preuves et signe ou refuse les critères préalablement définis.',
'Changements. Modification de scope, données, environnement, cible ou service versionnée et revue par les owners concernés.':'Changements. Toute modification du périmètre, des données, de l’environnement, de la cible ou d’un service est versionnée et soumise au Directeur avant application.',
'Action opérationnelle. Mandat séparé: opérateur, cible, durée, données, actions, preuve et arrêt.':'Action opérationnelle. Le Directeur délivre un mandat séparé qui nomme l’opérateur (Directeur ou stagiaire), la cible, la durée, les données, les actions, la preuve et l’arrêt.'}
for p in doc.paragraphs:
    if p.text in role_map: set_p(p,role_map[p.text])

# Callouts.
set_callout(base_tables[6], 'Règle de choix / C1 ne peut soutenir une démonstration ML qu’après autorisation du Directeur pour le nouvel usage et le fichier exact, vérification des droits, source primaire du mapping et protocole approuvé. C0 peut servir aux fixtures de workflow expressément autorisées; une simulation ne prouve pas la performance ML. Aucun transfert externe n’est implicite.')
set_callout(base_tables[14], 'Portée / Architecture logique uniquement. Le Directeur arbitre stack, stockage, identité, hébergement et coûts via le questionnaire. Aucune installation, version, dépense, base, compte, fournisseur, transfert, endpoint ou cible n’est adopté par ce schéma.')
set_callout(base_tables[20], 'Règle d’arrêt / Si décision du Directeur, droit, permission de transfert, version, ressource, cible ou coût ne peut être confirmé, rester à la documentation ou à une simulation synthétique expressément autorisée. Aucun test n’est exécuté parce qu’il apparaît dans la roadmap.')
set_callout(base_tables[24], 'Budget global / Aucun budget, devis, facture, service ou contrat n’est approuvé. Les tableaux comparent des prix publics datés, sans fixer un achat. Le MVP local peut éviter les frais de licence/cloud, mais énergie, poste, sauvegardes, support et autres coûts ne sont pas réputés gratuits. Les prix sont en USD, EUR ou XOF; TVA et change sont à vérifier par le Directeur.')
set_callout(base_tables[27], 'TCO de travail / Matériel éventuellement acquis + énergie mesurée + licences/services + calcul + stockage + réseau/transfert + DNS/domaine/TLS + journaux + sauvegardes/restauration + support + taxes/frais de change. Aucun coût horaire du stagiaire n’est inclus.')

# Core functional scope: exactly two people and explicit Director authorization.
set_table(base_tables[4],[
['Personne du projet','Responsabilité dans EM MLOps Deploy','Décision ou preuve associée'],
['Directeur d’EM Consulting Bénin — décideur unique','Bénéficiaire et référent métier/technique/ML; fournit ou autorise données et simulations; choisit périmètre, stack, environnement, budget, transferts et essais; valide les résultats et signe la recette.','Décisions et permissions écrites, y compris fichier exact, usage, destination, durée, test et version.'],
['Stagiaire — porteur et réalisation technique','Prépare cahier, spécifications, stack, tests avant code, implémentation future et rapports; exécute uniquement ce que le Directeur autorise; signale limites/coûts.','Livrables datés, références, tests autorisés, résultats et demandes adressées au Directeur. Le stagiaire ne s’auto-autorise pas.']], [1.55,3.1,2.05])
set_table(base_tables[5],[
['Dans le MVP proposé','Hors périmètre par défaut'],
['Un projet, une tâche, un candidat; noyau de travail Directeur + stagiaire.','Tiers utilisateurs, équipe élargie, clients, multi-organisation ou multi-tenant.'],
['Manifeste versionné et rapport local; références plutôt que copies de données.','Registry central ou stockage distant sans besoin et décision du Directeur.'],
['Préparation, évaluation et rapport pour une tâche tabulaire autorisée.','Données client/internes, URL en direct, crawling, collecte Web ou flux SIEM.'],
['Runner local batch limité, après autorisation écrite.','Endpoint public, serving permanent, API d’inférence ou trafic externe.'],
['Revue et décision du Directeur distinctes du calcul du stagiaire.','Auto-promotion, réentraînement ou action cyber automatique.'],
['Journal minimal et rapport consultable hors ligne.','SLA, astreinte, dashboard production ou monitoring 24/7.'],
['HP local CPU-only, sous validation du Directeur.','Achat de GPU, hébergement cloud ou transfert externe non autorisés.'],
['C0 pour fixtures; C1 après nouvelle autorisation du Directeur.','Supposition de disponibilité, permission, propriété ou accès à un système.']], [3.35,3.35])

set_table(base_tables[7],[
['ID','Exigence et comportement attendu','Critère d’acceptation observable'],
['FR-01','Créer scope/candidat avec tâche, objectif, décision du Directeur et mode.','Référence stable; champ absent visible; aucun traitement avant autorisation.'],
['FR-02','Référencer source/version, licence déclarée, finalité, permission, date, format et validation du Directeur.','Le Directeur autorise le fichier exact et le nouvel usage; absence/hors scope bloque le pré-vol.'],
['FR-03','Décrire schéma, codage, exclusions, doublons et risques de fuite avant évaluation.','Méthode et contrôles affichés; aucun mapping métier inféré d’un code numérique.'],
['FR-04','Relier révision de code, configuration non secrète, environnement et dépendances exactes.','Rapport sur versions réellement verrouillées; aucun secret exporté.'],
['FR-05','Créer demande avec travail, mode, références, limites, cible logique et autorisation.','Réception distincte du lancement; aucun run/résultat fictif.'],
['FR-06','Pré-vol des droits, références, version, mapping, configuration, capacité et destination.','Décision/permission manquante = motif visible et aucun runner.'],
['FR-07','Exécuter une tâche batch via processus local séparé, privilèges/ressources limités.','Run réel sous mandat du Directeur; pas de listener/sortie réseau par défaut.'],
['FR-08','Enregistrer statut, dates réelles, code de sortie, version et erreur sûre.','Run absent sans ID/métrique; échec ne devient pas succès.'],
['FR-09','Présenter métriques conformes au mapping avec support, méthode, split et seuil.','Métriques par classe seulement après validation; sinon codes bruts.'],
['FR-10','Référencer artefact/parents; consigner format, taille, hash si permis.','Hash = identité binaire, pas preuve de droits, provenance ou sûreté.'],
['FR-11','Générer dossier de revue d’une version exacte, preuves, limites et contrôles manquants.','Le Directeur retrouve références/support/mode/dates sans données brutes.'],
['FR-12','Enregistrer décision motivée du Directeur pour usage/version déterminés.','Décision datée, scope et restrictions; aucun rôle tiers d’approbation.'],
['FR-13','Créer intention avec cible, mode, fenêtre, arrêt, retour et autorisation du Directeur.','Intention documentaire; aucun contact de cible ou changement réseau.'],
['FR-14','Inférence batch locale non-production seulement si le Directeur l’autorise séparément.','Rapport : fichier, version, opérateur (Directeur/stagiaire), mode, résultat.'],
['FR-15','Arrêter/retirer/archiver selon décision de conservation du Directeur.','Le stagiaire documente; aucune suppression déclarée sans preuve.'],
['FR-16','Produire manifeste machine-lisible et rapport lisible hors ligne.','Synthèse, références, méthode, résultats, erreurs, décision et limites.'],
['FR-17','Préserver historique des modifications et relations entre versions.','Tout changement de données/code/configuration/environnement/modèle crée une version.'],
['FR-18','Traiter timeout et reprises sans doublon d’effet.','Relire même référence et obtenir accord du Directeur avant nouvelle commande.']], [0.75,3.35,2.5])

# Data objects and workflow gates.
set_table(base_tables[9],[
['Objet','Champs minimaux','Limite / règle'],
['Candidat/scope','ID, projet, tâche, objectif, version, mode et décision du Directeur.','Un scope par tranche; champ absent = BLOCKED, pas de supposition.'],
['Source de données','Référence exacte, version, provenance/licence déclarée, finalité, date et format.','Directeur fournit/autorise; aucune copie brute sans mandat.'],
['Autorisation','Décision datée du Directeur, fichier, nouvel usage, destination/transfert, durée et restrictions.','Permission antérieure ne s’étend pas à nouvel usage/fournisseur.'],
['Configuration','Code, configuration non secrète, runtime, versions verrouillées et environnement.','Aucun secret dans manifeste/rapport.'],
['Demande/run','ID, tâche, opérateur (Directeur/stagiaire), mode, cible logique, début/fin et état.','Pas d’ID de run inventé.'],
['Évaluation','Méthode, split, support, unité, métriques permises et limites.','`-1/1` opaque tant que mapping primaire non autorisé/validé.'],
['Artefact','Référence, type, format, version, parentage et hash si permis.','Hash n’établit ni permission ni provenance.'],
['Décision','Décision du Directeur, version, usage, date, motif, restrictions et durée.','Pas d’auto-approbation; aucune autorisation production implicite.'],
['Journal/rapport','Statuts, dates, erreurs sûres et références minimales.','Minimiser payload, secrets et chemins; rétention fixée par le Directeur.']], [1.3,2.75,2.55])
set_table(base_tables[10],[
['Étape','Action','Sortie / porte'],
['1. Cadrer','Le Directeur confirme tâche, valeur, finalité, scope, mode et interdictions.','Scope/critères décidés par écrit.'],
['2. Données','Le Directeur fournit ou autorise C1 avec droits/fichier/mapping; sinon C0 si approuvé.','Référence et limites; pas de transfert implicite.'],
['3. Préparer','Le stagiaire référence source, code, configuration, environnement et split.','Manifeste versionné; pas de donnée brute non autorisée.'],
['4. Contrôler','Vérifier autorisation écrite, cible, versions, capacité, transfert et limites.','Si une porte manque, arrêt avant runner.'],
['5. Exécuter','Le stagiaire lance le batch local sous mandat précis du Directeur.','Statut, durée, code de sortie, logs minimisés.'],
['6. Évaluer','Le stagiaire applique protocole/métriques approuvés par le Directeur.','Rapport/support/méthode; codes bruts si mapping inconnu.'],
['7. Revoir','Le Directeur examine la version exacte et tranche sur le scope.','Décision motivée, datée et limitée.'],
['8. Démo','Le Directeur fixe fenêtre, cible, arrêt, retour, transfert; stagiaire prépare l’intention.','Intention seule, aucune action automatique.'],
['9. Clôturer','Le Directeur fixe conservation/suite; le stagiaire consigne preuves permises.','État final et rétention documentés.']], [1.15,3.25,2.2])

# Interface modes, modules and stack with current versions/licences.
set_table(base_tables[11],[
['Mode','Ce qu’il démontre','Ce qu’il ne démontre pas'],
['Documentaire','Compréhension du cahier, sources et états proposés.','Aucun comportement ou résultat produit.'],
['Simulation synthétique','Branchements/messages sur fixtures inventées autorisées.','Entraînement représentatif, performance, cible réelle ou détection.'],
['Réel non-production batch','Exécution effective sur version/entrée autorisées, localement.','Service distant, production, trafic client ou SLA.'],
['Production','Hors périmètre du MVP.','Aucune preuve d’aptitude à l’exploitation.']], [1.5,2.6,2.5])
set_table(base_tables[12],[
['Module','Fonction','Frontière / limite'],
['CLI/rapport','Créer demande, afficher références et produire rapport hors ligne.','Aucune connexion réseau ou commande de déploiement active.'],
['Noyau de contrôle','Valider scope, références, états et préconditions.','Refus par défaut si autorisation du Directeur manque.'],
['Manifeste','Versionner source, code, environnement, run, métriques, artefact, décision.','JSON proposé; stockage local; accès/rétention/backup à valider.'],
['Runner local','Tâche ML dans processus séparé, limité.','Privilèges minimaux, réseau fermé par défaut; isolation à valider.'],
['Évaluation','Mesures et rapport selon mapping/protocole approuvés.','Pas de classe/seuil inventé; CPU d’abord.'],
['Revue humaine','Présenter preuves et enregistrer la décision du Directeur.','Directeur seul approbateur; pas d’approbation automatique.'],
['Artefact','Type/format/version/hash éventuel/parentage.','Pas de chargement sans provenance, format de confiance et permission.'],
['Journal minimal','Statuts, dates, erreurs et événements nécessaires.','Pas de payload, secret ou donnée superflue.']], [1.35,2.85,2.4])
set_table(base_tables[13],[
['Couche','Baseline candidate et versions vérifiées au 28-10-2026','Licence/coût, alternatives et décision requise'],
['Runtime','Python 3.14.10 (release 25-10-2026), environnement virtuel; compatibilité OS à vérifier.','PSF License v2; 0 frais de licence. Aucun runtime installé ici; le Directeur approuve version avant installation.'],
['CLI','`argparse`, `pathlib`, `csv`, `json`, `sqlite3` de la bibliothèque standard.','0 frais additionnels; MVP CLI locale. Typer optionnel, non nécessaire.'],
['Entrées/sorties','CSV local + manifeste JSON versionné; rapport lisible.','Bibliothèque standard; Pandas seulement si justifié/autorisé.'],
['ML tabulaire','scikit-learn 1.9.1 stable; baseline LogisticRegression CPU; RandomForest seulement en comparaison approuvée.','BSD 3-Clause, pas de frais de licence. Dépendances minimales : NumPy ≥1.24.1, SciPy ≥1.10.0, Narwhals ≥2.0.1, joblib ≥1.4.0, threadpoolctl ≥3.5.0; wheels Windows x64 pour Python 3.14 référencées sur PyPI. Compatibilité documentaire seulement, à verrouiller/vérifier avant toute installation; aucune performance démontrée.'],
['Modèle externe/format','Pas de LLM/service IA dans le MVP; format sûr et provenance à revoir avant récupération.','Modèle, code, poids et données peuvent avoir des licences distinctes; voir procédure 5.7.'],
['Tests','`unittest` standard library; `pytest` est une alternative à examiner après arbitrage.','Licence/dépendances exactes à consigner; cas/oracles rédigés avant code futur.'],
['Manifeste/stockage local','JSON versionné; SQLite locale seulement si un index structuré est requis.','Pas de frais de service; sauvegarde/rétention à décider. Pas de DB distante par défaut.'],
['Tracking/registry — option','Manifeste-first; MLflow OSS 3.17.2 uniquement si recherche multi-runs/collaboration/registry est confirmée.','Dépôt MLflow Apache-2.0; 0 frais de licence OSS. Option tracking/registry, non base/hébergement; backend SQL, artifact store, accès, backup et opérations sont des coûts distincts; version à revalider.'],
['Versionnement data — option','DVC OSS 3.67.1 seulement si versionnement Git-natif de fichiers/pipelines répond à besoin établi.','Dépôt DVC Apache-2.0, 0 frais de licence pour le code OSS; DVC Studio/GTO, remote/cache/credentials/transfert et conditions distincts à vérifier; aucune adoption/copie n’est autorisée par le nom de l’outil.'],
['Base relationnelle — option','PostgreSQL 18.6 (version mineure stable courante observée); PostgreSQL 19 encore RC1.','Licence PostgreSQL permissive, sans frais logiciel; administration, backup et hébergement restent. Choix seulement si besoin confirmé.'],
['UI Web — option','Django 5.2.18 LTS + templates si le Directeur demande une UI Web; Django 6.1.2 est le plus récent observé.','BSD, sans frais de licence; LTS annoncée jusqu’en avril 2028; version/compatibilité à revalider.'],
['Compute / hosting','CPU local par défaut; pas de GPU NVIDIA présumé. Aucun hébergement pour MVP.','L4 cloud seulement si benchmark autorisé prouve le besoin; fournisseurs/régions non choisis. Voir section 12.']], [1.3,2.8,2.5])

set_table(base_tables[15],[
['Besoin confirmé / approche','Alternative à comparer','Avantages, limites et porte du Directeur'],
['Build complet sur mesure','Construire tracking/registry/orchestration/serving maison.','Non recommandé pour un MVP unique : réimplémente fonctions standards et augmente maintenance/sécurité; seulement si besoin documenté non couvert.'],
['Buy / plateforme managée','Service commercial hébergé choisi après diligence.','Peut réduire les opérations d’infrastructure; prix, région, transferts, support, contrat, export et sécurité inconnus. Aucun fournisseur retenu.'],
['Hybrid léger — shortlist R4, non approuvée','Runner Python + MLflow OSS 3.17.2 (Apache-2.0); manifest-first local demeure le point de départ le plus léger.','MLflow apporte tracking/registry; backend SQL, artifact store, accès, backup et opérations à prévoir. Le Directeur confirme le besoin avant adoption.'],
['Orchestration multi-pipeline — V2 seulement','Kubeflow Pipelines 2.17.3 (Apache-2.0; pas de frais de licence OSS connus) + Kubernetes, avec tracking séparé.','Pertinent pour workflows multiples/distribués; cluster/calcul/stockage/ops restent des coûts, charge élevée et disproportionnée pour un workflow local tant qu’aucun cluster n’est confirmé.'],
['Collaboration / nombreux runs','MLflow OSS pour tracking + registry; backend SQL et artifact store séparés.','Le Directeur confirme besoin, accès, sauvegarde, rétention, région, coût et exploitation; version/licences à revalider.'],
['Versionnement Git-native de grands jeux/pipelines','DVC OSS 3.67.1 (Apache-2.0) + remote/cache, si besoin établi.','DVC Studio/GTO et remote/credentials/transfert sont distincts; destination, permission, région, coût et rétention à approuver.'],
['Prédiction synchrone','Django/API privée ou serving ciblé.','Besoin confirmé; identité, réseau, limites, support, rollback et budget approuvés.'],
['UI/saisies Web','Django 5.2 LTS + templates + PostgreSQL 18.x.','Le Directeur confirme parcours, région, données, droits, backup et coûts avant code.'],
['CPU démontré insuffisant','Location ponctuelle de GPU NVIDIA L4; achat seulement après benchmark/devis.','Charge mesurée; transfert, région/contrat et plafond approuvés; pas de GPU par défaut.']], [1.65,2.35,2.6])
