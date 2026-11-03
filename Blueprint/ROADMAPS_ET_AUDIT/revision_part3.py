# Final navigation, source register, typography, save and structural verification.
from io import BytesIO
from PIL import Image, ImageDraw, ImageFont
def add_external_link(p, label, url):
    rid=p.part.relate_to(url,RT.HYPERLINK,is_external=True)
    h=OxmlElement('w:hyperlink'); h.set(qn('r:id'),rid)
    r=OxmlElement('w:r'); rp=OxmlElement('w:rPr')
    c=OxmlElement('w:color'); c.set(qn('w:val'),'0563C1'); rp.append(c)
    u=OxmlElement('w:u'); u.set(qn('w:val'),'single'); rp.append(u)
    r.append(rp); tx=OxmlElement('w:t'); tx.text=label; r.append(tx); h.append(r); p._p.append(h)

def add_internal_link(p,label,anchor):
    h=OxmlElement('w:hyperlink'); h.set(qn('w:anchor'),anchor); h.set(qn('w:history'),'1')
    r=OxmlElement('w:r'); rp=OxmlElement('w:rPr')
    c=OxmlElement('w:color'); c.set(qn('w:val'),'0563C1'); rp.append(c)
    u=OxmlElement('w:u'); u.set(qn('w:val'),'single'); rp.append(u)
    r.append(rp); tx=OxmlElement('w:t'); tx.text=label; r.append(tx); h.append(r); p._p.append(h)

# Append the internal comparative sources found and the official pages used for the dated stack/cost claims.
internal_sources=[
'Roadmap de référence : Blueprint/ROADMAPS_ET_AUDIT/ROADMAP_EM_MLOPS_DEPLOY.md — S0–S7, charges, tests pré-code et portes conditionnelles.',
'Comparatif stack/outils retrouvé : Blueprint/02_RECHERCHE_ET_SOURCES/R4_MATRICE_OPTIONS_MLOPS.md; complément : R4_ETAT_DE_L_ART_MLOPS.md — build/buy/hybrid, MLflow, KFP, API/serving et limites.',
'Comparatif de traçabilité/registre : Blueprint/05_ML_TRACKING_ET_ARTEFACTS/R6_COMPARAISON_OUTILS_TRACKING.md — manifeste contrôlé, MLflow OSS, DVC, formats, accès, transferts et gates.',
'Sources internes coûts/architecture/décisions relues : Blueprint/08_INFRASTRUCTURE_ET_COUTS/R11_REGISTRE_PRIX_ET_RESPONSABILITES.md; Blueprint/11_CAHIER_DES_CHARGES/R16_DECISIONS_ET_PORTES.md; R16_ARCHITECTURE_BACKEND.md; R16_REGISTRE_REVALIDATION_SOURCES.md.'
]
p=doc.add_paragraph(style='Heading 2'); p.add_run('Sources internes de cadrage (consultées en lecture seule)')
for line in internal_sources:
    pp=doc.add_paragraph(style='Normal'); pp.add_run('• '+line)

