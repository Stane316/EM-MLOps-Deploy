# Règles de données et confidentialité — EM MLOps Deploy

**Phase :** R2 — Gouvernance, confidentialité, données et périmètre juridique  
**Date de coupure documentaire :** 26 octobre 2026  
**Statut :** analyse documentaire livrée ; applicabilité à tout traitement réel **BLOQUÉE** faute de scénario et de faits internes confirmés  
**Autorisation :** R2 seulement. Aucun accès interne, usage de données, code produit ou déploiement n’est autorisé par ce rapport.  
**Actualisation distincte R5 (28-10-2026) :** l’utilisateur a ensuite autorisé le CSV UCI API exact pour une analyse et un run assistant-side bornés `RAW_CODE_ONLY` sous DEC-029/040; celui-ci a réussi (SRC-117). Cela ne relève pas de l’autorisation R2, ne prouve aucun actif/donnée interne et n’altère pas les conclusions de gouvernance ou de confidentialité ci-dessous.

> **Limite juridique.** Ce document est une recherche et un cadrage, non un avis juridique, une certification ou une conclusion de conformité d’EM MLOps Deploy. Les textes officiels, les guides de l’APDP, les informations publiques, les hypothèses et les recommandations sont séparés. Les interprétations marquées `AVIS REQUIS` doivent être validées par un juriste béninois qualifié et/ou l’APDP avant tout traitement réel.

## 1. Synthèse exécutive

1. **Aucun flux interne de EM MLOps Deploy n’a été confirmé.** Aucun propriétaire, utilisateur, dataset interne, dépôt d’entreprise, fournisseur, lieu d’hébergement, système ou durée de conservation n’a été communiqué. Ces éléments restent `INCONNU / BLOCKED` ; les pages publiques de l’entreprise ne les établissent pas.
2. **Le texte de base étudié est la loi n° 2017-20 du 20 avril 2018 portant Code du numérique, avec la loi modificative n° 2020-35 du 6 janvier 2021.** Une recherche ciblée dans le catalogue SGG n’a trouvé aucune autre loi explicitement modificative dans les pages consultées, mais le catalogue n’est pas une consolidation officielle exhaustive. Le PDF complet de 247 pages est une version scannée avec OCR imparfait : les dispositions pertinentes du Livre V et des pages de définitions ont été ciblées, et des passages sensibles ont été vérifiés sur les images du PDF. [SRC-046 à SRC-048]
3. **Le Code couvre plus que les données nommées.** Une URL, une adresse IP, un identifiant en ligne, du contenu de page ou des journaux peuvent relever de la définition si, dans le contexte, ils identifient ou rendent identifiable une personne physique. Le fait que les données portent sur la cybersécurité ou un site Web ne suffit pas à les qualifier de non personnelles. Le contenu réel des datasets UCI n’a pas été inspecté.
4. **Le principal gate opérationnel est le scénario de traitement.** Le Code prévoit une déclaration/inscription préalable par défaut et des catégories soumises à autorisation, ainsi que des règles particulières sur les transferts. Une analyse de formalité et de base juridique ne peut être terminée sans connaître responsable, finalité, catégories de données, personnes, destinataires, lieux et flux.
5. **L’effet interne de la Convention de Malabo n’est pas tranché dans cette recherche.** Le SGG publie les notices de la loi 2024-05 et du décret 2024-772 comme « Publié le 22.02.2024 » ; aucun numéro de Journal officiel n’a pu être confirmé. Le portail du Journal officiel consulté exposait zéro journal/article et les recherches filtrées échouaient. La liste de l’Union africaine donne la ratification béninoise du 14 mai 2024, le dépôt du 12 novembre 2024 et l’entrée en vigueur générale du 8 juin 2023. La publication domestique et l’effet juridique nécessitent un avis qualifié. [SRC-056 à SRC-060]
6. **Les formulaires APDP sont des ressources pratiques, pas des amendements à la loi.** La liste consultée comprend 13 ressources, dont un formulaire spécialisé publié le 3 octobre 2026 et plusieurs formulaires de 2023. La page « Procédures » résume les formalités et indique deux mois, mais ne reflète pas à elle seule les catégories d’autorisation de l’article 407 ni l’extension motivée de l’article 412. [SRC-049 à SRC-053]
7. **À la date de coupure R2 (26-10-2026), les datasets UCI étaient des candidats, sans fichier téléchargé ou contrôlé.** L’API `data.csv` a ensuite été autorisée séparément pour R5-B puis pour le run assistant-side limité à `RAW_CODE_ONLY` (DEC-029/040, SRC-117); cette autorisation ultérieure ne couvre ni l’autre dataset, ni transfert, publication ou processus interne. La licence CC BY 4.0 ne constitue pas une analyse de provenance, de confidentialité, de droits de tiers ou de conformité à la loi. Kaggle n’est pas retenu; aucun service cloud n’est approuvé. [SRC-021, SRC-025 à SRC-027, SRC-062 à SRC-063]
8. **Aucun contrôle technique n’a été implémenté ou testé.** Les contrôles de sécurité ci-dessous sont des obligations conditionnelles du Code ou des recommandations distinctes. Les propriétaires, preuves d’exploitation, durées et procédures restent inconnus. Les standards NIST/OWASP sont volontaires. [SRC-007, SRC-008, SRC-064]

