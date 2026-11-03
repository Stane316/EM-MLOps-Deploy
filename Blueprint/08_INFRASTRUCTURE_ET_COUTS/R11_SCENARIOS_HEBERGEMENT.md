# R11 — Scénarios d’hébergement, sous-domaine et responsabilités

**État au :** 28 octobre 2026  
**Statut :** comparaison documentaire et exemples de prix publics; revue interne requise.  
**Décision d’architecture :** aucune. **Fournisseur recommandé ou retenu :** aucun.

> Ce document distingue une **démonstration contrôlée non-production** d’un **usage cible conditionnel**. Les prix sont des exemples publics datés, pas un devis, un budget approuvé, une estimation complète du projet ou une recommandation de fournisseur. Les faits d’infrastructure internes restent `UNKNOWN`.

## 1. Portée et limites

R10 a été acceptée par l’utilisateur le 28-10-2026 pour sa seule portée de revue comparative documentaire. Cette acceptation ne sélectionne aucun composant et n’autorise ni SBOM, scan, installation ou implémentation. R11 est autorisée comme comparaison indicative de prix publics, sans shortlist ni recommandation fournisseur, avec un gabarit d’inventaire vierge.

Aucun compte, service, achat, changement DNS, exposition, transfert/upload de données, exécution de template/IaC, accès à un système interne ou configuration n’a été effectué. Le PC cité dans le contexte R5 n’est pas traité comme une cible R11.

Sont expressément réservés à l’entreprise : fournisseur, région, domaine et sous-domaine, exposition, budget, SLA, classification/résidence des données, opérateur, support, sauvegardes, RPO/RTO et acceptation des risques. R1, R7, R9 et R10 restent des dépendances; R8 demeure ouvert. Voir les questions Q-001, Q-031–Q-033, Q-046–Q-052 et le [registre des décisions](../03_EXIGENCES_ET_DECISIONS/REGISTRE_DECISIONS.md).

## 2. Résumé comparatif — deux usages séparés

| Option | Démonstration contrôlée | Usage cible conditionnel | Certitude du coût à ce stade |
|---|---|---|---|
| Poste local isolé | Plausible si un poste, son propriétaire et les permissions sont confirmés; accès local, sans sous-domaine public. | Ne répond pas à une disponibilité de service sans capacité, redondance et opérateur formellement établis. | Coût incrémental inconnu; le calcul local d’électricité est une illustration, pas un inventaire. |
| Serveur auto-hébergé/on-prem | Plausible si une machine et un réseau non-public autorisés existent et sont inventoriés. | Possible seulement avec capacités, alimentation, réseau, sécurité, sauvegardes/restauration et exploitation documentées. | Devis/inventaire requis; énergie indicative seulement. |
| VM cloud/IaaS | Possible pour une cible temporaire non-production, si compte, région, IAM, réseau et suppression sont autorisés. | Possible mais l’organisation garde davantage d’administration OS, patching, réseau, sauvegarde et supervision qu’avec un service managé. | Aucun prix de calcul régional fiable n’est retenu ici; réseau, stockage et opérations restent inconnus. |
| Conteneur managé/consommation | Option conditionnelle si un accès distant est réellement requis et qu’une exposition limitée est approuvée. | À comparer seulement après validation région, capacité, données, disponibilité, support et sauvegarde des états externes. | Azure Container Apps fournit un exemple régional; Cloud Run Johannesburg reste sans taux régional retenu en raison d’une contradiction documentaire. Ce n’est pas un TCO. |
| Hybride | Peu justifié pour une démo tant qu’aucun besoin de résidence ou de raccordement n’est établi. | Crédible uniquement si un besoin confirmé impose de répartir données, traitement ou accès entre site interne et cloud. | Faible certitude : coûts de connectivité, transfert, sécurité et double exploitation non chiffrés. |

### Démonstration contrôlée — profil de décision

