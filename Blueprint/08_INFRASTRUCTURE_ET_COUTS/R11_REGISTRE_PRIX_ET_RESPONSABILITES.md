# R11 — Registre des prix publics et des responsabilités

**Consultation :** 28 octobre 2026.  
**Portée :** points de prix officiels à titre illustratif et registre des responsabilités à attribuer.  
**Décision fournisseur/région/domaine :** aucune. **Devis :** aucun. **Coût réellement engagé ou vérifié pour EM MLOps :** aucun connu.

> Un prix de liste n’est ni un devis, ni un coût total, ni une approbation d’achat. Sauf indication contraire, les prix cloud ci-dessous sont des montants publics affichés en USD, consultés le 28-10-2026; ils peuvent varier selon date, région, service, plan, taxes, change, consommation et contrat. Les champs internes demeurent `UNKNOWN`.

## 1. Classification des montants

| Classe de preuve | Définition | État pour R11 |
|---|---|---|
| Coût réel connu | Facture, contrat, ressource/consommation ou prix interne vérifiés pour EM MLOps. | **Aucun.** |
| Prix public daté | Tarif/liste officiel consulté avec unité, portée et date; prix non contractuel. | Exemples ci-dessous, notamment Azure Container Apps, DNS, support et SBEE. |
| Devis | Offre écrite, datée, d’un fournisseur pour une entité, portée et région précises. | **Aucun demandé/reçu.** |
| Inconnu | Pas de profil/volume/service vérifié, portée ou taux local fiable; n’est pas égal à zéro. | Domaine, usage, egress, stockage, logs, backup/restore, opérateur, support choisi, matériel, ISP, taxes/change, budget. |

## 2. Registre des prix et sources officielles