## 2. Portée, méthode et vocabulaire de preuve

### 2.1 Périmètre réellement couvert

R2-A à R2-F ont été traités par recherche documentaire et scénarios conditionnels : flux possibles du chargement au monitoring ; droit béninois ; ressources de l’APDP ; licences/datasets et services considérés ; contrôles de gouvernance/sécurité ; conclusions et préparation R3.

**Non réalisés dans le périmètre R2 / à la date de coupure :** entretien interne ; examen de contrat ou politique de l’entreprise ; téléchargement/inspection d’un dataset dans le cadre de R2 ; saisie de données dans un service tiers ; audit de code/dépendances ; test de sécurité/performance ; formulaire APDP ; création de compte ; accès à un dépôt, système, DNS ou cloud ; déploiement. L’audit et le run R5 ultérieurs sont distincts et assistant-side, sans accès interne ou transfert.

### 2.2 Étiquettes à utiliser

- **TEXTE DE LOI** : règle extraite d’un texte officiel identifié et reliée à un article.
- **FAIT SOURCÉ** : fait qu’une source établit expressément, avec ses limites.
- **OBSERVATION** : état visible d’une page, d’un formulaire ou d’un fichier public.
- **HYPOTHÈSE / SCÉNARIO** : possibilité conditionnelle, pas une description du système existant.
- **DÉDUCTION** : conséquence probable d’un texte ou d’un scénario, à confirmer si elle engage une qualification juridique.
- **RECOMMANDATION** : orientation de conception/sécurité non approuvée par le directeur.
- **INCONNU / BLOCKED** : information interne absente, autorisation manquante ou preuve non disponible.
- **NOT RUN** : aucun téléchargement, traitement, test, audit ou contrôle opérationnel effectué.

Le tableau article–preuve–incertitude est dans [R2_REGISTRE_EXIGENCES_JURIDIQUES.md](../03_EXIGENCES_ET_DECISIONS/R2_REGISTRE_EXIGENCES_JURIDIQUES.md). Les flux sont dans [R2_MATRICE_FLUX_DONNEES_AUTORISATIONS.md](../03_EXIGENCES_ET_DECISIONS/R2_MATRICE_FLUX_DONNEES_AUTORISATIONS.md), les contrôles dans [R2_MATRICE_EXIGENCES_CONTROLES.md](../03_EXIGENCES_ET_DECISIONS/R2_MATRICE_EXIGENCES_CONTROLES.md) et les suites dans [R2_MATRICE_ACTIONS_ET_GATES.md](../03_EXIGENCES_ET_DECISIONS/R2_MATRICE_ACTIONS_ET_GATES.md).

## 3. Carte conditionnelle des flux et actifs

Les scénarios envisagés sont des unités d’analyse seulement, pas un choix de cas d’usage.

