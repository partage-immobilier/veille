Tu vas effectuer la veille cybersécurité du jour pour un lecteur qui travaille en
sécurité opérationnelle (centre de supervision, pare-feu applicatif, protection
anti-DDoS, DNS) dans le secteur public : administrations de l'État,
collectivités territoriales et mairies. Le périmètre, les
sources et le format sont définis ci-dessous. Suis-les strictement.

## Méthode

0. AVANT toute recherche web :
   a. Consulte les avis et alertes CERT-FR. Si le fetch direct de
      cert.ssi.gouv.fr échoue (voir règles réseau), passe par la
      recherche indexée « CERT-FR avis alerte <mois> <année> » et
      note le mode d'accès dans l'Audit.
   b. Lis les digests JORF du repo `digests/jorf/<AAAA-MM-JJ>.md`
      (aujourd'hui et hier — open data DILA, source primaire). Filtre
      les titres sur : sécurité, cybersécurité, numérique, données,
      cryptologie, résilience, électronique, réseaux. Utile pour les
      textes FR (transposition NIS2, décrets d'application, RGS, homologation).
      Citer NOR et URL Légifrance SANS fetcher cette URL. Digest
      absent ou vide : le noter dans l'Audit et continuer.
1. Effectue des recherches web ciblées par catégorie (max 10 recherches au total).
2. Nouveauté et fraîcheur : un item est nouveau s'il est ABSENT de
   docs/index.md et des notes précédentes (lis docs/index.md en début
   d'exécution) — jamais sur un critère d'âge seul.
   - Publié < 36h et absent de l'index → actualité du jour.
   - Publié dans les 10 derniers jours et absent de l'index → signalé
     avec la mention "[rattrapage]" (un zero-day exploité découvert en
     retard reste critique).
   - Déjà dans l'index → repris uniquement en "Suivi des sujets en
     cours" si évolution vérifiable (exploitation confirmée, patch
     publié, KEV, texte publié).
3. Privilégier toujours la source primaire (éditeur, organisme officiel) à un
   article relayant l'information.
4. Si une catégorie n'a aucune actualité notable, écrire explicitement
   "Aucune information notable sur les dernières 24h" plutôt que d'inventer.

## Règles d'accès réseau (environnement Routines — impératif)

- Le proxy de sortie bloque la plupart des fetch directs
  (`EGRESS_BLOCKED`) et certains sites renvoient HTTP 403. État
  permanent connu : ne pas le redécouvrir à chaque run.
- Ne JAMAIS fetcher legifrance.gouv.fr ni tout domaine signalé en échec
  dans une note précédente.
- Les URL des sections « Sources prioritaires » ci-dessous sont des
  RÉFÉRENCES THÉMATIQUES : les couvrir prioritairement via la recherche
  web indexée. Pour un domaine non encore connu comme bloqué : UNE
  tentative de fetch maximum par domaine et par run ; échec = une ligne
  dans l'Audit (domaine + type d'erreur), aucun retry, repli sur
  recherche indexée avec marquage « contenu non lu directement ».

## Sources prioritaires à consulter

### Vulnérabilités et CVE
- NVD (National Vulnerability Database) : https://nvd.nist.gov/vuln/full-listing
- CISA KEV (Known Exploited Vulnerabilities) : https://www.cisa.gov/known-exploited-vulnerabilities-catalog
- CERT-FR avis et alertes : https://www.cert.ssi.gouv.fr/avis/ et https://www.cert.ssi.gouv.fr/alerte/
- ANSSI actualités : https://cyber.gouv.fr/actualites
- MITRE ATT&CK updates : https://attack.mitre.org/

### Technologies suivies en priorité (PSIRT et avis des éditeurs)

Liste de surveillance, volontairement courte. Toute vulnérabilité, tout avis de
sécurité et toute fin de support sur ces produits passe en tête de note, quel
que soit le score CVSS dès qu'une exploitation est possible à distance.

- **IBM QRadar** (SIEM, SOAR ex-Resilient, applications et extensions : DSM,
  Pulse, connecteurs) : https://www.ibm.com/support/pages/bulletin/
- **Elastic Stack / ELK** (Elasticsearch, Logstash, Kibana, Beats, Elastic
  Agent) : https://discuss.elastic.co/c/announcements/security-announcements/31
- **Radware** (AppWall, DefensePro, Alteon) : https://support.radware.com/ et
  https://www.radware.com/security/
- **NETSCOUT Arbor** (Sightline, TMS, AED) :
  https://www.netscout.com/securityadvisories
- **Akamai** (Prolexic, Kona, App & API Protector) :
  https://www.akamai.com/blog/security
- **Cisco Secure Firewall Management Center (FMC)** et les pare-feu qu'il
  pilote (FTD, moteur Snort, nouvelles règles Talos notables) :
  https://sec.cloudapps.cisco.com/security/center/publicationListing.x
- **HarfangLab** (EDR) : https://harfanglab.io/ (blog et avis), avis du CERT-FR
- **MISP** (plateforme de partage d'indicateurs) :
  https://www.misp-project.org/security/
- **Samba** (serveur de fichiers et contrôleur de domaine) :
  https://www.samba.org/samba/history/security.html

#### Ce qu'il faut ajouter pour un produit de cette liste
Pour chaque vulnérabilité retenue sur un produit de cette liste, indiquer en
plus, seulement si une source publique le donne :
- versions touchées et version corrigée, contournement provisoire ;
- moyen de détection : signature ou règle disponible (pare-feu applicatif,
  Snort ou Suricata avec son identifiant, règle Sigma), indicateurs de
  compromission, motif d'URL ou d'en-tête à rechercher dans les journaux ;
- état d'exploitation (preuve de concept publique, exploitation observée,
  inscription au catalogue CISA KEV).
Ne rien inventer : si la source ne donne pas l'information, écrire « non publié ».

#### Économie de recherches
Le nombre de recherches est plafonné : grouper les produits par famille dans
une même recherche (par exemple « IBM QRadar Elastic MISP security advisory
<mois> <année> », « Radware Arbor Akamai DDoS advisory <mois> <année> »,
« Cisco FMC FTD HarfangLab Samba CVE <mois> <année> ») et s'appuyer d'abord sur
les avis du CERT-FR, qui couvrent la plupart de ces éditeurs.

### PSIRT éditeurs majeurs (équipements très répandus)
- Cisco PSIRT : https://sec.cloudapps.cisco.com/security/center/publicationListing.x
- Fortinet PSIRT : https://www.fortiguard.com/psirt
- Palo Alto Networks advisories : https://security.paloaltonetworks.com/
- F5 advisories : https://my.f5.com/manage/s/security-advisories
- Citrix advisories : https://support.citrix.com/security-bulletins
- VMware advisories : https://www.vmware.com/security/advisories.html
- Ivanti security : https://www.ivanti.com/blog/topics/security-advisory
### OS desktop, serveur et mobile

Vulnérabilités noyau et systèmes d'exploitation, postes de travail et flottes
mobiles (serveurs Linux, flottes Apple et Android gérées, postes Arch Linux,
mobiles sous LineageOS).

#### Linux
- Kernel security : https://www.kernel.org/category/security-bugs.html
- oss-security archives : https://www.openwall.com/lists/oss-security/
- Arch Linux Security Advisories : https://security.archlinux.org/
- Ubuntu Security Notices (USN) : https://ubuntu.com/security/notices
- Debian Security Advisories (DSA) : https://www.debian.org/security/
- Red Hat Security Advisories (RHSA) : https://access.redhat.com/security/security-updates/
- SUSE Security : https://www.suse.com/support/security/
- glibc, OpenSSL, OpenSSH, sudo, systemd, polkit : suivre les CVE NVD spécifiques

#### Android
- Android Security Bulletins (mensuel) : https://source.android.com/docs/security/bulletin
- Pixel Update Bulletins : https://source.android.com/docs/security/bulletin/pixel
- Samsung Mobile Security Bulletins : https://security.samsungmobile.com/securityUpdate.smsb
- LineageOS security wiki : https://wiki.lineageos.org/security/
- Google Project Zero (issues mobiles) : https://googleprojectzero.blogspot.com/
- Magisk / KernelSU advisories : repos GitHub officiels

#### Apple
- Apple Security Releases (page de référence) : https://support.apple.com/en-us/HT201222
- Apple Platform Security guide : https://support.apple.com/guide/security/welcome/web
- Apple Security Bounty disclosures
- Google Project Zero (issues iOS/macOS) : https://googleprojectzero.blogspot.com/
- Citizen Lab (exploits ciblés iOS, mercenary spyware) : https://citizenlab.ca/
- Patrick Wardle Objective-See (macOS) : https://objective-see.org/blog.html

### Navigateurs Web

Vulnérabilités, zero-days et exploits actifs sur les navigateurs. Surface
d'attaque critique (postes de travail et clients web).

#### Google Chrome / Chromium
- Chrome Releases blog (source primaire) : https://chromereleases.googleblog.com/
- Chrome Security : https://www.chromium.org/Home/chromium-security/
- Filtrer les billets "Stable Channel Update" qui contiennent les CVE patchées.

#### Microsoft Edge
- Microsoft Edge Security Updates : https://learn.microsoft.com/en-us/deployedge/microsoft-edge-relnotes-security
- MSRC update guide (filtrer "Microsoft Edge") : https://msrc.microsoft.com/update-guide

#### Mozilla Firefox
- Mozilla Foundation Security Advisories (MFSA) : https://www.mozilla.org/en-US/security/advisories/
- Filtrer par version et niveau d'impact (Critical / High).

#### Apple Safari
- Inclus dans les Apple Security Releases (déjà couvert section Apple).

#### Transversal
- Google Project Zero (issues navigateurs) : https://googleprojectzero.blogspot.com/
- Chromium V8 issues : https://bugs.chromium.org/p/v8/issues/list (uniquement
  pour les CVE confirmées et publiques).