| ID source | Fournisseur / poste | Prix observé ou résultat | Portée, unité et calcul indicatif | Date / qualité de preuve | Limites, exclusions et décision réservée |
|---|---|---|---|---|---|
| SRC-180 | Microsoft Azure — Azure Container Apps Consumption, calcul actif | 0,000024 USD/vCPU-seconde; 0,000003 USD/GiB-seconde; 0,40 USD/million de requêtes standard; taux idle CPU/mémoire distincts | API Retail Prices en `USD`, `southafricanorth` (Johannesburg), service Azure Container Apps. Exemple 1 vCPU + 2 GiB : 40 h actives = 4,32 USD bruts; 730 h = 78,84 USD bruts. | 28-10-2026; prix de liste régional renvoyé par API, pas devis. | Coût compute partiel. Requêtes, egress, stockage, réseau privé, données, logs, IP, DNS/domaine, backup, support, taxes/change et travail humain exclus. Un compteur ne confirme pas capacité/quota ou admissibilité d’une fonctionnalité. Revalider avant décision. |
| SRC-181 | Microsoft Azure — crédits mensuels ACA / scale-to-zero / profils | Crédit par subscription/mois : 180 000 vCPU-s, 360 000 GiB-s et 2 M requêtes. Zéro replicas : pas de frais de consommation des ressources; ressources inactives/replica minimum ont règles/tarifs différents. | Crédit partagé par subscription, sous les conditions de facturation publiées. Profil illustratif peut bénéficier du crédit si encore disponible; la workbook expose une sensibilité entre 0 % et 100 % de crédit résiduel. | 28-10-2026; documentation Microsoft, pas un crédit constaté sur le projet. | Solde réellement disponible `UNKNOWN`; crédit non garanti pour l’usage projet. Ressources actives pendant le temps saisi, pas un objectif SLA. Service/région/quotas à vérifier. |
| SRC-180 | Microsoft Azure — compteur conditionnel d’environnement ACA | 0,146 USD/heure pour `Environment Management Hour`, dates observées 01-09-2026 à 31-10-2026 | 730 h donneraient 106,58 USD si le compteur et son champ s’appliquaient. | 28-10-2026; métadonnée prix listée par API, fin de prix le 31-10-2026. | Exclu des exemples de base; applicability/non applicability dépend du profil/feature. Expire après trois jours de la date consultée : ne pas extrapoler sans revalidation. Aucune estimation d’environnement choisie. |
| SRC-192 | AWS Route 53 — zone DNS et requêtes | 0,50 USD/mois pour chacune des 25 premières hosted zones; requêtes standard 0,40 USD/million dans la tranche initiale. | Zone par mois, requêtes par million; exemple 1 zone = 0,50 USD/mois hors requêtes. | 28-10-2026; prix public AWS, pas devis. | Ne comprend pas l’achat/renouvellement du nom de domaine, ingress/compute, trafic, TLS tiers ou exploitation. Volume et nombre de zones inconnus. |
| SRC-188 | Google Cloud DNS — zone DNS et requêtes | Pas de free tier; première tranche de zones 0,000273973 USD/zone-heure; requêtes standard 0,40 USD/million. | 1 zone × 730 h = environ 0,20 USD/mois, hors requêtes. | 28-10-2026; prix public Google, pas devis. | N’est pas un tarif de domaine/registrar. Nombre de zones, requêtes, taxes/FX et propriétaire inconnus. |
| SRC-188 | Google Cloud global external Application Load Balancer — règle d’acheminement | 0,025 USD/règle globale/heure pour les cinq premières règles; une règle × 730 h = 18,25 USD/mois. | Calcul de frais horaires de règle seulement; exemple Google Cloud Run Johannesburg domain-mapping: utiliser un LB est l’option recommandée par doc Google. | 28-10-2026; prix public Google. | Traitement des données régional, egress, DNS, Cloud Run, logs, sécurité et opérateur exclus. Le rendu de prix de trafic était régional/paramètre par défaut; pas de tarif Johannesburg affirmé. Aucun LB sélectionné. |
| SRC-185–186 | Google Cloud Run — prix régional Johannesburg | Aucun taux Johannesburg retenu. Une page Pricing affichait des taux par défaut Iowa, dont instance-based 0,000018 USD/vCPU-s et 0,000002 USD/GiB-s; la classification Johannesburg est contradictoire entre Pricing (Tier 1) et Locations (Tier 2). | Les taux Iowa **ne sont pas** substitués comme taux `africa-south1`. | 28-10-2026; divergence documentaire Google constatée. | Revalider le tier et le prix dans une calculatrice officielle pour la région/service précis avant tout chiffrage. Cloud Billing Catalog API non authentifiée a échoué 403 (SRC-198); aucun credential utilisé. |
| SRC-191, SRC-190 | AWS EC2 — prix et région Cape Town | L’URL `region=af-south-1` affichait par défaut US East (Ohio); l’exemple `t3.small` à 0,0208 USD/h est un taux Ohio, **exclu**. AWS documente `af-south-1` Cape Town avec 3 AZ et opt-in pour comptes standards. | Aucun coût EC2 Cape Town intégré au workbook. | 28-10-2026; page tarifaire consultée non régionale dans le rendu; région confirmée par docs AWS. | Ne pas réutiliser 0,0208 USD/h comme tarif Cape Town. Aucun SKU, disque, réseau, quota ou compte AWS choisi/consulté. |
| SRC-184 | Microsoft Azure — support | Basic inclus; Developer 29 USD/mois; Standard 100 USD/mois; ProDirect 1 000 USD/mois. | Prix mensuels de plans publics; aucun ajouté au calcul ACA. | 28-10-2026; page officielle. | Plan choisi/inclus dans contrat `UNKNOWN`; le support du fournisseur n’est ni un opérateur local, ni astreinte, ni SLA métier. Conditions/éligibilité à revalider. |
| SRC-193 | AWS — support | Basic inclus; Business Support+ minimum 29 USD/compte/mois ou montant calculé selon paliers; Enterprise minimum 5 000 USD/mois; Unified Operations minimum 50 000 USD/mois. | Exemples de minimums publics/conditions de plan AWS. | 28-10-2026; page officielle. | Aucune souscription; prix/conditions selon charges et contrat. Ne chiffre pas les responsabilités d’exploitation de l’entreprise. |
| SRC-189 | Google Cloud — support | Basic inclus; Standard minimum 29 USD/mois ou 3 % des coûts éligibles (le plus élevé); Enhanced minimum 100 USD; Premium minimum 15 000 USD. | Montants de plans affichés au moment de la consultation. | 28-10-2026; page officielle. | Aucun plan souscrit ou ajouté au calcul. Support provider ≠ opérateur, supervision, restauration ou SLA applicatif. Revalider l’éligibilité et le tarif. |
| SRC-194 | AWS Backup — sauvegarde | Charges liées au service/région, stockage protégé, copies/transferts inter-région, volume restauré et options. Aucun montant total calculable. | Volume de données, rétention, fréquences, région, restaurations, évaluations et stockage froid nécessaires pour estimer. | 28-10-2026; prix publics décrits par l’outil AWS. | Taille/retention/destination/restore `UNKNOWN`; aucune politique ou backup créé/testé. Coût demeure `UNKNOWN`, non zéro. |
| SRC-197 | Microsoft Azure Backup — sauvegarde | Page expose des postes instance protégée et stockage, mais les montants consultés apparaissaient `$-` sans sélectionner un workload/région concret. | Pas de tarif utile pour totaliser sans service, taille, région, durée et paramètres. | 28-10-2026; page officielle rendue sans montant applicable. | Aucun coût ajouté au modèle; ne pas interpréter `$-` comme gratuit. Aucun backup/restore créé/testé. |
| SRC-195 | AWS Certificate Manager — certificat TLS | Certificat public non exportable sans frais lorsque utilisé avec un service AWS intégré à ACM, selon les conditions publiées. | Coût certificat seul potentiel : 0 USD si intégration correspondante; CNAME de validation doit persister pour renouvellement automatique. | 28-10-2026; prix/doc officielles. | Ne comprend pas domaine/DNS/ingress; certificat exportable ou usage hors service intégré peut être tarifé différemment. Aucun certificat créé. |
| SRC-182 | Azure Container Apps — certificat TLS managé | Certificat managé annoncé gratuit sous conditions de domaine/ingress/validation et accessibilité de renouvellement. | Tarif du certificat seul annoncé gratuit pour ce cas pris en charge. | 28-10-2026; documentation Microsoft. | CNAME/TXT/CAA/reachability publique DigiCert/état running requis selon cas; renouvellement peut interagir avec arrêt/scale-to-zero. Gratuit ne signifie pas domaine/DNS/exposition/gratuit de bout en bout. Aucun domaine/certificat utilisé. |
| SRC-196 | SBEE — énergie professionnelle en basse tension | La page professionnels consultée affiche postpaid BT 125 FCFA/kWh + 500 FCFA/kVA souscrit. | Sensibilité calculée à titre d’illustration : 0,10 kW moyen × 730 h × 125 = 9 125 FCFA énergie variable/mois. | 28-10-2026; page publique SBEE, date de mise à jour non visible. | Catégorie client, contrat, kVA, puissance réellement mesurée, consommation, frais et applicabilité au site `UNKNOWN`. Une ancienne page SBEE indique d’autres taux; ne pas budgéter sans vérifier facture/grille applicable. Énergie seule; pas UPS, refroidissement, ISP, serveur, amortissement, maintenance ou main-d’œuvre. |
| N/A | Domaine et registrar | Aucun prix de domaine enregistré/renouvellement collecté. | TLD, durée, registrar, prix et taxes varient. | Aucun devis/compte recherché. | Ne pas confondre zone DNS avec achat de domaine; titulaire/owner DNS et budget `UNKNOWN`. |
| N/A | Coûts de travail, réseau, énergie cloud, egress, logs et stockage | Aucun montant total disponible. | Exigent trafic/volume, profil/charge, politique de conservation, horaire, taux opérateur, region et devis. | Non chiffré au 28-10-2026. | Inconnu n’est pas zéro; compléter un modèle avec inventaire autorisé, tarifs régionaux valides et offres écrites au besoin. |