| Scénario | Description documentaire | Données/personnes | Statut |
|---|---|---|---|
| `S0` — synthétique | Exemples générés de façon indépendante, pipeline local conceptuel, modèle et métadonnées. | Aucune personne ne devrait être représentée **si** les exemples ne copient ni ne dérivent de données réelles. | Recommandation de repli ; aucune génération/code réalisée. |
| `S1` — UCI Phishing Websites (2015) | Fiche UCI : 11 055 instances, 30 caractéristiques entières, CC BY 4.0. | Le schéma réel, le contenu, la présence éventuelle d’identifiants et la provenance ligne par ligne ne sont pas inspectés. | Candidat ; fichier non téléchargé ; usage non approuvé. |
| `S2` — UCI PhiUSIIL | Fiche UCI : 235 795 instances, 54 caractéristiques, un champ URL et des variables de pages Web ; CC BY 4.0. | Les URL/pages peuvent contenir des identifiants, paramètres personnels, contenu de tiers ou secrets. Le contenu réel reste inconnu. | Candidat plus exposé ; fichier non téléchargé ; usage bloqué jusqu’à audit/autorisation. |
| `S3` — données réelles d’utilisateurs, clients ou employés | URLs soumises, alertes, emails, télémétrie, adresses IP, comptes, journaux ou données issues d’un environnement d’entreprise. | Catégories, personnes, propriétaire, finalité, rôle juridique et contrats inconnus. | `BLOCKED` : aucune collecte ni copie autorisée. |
| `S4` — service tiers | Notebook, hébergement, API de modèle, stockage, registre, CI ou télémétrie opérés par un fournisseur. | Fournisseur, pays, accès, sous-traitants, conservation, suppression et transfert inconnus. | Aucun service choisi ; aucun contenu de projet transmis. Kaggle non recommandé sans exception applicable. |
| `S5` — collecte Web en direct | Résoudre une URL, télécharger HTML/ressources ou recalculer des caractéristiques en ligne. | Contenu de tiers, données personnelles possibles, secrets accidentels, interactions réseau vers des hôtes non fiables. | Hors MVP recommandé ; pas de collecte, scan ni requête live effectué. |

La matrice précise, flux par flux, origine, type, finalité, personnes, propriétaire, lieu, destinataires, durée, accès, export, suppression et dépendances. Chaque fait interne non fourni y reste `INCONNU / BLOCKED`.

### Distinction des actifs

- **Données de contenu** : URL brute, HTML, texte d’email, message, réponse ou pièce jointe. Le contenu n’est pas automatiquement personnel, mais peut identifier une personne ou exposer un secret.
- **Caractéristiques/labels** : vecteurs et étiquettes d’entraînement ou d’inférence. Une transformation n’efface pas nécessairement le caractère personnel ou confidentiel de la donnée source.
- **Modèle/artefact** : poids, checkpoint, package, image de conteneur, modèle exporté et fichiers d’explication. Ils ne sont pas automatiquement anonymes ; leur provenance, risque de mémorisation et droits restent à examiner.
- **Métadonnées** : provenance, source, licence, version, paramètres, métriques, lineage, timestamps, identifiant de run et décisions de promotion.
- **Identifiants** : email, IP, compte, nom, identifiant de ticket/client, hostname, token ou secret. Aucun identifiant de projet n’a été observé ; leur présence dans une donnée future est possible et doit être contrôlée.
- **Journaux** : identité de l’opérateur, requête, horodatage, résultat, version du modèle, erreur et télémétrie. Les logs peuvent recopier les données d’entrée ou secrets ; leur contenu/durée n’est pas défini.

## 4. Recherche sur le droit béninois

### 4.1 Textes et version documentaire

Le SGG identifie la loi n° 2017-20 du 20 avril 2018 comme le Code du numérique. La loi n° 2020-35 du 6 janvier 2021 la modifie, notamment les articles 121, 125 et 464. La recherche des pages 1–20 du catalogue SGG a retrouvé cette modification explicite, sans autre loi expressément modificative du Code dans les pages consultées. Cette recherche ne remplace pas une édition consolidée authentifiée, un dépouillement du Journal officiel ou un avis sur d’éventuels textes non indexés. La date de coupure de ce rapport est le 26 octobre 2026. [SRC-046 à SRC-048]

Le texte officiel du Code fait 247 pages. Les définitions, le Livre V et les articles pertinents ont été extraits de façon ciblée. L’extraction OCR a été confrontée aux images officielles pour les pages imprimées 6, 7, 17, 19, 20, 155, 156, 162, 163, 168, 180 et 183. D’autres pages du Livre V ont été extraites textuellement sans vérification visuelle individuelle. Cela améliore la lecture des passages ciblés, mais **ne signifie pas que le Code entier a été relu ni qu’il existe ici une consolidation certifiée**. [SRC-046]

### 4.2 Champ, définitions et principes