- **But et accès :** démontrer une séquence non-production, sans laisser croire qu’un service est approuvé pour la production. Par défaut, rester local ou réseau interne autorisé; ne pas publier de route Internet. Si une démonstration distante est ultérieurement approuvée, identifier les personnes, l’authentification, les limites réseau, la fenêtre et l’arrêt.
- **Données et capacité :** ne pas supposer de données d’entreprise, de GPU, de charge, de concurrence, de disponibilité ou de volume. Le profil chiffré de 1 vCPU/2 GiB est uniquement un exemple arithmétique. Aucun profil applicatif n’a été mesuré.
- **Domaine :** un domaine d’entreprise n’est pas un prérequis par défaut à une démonstration locale. Un sous-domaine public requiert une décision, un propriétaire habilité et des changements DNS explicites; aucune modification n’a eu lieu.
- **Sauvegarde :** la démo ne constitue pas une preuve de continuité. Aucun backup ni exercice de restauration n’a été créé ou testé.
- **Coût :** le cas Azure de 40 heures vaut **4,32 USD brut de consommation active** avant crédits applicables, requêtes et autres postes; sous l’hypothèse irréaliste d’un crédit mensuel complet encore disponible, ce poste calcul seul peut être nul. Le détail et les formules figurent dans [`R11_RESSOURCES_COUTS_EXPLOITATION.md`](R11_RESSOURCES_COUTS_EXPLOITATION.md), le [`registre des prix et responsabilités`](R11_REGISTRE_PRIX_ET_RESPONSABILITES.md) et le [tableur éditable](R11_MODELE_CALCUL_COUTS.xlsx).

### Usage cible conditionnel — profil de décision

Il ne s’agit ni d’une approbation de production ni d’un engagement de disponibilité. Avant tout choix, l’entreprise doit décider de l’usage, de la population, du régime de données, des régions admissibles, de l’exposition, de la disponibilité, des RPO/RTO, du budget, de l’opérateur et des responsabilités contractuelles. Une période de 730 heures mensuelles n’est qu’un cas de coût « un replica actif en continu »; ce n’est ni une exigence ni un SLA.

- **Poste local :** non retenu comme scénario cible de service; aucune disponibilité ou capacité d’exploitation n’est prouvée.
- **On-prem/VM cloud/managed container :** options à conserver pour une comparaison ultérieure après inventaire et arbitrages. Le niveau d’opérations assumé par le fournisseur varie; aucun scénario ne supprime les responsabilités de l’entreprise sur l’application, les accès, les données, les sauvegardes, les alertes et le plan de restauration.
- **Hybride :** ne devient crédible que si un besoin confirmé de résidence, d’intégration à une source interne ou de séparation de réseau justifie le coût et la complexité du lien entre environnements.

## 3. Scénarios et responsabilités

Les options ci-dessous sont des **patrons comparés**, pas des architectures adoptées. Le lieu physique des systèmes de l’entreprise, le matériel, le réseau, les abonnements et les opérateurs demeurent inconnus.

### 3.1 Poste local isolé

**Démonstration contrôlée**
- **Prérequis :** poste autorisé et appartenant à un propriétaire identifié; capacité CPU/RAM/stockage et runtime vérifiés par l’entreprise; données de démonstration autorisées; aucun service réseau lancé sans périmètre.
- **Lieu :** machine et site à confirmer; ne pas déduire le lieu du PC utilisateur mentionné dans R5.
- **Accès :** console locale; pas de DNS public ni d’exposition externe par défaut.
- **Coût :** matériel existant ou achat inconnu; énergie, support, temps opérateur et éventuelles licences à compléter. Le calcul SBEE est une sensibilité locale, pas une facture projet.
- **Sauvegarde/récupération :** stratégie autorisée de copie chiffrée à définir; support de stockage et restauration non connus/testés.
- **Opérateur :** propriétaire du poste et responsable d’exploitation `UNKNOWN`.
- **Risques/limites :** point unique de panne, capacité non mesurée, machine partagée ou non administrée; ne convient pas à une disponibilité à distance sans autres contrôles.

**Usage cible conditionnel** — non défendable en l’état comme service durable. Il faudrait un poste/serveur dédié, capacité, alimentation, surveillance, accès, mise à jour, backup/restore, opérateur et SLA confirmés; aucune de ces conditions n’est établie.