sources=[
('Python.org — Python 3.14.10, publié le 25 octobre 2026; version/runtime à revalider avant usage.','https://www.python.org/downloads/release/python-31410/'),
('Python documentation — licence et avis applicables à la distribution Python.','https://docs.python.org/3/license.html'),
('PyPI — scikit-learn 1.9.1; licence BSD 3-Clause, dépendances minimales et wheels référencées.','https://pypi.org/project/scikit-learn/1.9.1/'),
('Django — versions publiées/supportées; candidat Django 5.2 LTS et version la plus récente observée.','https://www.djangoproject.com/download/'),
('PostgreSQL — politique de versionnement; version mineure stable 18.6 et PostgreSQL 19 RC1 au snapshot.','https://www.postgresql.org/support/versioning/'),
('PostgreSQL — licence permissive du moteur.','https://www.postgresql.org/about/licence/'),
('MLflow — documentation officielle, tracking et Model Registry; version/permissions à revalider.','https://mlflow.org/docs/latest/'),
('DVC — documentation officielle; versionnement data/pipeline et fonctionnement des remotes.','https://dvc.org/doc'),
('Supabase — tarifs, quotas Free/Pro et sauvegardes.','https://supabase.com/pricing'),
('Supabase — liste des régions publiées; aucune région Afrique indiquée dans la consultation.','https://supabase.com/docs/guides/platform/regions'),
('Supabase — conditions de mise en pause des projets gratuits.','https://supabase.com/docs/guides/platform/free-project-pausing'),
('Render — tarifs des Web Services et Postgres.','https://render.com/pricing'),
('Render — régions publiées (Oregon, Ohio, Virginia, Frankfurt, Singapore; aucune région africaine listée).','https://docs.render.com/regions'),
('Render — limites Free : Web Service éphémère/sleep et expiration du Postgres gratuit.','https://docs.render.com/free'),
('Melbicom — offres VPS annoncées à Lagos et prix publics en EUR, consultés le 28-10-2026.','https://www.melbicom.net/virtualserver/africa/'),
('Benin Hosting — prix VPS affichés en XOF; localisation physique du plan à confirmer par écrit.','https://www.beninhosting.com/hebergement-vps-benin/'),
('RunPod — page de prix GPU/stockage; tarif L4 et SKU précis à revalider à cause d’un extrait contradictoire.','https://www.runpod.io/pricing'),
('BCEAO — cours de référence du 27-10-2026 : USD/XOF 588,3000; EUR/XOF 655,9570.','https://www.bceao.int/fr/cours/cours-de-reference-des-principales-devises-contre-Franc-CFA'),
('DGI Bénin — disponibilité du Code Général des Impôts 2026; fiscalité à qualifier selon service/transaction.','https://www.impots.bj/actualites/le-code-general-des-impots-2026-est-disponible'),
('DGI Bénin — Code Général des Impôts 2026, PDF officiel consolidé.','https://api.impots.bj/media/6984ebbbb7bc0_B%C3%A9nin-Code%20G%C3%A9n%C3%A9ral%20des%20Imp%C3%B4ts%202026.pdf'),
('DGI Bénin — page explicative TVA indiquant le taux standard; à confirmer à partir du CGI 2026 pour les services transfrontaliers.','https://www.impots.finances.gouv.bj/taxe-sur-la-valeur-ajoutee-tva/'),
('SBEE — tarif professionnel publié; catégorie de compteur et applicabilité au poste restent à confirmer.','https://sbee.bj/professionnels/tarifications/')]
p=doc.add_paragraph(style='Heading 2'); p.add_run('Sources officielles reconsultées — instantané au 28 octobre 2026')
for label,url in sources:
    pp=doc.add_paragraph(style='Normal'); pp.paragraph_format.space_after=Pt(3); pp.add_run('• '+label+' '); add_external_link(pp,'Page officielle',url)

# Add a linked, navigable table of contents in place of the old manual list.
for p in doc.paragraphs:
    if p.text.startswith('Le sommaire utilise les styles de titres'):
        set_p(p,'Sommaire interactif : chaque entrée ci-dessous pointe vers son titre. Dans Word, Ctrl+clic peut être requis selon les paramètres de navigation.')
        break
old_toc=None
for p in list(doc.paragraphs):
    if p.style.name=='Normal' and 'Résumé exécutif' in p.text and '1. Présentation générale' in p.text and '15. Sources externes' in p.text:
        old_toc=p; break