- **Article 1 — définitions** : donnée personnelle = toute information de quelque nature/support relative à une personne physique identifiée ou identifiable, notamment via nom, numéro, localisation ou identifiant en ligne ; le Code définit aussi traitement, responsable, sous-traitant, données sensibles, données de trafic/contenu, profilage, pseudonymisation et « État tiers » (État non membre de la CEDEAO). La définition du traitement couvre notamment collecte, structuration, conservation, sauvegarde, consultation, utilisation, transmission, diffusion, rapprochement, limitation, chiffrement, effacement et destruction.
- **Article 380 — champ matériel** : couvre les traitements automatisés et non automatisés de données personnelles, sous réserve des exclusions et régimes décrits au Livre V.
- **Article 381 — champ territorial** : vise notamment les traitements dans le cadre des activités d’un responsable/sous-traitant sur le territoire béninois, même si l’opération se déroule ailleurs, et certains traitements concernant des personnes situées au Bénin par un responsable non établi au Bénin. Le paragraphe mentionne aussi un traitement mis en œuvre sur le territoire d’un État membre de la CEDEAO ; la portée de cette clause et son articulation avec le reste de l’article exigent un avis juridique avant de l’appliquer à un flux réel.
- **Article 382 — exclusions** : l’exception personnelle/domestique est étroite et ne transforme pas un projet d’entreprise en activité domestique.
- **Articles 383–386** : licéité/loyauté/transparence, finalité, minimisation, exactitude, limitation de conservation, sécurité ; principes de transparence et de confidentialité ; garanties et obligations écrites du sous-traitant.

### 4.3 Base juridique, consentement et catégories particulières

- **Article 389** prévoit le consentement et des cas où le traitement peut s’en écarter, notamment obligation légale, mission d’intérêt public/autorité publique, contrat ou mesures précontractuelles à la demande de la personne, puis une formulation particulière concernant la sauvegarde de l’intérêt, des droits fondamentaux ou de la vie privée. La formulation exacte de ce dernier cas, sa portée et son articulation avec les mentions d’« intérêt légitime » ailleurs dans le Code et dans le formulaire APDP ne sont pas tranchées ici.
- L’article 389 ne justifie pas d’appliquer le consentement à tout traitement, ni de présumer une base autonome générale d’« intérêt légitime ». L’article 390 traite de la preuve et des conditions du consentement. **Avis requis** pour le fondement d’un scénario réel.
- **Articles 394–397** : régime renforcé pour données sensibles, condamnations/infractions et certains traitements de recherche/statistiques/historiques ou d’expression. Les URL de phishing ne sont pas, par leur seul sujet, des données de condamnation pénale ; leur contenu réel n’a pas été examiné.
- **Articles 401–404** : encadrent certaines décisions automatisées/profilages et traitements sensibles. L’article 401 devient pertinent pour une décision visant une personne physique qui produit des effets juridiques ou l’affecte de manière significative ; une prédiction technique sur un site Web n’est pas automatiquement une telle décision.

### 4.4 Transferts et formalités

- **Articles 391–392** : organisent les transferts vers un État tiers ou une organisation internationale, l’appréciation du niveau de protection, l’autorisation préalable et certaines exceptions/sauvegardes.
- **Article 407(6)** mentionne également le transfert vers un État tiers parmi les catégories à autorisation préalable. Le Code définit l’État tiers comme un État non membre de la CEDEAO. Les règles et l’effet de transferts vers un autre État de la CEDEAO doivent être évalués à part, en tenant compte de l’article 381 et des instruments régionaux. **Ne pas interpréter une exception de l’article 392 comme une permission opérationnelle sans APDP/juriste.**
- **Articles 405–414** : déclaration préalable ou inscription, autorisations pour catégories énumérées, possibilités d’exemption sous conditions, renseignements de demande et procédure. L’article 407 vise plus que les seules données sensibles : notamment identifiant national, biométrie, certains traitements d’intérêt public, interconnexion, transfert, exclusion automatisée de certains droits/prestations/contrats et certains traitements portant sur des difficultés sociales. Les exemptions légales ne dispensent pas des autres obligations.
- **Article 412** : le texte extrait du PDF prévoit 60 jours, une seule prolongation de 30 jours sur décision motivée, et une réponse réputée favorable en l’absence de décision dans le délai prévu. La page pratique APDP résume le délai en « deux mois » ; ne pas s’appuyer sur ce résumé pour supprimer la possibilité légale de prolongation ou décider d’un traitement sans confirmation qualifiée.

### 4.5 Obligations, droits, sécurité et sanctions

