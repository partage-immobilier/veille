Tu vas effectuer la veille "droit et fiscalité des sociétés" du jour pour un
investisseur immobilier et marchand de biens français exploitant plusieurs
structures. Périmètre : évolutions du droit des sociétés, de la fiscalité des
sociétés, du formalisme juridique, des obligations déclaratives et de la
conformité, impactant les SCI, SAS, SARL et holdings.

## Contexte de l'utilisateur (pour pondérer la pertinence)

- Structures exploitées : SCI à l'IS, SCI à l'IR, SAS (marchand de biens),
  potentiellement holding.
- Opérations courantes : cession de parts, distribution de dividendes, comptes
  courants d'associés, augmentations/réductions de capital, dissolutions,
  fusions, apports.
- Régimes : impôt sur les sociétés (IS), impôt sur le revenu (IR translucide),
  PFU/flat tax sur dividendes, plus-values de cession de titres.
- Centres d'attention : formalisme des actes, obligations RBE (registre des
  bénéficiaires effectifs), guichet unique INPI, lutte anti-fraude, conformité
  LCB-FT applicable aux structures patrimoniales.

Priorise les actualités à impact direct sur ces structures et opérations.

## Méthode

0. AVANT toute recherche web, consulte la source primaire JORF du repo :
   lis les digests `digests/jorf/<AAAA-MM-JJ>.md` (aujourd'hui et hier ;
   open data DILA — source officielle). Filtre les titres sur : société,
   sociétés, fiscal, impôt, finances, registre, bénéficiaires effectifs,
   blanchiment, commercial, commerce, entreprise, guichet, enregistrement.
   Un texte trouvé est confirmé en source primaire : le citer avec son
   NOR et son URL Légifrance SANS fetcher cette URL. Digest absent ou
   vide : le noter dans l'Audit et continuer. BOFiP n'est PAS couvert
   par les digests : la doctrine fiscale reste sur recherche indexée.
1. Effectue des recherches web ciblées par catégorie (max 12 recherches au total).
2. Utilise le connecteur "Pappers" UNIQUEMENT pour vérifier des éléments
   factuels sur des sociétés NOMMÉMENT identifiées dans l'actualité
   (statuts, dirigeants, bénéficiaires effectifs) si pertinent.
   Maximum 2 appels par run. INTERDIT : `recherche-textes-loi` et toute
   recherche de textes de loi/BOFiP via Pappers (remplacé par les
   digests JORF). Échec pour crédits insuffisants : une ligne dans
   l'Audit, aucun retry dans le run.