if old_toc is None: raise ValueError('Ancien sommaire introuvable')
toc=[
('Résumé exécutif','TOC_RESUME','Heading 1'),
('1. Présentation générale','TOC_S01','Heading 1'),
('2. Spécifications du projet','TOC_S02','Heading 1'),
('3. Spécifications fonctionnelles et règles de gestion','TOC_S03','Heading 1'),
('4. Parcours de bout en bout','TOC_S04','Heading 1'),
('5. Architecture et stack recommandées','TOC_S05','Heading 1'),
('5.5 Base de données et hébergement : distinguer les couches','TOC_S05_DB','Heading 2'),
('5.6 Questionnaire d’arbitrage adressé au Directeur','TOC_S05_Q','Heading 2'),
('5.7 Choix, provenance et récupération d’un modèle','TOC_S05_MODEL','Heading 2'),
('6. Sécurité, données et conformité','TOC_S06','Heading 1'),
('7. Tests et critères d’acceptation','TOC_S07','Heading 1'),
('8. Plan de réalisation','TOC_S08','Heading 1'),
('8.1 Roadmap conditionnelle S0–S7','TOC_S08_ROADMAP','Heading 2'),
('9. Livrables et modalités de remise','TOC_S09','Heading 1'),
('10. Indicateurs de succès','TOC_S10','Heading 1'),
('11. Risques et mesures de maîtrise','TOC_S11','Heading 1'),
('12. Budget et ressources','TOC_S12','Heading 1'),
('12.5 Préconditions avant hébergement, achat ou transfert','TOC_S12_GATES','Heading 2'),
('13. Gouvernance et responsabilités','TOC_S13','Heading 1'),
('14. Glossaire','TOC_S14','Heading 1'),
('15. Sources externes','TOC_S15','Heading 1')]
ids=[]
for el in doc.element.body.iter():
    if el.tag==qn('w:bookmarkStart'):
        try: ids.append(int(el.get(qn('w:id'))))
        except (ValueError,TypeError): pass
next_id=max(ids,default=0)+1
for label,anchor,style in toc:
    matches=[p for p in doc.paragraphs if p.text.strip()==label and p.style.name==style]
    if len(matches)!=1: raise ValueError(f'Cible sommaire non unique : {label} ({len(matches)})')
    target=matches[0]; start=OxmlElement('w:bookmarkStart'); start.set(qn('w:id'),str(next_id)); start.set(qn('w:name'),anchor)
    end=OxmlElement('w:bookmarkEnd'); end.set(qn('w:id'),str(next_id))
    pPr=target._p.find(qn('w:pPr')); target._p.insert(1 if pPr is not None else 0,start); target._p.append(end); next_id+=1
for label,anchor,style in toc:
    x=OxmlElement('w:p'); old_toc._p.addprevious(x); p=Paragraph(x,doc._body); p.style='Normal'
    p.paragraph_format.left_indent=Inches(0.18 if style=='Heading 2' else 0.0)
    p.paragraph_format.space_after=Pt(2); p.paragraph_format.keep_together=True
    add_internal_link(p,label,anchor)
old_toc._p.getparent().remove(old_toc._p)

# Readability: modestly enlarge body text and tables while preserving cover and page geometry.
for name,size,font in [('Normal',11,'Aptos'),('List Bullet',10.75,'Aptos'),('Small Note',9.5,'Aptos'),('Caption',10.5,'Aptos'),('Heading 1',18,'Aptos Display'),('Heading 2',14,'Aptos Display'),('Heading 3',12,'Aptos Display')]:
    try:
        st=doc.styles[name]; st.font.name=font; st.font.size=Pt(size)
    except KeyError: pass