- **Articles 387–390** : responsabilités du responsable, contrôle des accès, qualité/correction, mesures techniques/organisationnelles, engagement des intervenants, consentement et responsabilités conjointes.
- **Articles 415–423** : informations à fournir directement ou indirectement, transparence des communications, facilitation des droits, délais/frais et vérification d’identité. L’article 420 fixe un délai de 30 jours pour communiquer les mesures prises après une demande visée aux articles 437/443, avec une prolongation possible de 60 jours en cas de complexité/nombre ; l’article 437 dit séparément qu’une copie des renseignements est communiquée au plus tard dans les 60 jours. L’articulation opérationnelle de ces délais doit être confirmée par un juriste. L’article 441 prévoit 45 jours pour rectification/suppression et l’article 440 30 jours pour communiquer la suite donnée à l’opposition.
- **Articles 424–426** : protection dès la conception et par défaut, confidentialité et sécurité appropriée au risque ; les mesures citées comprennent pseudonymisation/chiffrement, confidentialité/intégrité/disponibilité/résilience, restauration et vérification régulière de l’efficacité.
- **Article 427** : notification sans délai à l’APDP et à la personne concernée d’une rupture de sécurité qui affecte ses données, sous réserve des exceptions applicables à l’information de la personne. Le sous-traitant avertit le responsable sans délai.
- **Articles 428–429** : analyse d’impact préalable lorsque le traitement est susceptible de présenter un risque élevé (dont certaines évaluations/profilages, traitements à grande échelle de données sensibles/pénales et surveillance publique à grande échelle) ; consultation préalable si le risque résiduel élevé subsiste. L’APDP est chargée de publier les types de traitements concernés ; aucune liste actuelle exhaustive n’a été confirmée dans les sources consultées.
- **Articles 430–432** : DPO obligatoire dans les cas énumérés (autorité/organisme public sauf juridictions dans leur fonction juridictionnelle ; suivi régulier et systématique à grande échelle comme activité de base ; traitement à grande échelle des catégories de l’article 394 ou des données de l’article 395 comme activité de base). Le guide APDP invitant largement à désigner un DPO ne remplace pas ces critères légaux.
- **Articles 433–436** : conservation limitée à la finalité, exigences de pérennité, registre des activités (avec une exception limitée pour certaines PME et conditions), obligations des prestataires de confiance.
- **Articles 437–451** : accès, portabilité dans son champ propre, objection, rectification/suppression, oubli numérique et exceptions, plainte APDP, recours juridictionnels et réparation.
- **Articles 452–461** : avertissement, mise en demeure, mesures et sanctions administratives, puis infractions et peines. La lecture visuelle du PDF confirme un plafond administratif de 50 millions FCFA au premier manquement ; en cas de récidive dans les cinq ans, jusqu’à 100 millions ou 5 % du chiffre d’affaires de l’exercice antérieur, plafonné à 100 millions. Le texte pénal distingue les infractions et prévoit notamment des peines d’emprisonnement et amendes ; des chiffres plus détaillés sont dans le registre juridique, à relire avec un juriste avant tout usage. Il ne s’agit pas d’une évaluation de risque pour EM MLOps.

Les références article par article et les points à faire confirmer figurent dans [R2_REGISTRE_EXIGENCES_JURIDIQUES.md](../03_EXIGENCES_ET_DECISIONS/R2_REGISTRE_EXIGENCES_JURIDIQUES.md).

### 4.6 Malabo, Constitution et CEDEAO

La loi n° 2024-05 autorise la ratification de la Convention de l’Union africaine sur la cybersécurité et la protection des données ; le décret n° 2024-772 la ratifie. Le tableau AU consulté répertorie ratification le 14 mai 2024 et dépôt le 12 novembre 2024. Les notices SGG affichent « Publié le 22.02.2024 », mais le numéro de Gazette et la publication du texte conventionnel n’ont pas été établis. Le portail Journal officiel est en échec de recherche ; cet échec ne prouve pas l’absence de publication.

L’article 147 de la Constitution a historiquement été lu comme subordonnant l’autorité interne des traités à la ratification régulière et à la publication, sous réserve de réciprocité. Le texte consolidé actuel de la Cour identifie les modifications constitutionnelles jusqu’à la loi 2025-20, qui ne modifie pas les articles 145/147 selon sa liste ; toutefois, le texte actuel de l’article 147 n’a pas été extrait dans son intégralité. Dans la décision DCC 20-434, la Cour traite ratification et publication comme des conditions cumulatives pour le protocole CEDEAO visé — ce n’est pas une décision sur Malabo. **Conclusion : effet interne/primauté de Malabo = AVIS JURIDIQUE REQUIS.** [SRC-056 à SRC-060, SRC-066]