### URLs officielles consultées (les références de la table)

- `SRC-180` — Azure Retail Prices API, Azure Container Apps `southafricanorth`: https://prices.azure.com/api/retail/prices?currencyCode=USD&%24filter=serviceName%20eq%20%27Azure%20Container%20Apps%27%20and%20armRegionName%20eq%20%27southafricanorth%27
- `SRC-181` — Azure Container Apps billing: https://learn.microsoft.com/en-us/azure/container-apps/billing ; workload profiles: https://learn.microsoft.com/en-us/azure/container-apps/workload-profiles-overview ; quotas: https://learn.microsoft.com/en-us/azure/container-apps/quotas
- `SRC-182` — Azure Container Apps managed certificates: https://learn.microsoft.com/en-us/azure/container-apps/custom-domains-managed-certificates
- `SRC-184` — Azure support plans: https://azure.microsoft.com/en-us/support/plans
- `SRC-185–186` — Google Cloud Run pricing: https://cloud.google.com/run/pricing ; Cloud Run locations: https://docs.cloud.google.com/run/docs/locations
- `SRC-187` — Cloud Run custom domains: https://docs.cloud.google.com/run/docs/mapping-custom-domains
- `SRC-188` — Cloud DNS pricing: https://cloud.google.com/dns/pricing ; Cloud Load Balancing pricing: https://cloud.google.com/load-balancing/pricing
- `SRC-189` — Google Cloud support: https://cloud.google.com/support
- `SRC-190` — AWS Regions: https://docs.aws.amazon.com/global-infrastructure/latest/regions/aws-regions.html
- `SRC-191` — AWS EC2 On-Demand pricing (the fetched page rendered Ohio): https://aws.amazon.com/ec2/pricing/on-demand/?region=af-south-1
- `SRC-192` — Route 53 pricing: https://aws.amazon.com/route53/pricing/
- `SRC-193` — AWS support pricing/plans: https://aws.amazon.com/premiumsupport/pricing/ ; https://aws.amazon.com/premiumsupport/plans/
- `SRC-194` — AWS Backup pricing: https://aws.amazon.com/backup/pricing/
- `SRC-195` — AWS Certificate Manager pricing and DNS validation: https://aws.amazon.com/certificate-manager/pricing/ ; https://docs.aws.amazon.com/acm/latest/userguide/dns-validation.html
- `SRC-196` — SBEE professional tariffs: https://sbee.bj/professionnels/tarifications/
- `SRC-197` — Azure Backup pricing: https://azure.microsoft.com/en-us/pricing/details/backup/
- `SRC-198` — Google Cloud Billing Catalog API request attempted (HTTP 403; no price obtained): https://cloudbilling.googleapis.com/v1/services/152E-C115-5142/skus?currencyCode=USD&pageSize=1000

