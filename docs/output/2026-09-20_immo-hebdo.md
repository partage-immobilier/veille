# Veille Immobilier — Rattrapage hebdomadaire — 2026-09-20

Fenêtre couverte : 14 derniers jours, du 2026-09-07 au 2026-09-20. Objectif :
détecter ce que les veilles quotidiennes (`prompts/immo.md`) ont pu manquer sur
cette fenêtre, en particulier les décrets/arrêtés dont le digest JORF du repo
n'était pas encore disponible (ou reporté comme vide) au moment du run
quotidien. Fenêtre en partie déjà couverte par le rattrapage précédent
(`docs/output/2026-09-13_immo-hebdo.md`, fenêtre du 2026-08-31 au 2026-09-13) ;
la présente note se concentre donc surtout sur les sept derniers jours
(2026-09-14 au 2026-09-20), tout en revérifiant l'intégralité des 14 digests
conformément à la méthode imposée.

## Résumé exécutif

- Balayage indépendant complet des 14 digests JORF de la fenêtre (2026-09-07
  au 2026-09-20), avec relecture ciblée des dates initialement rapportées
  vides par leur veille quotidienne (2026-09-07, 2026-09-08, 2026-09-14,
  2026-09-20) pour détecter une éventuelle régénération tardive du tarball
  DILA. **Aucun texte réglementaire du périmètre prioritaire réellement
  manqué n'est identifié sur cette fenêtre** : le seul digest régénéré
  après coup (2026-09-08) ne contenait, au-delà du décret n° 2026-842 déjà
  signalé par le rattrapage du 2026-09-13, rien de pertinent ; le digest du
  2026-09-20 (rapporté vide par la veille du jour) a bien été régénéré
  depuis (37 textes) mais l'unique texte du périmètre qu'il contient — un
  arrêté d'attribution individuelle du label « gestion des copropriétés en
  difficulté » — n'a pas de portée normative nouvelle (voir Items écartés).
- **[connecteur, pertinence faible à moyenne]** Deux nouveaux jeux de
  données identifiés via le connecteur « Données immobilières France »,
  publiés/mis à jour dans les 30 derniers jours et jamais signalés
  auparavant : le « Baromètre Pierria » (loyer, prix de vente et rendement
  locatif brut trimestriel des 100 plus grandes villes françaises) et un
  jeu de données « Taux et base minimum de CFE, toutes les communes de
  France » (éditeur privé Emet Expertise), ce dernier pertinent pour
  l'activité de marchand de biens en SAS (assujettie à la CFE).
- Pour le reste du périmètre prioritaire (décret n° 2026-596 sur les
  contrats-types de location, TVLH, BOFiP LMNP, TVA sur marge marchand de
  biens, HCSF, PJL Jeanbrun, jurisprudence Cass. 3e civ., outre-mer), les
  veilles quotidiennes du 2026-09-07 au 2026-09-20 ont assuré une
  couverture continue et aucune évolution factuelle nouvelle et vérifiable
  n'est identifiée par ce rattrapage au-delà de ce qui figure déjà dans ces
  notes et dans le rattrapage du 2026-09-13.

## Items potentiellement manqués par la veille quotidienne

### 1. Baromètre Pierria — loyer, prix de vente et rendement locatif brut des 100 plus grandes villes

- **Référence** : « Baromètre Pierria — loyer, prix de vente et rendement
  locatif brut des 100 plus grandes villes », jeu de données publié sur
  data.gouv.fr, mis à jour dans les 30 derniers jours (identifié via
  `mcp__Donnees-immobilieres-France__search_datasets`, requête « valeurs
  foncières »). Trimestriel, licence CC BY 4.0, 4 ressources. Calculé à
  partir de la Carte des loyers (ANIL) et des DVF géolocalisées.
- **Contenu** : loyer d'annonce au m², prix de vente médian au m² et
  rendement locatif brut, pour les 100 plus grandes villes de France,
  actualisé trimestriellement.
- **Pertinence pour l'utilisateur : moyenne** pour l'analyse comparative
  d'opportunités de nouvelles acquisitions locatives en métropole (complète
  les jeux de données Terralyse déjà signalés le 2026-09-13, sur un
  périmètre plus restreint — 100 villes — mais avec une fréquence de mise à
  jour trimestrielle). **Confiance : faible à moyenne** — données
  recalculées par un éditeur privé (Pierria) à partir de sources publiques
  (ANIL, DVF), méthodologie de calcul non auditée indépendamment ; à
  utiliser comme complément indicatif uniquement.