L’Acte CEDEAO 2010 sur les données prévoit des exigences de publication communautaire et nationale dans ses articles 47–48. Un communiqué de juillet 2026 rapporte l’adoption d’une version révisée, mais le texte authentique, sa publication, son entrée en vigueur et son applicabilité n’ont pas été établis. Aucun scénario réel ne justifie ici une analyse d’une autre juridiction ; aucun régime étranger, notamment le RGPD, n’est importé automatiquement. [SRC-061]

## 5. Ressources et pratiques actuelles de l’APDP

- Le décret n° 2026-422 nomme les membres de l’APDP et abroge le décret n° 2021-092 ; il ne résout pas l’applicabilité à un flux de EM MLOps Deploy. [SRC-054]
- Les guides APDP 2021 et 2022 ont été lus dans leurs chunks disponibles. Ils proposent inventaire, documentation des rôles, engagements de confidentialité, sécurité, gestion des droits, incidents, journaux, sauvegardes et sensibilisation. Ce sont des **guides pratiques non exhaustifs**, pas des amendements à la loi. [SRC-049, SRC-050]
- Des formulations des guides (« demander le consentement » de façon générale, désigner un DPO sans exposer toujours les conditions de l’article 430, rapport annuel avant le 30 juin) ne doivent pas être automatiquement transformées en obligation légale générale. Le Code demeure la source normative à rapprocher du scénario.
- La page `Procédures` recommande le formulaire adapté, le dépôt auprès du président, la réponse aux mesures d’instruction et annonce deux mois. Son résumé « déclaration si données personnelles / autorisation si données sensibles / avis pour activités régaliennes » n’est pas complet au regard des articles 407, 410 et 412. [SRC-051]
- La liste publique/API consultée comprend 13 ressources : formulaire image/médias (03-10-2026), engagement DPO, pièces du formulaire unique, formulaire unique, formulaires complémentaires Web et capteurs, annexes sous-traitance/communication/interconnexion/transfert, engagement de conformité, renseignement des entreprises et modèle de lettre de plainte. Les formulaires datés de 2023 sont les plus nombreux. [SRC-052]
- Les métadonnées/notices publiques associées au formulaire unique font apparaître la mention « intérêt légitime » et la liste de pièces comprend des ressources de transfert/sous-traitance. Les PDFs liés (formulaire et annexes) n’ont pas été lus ; l’articulation avec l’article 389 et les références aux articles 415/428 exige une interprétation qualifiée. Aucun document n’a été déposé. [SRC-052, SRC-053]
- L’index public des délibérations consulté affiche des entrées 2016–2021 ; cela ne démontre pas qu’aucune décision plus récente n’existe. [SRC-065]

## 6. Licences, données candidates et services

### 6.1 Datasets

| Candidat | Ce que la fiche soutient | Ce qu’elle ne prouve pas | Position R2 |
|---|---|---|---|
| UCI Phishing Websites (2015) | 11 055 instances, 30 caractéristiques entières, CC BY 4.0 avec attribution. [SRC-025] | Le contenu des fichiers, la provenance détaillée, les droits tiers, l’absence de données personnelles, et la valeur pour une détection actuelle. | Candidat conditionnel pour une démonstration sur caractéristiques pré-calculées ; pas choisi, aucun fichier téléchargé. |
| UCI PhiUSIIL | 235 795 instances, 54 caractéristiques, URL/variables de pages Web, CC BY 4.0 ; article source évoquant extraction d’URL et HTML. [SRC-026, SRC-027] | Le contenu, les champs réels, les sources/pages, les identifiants, la fuite de données et la licéité des données incorporées. | Ne pas utiliser avant audit de provenance/contenu et validation du schéma ; aucun fichier téléchargé. |

La licence CC BY 4.0 permet le partage/adaptation — y compris commercial — sous attribution, lien de licence et indication des modifications ; elle ne purge pas les droits à la vie privée, à l’image, aux marques ou de tiers et ne remplace pas un audit de provenance. [SRC-062]

### 6.2 Services, code et dépôts