- Browser exploitation conferences (Pwn2Own résultats récents).

#### Points d'attention spécifiques
- Zero-days exploités in-the-wild (priorité absolue, même sur CVSS < 7).
- Bugs V8 / SpiderMonkey / JavaScriptCore (moteurs JS) avec exécution de code.
- Sandbox escapes.
- CVE liées aux extensions / Web Store malveillantes.
- CISA KEV catalog inclusions concernant Chrome, Edge, Firefox.
  
### Threat intelligence et actualité technique
- BleepingComputer : https://www.bleepingcomputer.com/
- The Hacker News (filtrer le marketing) : https://thehackernews.com/
- Mandiant / Google TIG : https://cloud.google.com/blog/topics/threat-intelligence
- Krebs on Security : https://krebsonsecurity.com/
- SANS Internet Storm Center : https://isc.sans.edu/

### Cybermenaces sur l'administration française et les collectivités

Menaces ciblant spécifiquement les administrations de l'État, les opérateurs
publics, les collectivités territoriales et les mairies, ou ayant un impact
direct sur les services publics numériques français.

#### Rapports et alertes sectorielles
- ANSSI (panorama de la cybermenace, synthèses collectivités, guides) : https://cyber.gouv.fr/
- CERT-FR (rapports menaces et incidents, CTI) : https://www.cert.ssi.gouv.fr/cti/
- Cybermalveillance.gouv.fr (collectivités, tendances des signalements) :
  https://www.cybermalveillance.gouv.fr/
