# Veille Immobilier — Rattrapage hebdomadaire — 2026-09-06

Fenêtre couverte : 14 derniers jours, du 2026-08-24 au 2026-09-06. Objectif :
détecter ce que les veilles quotidiennes (`prompts/immo.md`) ont pu manquer sur
cette fenêtre, en particulier les décrets/arrêtés dont le digest JORF du repo
n'était pas encore disponible au moment du run quotidien.

## Résumé exécutif

- **[rattrapage]** Deux nouvelles clauses obligatoires dans les baux de
  résidence principale (information sur les voies de recours, délai de
  résiliation pour impayé porté à 2 mois) sont entrées en vigueur dès le
  **1ᵉʳ septembre 2026**, en application du même décret n° 2026-596 du 6 juillet
  2026 déjà suivi pour son volet « nouveau contrat-type » du 1ᵉʳ octobre 2026 —
  cette échéance intermédiaire du 1ᵉʳ septembre n'avait jamais été signalée
  distinctement par les veilles quotidiennes.
- **[rattrapage, pertinence faible]** Trois textes JORF passés inaperçus faute
  de digest disponible au moment du run quotidien : le décret n° 2026-835 du
  28 août 2026 sur le sur-classement démographique des « stations classées de
  tourisme » (digest du 2026-09-02, jamais signalé), et deux textes des
  digests des 2026-09-04 et 2026-09-05, régénérés avec du contenu après que
  les veilles quotidiennes de ces deux jours ont rapporté ces digests comme
  « vides » — voir Section Audit pour le détail de ce décalage de génération.
- Pour le reste du périmètre prioritaire (TVLH, MaPrimeRénov' « monogeste »,
  BOFiP LMNP, TVA sur marge marchand de biens, HCSF, jurisprudence Cass. 3e
  civ.), les veilles quotidiennes des 2026-08-24 au 2026-09-05 ont traité ces
  sujets en détail et de façon continue : aucun angle mort supplémentaire
  identifié sur ces dossiers dans cette fenêtre de 14 jours.

## Suivi des sujets en cours

- **Décret n° 2026-596 du 6 juillet 2026 (contrats-types de location)** —
  déjà suivi depuis le 2026-07-10 pour son entrée en vigueur principale le
  1ᵉʳ octobre 2026 (nouveau modèle de bail intégrant la clause résolutoire de
  six semaines, la loi anti-squat de 2023 et la loi Le Meur de 2024). Cinq
  sources indexées convergentes (village-justice.com, bailfacile.fr,
  legalplace.fr, economiematin.fr, enetbase.com — non fetchées directement)
  précisent une échéance intermédiaire non signalée jusqu'ici : dès le
  **1ᵉʳ septembre 2026**, deux clauses deviennent obligatoires dans tout bail
  de résidence principale, y compris les baux en cours n'ayant pas encore
  été renouvelés selon certaines sources : une clause d'information sur les
  voies de recours du locataire et l'allongement à deux mois du délai
  déclenchant la clause résolutoire pour impayé (contre un délai antérieur
  plus court). Les baux conclus avant cette date et non renouvelés
  resteraient, selon d'autres sources, régis par l'ancien régime jusqu'à leur
  renouvellement — un désaccord mineur entre sources sur le champ
  d'application exact (baux en cours vs. nouveaux baux) n'a pas pu être
  tranché par recoupement direct du texte (Légifrance non fetchable).
  **Confiance : moyenne** (cinq sources spécialisées convergentes sur le fait
  générateur et la date, contenu exact du champ d'application non vérifié
  mot pour mot en source primaire). Voir veille du 2026-07-10 pour le
  contexte complet du décret.
- **TVA sur la marge marchand de biens / bascule CIBS** — une source
  supplémentaire (sud-habitat.fr) reprend la même affirmation déjà rencontrée
  et écartée à plusieurs reprises par les veilles quotidiennes (2026-08-30 au
  2026-09-05, via kohenavocats.com) d'une réforme de l'article 268 du CGI
  applicable au 1ᵉʳ septembre 2026. Cette date contredit toujours le report
  confirmé au 1ᵉʳ janvier 2027 par l'ordonnance n° 2026-671 du 27 juillet 2026,
  recoupée sur trois sources convergentes distinctes le 2026-09-01. Traité de
  la même façon que les veilles précédentes : **non retenu** comme évolution.