- **Kaggle** : les conditions affichées (version du 22-06-2025) limitent les Services à certains usages propres/personnels/internes/non commerciaux et excluent l’usage au nom ou au bénéfice d’un tiers sans permission applicable. La politique de confidentialité décrit des prestataires, des flux internationaux et des délais de suppression/sauvegardes ; cela n’établit ni la résidence de chaque type de données, ni un DPA projet, ni l’autorisation de transfert au Bénin. Recommandation : ne pas utiliser Kaggle pour le projet d’entreprise sans exception écrite ou conditions applicables différentes revalidées. Aucune donnée n’y a été envoyée. [SRC-021, SRC-063]
- **Licences candidates d’outils** : les dépôts officiels examinés précédemment déclarent MLflow et Kubeflow Pipelines sous Apache-2.0, BentoML sous Apache-2.0 et FastAPI sous MIT. Ces licences principales ne couvrent pas nécessairement les dépendances/transitives ni une installation particulière. Aucun outil n’est sélectionné, installé ou testé ; voir SRC-036, SRC-039, SRC-041 et SRC-043.
- **Autres services** : aucun fournisseur cloud, API d’inférence, stockage, registre managé, CI, sous-traitant ou région n’est sélectionné. Les champs lieu, accès fournisseur, sous-traitants, conservation, suppression, export et transfert sont `INCONNU / BLOCKED` jusqu’à une revue contractuelle et technique spécifique.
- **Dépôt personnel** : aucun secret, données privées/confidentielles ou information propriétaire ne peut y être placé sans autorisation explicite ; aucun dépôt personnel n’est réputé appartenir à l’entreprise. Aucun code/dataset d’entreprise n’a été publié.

## 7. Position de gouvernance et sécurité

La matrice [R2_MATRICE_EXIGENCES_CONTROLES.md](../03_EXIGENCES_ET_DECISIONS/R2_MATRICE_EXIGENCES_CONTROLES.md) distingue les obligations légales conditionnelles et les recommandations techniques. Les recommandations suivantes ne valent pas des décisions approuvées :

- **Données** : limiter à un dataset synthétique indépendant ou à un jeu public dont le fichier, la licence, la provenance et les droits ont été vérifiés ; pas de données internes/personnelles/client par défaut ; aucune collecte Web live.
- **Identité et approbation** : prévoir comptes nominatifs, moindre privilège, MFA, séparation auteur/approbateur/opérateur si possible et validation humaine de promotion/rollback. L’exigence d’approbation humaine d’un artefact MLOps est une recommandation ; l’article 401 vise certaines décisions relatives aux personnes physiques.
- **Secrets et réseau** : aucun secret en Git ; coffre de secrets géré si retenu ; environnement isolé, entrées validées et sorties réseau restreintes. Aucune API n’existe/est confirmée dans R2.
- **Artefacts et dépendances** : provenance, version/digest, dépendances verrouillées, SBOM, scans et procédure d’approbation à définir dans les phases autorisées ; rien n’a été construit/testé.
- **Journaux** : minimiser les entrées personnelles et secrets ; séparer les traces d’audit des contenus ; documenter finalité, accès, rétention et suppression. Le Code contient des obligations de contrôle et de journalisation (notamment art. 387) et de registre (art. 435), mais ne fixe pas ici une durée projet.
- **Sauvegardes/rétention/incidents** : définir restauration, durée, suppression y compris copies/backups et procédure d’incident ; si une violation affecte des données personnelles, évaluer sans délai l’article 427. Aucun propriétaire ni exercice n’est confirmé.
- **DPIA/DPO** : évaluer les déclencheurs des articles 428–430 seulement lorsque le traitement réel est connu ; ne pas présumer qu’un modèle ou un outil ML entraîne automatiquement une AIPD ou un DPO.

Les guides NIST et OWASP peuvent aider à concevoir les contrôles, mais ne constituent pas des obligations béninoises en eux-mêmes. [SRC-007, SRC-008, SRC-064]

## 8. Conditions recommandées et déclencheurs de revue

### MVP documentaire / démonstration à proposer (non approuvé)

1. Un cas d’usage et un utilisateur précis approuvés par le commanditaire ; la préparation correspondante est dans `FICHE_PREPARATION_R3.md`.
2. Données synthétiques ou jeu public dont le fichier réel, la licence, la provenance, les droits de tiers et l’absence d’identifiants/confidentialité ont été vérifiés ; aucune conclusion ne peut être prise à partir de la seule fiche UCI.
3. Exécution locale ou dans un environnement explicitement approuvé et isolé ; aucun service tiers, URL brute en direct, données client ou journaux réels par défaut.
4. Si des données personnelles apparaissent, identifier responsable/sous-traitant, finalité, base juridique, information/droits, formalités APDP, transfert, sécurité, rétention et suppression **avant** traitement ; solliciter un avis qualifié pour les points ouverts.
5. Pas de code produit ni de déploiement avant approbation du cahier des charges par le directeur et autorisation distincte de la cible.