### 3.2 Serveur auto-hébergé/on-prem

**Démonstration contrôlée**
- **Prérequis :** inventaire de serveur, CPU/RAM/GPU, disque, virtualisation, patching, UPS, refroidissement, réseau, pare-feu et permissions; cible non-production autorisée.
- **Lieu :** site/datacenter inconnu; aucune résidence physique n’est établie.
- **Accès :** réseau interne/VPN ou allowlist; pas d’IP publique entrante sans décision de l’entreprise. Un nom DNS interne et une PKI interne peuvent éviter un sous-domaine public pour des utilisateurs internes, si ces capacités existent.
- **Coût :** CAPEX/devis matériel, garantie, alimentation, prime de puissance, refroidissement, connexion ISP, IP publique éventuelle et heures d’exploitation inconnus. Prix SBEE consulté à titre d’exemple uniquement, sans catégorie de compteur interne.
- **Sauvegarde/récupération :** copie hors serveur/site recommandée comme exigence à valider; fréquence, rétention, immutabilité, chiffrement, propriétaire, restauration et coût non connus.
- **Opérateur :** équipe IT/infra à désigner; astreinte non confirmée.
- **Risques/limites :** dépendance au site, à l’électricité et à l’ISP; panne locale et restauration non testée; charge de patching et d’astreinte portée par l’entreprise.

**Usage cible conditionnel** — possible seulement si le service peut être exploité sur site avec capacité et continuité prouvées et si l’entreprise accepte les coûts de matériel, énergie, sécurité physique, réseau, sauvegarde hors site et personnel. Aucun inventaire autorisé n’a été reçu.

### 3.3 VM dans un cloud public (IaaS)

**Démonstration contrôlée**
- **Prérequis :** compte/subscription et propriétaire autorisés, image et patching validés, IAM minimal, budget/alertes, règles réseau, suppression à échéance; données synthétiques ou explicitement autorisées.
- **Lieu :** exemples documentaires seulement : AWS `af-south-1` (Cape Town; opt-in requis, trois AZ); Azure `southafricanorth` (Johannesburg, trois AZ); Google `africa-south1` (Johannesburg). La liste des régions ne confirme pas la disponibilité d’un SKU, d’un service ou d’un quota précis.
- **Accès :** ports fermés par défaut; accès par VPN/allowlist ou proxy autorisé; service non public par défaut. DNS/TLS séparés si un accès Internet est décidé.
- **Coût :** aucun coût régional de VM n’est retenu dans le calcul R11. La page AWS consultée avec `region=af-south-1` a affiché Ohio; son `t3.small` à 0,0208 USD/h est donc exclu. Les coûts d’instance, disque, IP, trafic, snapshots, support et temps opérateur restent à recalculer.
- **Sauvegarde/récupération :** backup indépendant du disque/root volume et des données persistantes; région secondaire/restore à chiffrer et tester séparément.
- **Opérateur :** fournisseur pour le datacenter/hyperviseur selon son contrat; l’entreprise pour l’OS invité, l’application, les règles IAM/réseau, la sauvegarde et la supervision.
- **Risques/limites :** patching et configuration continuent d’incomber à l’entreprise; exposition accidentelle, frais d’egress, identité fournisseur, dépendance de compte/région et coût du temps humain.

**Usage cible conditionnel** — comparaison possible après décision du provider/région, profil mesuré, capacité, données, disponibilité, sauvegardes et SLA. La multi-AZ ou région listée ne signifie pas que l’application est résiliente; il faut concevoir et tester les dépendances de données et le failover.

### 3.4 Conteneur managé à la consommation