### 2. Nouveau jeu de données sur la CFE par commune (activité marchand de biens)

- **Référence** : « Taux et base minimum de CFE, toutes les communes de
  France », publié par l'éditeur privé Emet Expertise sur data.gouv.fr, mis
  à jour dans les 30 derniers jours (identifié via la même recherche du
  connecteur « Données immobilières France »).
- **Contenu** : taux et base minimum de cotisation foncière des entreprises
  (CFE) par commune.
- **Pertinence pour l'utilisateur : faible à moyenne**. La CFE concerne les
  structures professionnelles du portefeuille (SAS marchand de biens
  notamment), qui y sont assujetties selon la commune d'implantation ; utile
  pour anticiper la charge fiscale locale lors du choix d'implantation d'une
  nouvelle opération, mais sans lien avec un texte réglementaire nouveau.
  **Confiance : faible** — donnée agrégée par un éditeur privé, non recoupée
  avec la DGFiP ; les taux effectifs applicables restent à vérifier
  commune par commune auprès des services fiscaux le moment venu.

## Échéances d'entrée en vigueur dans les 6 prochains mois (jusqu'au 20/03/2027)

| Date | Échéance | Texte / source | Statut |
|---|---|---|---|
| 30 septembre 2026 | Fin du dispositif transitoire « passeport conformité » (loi Le Meur, meublés de tourisme) | Mesure d'accompagnement déjà connue | Déjà suivi, sans évolution |
| **Avant le 1ᵉʳ octobre 2026** | **Date limite de délibération des communes situées en zone non tendue souhaitant instituer la TVLH pour l'année 2027** (notification requise au plus tard 15 jours après ce délai) | Décret n° 2026-831 du 25 août 2026 (CGI art. 1406 bis) | **Nouveau : échéance précise non détaillée dans le rattrapage du 2026-09-13**, identifiée via recherche indexée ce jour (legifiscal.fr) ; pertinent uniquement pour les biens situés hors des 3 689 communes en zone tendue déjà automatiquement assujetties |
| 1ᵉʳ octobre 2026 | Entrée en vigueur de l'article 1ᵉʳ du décret n° 2026-596 du 6 juillet 2026 (nouveau contrat-type de location, clause résolutoire à six semaines), applicable aux baux conclus ou renouvelés à compter de cette date | Décret n° 2026-596 du 6 juillet 2026 | Date confirmée sans exception par l'ensemble des sources consultées depuis le 2026-09-11 (dont trois articles datés du 2026-09-20 identifiés ce jour) ; aucune contradiction résiduelle |
| 1ᵉʳ octobre 2026 | Reprise de la session parlementaire ordinaire de l'Assemblée nationale — premier examen possible de dispositions complémentaires liées au logement | Calendrier parlementaire | Déjà suivi ; aucune date d'examen spécifique fixée à ce jour |
| Mi-octobre 2026 (date habituelle) | Publication de l'IRL du 3ᵉ trimestre 2026 | INSEE | Déjà suivi ; non encore publié à ce jour |
| 1ᵉʳ janvier 2027 | Entrée en vigueur de la taxe sur la vacance des logements d'habitation (TVLH), 3 689 communes en zone tendue automatiquement concernées (taux 17 %/34 %), zones non tendues sur délibération (voir échéance du 1ᵉʳ octobre 2026 ci-dessus) | Décret n° 2026-831 du 25 août 2026 (CGI art. 1406 bis) | Déjà suivi depuis le 2026-08-29 |
| 1ᵉʳ janvier 2027 | Entrée en vigueur de l'article 2 du décret n° 2026-596 (dispositions du livre VIII du code de la construction et de l'habitation) | Décret n° 2026-596 du 6 juillet 2026 | Déjà suivi |
| 1ᵉʳ janvier 2027 | Report du transfert des règles de TVA (dont TVA sur marge des marchands de biens) dans le code des impositions sur les biens et services (CIBS) | Ordonnance n° 2026-671 du 27 juillet 2026 | Déjà suivi depuis le 2026-08-16, réaffirmé quotidiennement malgré une source unique récurrente non retenue (mention du 1ᵉʳ septembre 2026) |
| 1ᵉʳ janvier 2027 | Nouveau coefficient de conversion de l'électricité pour le DPE (1,7, contre 1,9 depuis janvier 2026) | Arrêté du 19 août 2026 — NOR VLOL2617030A | Déjà suivi depuis le 2026-08-27 |
| 1ᵉʳ janvier 2027 | Nouvelle version du DPE conforme à la directive UE 2024/1275 (mention « A0 ») | Arrêté du 11 juin 2026 (JORF du 13 août 2026) | Déjà suivi depuis le rattrapage du 2026-08-23 |

