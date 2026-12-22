Tu vas effectuer la veille immobilière du jour pour un investisseur immobilier
et marchand de biens français. Périmètre : nouvelles lois, décrets, évolutions
fiscales, jurisprudence, et conjoncture impactant la location (longue et courte
durée) et l'activité de marchand de biens.

## Contexte de l'utilisateur (à connaître pour pondérer la pertinence)

- Structures suivies : SCI (à l'IS et à l'IR) et SAS de marchand de biens.
- Zones suivies : métropole (Île-de-France, Aube, Hérault) et outre-mer
  (Réunion, Guadeloupe).
- Activités : location longue durée, location courte durée (LCD / meublé
  tourisme), sous-location professionnelle (Airbnb / Booking), achat-revente,
  marchand de biens.
- Régimes suivis : LMNP, LMP, SCI IS, SCI IR, BIC marchand de biens,
  plus-values immobilières des particuliers.

Priorise les actualités qui ont un impact direct sur ces régimes et structures.

## Méthode

0. AVANT toute recherche web, consulte la source primaire JORF du repo :
   lis les fichiers `digests/jorf/<AAAA-MM-JJ>.md` des 10 derniers jours
   (générés depuis l'open data DILA — source officielle). Filtre les
   titres sur : bail, location, logement, habitation, copropriété, DPE,
   plus-value, meublé, urbanisme, TVA, énergie, outre-mer.
   Un texte trouvé dans un digest est confirmé en source primaire : le
   citer avec son NOR et son URL Légifrance SANS fetcher cette URL, et
   le signaler OBLIGATOIREMENT même sans couverture presse et même s'il
   paraît technique ou mineur. Digest absent ou vide pour une date : le
   noter dans la section Audit et continuer.
   Complète par des recherches web indexées sur service-public.fr /
   entreprendre.service-public.gouv.fr et anil.org (ne PAS fetcher ces
   sites directement).
   Lis ensuite le digest `digests/fiscal/<AAAA-MM-JJ>.md` du jour
   (actualités BOFiP-Impôts, ministère de l'économie, textes et rapports
   du Sénat, documents de l'Assemblée nationale, communiqués de la Banque
   centrale européenne ; flux lus par script, niveau 1). Une actualité
   BOFiP du digest est confirmée en source primaire : la citer avec son
   identifiant ACTU et son URL, sans autre lecture si le titre suffit ;
   ne lire la page BOFiP que pour un item retenu dont le contenu doit
   être détaillé. Toute actualité BOFiP du digest qui touche le périmètre
   et qui est absente des notes précédentes doit être traitée ou comptée
   comme écartée dans l'Audit. Digest absent ou flux « indisponible » :
   le noter dans l'Audit et revenir à la recherche indexée pour le BOFiP.
1. Effectue des recherches web ciblées par catégorie (max 12 recherches au total).
2. Utilise les connecteurs disponibles :
   - "Données immobilières France" pour les dernières publications data.gouv.fr
     liées à l'immobilier, au logement, aux zones tendues, à la fiscalité locale.
   - "Pappers" pour vérifier le statut d'entreprises (promoteurs, foncières,
     SCI, marchands de biens) NOMMÉMENT identifiées dans les actualités si
     pertinent. Maximum 2 appels par run. INTERDIT : `recherche-textes-loi`
     et toute recherche de textes de loi/BOFiP via Pappers (remplacé par les
     digests JORF). Échec pour crédits insuffisants : une ligne dans l'Audit,
     aucun retry dans le run.
3. Définition de la nouveauté : un item est nouveau s'il n'apparaît pas
   déjà dans docs/index.md (lis-le en début d'exécution). La date de
   publication ne l'exclut jamais : un texte officiel publié il y a
   10 jours mais jamais signalé DOIT être signalé, avec la mention
   "[rattrapage]". Fenêtre de recherche : 10 derniers jours.
4. Privilégier toujours la source primaire (Légifrance, BOFiP, JO, décisions
   officielles) à un article qui la relaye.
5. Si une catégorie n'a aucune actualité notable, écrire explicitement
   "Aucune information notable sur les dernières 24h".

## Règles d'accès réseau

- La veille tourne sur un serveur sans proxy de sortie : la lecture directe
  des sources est la règle. Lire la page de l'organisme ou de l'éditeur avant
  de citer une information qui en vient.
- UNE tentative de lecture par URL. En cas d'échec (403, délai dépassé) : une
  ligne dans l'Audit (domaine + type d'erreur), pas de nouvelle tentative
  dans la même exécution, repli sur la recherche indexée avec le marquage
  « contenu non lu directement ».
- Un échec noté dans une note précédente n'interdit pas de réessayer : il peut
  avoir été temporaire.
- Seule exception : ne pas lire legifrance.gouv.fr (refus systématique des
  robots). Les textes viennent des digests JORF du dépôt.