for p in doc.paragraphs:
    style=p.style.name if p.style else 'Normal'
    if style=='Heading 1':
        target=18; p.paragraph_format.keep_with_next=True; p.paragraph_format.space_before=Pt(12); p.paragraph_format.space_after=Pt(6)
    elif style=='Heading 2':
        target=14; p.paragraph_format.keep_with_next=True; p.paragraph_format.space_before=Pt(8); p.paragraph_format.space_after=Pt(4)
    elif style=='Heading 3': target=12; p.paragraph_format.keep_with_next=True
    elif style=='Small Note': target=9.5
    elif style=='Caption': target=10.5
    elif style=='List Bullet': target=10.75; p.paragraph_format.space_after=Pt(3)
    elif style=='Normal': target=11; p.paragraph_format.space_after=Pt(5); p.paragraph_format.line_spacing=1.08
    else: target=None
    if target:
        for r in p.runs:
            if style.startswith('Heading') or r.font.size is None or r.font.size.pt<=11:
                r.font.size=Pt(target)
            if r.font.name is None: r.font.name='Aptos'
for table in doc.tables:
    table.alignment=WD_TABLE_ALIGNMENT.CENTER
    for ri,row in enumerate(table.rows):
        for cell in row.cells:
            cell.vertical_alignment=WD_CELL_VERTICAL_ALIGNMENT.TOP
            for p in cell.paragraphs:
                p.paragraph_format.space_after=Pt(2); p.paragraph_format.line_spacing=1.0
                for r in p.runs:
                    r.font.name='Aptos'
                    if r.font.size is None or r.font.size.pt<9.5: r.font.size=Pt(9.5)
for sec in doc.sections:
    for p in list(sec.header.paragraphs)+list(sec.footer.paragraphs):
        for r in p.runs:
            r.font.name='Aptos'
            if r.font.size is None or r.font.size.pt<9.5: r.font.size=Pt(9.5)

doc.core_properties.title='Cahier des charges — EM MLOps Deploy — Version 1.1'
doc.core_properties.subject='Spécifications fonctionnelles/techniques, roadmap, options de stack et coûts pour décision du Directeur'
doc.core_properties.keywords='EM MLOps Deploy, cahier des charges, roadmap, stack, coûts, arbitrage du Directeur'
doc.core_properties.revision=2

# Correct the existing architecture diagram's generic actor box to the two authorized project roles.
if len(doc.inline_shapes)<2: raise RuntimeError('Expected the existing interaction diagram image')
shape=doc.inline_shapes[1]
rid=shape._inline.graphic.graphicData.pic.blipFill.blip.get(qn('r:embed'))
image_part=doc.part.related_parts[rid]
im=Image.open(BytesIO(image_part.blob)).convert('RGBA')
draw=ImageDraw.Draw(im)
draw.rectangle((78,154,408,288),fill=(238,242,247,255))
font_header=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',23)
font_body=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',16)
center_x=(68+419)/2
for text,y,font,color in [
    ('Directeur & stagiaire',194,font_header,(23,50,77,255)),
    ('Directeur : décide / autorise',231,font_body,(52,74,89,255)),
    ('Stagiaire : réalise sur mandat',258,font_body,(52,74,89,255))]:
    draw.text((center_x,y),text,font=font,fill=color,anchor='mm')
buf=BytesIO(); im.save(buf,format='PNG'); image_part._blob=buf.getvalue()

doc.save(path)
from zipfile import ZipFile
with ZipFile(path,'r') as z:
    bad=z.testzip()
    if bad: raise RuntimeError(f'DOCX package damaged: {bad}')
check=Document(path)
anchors=[el.get(qn('w:anchor')) for el in check.element.body.iter() if el.tag==qn('w:hyperlink') and el.get(qn('w:anchor'))]
bookmarks=[el.get(qn('w:name')) for el in check.element.body.iter() if el.tag==qn('w:bookmarkStart')]
missing=sorted(set(anchors)-set(bookmarks))
if missing: raise RuntimeError(f'Unresolved internal TOC targets: {missing}')
print('Saved:',path)
print('Backup:',backup)
print('Paragraphs:',len(check.paragraphs),'Tables:',len(check.tables),'Internal TOC links:',len(anchors),'Bookmarks:',len(bookmarks))
print('Unresolved internal TOC targets:',missing)
print('File bytes:',path.stat().st_size)