### Sources détaillées

- Azure Container Apps tarif régional/API, facturation, profils/quota : `SRC-180–181` dans [`REGISTRE_SOURCES.md`](../02_RECHERCHE_ET_SOURCES/REGISTRE_SOURCES.md).
- Certificat Azure : `SRC-182`; régions Azure : `SRC-183`; support Azure : `SRC-184`; Azure Backup : `SRC-197`.
- Google Cloud Run prix/lieux : `SRC-185–186`; domain mapping : `SRC-187`; DNS et Load Balancer : `SRC-188`; support : `SRC-189`.
- Régions et prix EC2 AWS : `SRC-190–191`; Route 53 : `SRC-192`; support : `SRC-193`; AWS Backup : `SRC-194`; ACM : `SRC-195`.
- Tarification SBEE : `SRC-196`; limitation API de catalogue GCP : `SRC-198`.

## 3. Responsabilités — RACI à compléter (aucun owner nommé)

Les fonctions ci-dessous sont à attribuer par l’entreprise. Elles ne prouvent pas qu’une équipe, une personne, une compétence ou une astreinte existe. Les rôles du fournisseur (opérer l’infrastructure sous-jacente/plateforme selon contrat, fournir le support sous un plan actif) ne remplacent pas les owners du projet.

| Domaine / activité | Démonstration contrôlée — attribution requise | Usage cible conditionnel — attribution requise | État / preuve avant décision |
|---|---|---|---|
| Usage, public visé, données et budget | Commanditaire/owner métier à désigner | Commanditaire + owners des données et finances à désigner | `UNKNOWN`; décision d’objectif, audience, classification, plafond, devise/taxes/FX requise. |
| Fournisseur, compte, facturation, quotas/région | Owner compte et approbateur à désigner avant toute création | Owner service/compte, achats/finance, IT/sécurité à désigner; région/SKU/quota à vérifier | Aucun compte/service sélectionné; aucun compte créé, aucune offre reçue. |
| Poste local/on-prem et réseau site | Propriétaire machine/site, IT et autorisation d’accès à désigner | Owner matériel/site, alimentation/UPS/refroidissement, réseau/firewall et maintenance à désigner | Aucun inventaire interne; aucun système consulté; site, capacité et ISP `UNKNOWN`. |
| DNS, sous-domaine, registrar et TLS | Par défaut, non requis pour démo locale; si accès externe décidé, owner du domaine/DNS à désigner | Owner domaine/DNS/certificat, réseau/sécurité et approbateur d’exposition | Domaine, registrar, TLD, zone, IP, CAA, certificat, audience et expiration `UNKNOWN`; aucun changement. |
| Identité, réseau, ingress/egress, secrets | Opérateur autorisé fixe allowlist/VPN, authentification, durée et arrêt si accès distant approuvé | IAM/IT, sécurité/réseau, owner applicatif; procédure de rotation/accès et audit à décider | Aucun compte, secret, règle réseau ou endpoint inspecté/configuré; exposition publique non approuvée. |
| Code, image, patching et déploiement | Mainteneur de démo/artefact et reviewer à désigner; version/entrée synthétique ou autorisée | Owner du service/plateforme, mainteneur d’image, change approver et patching à désigner | Aucun artefact EM/outil sélectionné ou deployé; R6/R7/R9/R10 gates subsistent. |
| Données persistantes, backups, RPO/RTO et restauration | Owner de données à désigner; décider si état de démo doit être conservé, protéger puis tester le restore si autorisé | Owner données/plateforme et opérateur de backup/DR à désigner; RPO/RTO, copie isolée, rétention et test écrits | Aucun backup/restore effectué; volume, résidence, clé, fréquence, fenêtre et coût `UNKNOWN`. |
| Monitoring, incident, horaires et arrêt | Nommer un point de contact et plage de couverture réaliste; arrêt explicite à la fin | Owner service + opérateur/astreinte + escalade et incident commander à décider selon SLA | Aucun canal, opérateur, seuil, temps de réponse ou couverture 24/7 confirmé. |
| Support fournisseur | Pas requis par défaut; si souscrit, achats/finance et contact nommé | Décider plan, conditions, destinataires du support et coûts; distinguer du support applicatif | Aucun plan choisi/souscrit; les prix cités sont des références non contractuelles. |
| Contrôle TCO/dépassement et retrait | Owner approbation budget, durée/arrêt et nettoyage à désigner | Finance/IT rapprochement récurrent, alertes, plafond, traitement d’écart et retrait à désigner | Budget, devise, taxe, FX, prix complet, owner et procédure de suppression `UNKNOWN`. |