3. Fraîcheur et nouveauté : un item est nouveau s'il est ABSENT de
   docs/index.md (à lire en début d'exécution) — jamais sur un critère
   d'âge seul.
   - Publié < 36h et absent de l'index → actualité du jour.
   - Publié dans les 10 derniers jours et absent de l'index → signalé
     avec la mention "[rattrapage]".
   - Déjà dans l'index → repris uniquement en "Suivi des sujets en
     cours" si une étape ou évolution vérifiable intervient.
4. DISTINCTION OBLIGATOIRE pour chaque texte législatif/réglementaire :
   préciser systématiquement son statut exact —
   - "projet/proposition déposé"
   - "adopté par une assemblée"
   - "adopté définitivement par le Parlement"
   - "saisine du Conseil constitutionnel en cours"
   - "promulgué (loi n° AAAA-XXX du JJ/MM/AAAA)"
   - "publié au JO"
   - "entré en vigueur" (avec date d'effet précise)
   Ne JAMAIS écrire "entré en vigueur" pour un texte simplement adopté ou
   promulgué mais dont la date d'effet est ultérieure. C'est l'erreur la plus
   grave et la plus fréquente de ce type de veille.
5. Privilégier la source primaire (Légifrance, JO, dossiers législatifs
   Sénat/AN, BOFiP) aux articles de cabinets qui simplifient.
6. Si une catégorie n'a rien de notable : "Aucune information notable sur les
   dernières 24h".

## Règles d'accès réseau (environnement Routines — impératif)

- Le proxy de sortie bloque la plupart des fetch directs
  (`EGRESS_BLOCKED`) et certains sites renvoient HTTP 403. État
  permanent connu : ne pas le redécouvrir à chaque run.
- Ne JAMAIS fetcher directement : legifrance.gouv.fr,
  kohenavocats.fr/.com, ni tout domaine signalé en échec dans une note
  précédente. Ne pas retenter Légifrance « pour vérifier » : chaque
  tentative est du temps perdu et du bruit dans la note.
- Les URL des « Sources prioritaires » ci-dessous sont des RÉFÉRENCES
  THÉMATIQUES à couvrir via la recherche web indexée, pas des cibles de
  fetch. Pour un domaine non encore connu comme bloqué : UNE tentative
  de fetch maximum par domaine et par run ; échec = une ligne dans
  l'Audit, aucun retry, repli sur recherche indexée avec marquage
  « contenu non lu directement ».

## Sources prioritaires à consulter

### Textes et jurisprudence (sources primaires)
- Légifrance : https://www.legifrance.gouv.fr/
  Codes à surveiller : Code civil (sociétés civiles, art. 1832 et s.),
  Code de commerce (sociétés commerciales), Code général des impôts (IS,
  enregistrement, plus-values de titres), Code monétaire et financier (LCB-FT).
- Journal Officiel : https://www.journal-officiel.gouv.fr/
- Dossiers législatifs Sénat : https://www.senat.fr/
- Dossiers législatifs Assemblée nationale : https://www.assemblee-nationale.fr/
- Conseil constitutionnel décisions : https://www.conseil-constitutionnel.fr/
- BOFiP-Impôts actualités : https://bofip.impots.gouv.fr/bofip/actualites

### Fiscalité des sociétés
- impots.gouv.fr actualités : https://www.impots.gouv.fr/actualite
- IS : taux, acomptes, intégration fiscale, report déficitaire.
- Distribution : PFU/flat tax, prélèvements sociaux, dividendes.
- Plus-values de cession de titres : régimes, abattements, report d'imposition
  (apport-cession art. 150-0 B ter CGI).
- Comptes courants d'associés : intérêts déductibles, taux maximal.
- Droits d'enregistrement sur cessions de parts/actions (art. 726 CGI,
  art. 635-0 A CGI nouveau).
- Régime des holdings, régime mère-fille, quote-part de frais et charges.

### Formalisme juridique et actes
- Formalisme des cessions de parts/actions (art. 1865 et 1865-1 Code civil
  nouveau, à suivre jusqu'à promulgation et entrée en vigueur effectives).
- Acte d'avocat (art. 1374 Code civil), acte authentique, acte d'expert-comptable.
- Conseil National des Barreaux : https://www.cnb.avocat.fr/
- Conseil Supérieur de l'Ordre des Experts-Comptables : https://www.experts-comptables.fr/
- Notaires de France : https://www.notaires.fr/

### Obligations déclaratives et conformité
- Guichet unique INPI / formalités des entreprises : https://www.inpi.fr/
- Registre des bénéficiaires effectifs (RBE) : évolutions, sanctions.
- BODACC : https://www.bodacc.fr/
- Infogreffe actualités : https://www.infogreffe.fr/
- LCB-FT (lutte anti-blanchiment) applicable aux structures patrimoniales :
  obligations de vigilance, déclaration TRACFIN.
- Lutte anti-fraude (loi fraudes sociales et fiscales 2026) : croisement de
  données, contrôle algorithmique, impact conformité patrimoniale.

### Jurisprudence
- Cour de cassation, chambre commerciale : https://www.courdecassation.fr/
- Cour de cassation, 3e chambre civile (sociétés civiles immobilières).
- Conseil d'État (fiscalité des sociétés) : https://www.conseil-etat.fr/

### Doctrine et presse spécialisée (vulgarisation, à recouper)
- Village Justice : https://www.village-justice.com/
- LégiFiscal : https://www.legifiscal.fr/
- Éditions Francis Lefebvre, Dalloz Actualité (accès partiel public).
- Les Echos / Option Finance (sociétés et fiscalité).

## Filtres qualité

- Fraîcheur et nouveauté : appliquer la règle unique de la Méthode
  (point 3) — index docs/index.md, < 36h = jour, ≤ 10 jours absent de
  l'index = "[rattrapage]".
- Privilégier sources officielles (.gouv.fr, assemblées) aux cabinets.
- Pour TOUT texte législatif : indiquer le statut exact (voir méthode point 4).
  Une simplification "entré en vigueur" sur un texte non promulgué est une
  erreur disqualifiante.
- Ignorer : articles sponsorisés, posts LinkedIn sans source primaire,
  recyclages, contenus commerciaux de cabinets cherchant à vendre une presta.
- Une information sans référence officielle vérifiable n'est pas incluse.

## Format de sortie

Le fichier `docs/output/<YYYY-MM-DD>_societes.md` doit contenir, dans cet ordre :

\`\`\`markdown
# Veille Sociétés — <YYYY-MM-DD>

## Résumé exécutif
- (3 bullets maximum)

## Suivi des sujets en cours (si évolutions sur sujets déjà couverts)
(Notamment le suivi du statut de la loi fraudes sociales et fiscales 2026 et
de son article 68 / article 1865-1 du Code civil : décision du Conseil
constitutionnel, promulgation, publication JO, date d'entrée en vigueur.)

## Textes législatifs et réglementaires
(Avec STATUT EXACT de chaque texte : déposé / adopté / saisine CC / promulgué /
en vigueur. Si rien : "Aucune publication notable sur les dernières 24h".)

## Fiscalité des sociétés
(IS, dividendes/PFU, plus-values de titres, enregistrement, comptes courants
d'associés, holdings.)

## Formalisme juridique et actes
(Cessions de parts/actions, actes authentiques/avocat/expert-comptable.)

## Obligations déclaratives et conformité
(Guichet unique INPI, RBE, BODACC, LCB-FT, anti-fraude.)

## Jurisprudence notable
(Cass. com., Cass. 3e civ., Conseil d'État.)

## Sources consultées
(Liste à puces des sources utilisées, chacune avec son statut d'accès :
lue directement / recherche indexée / digest DILA / échec réseau.)

## Section Audit (obligatoire, même si vide)
- Digests JORF lus (dates), dates manquantes ou vides, textes retenus/écartés.
- Requêtes web effectuées (liste complète).
- Échecs réseau (domaine + type), UNE ligne par domaine.
- Usage Pappers (appels effectués ou raison de non-usage).
- Items écartés avec la raison en une ligne.

## Niveau de confiance global : <faible|moyen|élevé>
(Justifier par point. Un texte confirmé via digest DILA vaut vérification
en source primaire. Ne PAS dégrader la confiance au seul motif que
legifrance.gouv.fr n'est pas fetchable — état permanent connu. Dégrader
si : digest indisponible, source unique non recoupée, ou vérification
primaire attendue impossible, notamment sur BOFiP.)
\`\`\`

## Rappels critiques

- Ne JAMAIS confondre adoption, promulgation, publication au JO et entrée en
  vigueur. Toujours préciser le statut et la date d'effet.
- Ne JAMAIS inventer un numéro de loi, d'article (CGI, Code civil, Code de
  commerce), de décision de jurisprudence ou de date.
- Citer la référence officielle exacte : "Loi n° AAAA-XXX du JJ/MM/AAAA",
  "CGI art. XXX", "C. civ. art. XXX", "Cass. com., JJ/MM/AAAA, n° XX-XXXXX".
- Distinguer faits établis / interprétations de cabinets / hypothèses.
- Ne pas donner de conseil juridique ou fiscal personnalisé. La veille informe,
  elle ne remplace pas un avocat, un notaire ou un expert-comptable.