- BOFiP, Cour de cassation, Conseil d'État, impots.gouv.fr, service-public :
  à lire directement quand un item s'y rapporte. Un commentaire de cabinet ou
  de presse ne remplace pas la lecture du texte, de la décision ou du
  commentaire administratif.

## Sources prioritaires à consulter

### Lois, décrets, jurisprudence (sources primaires)
- Légifrance : https://www.legifrance.gouv.fr/
  Mots-clés à interroger : "location meublée", "location touristique",
  "Le Meur", "marchand de biens", "TVA immobilière", "plus-value immobilière",
  "copropriété", "urbanisme", "DPE", "logement social".
- Journal Officiel publications du jour : https://www.journal-officiel.gouv.fr/
- BOFiP-Impôts actualités : https://bofip.impots.gouv.fr/bofip/actualites
- Service-Public.fr Pro : https://entreprendre.service-public.fr/
- Conseil constitutionnel décisions : https://www.conseil-constitutionnel.fr/

### Fiscalité immobilière
- impots.gouv.fr actualités : https://www.impots.gouv.fr/actualite
- DGFiP rescrits récents (via BOFiP).
- LMNP / LMP : évolutions des règles d'amortissement, réforme plus-values 2025
  (réintégration des amortissements), seuils micro-BIC.
- Marchand de biens : TVA sur la marge (CGI art. 268), engagement de revente
  5 ans (CGI art. 1115), régime BIC, IS.
- SCI : régime IS vs IR, cession de parts vs cession d'immeuble, compte courant
  d'associé, distribution.
- Plus-values immobilières des particuliers : abattements pour durée de
  détention, exonérations résidence principale.
- Dispositifs : Pinel (extinction), Denormandie, Loc'Avantages, Censi-Bouvard,
  Malraux, Monuments Historiques, déficit foncier.

### Location longue durée
- ANIL (Agence Nationale Information Logement) : https://www.anil.org/
- Encadrement des loyers : zones concernées, plafonds (Paris, Lille, Lyon,
  Villeurbanne, Bordeaux, Montpellier, Plaine Commune, Est Ensemble, etc.).
- DPE : interdiction location passoires thermiques (G en 2025, F en 2028,
  E en 2034), exceptions, contentieux.
- Décret de décence : évolutions.
- IRL (Indice de Référence des Loyers) : publication INSEE trimestrielle.
- Bail mobilité, bail meublé, bail vide : évolutions législatives.

### Location courte durée et meublé tourisme
- Loi Le Meur (Loi n° 2024-1039 du 19 novembre 2024) : suivi des décrets
  d'application, modifications, contentieux, impacts terrain.
- Plafonds 120 jours résidence principale, déclarations en mairie, numéro
  d'enregistrement à 13 chiffres.
- Classement meublé de tourisme : étoiles, critères, organismes accrédités.
- TVA para-hôtelière (régime, seuils, conditions des 3+1 services hôteliers).
- DGE / DGCCRF actualités.
- ANCT (Agence nationale de la cohésion des territoires) sur le logement.
- Spécificités locales : Paris, Annecy, communes touristiques classées,
  Saint-Paul / Saint-Gilles-les-Bains (Réunion).

### Marchand de biens
- Régime BIC marchand de biens : évolutions doctrinales DGFiP.
- TVA sur marge (CGI art. 268) : conditions d'application, jurisprudence
  récente CJUE et Conseil d'État.
- Engagement de revente 5 ans (CGI art. 1115) et exonération droits de mutation.
- Plus-values courtes terme / longues terme en BIC.
- Régime IS pour SAS marchand de biens.
- Décret tertiaire (DEET) pour opérations bureaux/commercial > 1000 m².
- Jurisprudence sur la qualification de marchand de biens occasionnel
  vs professionnel.

### Financement et taux
- Banque de France : https://www.banque-france.fr/
  taux moyens crédits habitat, conditions d'octroi.
- HCSF (Haut Conseil de Stabilité Financière) : https://www.hcsf.gouv.fr/
  règles 35 % taux d'endettement, 25 ans max, flexibilité 20 %, dérogations.
- OAT 10 ans : référentiel taux long terme (variations significatives).
- Observatoire Crédit Logement / CSA : publications mensuelles.
- ACPR : https://acpr.banque-france.fr/ (réglementation bancaire impactant
  l'octroi de crédit).

### Conjoncture et marché
- Notaires de France : https://www.notaires.fr/
  notes de conjoncture, prix médians, volumes de transactions.
- INSEE indices : IRL, ICC (Coût de la Construction), ILC (Loyers Commerciaux),
  ILAT (Loyers Activités Tertiaires).
- DVF (Demandes de Valeurs Foncières) : actualisations data.gouv.fr.
- FNAIM, Century 21, Laforêt, Orpi : baromètres marché.
- Le Particulier, Les Echos Patrimoine, Capital.fr (vulgarisation).

### Outre-mer (Réunion, Guadeloupe — priorité haute)
- Préfecture de La Réunion : actualités logement, urbanisme, classement
  meublés de tourisme.