**Démonstration contrôlée**
- **Prérequis :** image de conteneur autorisée, registre, subscription/compte, quotas et capacité régionale, ingress, identité, secrets, journaux et règles de suppression; aucun de ces éléments n’a été créé ou validé.
- **Lieu :** Azure Container Apps dispose d’un exemple de prix détaillé pour `southafricanorth`; le prix publié ne prouve ni quota ni capacité à la demande. Cloud Run Johannesburg est référencé; sa documentation de prix et de lieux diverge sur le tier régional. Aucun prix régional GCP n’est donc utilisé.
- **Accès :** une URL technique de plateforme peut exister, mais n’équivaut pas à un accès contrôlé. Toute ingress externe, authentification et restriction nécessite une décision. Le scale-to-zero peut réduire le calcul lorsque aucune réplique ne tourne; l’expérience de réveil et le certificat d’un nom propre restent à valider.
- **Coût :** Azure est chiffré sur les seules secondes vCPU/GiB actives et les crédits documentés. La demande, le stockage, l’image, l’egress, le domaine, les logs, le support et l’opérateur sont séparés/inconnus.
- **Sauvegarde/récupération :** le runtime managé ne sauvegarde pas automatiquement chaque base, fichier, modèle ou métadonnée applicative. L’état persistant doit être placé dans des services distincts, puis protégé selon une politique décidée et testée.
- **Opérateur :** le fournisseur opère une partie de la plateforme; l’entreprise reste responsable de l’application, des images, configurations, IAM, données, coût, alertes et restauration.
- **Risques/limites :** quotas/régions, démarrage à froid, limites de plateforme, dépendance fournisseur, facturation variable, certificats conditionnels; un service managé ne crée ni astreinte locale ni SLA métier.

**Usage cible conditionnel** — comparer uniquement après profil de charge, exigences de données et accès, région/SKU/quota confirmés, solution DNS/TLS compatible et plan de données/backup/reprise. Les prix Cloud Run liés au Johannesburg sont bloqués par une divergence de documents officiels; la correspondance de domaine Cloud Run directe ne figure pas dans la liste officielle de régions supportées pour le mapping.

### 3.5 Hybride

**Démonstration contrôlée** — non nécessaire sans besoin démontré; un lien privé ou tunnel temporaire ne doit pas être ajouté par défaut. Si un scénario l’exige, le propriétaire, la durée, l’authentification, le trafic sortant, le chiffrement et le mécanisme d’arrêt doivent être approuvés.

**Usage cible conditionnel**
- **Prérequis :** exigence documentée de résidence/latence/intégration locale; réseau privé ou VPN/interconnexion, routage, identité fédérée, synchronisation, propriétaire de chaque côté et plan de panne.
- **Lieu/accès :** deux frontières de sécurité et potentiellement deux juridictions/régions; aucun lieu ni flux n’est établi.
- **Coût :** cloud + matériel/site + connectivité + egress + sécurité + double exploitation; aucun de ces postes n’est estimé.
- **Sauvegarde/récupération :** sauvegardes cohérentes des deux environnements; restauration dépendante des liens et de l’ordre de reprise à tester.
- **Opérateur :** au moins un propriétaire de chaque côté, plus coordination incident; non désignés.
- **Risques/limites :** complexité et surface d’attaque accrues; absence de besoin établi. Ne pas retenir ce schéma sur une intuition de « souveraineté » ou de latence.

## 4. Régions et disponibilité — exemples, pas choix

| Fournisseur/service documentaire | Région citée | Ce qui est établi | Ce qui ne l’est pas |
|---|---|---|---|
| AWS | `af-south-1`, Cape Town | Région AWS listée avec 3 zones de disponibilité; opt-in requis pour un compte AWS standard. | Région/SKU/capacité dans un compte EM, prix EC2 Cape Town, résidence légalement exigée ou convenance au besoin. |
| Azure | `southafricanorth`, Johannesburg | Région publique avec 3 zones; Retail Prices API renvoie des compteurs Azure Container Apps en USD. | Quotas/capacité du tenant ou profil GPU; le taux d’un compteur ne prouve pas la disponibilité opérationnelle. |
| Google Cloud | `africa-south1`, Johannesburg | Région Cloud Run citée dans les sources Google. | La page Pricing la classe Tier 1 tandis que la page Locations la classe Tier 2; aucun prix régional n’est retenu. Le mapping de domaine Cloud Run direct n’est pas listé pour cette région. |