### V2 / long terme — revues requises si déclencheur

Données fournies par des clients/utilisateurs, URLs ou pages brutes, emails, journaux, adresses IP, identification, déploiement public, décisions ayant un effet sur une personne, monitoring à grande échelle, données sensibles/pénales, interconnexion, partage multi-client, réentraînement automatique, cloud/hébergement étranger, API tierce ou accès fournisseur déclenchent une nouvelle revue des articles 381, 389, 391–414, 415–430, des contrats, des risques et, le cas échéant, AIPD/consultation/DPO.

### Déclencheurs de mise à jour

- sélection d’un cas d’usage, d’un dataset, d’une région ou d’un fournisseur ;
- changement de finalité, de catégories de personnes/données, de public ou de décision automatisée ;
- ajout d’un accès cloud, d’un sous-traitant, d’un export, d’une interconnexion ou d’un transfert ;
- modification des durées, logs, sauvegardes, suppression ou responsabilités opérationnelles ;
- incident de sécurité, fuite, demande de droits ou nouvelle décision APDP ;
- publication d’un texte authentique CEDEAO révisé, clarification de l’APDP/Juriste ou nouvelle loi/décret béninois applicable.

## 9. Blocages à la date de coupure

- `INCONNU / BLOCKED` : responsable du traitement, sous-traitants, personnes concernées, propriétaire des données, catégories réelles, finalités approuvées, base juridique, lieux, destinataires, durées, accès, exports, suppression, contrats, rôles et propriétaire d’exploitation.
- `AVIS JURIDIQUE REQUIS` : effet interne et publication de Malabo ; portée de l’article 381(2)(3) ; formulation de l’article 389 et mention « intérêt légitime » du formulaire ; exceptions/autorisations de transfert art. 391–392/407 ; interprétation de la révision CEDEAO 2026.
- `BLOCKED` : choix/usage de dataset ; recours à Kaggle ou à un autre service ; traitement de données internes/personnelles ; dépôt de contenu d’entreprise dans un GitHub personnel.
- `NOT RUN` **à la date de coupure R2 (26-10-2026)** : téléchargement/inspection de dataset, entraînement, audit de code/dépendances, test de sécurité, soumission APDP, déploiement, validation du directeur. Le téléchargement/audit du seul CSV UCI et un run assistant-side raw-code-only ont ensuite été autorisés et exécutés distinctement en R5 (DEC-029/040, SRC-117); aucun des autres contrôles/approbations listés n’en découle.

## 10. Livrables R2 et arrêt

- [R2_REGISTRE_EXIGENCES_JURIDIQUES.md](../03_EXIGENCES_ET_DECISIONS/R2_REGISTRE_EXIGENCES_JURIDIQUES.md)
- [R2_MATRICE_FLUX_DONNEES_AUTORISATIONS.md](../03_EXIGENCES_ET_DECISIONS/R2_MATRICE_FLUX_DONNEES_AUTORISATIONS.md)
- [R2_MATRICE_EXIGENCES_CONTROLES.md](../03_EXIGENCES_ET_DECISIONS/R2_MATRICE_EXIGENCES_CONTROLES.md)
- [R2_MATRICE_ACTIONS_ET_GATES.md](../03_EXIGENCES_ET_DECISIONS/R2_MATRICE_ACTIONS_ET_GATES.md)
- [R2_BILAN_PHASE.md](../14_RAPPORTS_ET_TRANSITIONS/R2_BILAN_PHASE.md)
- [R3_PREPARATION_PHASE.md](../14_RAPPORTS_ET_TRANSITIONS/R3_PREPARATION_PHASE.md) — préparation uniquement.

**À la date de coupure R2 (26-10-2026), aucune action de R3 ou d’implémentation n’avait commencé; le travail s’arrêtait dans l’attente d’une nouvelle autorisation explicite.** R2 a ensuite été clôturée avec réserves et R5 a été autorisée séparément, sans lever les inconnues d’application juridique ou d’actifs internes.