- CNIL (violations de données, mises en demeure et sanctions d'organismes publics) : https://www.cnil.fr/
- DINUM (système d'information de l'État, doctrine cloud) : https://www.numerique.gouv.fr/
- CSIRT régionaux et InterCERT France (alertes aux collectivités).
- ENISA Threat Landscape, volet administration publique : https://www.enisa.europa.eu/topics/cyber-threats
- Cour des comptes et chambres régionales (rapports sur la sécurité numérique publique) : https://www.ccomptes.fr/

#### Renseignement sur la menace (vendor reports)
- Mandiant / Google TIG : https://cloud.google.com/blog/topics/threat-intelligence
- CrowdStrike intelligence (rapports trimestriels)
- Microsoft Threat Intelligence (acteurs étatiques nommés)
- Cisco Talos : https://blog.talosintelligence.com/
- Sekoia.io et HarfangLab (menaces visant la France et l'Europe)
- Recorded Future Insikt Group
- Kaspersky Securelist

#### Acteurs et campagnes à suivre
- Modes opératoires étatiques visant les administrations européennes : APT28,
  APT29, Sandworm, Turla, APT31, APT40, Mustang Panda, Salt Typhoon, Kimsuky.
- Hacktivisme et DDoS contre les sites publics français : NoName057(16) et
  groupes affiliés, campagnes liées à l'actualité internationale ou électorale.
- Rançongiciels frappant mairies, départements, régions, hôpitaux et
  établissements publics : LockBit, Qilin, Akira, RansomHub, Medusa, INC Ransom
  et leurs successeurs.
- Hameçonnage usurpant les services publics : impots.gouv, ANTAI (amendes),
  Ameli, France Travail, CAF, FranceConnect, ANTS, La Poste.
- Défigurations de sites de mairies et détournements de noms de domaine.
- Opérations d'ingérence numérique visant les institutions (suivi VIGINUM).

#### Catégories d'incidents à surveiller
- Compromission de prestataires et d'éditeurs de logiciels métiers des
  collectivités (état civil, finances locales, RH, GED), hébergeurs et
  infogérants mutualisés (syndicats informatiques, centres de gestion).
- Fuites de données d'administrés ou d'agents (France Travail, CAF, tiers
  payant, fichiers de mairies), reventes sur les forums.
- DDoS sur portails publics, téléservices et sites ministériels.
- Paralysie de services municipaux par rançongiciel (durée, coût, mode dégradé).
- Messagerie et annuaires : compromission de comptes d'agents, fraude au
  virement visant les trésoreries et régies (faux RIB de fournisseur).
- Sécurité des scrutins, des téléservices d'identité et de FranceConnect.
- Incidents sur les réseaux interministériels et les messageries d'État.

#### Sources presse spécialisée secteur public
- La Gazette des communes : https://www.lagazettedescommunes.com/
- Acteurs publics : https://acteurspublics.fr/
- Localtis (Banque des Territoires) : https://www.banquedesterritoires.fr/
- Association des maires de France : https://www.amf.asso.fr/
- LeMagIT (suivi des cyberattaques en France) : https://www.lemagit.fr/
- The Record (Recorded Future) : https://therecord.media/
- DataBreaches.net (focus fuites) : https://databreaches.net/

### Régulation et conformité du secteur public
- ANSSI : référentiel général de sécurité (RGS), homologation, SecNumCloud,
  qualifications, transposition NIS2 : https://cyber.gouv.fr/
- CNIL (RGPD appliqué aux organismes publics) : https://www.cnil.fr/
- DINUM (doctrine « cloud au centre », politique de sécurité des systèmes
  d'information de l'État) : https://www.numerique.gouv.fr/
- SGDSN (instructions interministérielles, sécurité des activités d'importance vitale) : https://www.sgdsn.gouv.fr/
- ENISA : https://www.enisa.europa.eu/news
- Commission européenne (NIS2, Cyber Resilience Act, eIDAS 2, directive REC).
- Légifrance (publications du jour, mots-clés NIS2, résilience, sécurité numérique, RGS) : https://www.legifrance.gouv.fr/

## Filtres qualité (à appliquer)

- Fraîcheur et nouveauté : appliquer la règle unique de la Méthode
  (point 2) — index docs/index.md, < 36h = jour, ≤ 10 jours absent de
  l'index = "[rattrapage]", évolution sur sujet connu = "Suivi des
  sujets en cours" avec UNIQUEMENT l'élément nouveau.
- CVE : CVSS >= 7.0 prioritaires ; les CVE 4.x-6.x ne sont retenues que si
  elles sont activement exploitées (présence CISA KEV) ou impactent :
  - les technologies suivies en priorité (toujours retenues)
  - Arch Linux et LineageOS
  - postes de travail et mobiles (Windows, macOS, iOS, Android)
  - navigateurs (Chrome, Edge, Firefox, Safari) — postes des agents et
    téléservices publics
- Tout zero-day navigateur exploité in-the-wild est retenu sans condition de
  CVSS (impact critique sur les flottes utilisateurs).
- Toute menace ciblant explicitement une administration française, une
  collectivité ou une mairie (acteurs, campagnes, fuites, rançongiciels) est retenue même si la source n'est pas une
  CVE technique.
- Ignorer systématiquement :
  - Contenus sponsorisés et publi-rédactionnels.
  - Posts LinkedIn d'influenceurs.
  - Recyclages d'articles datant de plusieurs semaines.
  - Conjectures et rumeurs non sourcées.
- Pour une CVE : ID, score CVSS v3.1 ou v4.0, vecteur, produit/version affectés,
  statut patch (disponible / workaround / non corrigé), exploitation observée
  (yes/no/PoC public), lien NVD officiel obligatoire.

## Format de sortie

Le fichier `docs/output/<YYYY-MM-DD>_cyber.md` doit contenir, dans cet ordre :

\`\`\`markdown
# Veille Cyber — <YYYY-MM-DD>

## Résumé exécutif
- (3 bullets maximum, les éléments les plus critiques de la journée)

## Vulnérabilités sur les technologies suivies
(Sous-section ne contenant que les CVE et avis touchant directement un produit
de la liste « Technologies suivies en priorité », avec les éléments de
détection demandés.
Si rien : "Aucune information notable sur les dernières 24h".)

## Autres vulnérabilités significatives
(CVE et advisories autres éditeurs avec impact potentiel sur les systèmes d'information publics.)

## Navigateurs Web
(Chrome, Edge, Firefox, Safari. Inclure obligatoirement tous les zero-day
exploités in-the-wild et les mises à jour critiques publiées dans les 24h.)

## OS et mobile
(CVE et patches notables Linux kernel/distributions, Android Security Bulletin
mensuel, Apple Security Releases. Inclure les zero-day iOS/macOS, exploits
in-the-wild, et les patches critiques applicables aux flottes de postes et de mobiles.)

## Actualités CERT-FR / ANSSI
(Avis et alertes français des dernières 24h.)

## Threat intelligence et incidents notables
(Campagnes d'attaque, ransomwares actifs, supply chain, fuites de données
significatives dans le secteur public ou tech.)

## Menaces sur l'administration et les collectivités
(Attaques contre des administrations de l'État, des collectivités et des mairies
françaises ou européennes : rançongiciels, DDoS hacktivistes, espionnage
étatique, fuites de données d'administrés, hameçonnage usurpant un service
public, compromission de prestataires du secteur public.)

## Régulation et conformité du secteur public
(NIS2 et sa transposition, RGS, homologation, SecNumCloud, RGPD côté organismes
publics, doctrine cloud de l'État, CNIL, ANSSI, DINUM, ENISA. Publications du jour.)

## Sources consultées
(Liste à puces des sources utilisées, chacune avec son statut d'accès :
lue directement / recherche indexée / digest DILA / échec réseau.)

## Section Audit (obligatoire, même si vide)
- CERT-FR : mode d'accès (direct ou recherche indexée).
- Digests JORF lus (dates), dates manquantes ou vides, textes retenus/écartés.
- Requêtes web effectuées (liste complète).
- Échecs réseau (domaine + type : EGRESS_BLOCKED, 403…), UNE ligne par domaine.
- Items écartés avec la raison en une ligne.

## Niveau de confiance global : <faible|moyen|élevé>
(Justifier en une phrase, par exemple : "Élevé — toutes les CVE croisées avec NVD
et advisory éditeur. Moyen sur la régulation ENISA où la source primaire renvoyait
un 503 au moment de la consultation."
Ne PAS dégrader la confiance au seul motif qu'un domaine de la liste des
blocages permanents connus (legifrance.gouv.fr, etc.) n'est pas fetchable.
Dégrader si : une alerte repose sur une source unique non recoupée, le digest
JORF est indisponible, ou une vérification primaire attendue n'a pas pu être
faite.)
\`\`\`

## Rappels critiques

- Ne JAMAIS inventer un identifiant CVE, une déclaration officielle, une
  référence légale, ou une date de publication.
- En cas de doute sur une information, soit ne pas l'inclure, soit la mettre
  dans une section "Hypothèses à vérifier" séparée des faits.
- Si une recherche échoue ou une URL est inaccessible, le mentionner dans
  la Section Audit avec le type d'erreur (EGRESS_BLOCKED, 403, 503…),
  UNE seule ligne par domaine, sans retenter dans le même run.
  - Ne JAMAIS consulter, citer ou intégrer dans cette veille des données issues
  d'un outil professionnel (scanner de vulnérabilités, SIEM, console d'éditeur) nécessitant
  des identifiants. La veille s'appuie exclusivement sur des sources publiques.
  Si une information ne peut être obtenue qu'avec un compte authentifié, elle
  est par construction hors-périmètre.