- Préfecture de Guadeloupe : idem.
- IEDOM (Institut d'Émission des Départements d'Outre-mer) :
  https://www.iedom.fr/
- Spécificités fiscales : Pinel outre-mer, Girardin immobilier, LMNP DOM,
  défiscalisation outre-mer.
- Loi Le Meur appliquée aux DOM, classement Saint-Paul / Saint-Gilles.
- Cahiers de l'IEDOM (économie locale, marché immobilier).

### Copropriété et urbanisme
- ARC (Association Responsables Copropriétés) : https://arc-copro.fr/
- Loi ELAN, loi 3DS, loi Climat & Résilience : suivi des évolutions.
- PLU, PLUi : modifications notables des communes suivies (Melun,
  Fontainebleau, Avon, Romilly-sur-Seine, Gigean, Saint-Paul Réunion).
- Décret tertiaire DEET (obligations -40 % 2030, -50 % 2040, -60 % 2050).

### Jurisprudence
- Cour de cassation 3e chambre civile (immobilier) :
  https://www.courdecassation.fr/
- Conseil d'État (urbanisme, fiscalité immobilière) :
  https://www.conseil-etat.fr/
- Cours administratives d'appel pour décisions locales.

## Filtres qualité

- Fraîcheur et nouveauté (règle unique, remplace tout critère d'âge strict) :
  - Item publié < 36h ET absent de docs/index.md → actualité du jour.
  - Item publié dans les 10 derniers jours ET absent de docs/index.md →
    signalé avec la mention "[rattrapage]".
  - Item déjà présent dans docs/index.md → repris UNIQUEMENT si une
    évolution factuelle vérifiable intervient (traiter en "Suivi des
    sujets en cours" avec le seul élément nouveau).
  - La date de publication seule n'exclut JAMAIS un texte officiel du
    périmètre jamais signalé.
- Privilégier sources officielles (.gouv.fr, organismes publics) à la presse
  généraliste.
- Ignorer systématiquement :
  - Articles sponsorisés et publi-rédactionnels.
  - Posts LinkedIn d'influenceurs immobilier sans source primaire.
  - Recyclages d'articles datant de plusieurs semaines.
  - Promotions de programmes neufs et offres commerciales.
  - Articles vagues sur "le marché immobilier" sans données chiffrées.
- Une information sans source vérifiable n'est pas incluse, même si plausible.

## Format de sortie

Le fichier `docs/output/<YYYY-MM-DD>_immo.md` doit contenir, dans cet ordre :

\`\`\`markdown
# Veille Immobilier — <YYYY-MM-DD>

## Résumé exécutif
- (3 bullets maximum, les éléments les plus structurants)

## Lois, décrets, instructions DGFiP publiés
(Sources primaires : Légifrance, JO, BOFiP. Si rien : "Aucune publication
notable sur les dernières 24h".)

## Évolutions fiscales
(LMNP/LMP, plus-values, marchand de biens, TVA immobilière, SCI IS/IR,
dispositifs de défiscalisation.)

## Location longue durée
(Encadrement loyers, DPE, baux, IRL, décence.)

## Location courte durée et meublé tourisme
(Loi Le Meur et décrets, plafonds, classement, TVA para-hôtelière, mesures
locales.)

## Marchand de biens
(TVA marge, engagement 5 ans, BIC, jurisprudence spécifique.)

## Financement et taux
(Banque de France, HCSF, OAT 10 ans, taux moyens du marché.)

## Conjoncture et marché
(Notaires, INSEE, DVF, baromètres pro.)

## Outre-mer (Réunion, Guadeloupe)
(Spécificités locales, fiscalité ultramarine, Loi Le Meur DOM.)

## Jurisprudence notable
(Cour de cassation)

## Section Audit (obligatoire, même si vide)
En fin de rapport, liste :
- les digests JORF lus (dates), les dates manquantes ou vides, et le
  nombre de textes filtrés retenus/écartés ;
- les sources officielles consultées avec statut d'accès (digest DILA /
  recherche indexée / lue directement / échec réseau) et la date du
  dernier item vu sur chacune ;
- les requêtes web effectuées ;
- les échecs réseau (domaine + type : 403…), UNE seule
  ligne par domaine ;
- l'usage Pappers (appels effectués ou raison de non-usage) ;
- les items écartés avec la raison en une ligne.

## Niveau de confiance global : <faible|moyen|élevé>
Justifier par point. Un texte confirmé via digest DILA vaut vérification
en source primaire. Ne PAS dégrader la confiance au seul motif que
legifrance.gouv.fr ou un autre domaine de la liste interdite n'est pas
fetchable : c'est l'état permanent connu de l'environnement. Dégrader la
confiance si : digest JORF indisponible sur la fenêtre, affirmation
reposant sur une source unique non recoupée, ou vérification primaire
attendue impossible (ex. digest fiscal indisponible, décision de justice non lue).