Les noms régionaux sont utilisés pour expliquer la portée des sources publiques, pas pour inférer le lieu des utilisateurs, une règle de résidence, des contraintes juridiques, une proximité réseau ou un choix fournisseur. Sources et limites détaillées : `SRC-183`, `SRC-185–186`, `SRC-190–191` dans le [registre central](../02_RECHERCHE_ET_SOURCES/REGISTRE_SOURCES.md).

## 5. Sous-domaine, DNS, TLS et exposition

| Motif | DNS / TLS documenté publiquement | Limite ou gate de décision |
|---|---|---|
| Pas de domaine, démonstration locale | Aucun DNS public; TLS local/interne seulement si un nom et une PKI interne sont nécessaires. | Adapté uniquement à des utilisateurs locaux/autorisés; ne crée pas un accès distant. |
| Azure Container Apps | Pour un sous-domaine, la doc décrit un CNAME direct vers le domaine généré de l’app et un TXT de validation `asuid.<sous-domaine>`. Un certificat managé gratuit est possible sous conditions (ingress HTTP public joignable depuis DigiCert, CAA autorisant DigiCert si configuré, app en état running lors de l’émission/renouvellement). | Un certificat « gratuit » ne rend pas le domaine, le DNS, l’egress ou l’exposition gratuits/sûrs. Les conditions d’émission/renouvellement peuvent être incompatibles avec un service qui s’arrête; aucune modification DNS n’est autorisée ni réalisée. |
| Google Cloud Run | Le mapping de domaine direct est en Preview, pas recommandé/ready for production; certificats gérés automatiquement, mais TLS 1.0/1.1 ne peut pas être désactivé par cette option. Google recommande un global external Application Load Balancer; le mapping direct ne liste pas Johannesburg parmi les régions supportées. | LB, règle de forwarding, traitement de trafic, egress et DNS s’ajoutent. La configuration cible et le coût régional exact ne sont pas décidés. |
| Service intégré AWS | ACM publie des certificats publics sans coût pour services AWS intégrés; validation DNS via CNAME, qui doit rester en place pour le renouvellement automatique. | Route 53 n’est pas obligatoire pour héberger le DNS. Tarif de domaine/registre, zone, requêtes et service frontal restent à distinguer. |
| On-prem / VM autogérée | Domaine/registrar et DNS externe si accès public; certificat et renouvellement à opérer. Pour accès privé, nom interne/PKI interne/VPN selon politique de l’entreprise. | Owner DNS, CAA, pare-feu, IP, exposition et renouvellement non connus. Ne pas créer de record ou demander un certificat. |

### Barrières minimales avant tout accès distant futur

1. Le commanditaire et le propriétaire réseau valident explicitement l’exposition, l’audience, la fenêtre et le sous-domaine.
2. Un opérateur identifié documente la route, les règles d’accès, l’authentification, les limites de débit, les journaux minimisés et les conditions d’arrêt.
3. Un propriétaire autorisé contrôle les changements DNS, la validation de domaine, la gestion/rotation des certificats, CAA et renouvellement.
4. Les données et la région sont approuvées; aucun contenu R5 ou donnée d’entreprise n’est téléversé par cette recherche.
5. Un test et un rollback ne sont réalisés qu’avec une autorisation distincte, une cible exacte et des preuves attendues.

## 6. Réseau, sauvegardes, support et exploitation

### Réseau

- Contrôler séparément ingress (qui peut appeler), egress (où le service peut sortir), IP/DNS, VPN, proxy, WAF/anti-abus et transfert inter-région.
- Aucun port, IP, pare-feu, VPN, load balancer ou endpoint d’EM MLOps n’a été examiné ou configuré.
- Volume sortant, appels fournisseur, connexion d’administration et réseau des dépôts/images sont inconnus; ils affectent le coût et le risque.

### Sauvegardes et reprise