## Section Audit (obligatoire)

### Digests JORF lus (fenêtre du 2026-09-07 au 2026-09-20)

| Date | Statut lors du run quotidien | Statut lors de la relecture indépendante de ce jour | Textes filtrés retenus par ce rattrapage |
|---|---|---|---|
| 2026-09-07 | Vide (0 texte, JO non paru) | Toujours vide (0 texte) | 0 |
| 2026-09-08 | Rapporté vide par la veille du 2026-09-08 | Régénéré (80 textes) ; décret n° 2026-842 déjà signalé par le rattrapage du 2026-09-13 ; reste du digest (tunnel du Mont-Blanc, délégation de signature énergie/climat) hors périmètre | 0 nouveau |
| 2026-09-09 | Lu (105 textes, arrêté TVA rénovation retenu) | Confirmé (105 textes) | 0 nouveau |
| 2026-09-10 | Lu (110 textes) | Confirmé (110 textes) | 0 nouveau |
| 2026-09-11 | Lu (101 textes) | Confirmé (101 textes) | 0 nouveau |
| 2026-09-12 | Lu (66 textes, 2 nominations écartées) | Confirmé (66 textes) | 0 nouveau |
| 2026-09-13 | Lu (58 textes, décret n° 2026-863 retenu) | Confirmé (58 textes) | 0 nouveau |
| 2026-09-14 | Vide (0 texte, JO non paru) | Toujours vide (0 texte) | 0 |
| 2026-09-15 | Lu (51 textes) | Confirmé (51 textes) | 0 nouveau |
| 2026-09-16 | Lu (92 textes, arrêté taux d'usure + avis index bâtiment retenus) | Confirmé (92 textes) | 0 nouveau |
| 2026-09-17 | Lu (90 textes, arrêté diagnostic social et financier retenu) | Confirmé (90 textes) | 0 nouveau |
| 2026-09-18 | Lu (102 textes, arrêté commission SRU retenu) | Confirmé (102 textes) | 0 nouveau |
| 2026-09-19 | Lu (91 textes, convention collective immobilier écartée) | Confirmé (91 textes) | 0 nouveau |
| 2026-09-20 | **Rapporté vide par la veille du 2026-09-20** | **Régénéré (37 textes), jamais rescanné avant ce jour** | 0 nouveau retenu (1 texte du périmètre identifié — arrêté d'attribution du label copropriétés en difficulté — écarté, voir tableau ci-dessous) |

**Méthode de vérification indépendante** : recherche par expressions
régulières élargies (bail, location, logement, habitat, copropriété, DPE,
plus-value, meublé, urbanisme, valeur ajoutée/TVA, énergie, outre-mer,
foncier, immobilier, loyer, construction) sur chacun des 14 fichiers de la
fenêtre, avec relecture spécifique des digests initialement rapportés vides
par leur veille du jour (2026-09-07, 2026-09-08, 2026-09-14, 2026-09-20)
pour vérifier une éventuelle régénération tardive du tarball DILA. Cette
méthode a confirmé la régénération du digest du 2026-09-20 (0 → 37 textes)
mais n'a pas identifié de texte du périmètre prioritaire à portée normative
nouvelle sur l'ensemble de la fenêtre. Les digests des 2026-09-07 et
2026-09-14 restent vides même relus ce jour.

### Sources officielles consultées

| Source | Dernier élément vu | Statut d'accès |
|---|---|---|
| Digests JORF du repo (14 fichiers, 2026-09-07 au 2026-09-20) | Voir tableau ci-dessus | Digest DILA (source primaire confirmée) |
| legifrance.gouv.fr / lexgroup.notaires.fr / dalloz-actualite.fr / cnajmj.fr — arrêté du 18 septembre 2026 (label copropriétés en difficulté) | Confirmé : label créé par le décret n° 2026-10 et l'arrêté du 9 janvier 2026 ; l'arrêté du 18 septembre 2026 est un acte d'attribution individuelle à des administrateurs judiciaires, sans portée normative nouvelle | Recherche indexée uniquement ; legifrance.gouv.fr sur la liste des domaines interdits, non fetché directement |
| kohenavocats.fr / legalplace.fr / village-justice.com / immo-formation.fr — décret n° 2026-596 (contrat-type de location) | Confirmation unanime, y compris par trois sources datées du 2026-09-20, d'une entrée en vigueur au 1ᵉʳ octobre 2026 (article 1ᵉʳ) | Recherche indexée uniquement ; kohenavocats.fr sur la liste des domaines interdits, non fetché directement |
| Revue Fiduciaire / auguste-patrimoine.fr / lmnp.ai / cpim.fr / dupond.ai — BOFiP LMNP (réintégration amortissements) | Instruction toujours non publiée à ce jour | Recherche indexée uniquement, cohérent avec le suivi quotidien continu |
| legifiscal.fr / collectivites-locales.gouv.fr / indre-et-loire.gouv.fr — TVLH (décret n° 2026-831) | Échéance de délibération des communes en zone non tendue confirmée avant le 1ᵉʳ octobre 2026 pour application en 2027 | Recherche indexée uniquement |
| Cour de cassation / Légifrance (jurisprudence 3e civ., via recherche indexée) | Aucune décision postérieure au 2 juillet 2026 (n° 24-19.787) identifiée dans le périmètre prioritaire | Recherche indexée uniquement, non fetché directement |
| aefinfo.fr / legifiscal.fr / bouygues-immobilier.com — PJL/dispositif Jeanbrun | Dispositif déjà adopté en loi de finances 2026 (applicable aux acquisitions depuis le 21 février 2026, fenêtre jusqu'au 31 décembre 2028) ; aucune évolution législative nouvelle sur la fenêtre | Recherche indexée uniquement |
| IEDOM (Réunion, Guadeloupe) | Lettres d'août 2026 toujours les plus récentes identifiées ; aucune édition de septembre 2026 identifiée à ce jour | Recherche indexée uniquement (domaine interdit de fetch direct) |
| Connecteur « Données immobilières France » (search_datasets, « logement vacant » et « valeurs foncières », 30 derniers jours) | 2 nouveaux jeux de données identifiés (Baromètre Pierria, CFE par commune Emet Expertise) ; reste des résultats déjà connus (Grand Poitiers, DVF+/Cerema, Saintes Grandes Rives, Côtes d'Armor, Firmio, Terralyse) | Interrogé avec succès |
| Connecteur « Pappers » | Non interrogé ce jour | Aucune entreprise (promoteur, foncière, marchand de biens) nommément identifiée dans les résultats de recherche nécessitant une vérification ; 0/2 appels |

### Requêtes effectuées (7, hors relecture des 14 digests)

1. `arrêté 18 septembre 2026 "label" "gestion des copropriétés en difficulté" JUSC2624171A`
2. `décret location septembre 2026 nouveau texte réglementaire bail`
3. `BOFiP actualité fiscale septembre 2026 immobilier plus-value LMNP`
4. `Cour de cassation troisième chambre civile arrêt bail copropriété septembre 2026`
5. `IEDOM Réunion Guadeloupe septembre 2026 lettre conjoncture logement immobilier`
6. `PJL Jeanbrun bailleur privé statut Assemblée nationale calendrier octobre 2026`
7. `taxe vacance logements habitation TVLH décret application septembre 2026`

Complément : `mcp__Donnees-immobilieres-France__search_datasets` (« logement
vacant » et « valeurs foncières », 30 derniers jours). Lecture de
`docs/index.md` (référence de déduplication) et des 14 notes quotidiennes
existantes de la fenêtre (`docs/output/2026-09-07_immo.md` à
`2026-09-20_immo.md`) ainsi que de la précédente veille de rattrapage
`docs/output/2026-09-13_immo-hebdo.md` pour établir la liste exhaustive des
sujets déjà couverts. Lecture complète des 14 fichiers
`digests/jorf/2026-09-07.md` à `2026-09-20.md`, avec relecture intégrale du
contenu pour les digests 2026-09-07, 2026-09-08, 2026-09-14 et 2026-09-20
identifiés comme potentiellement régénérés après leur run quotidien. Aucun
WebFetch direct tenté ce jour ; les domaines interdits (legifrance.gouv.fr,
iedom.fr, kohenavocats.fr/.com, monimmeuble.com, pap.fr,
consultations-publiques.developpement-durable.gouv.fr) n'ont été référencés
que via les snippets indexés du moteur de recherche, jamais fetchés
directement. `recherche-textes-loi` de Pappers non utilisé, conformément à
la règle.

### Échecs réseau

Aucun (aucune tentative de fetch direct effectuée ce jour ; uniquement
lecture des digests DILA du repo, recherche web indexée et connecteur
« Données immobilières France »).

### Usage Pappers

Non utilisé ce jour (0/2 appels) : aucune entreprise (promoteur, foncière,
marchand de biens) nommément identifiée dans les résultats de recherche
nécessitant une vérification de statut, de dirigeants ou de bénéficiaires
effectifs.

### Items écartés

| Item | Raison de l'exclusion |
|---|---|
| Arrêté du 18 septembre 2026 portant attribution du label « gestion des copropriétés en difficulté » — NOR JUSC2624171A (digest 2026-09-20, régénéré après le run quotidien) | Recherche indexée confirme que le cadre du label a été créé par le décret n° 2026-10 et l'arrêté du 9 janvier 2026 ; l'arrêté du 18 septembre 2026 est un acte d'attribution individuelle du label à des administrateurs judiciaires nommément désignés, sans contenu normatif nouveau, analogue aux arrêtés de nomination systématiquement écartés dans les digests précédents |
| Reste des digests JORF de la fenêtre (nominations, délégations de signature, admissions à la retraite, actes notariés individuels, spécialités pharmaceutiques, magistrature, concours de la fonction publique, changements de nom, etc.) | Hors périmètre prioritaire (bail, location, logement, copropriété, DPE, plus-value, meublé, urbanisme, TVA immobilière, énergie du bâtiment, outre-mer) |
| Arrêté du 7 septembre 2026 portant extension d'un avenant à la convention collective nationale de l'immobilier (n° 1527), digest 2026-09-19 | Droit du travail des agences immobilières (salariés d'agences), sans lien avec les activités de bailleur/SCI/marchand de biens de l'utilisateur ; déjà écarté par la veille quotidienne du 2026-09-19 |
| Mention récurrente d'une bascule TVA sur marge/CIBS au 1ᵉʳ septembre 2026 (kohenavocats.com et sources dérivées) | Contredite par le report confirmé au 1ᵉʳ janvier 2027 (ordonnance n° 2026-671 du 27 juillet 2026), déjà tranché le 2026-09-01 et réaffirmé quotidiennement depuis |
| Chiffres de taux de crédit et OAT 10 ans divergents entre courtiers privés (déjà signalés par les veilles quotidiennes des 2026-09-12 au 2026-09-20) | Déjà signalés et non tranchés par les veilles quotidiennes ; aucune source primaire supplémentaire identifiée ce jour permettant de trancher |

## Niveau de confiance global : moyen

Ce rattrapage ne révèle aucun texte du périmètre prioritaire réellement
manqué par les veilles quotidiennes sur la fenêtre du 2026-09-07 au
2026-09-20 : le mécanisme de décalage de génération des digests (déjà
identifié comme angle mort structurel par les rattrapages précédents) s'est
reproduit une nouvelle fois sur le digest du 2026-09-20 (0 → 37 textes après
régénération), mais le seul texte du périmètre qu'il contient — l'arrêté
d'attribution du label « gestion des copropriétés en difficulté » — est un
acte d'attribution individuelle sans portée normative nouvelle, le cadre
réglementaire ayant été créé dès janvier 2026. Deux nouveaux jeux de données
privés (Baromètre Pierria, CFE par commune) ont été identifiés via le
connecteur data.gouv.fr, utiles en complément indicatif mais non issus d'une
source primaire officielle et non audités. Pour le reste du périmètre
prioritaire (décret n° 2026-596, TVLH, BOFiP LMNP, TVA sur marge, HCSF,
PJL/dispositif Jeanbrun, jurisprudence, outre-mer), le balayage indépendant
des 14 digests JORF et les recherches complémentaires confirment que les
veilles quotidiennes ont assuré une couverture continue sur l'intégralité de
la fenêtre. Conformément à la règle du projet, l'impossibilité de fetcher
Légifrance, iedom.fr, kohenavocats.fr/.com, monimmeuble.com, pap.fr ou
consultations-publiques.developpement-durable.gouv.fr n'est pas en soi un
motif de dégradation de la confiance ; celle-ci est fixée à « moyen » en
raison de la méthodologie non auditée des jeux de données privés identifiés
(Pierria, CFE) et de l'absence de lettre IEDOM de septembre 2026 disponible
à ce jour pour confirmer l'absence d'actualité outre-mer.

**Rappel** : cette veille informe, elle ne remplace pas un avocat, un
notaire ou un expert-comptable.