### Responsabilités du fournisseur vs celles de l’entreprise

| Modèle éventuel | Prestataire peut opérer (selon service/contrat) | L’entreprise conserve au minimum |
|---|---|---|
| Poste local/on-prem | Fournisseur matériel/ISP au titre de leurs contrats uniquement | Système, site, accès physique, réseau, énergie, patching, backup/restore, monitoring, service et opérateurs à répartir en interne. |
| VM/IaaS | Datacenter/hyperviseur et couches explicitement couvertes par le fournisseur | OS invité, application, IAM, pare-feu/réseau, images, données, coûts, sauvegarde, restauration et supervision selon contrat. |
| Conteneur managé | Partie du plan de contrôle/runtime managé et infrastructure conforme au contrat | Image, code, identité/configuration, données/stockage, exposition, quotas, coûts, logs, alertes, sauvegardes des états externes et runbooks. |
| Hybride | Couches de chaque fournisseur, sous leurs contrats | Raccordement, identité/interconnexion, synchronisation, frontière, coordination incident et reprise des deux environnements. |

Ce tableau décrit les responsabilités typiques à vérifier dans le contrat sélectionné; il ne constitue pas une analyse contractuelle d’un fournisseur choisi. Aucun provider, modèle, plan ou opérateur n’est retenu ici.