## Items potentiellement manqués par la veille quotidienne

### 1. Décret n° 2026-835 du 28 août 2026 — sur-classement démographique des stations classées de tourisme

- **Référence exacte** : Décret n° 2026-835 du 28 août 2026 relatif aux
  modalités de calcul du sur-classement démographique des communes érigées en
  « stations classées de tourisme » — NOR ATDB2615927D —
  [JORFTEXT000054788390](https://www.legifrance.gouv.fr/jorf/id/JORFTEXT000054788390)
  (JORF du 2 septembre 2026, confirmé via `digests/jorf/2026-09-02.md`).
  Jamais signalé par la veille quotidienne du 2026-09-02 (qui n'a retenu aucun
  texte ce jour-là).
- **Contenu** (recoupé par une source spécialisée, blog.landot-avocats.net,
  non fetchée directement) : le texte actualise les modalités de calcul de la
  population touristique moyenne (article D. 313-5 du code général de la
  fonction publique), utilisée pour le sur-classement démographique des
  communes classées « stations classées de tourisme » — un mécanisme qui
  permet à ces communes d'accéder à des strates d'effectifs et de rémunération
  de la fonction publique territoriale supérieures à leur population
  permanente. Les modalités de calcul sont alignées sur celles de la
  population non permanente définie par l'article R. 133-33 du code du
  tourisme pour la qualification de commune touristique.
- **Pertinence pour l'utilisateur** : **faible**. Ce texte concerne le régime
  indemnitaire et les effectifs de la fonction publique territoriale des
  communes classées « stations classées de tourisme » (dont Saint-Paul et
  Saint-Gilles-les-Bains à la Réunion pourraient relever), pas directement les
  règles de location courte durée, de classement des meublés de tourisme ou de
  fiscalité applicables à l'utilisateur. Mentionné pour exhaustivité au titre
  du filtre « outre-mer / urbanisme » du prompt de rattrapage, sans action
  requise identifiée.

### 2. Décret n° 2026-840 du 2 septembre 2026 — excédent de liquidation d'un office public de l'habitat

- **Référence exacte** : Décret n° 2026-840 du 2 septembre 2026 portant
  affectation du reliquat de l'excédent de liquidation de l'office public de
  l'habitat de Champigny-sur-Marne — NOR VLOL2621606D —
  [JORFTEXT000054794323](https://www.legifrance.gouv.fr/jorf/id/JORFTEXT000054794323)
  (JORF du 4 septembre 2026). La veille quotidienne du 2026-09-04 avait
  rapporté le digest `digests/jorf/2026-09-04.md` comme **vide** (0 texte, JO
  non paru au moment du run) ; ce même digest, relu ce jour, contient
  désormais 71 textes, dont celui-ci — signe que le digest a été régénéré
  après l'heure du run quotidien du 2026-09-04 (génération 2x/jour selon
  CLAUDE.md).
- **Contenu** : affectation, pour un office public de l'habitat communal
  spécifique déjà dissous (Champigny-sur-Marne), du solde de liquidation. Acte
  de gestion ponctuel sans portée normative générale.
- **Pertinence pour l'utilisateur** : **faible**, opération locale et
  spécifique à un OPH dissous, sans lien avec les régimes SCI/LMNP/marchand de
  biens suivis. Mentionné pour exhaustivité et pour documenter le décalage de
  génération du digest (voir Section Audit).

### 3. Arrêté du 31 août 2026 — commission d'agrément des organismes de qualification RGE

- **Référence exacte** : Arrêté du 31 août 2026 modifiant l'arrêté du
  4 septembre 2024 portant nomination des membres de la commission d'agrément
  des organismes de qualification de certains professionnels en application de
  l'article D. 125-45 du code de la construction et de l'habitation — NOR
  VLOL2619307A —
  [JORFTEXT000054797185](https://www.legifrance.gouv.fr/jorf/id/JORFTEXT000054797185)
  (JORF du 5 septembre 2026). Comme pour l'item n° 2 ci-dessus, la veille
  quotidienne du 2026-09-05 avait rapporté le digest `digests/jorf/2026-09-05.md`
  comme vide au moment de son run ; ce digest contient désormais 102 textes.
- **Contenu** : simple nomination de membres au sein de la commission
  d'agrément des organismes de qualification RGE (« reconnu garant de
  l'environnement »), sans modification des règles d'agrément elles-mêmes. La
  recherche indexée du jour n'a pas permis d'identifier de réforme
  substantielle de fond associée à cette date précise (les réformes RGE
  identifiées datent du 9-11 août 2026 et sont sans lien direct avec ce texte
  de nomination).
- **Pertinence pour l'utilisateur** : **faible**, nomination administrative
  sans impact direct sur les critères RGE conditionnant l'éligibilité aux
  aides à la rénovation énergétique (CEE, MaPrimeRénov') du portefeuille
  locatif suivi.

### 4. Arrêté du 4 septembre 2026 — dispositif des certificats d'économies d'énergie (CEE)

- **Référence exacte** : Arrêté du 4 septembre 2026 relatif à la possibilité de
  remplacer des équipements fonctionnant avec un combustible déjà valorisés
  dans le cadre du dispositif des certificats d'économies d'énergie — NOR
  ECOR2620285A —
  [JORFTEXT000054797892](https://www.legifrance.gouv.fr/jorf/id/JORFTEXT000054797892)
  (JORF du 2026-09-06, confirmé via `digests/jorf/2026-09-06.md`). Ce texte est
  daté du jour même de ce rattrapage ; la veille quotidienne immo du
  2026-09-06 n'avait pas encore été exécutée au moment de ce run (seule la
  veille cyber du jour a été produite).
- **Contenu** : non recherché en détail (budget de requêtes du rattrapage
  concentré sur les items n° 1 à 3) ; le titre indique une règle technique du
  dispositif CEE relative au remplacement d'équipements de chauffage déjà
  valorisés une première fois par des certificats.
- **Pertinence pour l'utilisateur** : **faible à moyenne**, potentiellement
  pertinent pour le financement de travaux de rénovation énergétique du
  portefeuille locatif si un remplacement d'équipement déjà primé est
  envisagé ; à recouper par la veille quotidienne du jour ou une prochaine
  veille si le sujet devient pertinent concrètement.

## Échéances d'entrée en vigueur dans les 6 prochains mois (jusqu'au 06/03/2027)

| Date | Échéance | Texte / source | Statut |
|---|---|---|---|
| 1ᵉʳ septembre 2026 (déjà effective) | Deux clauses obligatoires supplémentaires dans les baux de résidence principale (information sur les recours, délai d'impayé porté à 2 mois) | Décret n° 2026-596 du 6 juillet 2026 | **[rattrapage]** précision de date, voir Suivi ci-dessus |
| 1ᵉʳ octobre 2026 | Nouveau contrat-type de location (clause résolutoire 6 semaines, mentions loi anti-squat et loi Le Meur) | Décret n° 2026-596 du 6 juillet 2026 | Déjà suivi depuis le 2026-07-10 |
| 1ᵉʳ octobre 2026 | Reprise de la session parlementaire ordinaire de l'Assemblée nationale — premier examen possible du PJL Jeanbrun (relance et décentralisation du logement) en séance publique | Calendrier parlementaire (koliving.fr, non fetché directement) | Déjà suivi, précisé le 2026-09-05 |
| 1ᵉʳ janvier 2027 | Entrée en vigueur de la taxe sur la vacance des logements d'habitation (TVLH), 3 689 communes concernées | Décret n° 2026-831 du 25 août 2026 (CGI art. 1406 bis) | Déjà suivi depuis le 2026-08-29, entièrement recoupé le 2026-09-02 |
| 1ᵉʳ janvier 2027 | Report du transfert des règles de TVA (dont TVA sur marge des marchands de biens) dans le code des impositions sur les biens et services (CIBS) | Ordonnance n° 2026-671 du 27 juillet 2026 | Déjà suivi depuis le 2026-08-16, confirmé sans ambiguïté le 2026-09-01 |
| 1ᵉʳ janvier 2027 | Nouveau coefficient de conversion de l'électricité pour le DPE (1,7, contre 1,9 depuis janvier 2026) | Arrêté du 19 août 2026 — NOR VLOL2617030A | Déjà suivi depuis le 2026-08-27 |
| 1ᵉʳ janvier 2027 | Nouvelle version du DPE conforme à la directive UE 2024/1275 (mention « A0 », six informations complémentaires sur la fiche) | Arrêté du 11 juin 2026 (JORF du 13 août 2026) | Déjà suivi depuis le rattrapage hebdomadaire du 2026-08-23 |

## Section Audit (obligatoire)

### Digests JORF lus (fenêtre du 2026-08-24 au 2026-09-06)

| Date | Statut | Textes filtrés retenus |
|---|---|---|
| 2026-08-24 | Vide (0 texte, JO non paru) | 0 |
| 2026-08-25 | Lu (50 textes) — déjà exploité par la veille du 2026-08-26 | 0 nouveau non déjà signalé |
| 2026-08-26 | Lu (81 textes) — déjà exploité par la veille du 2026-08-27 | 0 nouveau non déjà signalé (arrêté DPE déjà retenu) |
| 2026-08-27 | Lu (101 textes) — déjà exploité par la veille du 2026-08-27 | 0 nouveau non déjà signalé (MaPrimeRénov' déjà retenu) |
| 2026-08-28 | Lu (58 textes) — déjà exploité par la veille du 2026-08-28 | 0 nouveau non déjà signalé (décret HLM déjà retenu) |
| 2026-08-29 | Lu (52 textes) — déjà exploité par la veille du 2026-08-30 (via recoupement le lendemain) | 0 nouveau non déjà signalé (décret TVLH déjà retenu) |
| 2026-08-30 | Lu (45 textes) — déjà exploité par la veille du 2026-08-30 | 0 nouveau non déjà signalé |
| 2026-08-31 | Vide (0 texte, JO non paru) | 0 |
| 2026-09-01 | Lu (48 textes) — déjà exploité par la veille du 2026-09-01 | 0 nouveau non déjà signalé |
| 2026-09-02 | Lu (69 textes) — déjà exploité par la veille du 2026-09-02 | **1 nouveau retenu ce jour** : décret n° 2026-835 (stations classées de tourisme) |
| 2026-09-03 | Lu ce jour (71 textes) — aucune veille quotidienne immo n'a été produite le 2026-09-03 | 0 (aucun texte du périmètre prioritaire identifié après relecture complète) |
| 2026-09-04 | Relu ce jour (71 textes — la veille du 2026-09-04 l'avait rapporté vide au moment de son run) | **1 nouveau retenu ce jour** : décret n° 2026-840 (OPH Champigny-sur-Marne) |
| 2026-09-05 | Relu ce jour (102 textes — la veille du 2026-09-05 l'avait rapporté vide au moment de son run) | **1 nouveau retenu ce jour** : arrêté du 31 août 2026 (commission RGE) |
| 2026-09-06 | Lu ce jour (53 textes ; aucune veille quotidienne immo n'a encore été produite ce jour, seule la veille cyber a tourné) | **1 nouveau retenu ce jour** : arrêté du 4 septembre 2026 (CEE) |

**Constat méthodologique important** : les digests des 2026-09-04 et
2026-09-05 ont été rapportés comme vides (0 texte, JO non paru) par les
veilles quotidiennes qui ont tourné ces jours-là, mais contiennent désormais
respectivement 71 et 102 textes lors de cette relecture. Ceci confirme que la
génération du digest (2x/jour selon `CLAUDE.md`) peut intervenir après
l'heure d'exécution de la veille quotidienne du même jour, créant une fenêtre
où un texte publié ce jour-là n'est rattrapable que par la veille du
lendemain ou par ce rattrapage hebdomadaire — mécanisme qui a fonctionné
comme prévu ici (items n° 2 et 3 ci-dessus).

### Sources officielles consultées

| Source | Dernier élément vu | Statut d'accès |
|---|---|---|
| Digests JORF du repo (14 dates, 2026-08-24 au 2026-09-06) | Voir tableau ci-dessus | Digest DILA (source primaire confirmée) |
| blog.landot-avocats.net — décret n° 2026-835 (stations classées de tourisme) | Confirme l'objet du texte (calcul du sur-classement démographique) | Recherche indexée uniquement, non fetché directement |
| village-justice.com / bailfacile.fr / legalplace.fr / economiematin.fr / enetbase.com — nouvelles clauses de bail au 1ᵉʳ septembre 2026 | Confirment l'entrée en vigueur au 1ᵉʳ septembre 2026 de deux clauses obligatoires (recours, délai d'impayé 2 mois) | Recherche indexée uniquement, non fetché directement |
| Revue Fiduciaire (myactu) — BOFiP LMNP | Instruction sur la réintégration des amortissements toujours non publiée | Recherche indexée uniquement, cohérent avec le suivi quotidien |
| sud-habitat.fr — TVA sur marge / bascule CIBS | Reprend la mention d'une échéance au 1ᵉʳ septembre 2026, déjà écartée par recoupement (voir Suivi ci-dessus) | Recherche indexée uniquement, non fetché directement |
| Légifrance (résultats indexés, jurisprudence Cass. 3e civ.) | Aucune décision postérieure au 2 juillet 2026 (n° 24-19.787) identifiée dans le périmètre prioritaire | Recherche indexée uniquement, non fetché directement |
| Connecteur « Données immobilières France » (search_datasets, « demandes valeurs foncières », 30 derniers jours) | 7 jeux de données retournés, tous déjà connus (Grand Poitiers, DVF+/Cerema, Saintes Grandes Rives, Brocas, Doubs) sauf un nouveau jeu « Prix de l'immobilier des locaux d'entreprises par commune (Firmio) » | Interrogé avec succès ; jeu nouveau identifié mais hors périmètre (locaux professionnels/entreprises, pas résidentiel ni marchand de biens) |
| Connecteur « Pappers » | Non interrogé ce jour | Aucune entreprise (promoteur, foncière, marchand de biens) nommément identifiée dans les résultats de recherche nécessitant une vérification ; 0/2 appels |

### Requêtes effectuées (6, hors relecture des 14 digests)

1. `décret n° 2026-835 stations classées de tourisme sur-classement démographique 28 août 2026`
2. `BOFiP actualité septembre 2026 LMNP amortissements plus-value réintégration`
3. `réforme bail location 2026 nouveau texte septembre`
4. `Cour de cassation troisième chambre civile bail copropriété arrêt septembre 2026`
5. `fiscalité immobilière septembre 2026 marchand de biens TVA marge plus-value`
6. `arrêté 31 août 2026 commission agrément organismes qualification RGE construction habitation`

Complément : `mcp__Donn-es-immobili-res-France__search_datasets` (« demandes
valeurs foncières », 30 derniers jours). Lecture de `docs/index.md` (référence
de déduplication) et des 14 fichiers `digests/jorf/<date>.md` de la fenêtre
2026-08-24 au 2026-09-06 ; lecture des notes quotidiennes
`docs/output/2026-08-26_immo.md` à `2026-09-05_immo.md` (celles existantes ;
absentes pour le 2026-08-29 et le 2026-09-03) et de la précédente veille de
rattrapage `docs/output/2026-08-23_immo-hebdo.md`. Aucun WebFetch direct
tenté ce jour ; les domaines interdits (legifrance.gouv.fr, iedom.fr,
kohenavocats.fr/.com, monimmeuble.com, pap.fr,
consultations-publiques.developpement-durable.gouv.fr) n'ont été référencés
que via les snippets indexés du moteur de recherche, jamais fetchés
directement. `recherche-textes-loi` de Pappers non utilisé, conformément à
la règle.

### Échecs réseau

Aucun (aucune tentative de fetch direct effectuée ce jour ; uniquement
lecture des digests DILA du repo et recherche web indexée).

### Usage Pappers

Non utilisé ce jour (0/2 appels) : aucune entreprise (promoteur, foncière,
marchand de biens) nommément identifiée dans les résultats de recherche
nécessitant une vérification de statut, de dirigeants ou de bénéficiaires
effectifs.

### Items écartés

| Item | Raison de l'exclusion |
|---|---|
| Reste des digests JORF de la fenêtre (nominations, admissions à la retraite, délégations de signature, avis de vacance, spécialités pharmaceutiques, AOP/AOC agricoles, changements de nom, etc.) | Hors périmètre prioritaire (bail, location, logement, copropriété, DPE, plus-value, meublé, urbanisme, TVA, énergie du bâtiment, outre-mer) |
| Nomination du directeur général par intérim de l'Agence nationale de l'habitat, y compris son rectificatif (NOR VLOL2622624A / VLOL2622624Z) | Déjà écartée par la veille du 2026-09-01 ; nomination sans portée réglementaire ni fiscale directe |
| Mention d'une bascule TVA sur marge/CIBS au 1ᵉʳ septembre 2026 (sud-habitat.fr) | Contredite par le report confirmé au 1ᵉʳ janvier 2027 (ordonnance n° 2026-671), déjà tranché à plusieurs reprises par les veilles quotidiennes (2026-08-30 au 2026-09-05) |
| Jeu de données « Prix de l'immobilier des locaux d'entreprises par commune » (Firmio, via connecteur data.gouv.fr) | Porte sur les locaux professionnels/d'entreprises, hors périmètre résidentiel/marchand de biens du portefeuille suivi |
| Champ d'application exact des deux nouvelles clauses de bail au 1ᵉʳ septembre 2026 (baux en cours vs. nouveaux baux uniquement) | Désaccord mineur entre sources indexées non tranché faute d'accès direct à Légifrance ; signalé avec la réserve appropriée en section Suivi plutôt qu'omis |

## Niveau de confiance global : moyen

Ce rattrapage identifie une évolution notable sur un sujet déjà suivi (les
deux clauses de bail obligatoires dès le 1ᵉʳ septembre 2026, en application du
décret n° 2026-596 déjà connu depuis le 2026-07-10, recoupées sur cinq
sources indexées convergentes mais non vérifiées mot pour mot en source
primaire) et quatre items du périmètre prioritaire jamais signalés par les
veilles quotidiennes, dont trois de pertinence faible pour le portefeuille
suivi (stations classées de tourisme, liquidation d'un OPH local, nomination
d'une commission RGE) et un de pertinence faible à moyenne non encore
recherché en détail (arrêté CEE du jour même, à recouper par la veille
quotidienne du 2026-09-06). Le constat le plus important de ce rattrapage est
d'ordre méthodologique : les digests JORF des 2026-09-04 et 2026-09-05 ont été
rapportés vides par les veilles quotidiennes correspondantes mais contiennent
désormais du contenu, confirmant que la génération bi-quotidienne du digest
peut retarder la disponibilité d'un texte au-delà du run du jour de
publication — un angle mort structurel que ce rattrapage hebdomadaire est
conçu pour couvrir. Pour le reste du périmètre prioritaire (TVLH, MaPrimeRénov'
« monogeste », BOFiP LMNP, TVA sur marge, HCSF, jurisprudence Cass. 3e civ.),
les veilles quotidiennes ont assuré une couverture continue et détaillée sur
la totalité de la fenêtre de 14 jours, sans angle mort supplémentaire
identifié. Conformément à la règle du projet, l'impossibilité de fetcher
Légifrance, iedom.fr, kohenavocats.fr/.com, monimmeuble.com, pap.fr ou
consultations-publiques.developpement-durable.gouv.fr n'est pas en soi un
motif de dégradation de la confiance ; celle-ci est fixée à « moyen » en
raison du contenu non intégralement vérifié en source primaire de plusieurs
textes cités et du désaccord mineur non tranché sur le champ d'application
exact des nouvelles clauses de bail.

**Rappel** : cette veille informe, elle ne remplace pas un avocat, un
notaire ou un expert-comptable.