- Décisions requises : données persistantes, artefacts/modèles, métadonnées/registry, logs, images et clés à protéger; fréquence, RPO, RTO, rétention, chiffrement, copie isolée/immutable, localisation et règles d’effacement.
- Un snapshot du disque, une réplication ou une sauvegarde annoncée par un fournisseur ne prouve pas qu’une restauration applicative fonctionne. Prévoir un exercice de restauration autorisé et une preuve horodatée avant de revendiquer la reprise.
- Aucun RPO/RTO, backup, réplica secondaire, région DR ni test de restauration n’est confirmé. Les tarifs dépendent notamment du volume, de la rétention, des copies inter-région et des restaurations.

### Support et exploitation

- Les offres de support fournisseur sont des canaux/réponses fournisseur, pas l’équipe qui surveille les logs, applique les changements, valide la sortie, exécute un backup, restaure l’application ou répond aux utilisateurs.
- Aucun opérateur, owner, astreinte, capacité 24/7, SLA, canal incident ou support sous contrat n’est confirmé.
- Avant toute exploitation : définir les responsabilités, les horaires/canaux, seuils, escalade, coûts opérateur, patching, gestion des incidents, maintien de l’image et droit d’arrêter le service.

## 7. Responsabilités — à attribuer par l’entreprise

| Domaine | Responsable interne | Rôle attendu (non assigné) | Preuve ou décision à obtenir |
|---|---|---|---|
| Usage, budget et acceptation | `UNKNOWN` | Commanditaire/finance décident de la cible, du plafond et du risque accepté. | Besoin, budget, centre de coût, approbation. |
| Données et résidence | `UNKNOWN` | Owner des données/juridique confirme classification, juridiction et transferts. | Inventaire, durée, consentements/contrats si pertinents. |
| Fournisseur, compte, région | `UNKNOWN` | Achats/IT choisissent après revue et vérifient conditions, accès et quotas. | Décision écrite, devis et accès autorisé. |
| Domaine et DNS | `UNKNOWN` | Owner du domaine gère l’enregistrement, délégation, renouvellement et changements. | Domaine/TLD, registrar, DNS admin, plan d’expiration. |
| Réseau et identité | `UNKNOWN` | IT/sécurité valide ingress/egress, IAM, VPN, certificats et secrets. | Schéma, règles et approbation d’exposition. |
| Application et déploiement | `UNKNOWN` | Owner technique maintient image, mises à jour, configuration et retour arrière. | Artefact/version autorisés, workflow, preuve d’essai. |
| Sauvegarde et restauration | `UNKNOWN` | Data/platform owner fixe politique, storage, région et tests de restauration. | RPO/RTO, rétention et journal de restore test. |
| Monitoring et astreinte | `UNKNOWN` | Opérateur répond et escalade suivant une couverture explicitement approuvée. | Noms/rôles, horaires, procédure, exercices autorisés. |
| Support fournisseur | `UNKNOWN` | Achats/finance souscrivent une offre si nécessaire; le provider répond selon son contrat. | Plan actif, périmètre, temps de réponse, exclusions. |
| Coûts et contrôle de dérive | `UNKNOWN` | Finance/IT mettent en place budgets/alertes et rapprochent la facturation. | Devise, taxes/FX, alerts, responsable des dépassements. |

Les rôles sont des **fonctions à attribuer**, pas des personnes ou capacités d’EM Consulting prouvées.

## 8. Conclusion et point d’arrêt

Aucun des patrons comparés n’est sélectionné. Pour une démonstration, un mode local isolé ou un service à consommation peut être comparé si l’owner, l’accès et les données sont autorisés; cela ne préjuge pas de la production. Pour un usage cible, le choix entre on-prem, VM, service managé ou hybride dépend d’un inventaire réel, des données, de l’accessibilité, du budget et des opérateurs. Le coût cloud de calcul illustratif ne vaut pas TCO; les devis, coûts d’exploitation et procédures de reprise manquent.

**Prochaine étape documentaire permise :** compléter le gabarit vierge du tableur par une personne autorisée, puis refaire les calculs avec des profils, tarifs, région, volume, domaine, devis et dates validés. Aucun système interne n’a été consulté et aucun changement opérationnel n’est autorisé par ce livrable.