## 4. Traçabilité vers le modèle de calcul

Le classeur [`R11_MODELE_CALCUL_COUTS.xlsx`](R11_MODELE_CALCUL_COUTS.xlsx) conserve les entrées de prix, formules, résultats statiques contrôlés, sensibilités d’énergie et inventaire vierge. La feuille Calcul distingue consommation active brute, crédits éventuels encore disponibles et requêtes au-delà des crédits, sans remplir de volume de trafic interne. L’entrée de crédits est une sensibilité et non la connaissance d’une subscription.

Les calculs de référence sont reproduits dans [`R11_RESSOURCES_COUTS_EXPLOITATION.md`](R11_RESSOURCES_COUTS_EXPLOITATION.md). Une ligne vide ou un poste non inclus signifie **non chiffré / `UNKNOWN`**, jamais zéro effectif.


## 5. Addendum de revalidation R16 — 28 octobre 2026

Read-only, mêmes sources publiques de R11, sans sélection de fournisseur ni nouveau service. Références SRC-213–216 au registre central et détail dans [`R16_REGISTRE_REVALIDATION_SOURCES.md`](../11_CAHIER_DES_CHARGES/R16_REGISTRE_REVALIDATION_SOURCES.md).

- **Azure ACA :** compteur d’usage actif `southafricanorth` reconsulté; les unités illustratives de SRC-180 restent les mêmes. Les crédits mensuels ne sont pas un solde constaté, le compteur d’environnement était conditionnel et daté jusqu’au 31-10-2026; aucune quote ou capacité ne s’en déduit.
- **Google Cloud Run :** contradiction Johannesburg Tier 1 (Pricing) / Tier 2 (Locations) toujours présente; aucun prix local retenu. Les valeurs Iowa restent exclues.
- **AWS EC2 :** la requête de prix `af-south-1` affiche toujours Ohio dans le rendu consulté; aucun prix Cape Town/SKU n’est conclu. 0,0208 USD/h Ohio reste exclu.
- **DNS, support, certificats et backup :** les pages publiques confirment les structures/prix conditionnels consignés, mais les coûts régionaux/complets dépendent de produits, profils, volumes et contrats inconnus. Les pages dynamiques backup ne livrent pas de montant exploitable sans paramètres; `$-` n’est pas zéro/gratuit.
- **SBEE :** le tarif professionnel BT postpayé cité reste visible sur la page publique; catégorie, contrat, site, puissance et facture du projet demeurent inconnus. Ce n’est pas un coût cloud.

Aucune ressource, domaine, clé, certificat, backup, compte, abonnement ou infrastructure n’a été créé; aucun devis, budget, service, responsabilité ou TCO n’est approuvé. Les pages peuvent changer et doivent être revalidées avant toute décision.
