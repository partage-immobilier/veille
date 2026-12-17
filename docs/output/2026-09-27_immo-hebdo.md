# Veille Immobilier — Rattrapage hebdomadaire — 2026-09-27

Fenêtre couverte : 14 derniers jours, du 2026-09-14 au 2026-09-27. Fenêtre en
partie déjà couverte par le rattrapage précédent (`docs/output/2026-09-20_immo-hebdo.md`,
fenêtre du 2026-09-07 au 2026-09-20) ; la présente note se concentre donc
surtout sur les sept derniers jours (2026-09-21 au 2026-09-27), tout en
revérifiant l'intégralité des 14 digests conformément à la méthode imposée.

## Résumé exécutif

- Balayage indépendant complet des 14 digests JORF de la fenêtre (2026-09-14
  au 2026-09-27) : **aucun texte réglementaire du périmètre prioritaire
  réellement manqué par les veilles quotidiennes n'est identifié**. Les deux
  digests initialement rapportés vides (2026-09-14 et 2026-09-21) restent
  vides à ce jour (0 texte, JO non paru) — aucune régénération tardive
  contrairement au digest du 2026-09-20 (déjà traité par le rattrapage
  précédent).
- **[connecteur, pertinence moyenne à élevée, à confirmer]** Le jeu de
  données officiel « Simulateur des ZONES TENDUES » (DILA / Premier
  ministre, sur data.gouv.fr), dont la ressource de référence recense
  notamment les données utilisées pour la taxe sur les logements vacants,
  affiche une date de dernière mise à jour du 2026-09-27, alors qu'il n'a
  jamais été signalé dans nos veilles. Voir « Items potentiellement
  manqués » pour le détail et les réserves de confiance.
- Pour le reste du périmètre prioritaire (décret n° 2026-596, TVLH, BOFiP
  LMNP, TVA sur marge/CIBS, HCSF, PJL Jeanbrun, jurisprudence Cass. 3e civ.,
  outre-mer), les veilles quotidiennes du 2026-09-14 au 2026-09-27 ont
  assuré une couverture continue ; seule une précision de calendrier sur le
  PJL Jeanbrun (voir « Suivi des sujets en cours ») complète ce qui est déjà
  suivi.

## Suivi des sujets en cours

- **PJL Jeanbrun (relance et décentralisation du logement)** — plusieurs
  articles de presse indexés (Journal de l'Agence, koliving.fr, non
  recoupés par une source officielle primaire à ce jour) indiquent que
  l'examen du texte en séance publique à l'Assemblée nationale, adopté par
  le Sénat le 9 juillet 2026, est désormais anticipé pour **novembre 2026**
  (sans date précise), après l'audition du ministre Vincent Jeanbrun en
  commission des affaires économiques le 16 septembre 2026 déjà suivie.
  Aucune inscription à l'ordre du jour n'est confirmée sur le site de
  l'Assemblée nationale à ce stade. **Confiance : faible** — sources de
  presse spécialisée uniquement, aucune confirmation sur le dossier
  législatif officiel (assemblee-nationale.fr) à ce jour (voir veille du
  2026-09-23).
- **Jurisprudence Cass. 3e civ. du 17 septembre 2026 (n° 24-20.973,
  toiture-terrasse à jouissance privative)** — recherche indexée
  complémentaire ce jour : toujours aucune fiche Légifrance retrouvée
  (recherche directe sur la référence infructueuse, mêmes billets de
  cabinet d'avocats spécialisé que ceux déjà cités). Aucune évolution par
  rapport à la veille du 2026-09-26 et du 2026-09-27 : point simplement
  reconfirmé comme non résolu, confiance inchangée à moyenne.

## Items potentiellement manqués par la veille quotidienne

### 1. Simulateur des ZONES TENDUES (DILA / Premier ministre) — jeu de données officiel jamais signalé

- **Référence** : « Simulateur des ZONES TENDUES », data.gouv.fr, organisme
  Premier ministre (DILA), créé le 2018-10-16, **dernière mise à jour
  affichée : 2026-09-27**. Identifié via
  `mcp__Donnees-immobilieres-France__search_datasets` (requête « logement
  vacant »). Ressource de référence au format JSON nommée
  `TaxeLogementVacant.json`, hébergée sur gitlab.com (dépôt
  `pidila/sp-simulateurs-data`), non fetchée directement (hors périmètre
  des domaines interdits mais contenu non lu directement, conformément à
  la règle de repli sur recherche indexée pour les ressources non
  triviales).
- **Contenu** : simulateur officiel service-public.fr/DILA permettant de
  déterminer si une commune est classée en zone tendue (pertinent pour
  l'encadrement des loyers, la taxe sur les logements vacants THLV/TVLH et
  les seuils de la loi Le Meur sur les meublés de tourisme).
- **Pertinence pour l'utilisateur : moyenne à élevée** — outil officiel
  directement utile pour vérifier le classement en zone tendue des communes
  du portefeuille (Île-de-France notamment), dans le contexte de l'échéance
  du 1ᵉʳ octobre 2026 (délibération TVLH pour les communes non listées) et
  de l'entrée en vigueur de la TVLH au 1ᵉʳ janvier 2027.
- **Confiance : faible** — la date de mise à jour affichée par data.gouv.fr
  peut refléter un simple rafraîchissement de métadonnées de moisson
  (harvesting) plutôt qu'une modification effective du contenu de la
  ressource de référence, dont le fichier JSON sous-jacent n'a pas été lu
  directement (hébergé hors data.gouv.fr, sur gitlab.com) ; à vérifier lors
  d'un prochain run si le contenu change réellement.

## Échéances d'entrée en vigueur dans les 6 prochains mois (jusqu'au 27/03/2027)

| Date | Échéance | Texte / source | Statut |
|---|---|---|---|
| **Avant le 1ᵉʳ octobre 2026** | Date limite de délibération des communes en zone non tendue souhaitant instituer la TVLH pour 2027 (notification requise 15 jours après) | Décret n° 2026-831 du 25 août 2026 (CGI art. 1406 bis) | Déjà suivi depuis le rattrapage du 2026-09-20 |
| 1ᵉʳ octobre 2026 | Entrée en vigueur de l'article 1ᵉʳ du décret n° 2026-596 du 6 juillet 2026 (nouveau contrat-type de location, clause résolutoire à six semaines) | Décret n° 2026-596 du 6 juillet 2026 | Déjà suivi ; confirmé sans exception par l'ensemble des sources consultées, y compris ce jour |
| 1ᵉʳ octobre 2026 | Reprise de la session parlementaire ordinaire de l'Assemblée nationale | Calendrier parlementaire | Déjà suivi |
| Novembre 2026 (sans date précise) | Examen en séance publique du PJL Jeanbrun anticipé par la presse spécialisée (non confirmé officiellement) | Voir « Suivi des sujets en cours » | Nouveau (précision de calendrier, confiance faible) |
| Mi-octobre 2026 (date habituelle) | Publication de l'IRL du 3ᵉ trimestre 2026 | INSEE | Déjà suivi ; non encore publié à ce jour |
| 1ᵉʳ janvier 2027 | Entrée en vigueur de la TVLH, 3 689 communes en zone tendue automatiquement concernées | Décret n° 2026-831 du 25 août 2026 | Déjà suivi |
| 1ᵉʳ janvier 2027 | Entrée en vigueur de l'article 2 du décret n° 2026-596 (dispositions du livre VIII du CCH) | Décret n° 2026-596 du 6 juillet 2026 | Déjà suivi |
| 1ᵉʳ janvier 2027 | Report du transfert des règles de TVA (dont TVA sur marge des marchands de biens) dans le CIBS | Ordonnance n° 2026-671 du 27 juillet 2026 | Déjà suivi ; une mention erronée d'une bascule au 1ᵉʳ septembre 2026 circule toujours sur certains sites spécialisés, sans nouvelle source primaire la confirmant |
| 1ᵉʳ janvier 2027 | Nouveau coefficient de conversion de l'électricité pour le DPE (1,7) | Arrêté du 19 août 2026 — NOR VLOL2617030A | Déjà suivi |
| 1ᵉʳ janvier 2027 | Nouvelle version du DPE conforme à la directive UE 2024/1275 (mention « A0 ») | Arrêté du 11 juin 2026 (JORF du 13 août 2026) | Déjà suivi |

## Section Audit (obligatoire)

### Digests JORF lus (fenêtre du 2026-09-14 au 2026-09-27)

| Date | Textes recensés (relecture de ce jour) | Textes filtrés retenus par ce rattrapage |
|---|---|---|
| 2026-09-14 | 0 (JO non paru — toujours vide ce jour, pas de régénération) | 0 |
| 2026-09-15 | 51 | 0 nouveau |
| 2026-09-16 | 92 | 0 nouveau (arrêté taux d'usure, avis index bâtiment déjà signalés le 2026-09-16) |
| 2026-09-17 | 90 | 0 nouveau (arrêté diagnostic social et financier déjà signalé le 2026-09-17) |
| 2026-09-18 | 102 | 0 nouveau (arrêté commission SRU NOR VLOL2623192A déjà signalé le 2026-09-18) |
| 2026-09-19 | 91 | 0 nouveau (avenant convention collective immobilier déjà écarté le 2026-09-19) |
| 2026-09-20 | 37 (déjà traité par le rattrapage du 2026-09-20 : arrêté label copropriétés en difficulté, écarté) | 0 nouveau |
| 2026-09-21 | 0 (JO non paru — toujours vide ce jour, pas de régénération) | 0 |
| 2026-09-22 | 51 | 0 nouveau |
| 2026-09-23 | 80 (85 lors du run quotidien du 2026-09-23 ; léger écart de recomptage sans impact sur le périmètre retenu) | 0 nouveau |
| 2026-09-24 | 93 | 0 nouveau (indice ILC + arrêté commission SRU NOR VLOL2624838A déjà signalés le 2026-09-24) |
| 2026-09-25 | 103 | 0 nouveau (indices ILAT et ICC déjà signalés le 2026-09-25) |
| 2026-09-26 | 80 | 0 nouveau |
| 2026-09-27 | 48 | 0 nouveau (arrêtés de nomination aux conseils d'administration d'EPA déjà écartés le 2026-09-27) |

**Méthode de vérification indépendante** : recherche par expressions
régulières élargies (bail, location, logement, habitat, copropriété, DPE,
plus-value, meublé, urbanisme, TVA/énergie, outre-mer, foncier, immobilier,
loyer, construction) sur chacun des 14 fichiers de la fenêtre, avec
relecture spécifique des digests initialement rapportés vides par leur
veille du jour (2026-09-14, 2026-09-21) pour vérifier une éventuelle
régénération tardive du tarball DILA. Aucune régénération constatée cette
semaine (contrairement au digest du 2026-09-20, déjà traité par le
rattrapage précédent). Tous les textes du périmètre identifiés par cette
relecture indépendante étaient déjà signalés ou écartés par les veilles
quotidiennes correspondantes.

### Sources officielles consultées

| Source | Dernier élément vu | Statut d'accès |
|---|---|---|
| Digests JORF du repo (14 fichiers, 2026-09-14 au 2026-09-27) | Voir tableau ci-dessus | Digest DILA (source primaire confirmée) |
| legalplace.fr / kohenavocats.fr / village-justice.com / service-public.gouv.fr — décret n° 2026-596 (contrat-type de location) | Entrée en vigueur au 1ᵉʳ octobre 2026 reconfirmée par des sources datées jusqu'au 2026-09-20, aucune contradiction | Recherche indexée uniquement ; kohenavocats.fr sur la liste des domaines interdits, non fetché directement |
| legifiscal.fr / revue-fiduciaire.com / amarris-immo.fr / aurep.com — BOFiP LMNP (réintégration amortissements) | Instruction BOFiP toujours non publiée à ce jour ; dernière clarification connue = réponse ministérielle du 24 mars 2026 | Recherche indexée uniquement, cohérent avec le suivi quotidien continu |
| kohenavocats.fr (25 septembre 2026) — Cass. 3e civ. 17 septembre 2026, n° 24-20.973 | Toujours pas de fiche Légifrance retrouvée par recherche indexée | Recherche indexée uniquement ; legifrance.gouv.fr non fetché directement, kohenavocats.fr sur la liste interdite |
| assemblee-nationale.fr (dossier législatif PJL Jeanbrun) / journaldelagence.com / koliving.fr | Examen en séance publique anticipé pour novembre 2026 par la presse spécialisée, sans date officielle confirmée sur le dossier législatif | Recherche indexée uniquement |
| legifiscal.fr / collectivites-locales.gouv.fr — TVLH (décret n° 2026-831) | Échéance de délibération avant le 1ᵉʳ octobre 2026 pour les communes en zone non tendue reconfirmée | Recherche indexée uniquement |
| cafpi.fr / reassurez-moi.fr / pretto.fr / economie.gouv.fr — HCSF | Maintien intégral des règles (35 %/25 ans/20 %) reconfirmé ; aucune nouvelle réunion annoncée entre la réunion du 15 septembre 2026 (déjà suivie) et le 27 septembre 2026 | Recherche indexée uniquement |
| iedom.fr (Réunion, Guadeloupe) | Lettres d'août 2026 toujours les plus récentes identifiées ; aucune édition de septembre 2026 identifiée à ce jour | Recherche indexée uniquement (domaine interdit de fetch direct) |
| fiscalonline.com / gide-realestate.com — TVA sur marge / jurisprudence CJUE Icade | Rappel du cadre CJUE (arrêt Icade du 30 septembre 2021) et de sa reprise par le Conseil d'État ; aucune décision nouvelle sur la fenêtre | Recherche indexée uniquement |
| Connecteur « Données immobilières France » (`search_datasets`, requêtes « valeurs foncières » et « logement vacant », 30 derniers jours) | 1 nouveau jeu de données officiel jamais signalé identifié (Simulateur des ZONES TENDUES, DILA) ; reste des résultats déjà connus (Grand Poitiers, DVF+/Cerema, Saintes Grandes Rives, Côtes d'Armor, Pierria, CFE Emet Expertise, Terralyse x2, Firmio) | Interrogé avec succès, complété par `get_dataset_info` et `list_dataset_resources` |
| Connecteur « Pappers » | Non interrogé ce jour | Aucune entreprise (promoteur, foncière, marchand de biens) nommément identifiée dans les résultats de recherche nécessitant une vérification ; 0/2 appels |

### Requêtes effectuées (9, hors relecture des 14 digests)

1. `décret location septembre 2026 nouveau texte réglementaire bail`
2. `BOFiP actualité fiscale septembre 2026 LMNP réintégration amortissements`
3. `Cour de cassation troisième chambre civile bail copropriété septembre 2026`
4. `PJL Jeanbrun projet de loi logement Assemblée nationale septembre 2026 calendrier`
5. `taxe vacance logements habitation TVLH décret application communes septembre 2026`
6. `"24-20.973" Cour de cassation legifrance`
7. `HCSF Haut Conseil Stabilité Financière octobre 2026 taux endettement crédit immobilier`
8. `IEDOM Réunion Guadeloupe septembre 2026 conjoncture logement immobilier lettre`
9. `TVA marge marchand de biens jurisprudence Conseil d'État CJUE septembre 2026`

Complément : `mcp__Donnees-immobilieres-France__search_datasets` (« valeurs
foncières » et « logement vacant », 30 derniers jours), suivi de
`get_dataset_info` et `list_dataset_resources` sur le Simulateur des ZONES
TENDUES. Lecture de `docs/index.md` (référence de déduplication), des 14
notes quotidiennes existantes de la fenêtre (`docs/output/2026-09-14_immo.md`
à `2026-09-27_immo.md`) et de la précédente veille de rattrapage
(`docs/output/2026-09-20_immo-hebdo.md`) pour établir la liste exhaustive
des sujets déjà couverts. Lecture complète des 14 fichiers
`digests/jorf/2026-09-14.md` à `2026-09-27.md`. Aucun WebFetch direct
tenté ce jour ; les domaines interdits (legifrance.gouv.fr, iedom.fr,
kohenavocats.fr/.com, monimmeuble.com, pap.fr,
consultations-publiques.developpement-durable.gouv.fr) n'ont été
référencés que via les snippets indexés du moteur de recherche, jamais
fetchés directement. `recherche-textes-loi` de Pappers non utilisé,
conformément à la règle.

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
| Reste des digests JORF de la fenêtre (nominations, délégations de signature, admissions à la retraite, actes notariés individuels, spécialités pharmaceutiques, magistrature, concours de la fonction publique, changements de nom, etc.) | Hors périmètre prioritaire (bail, location, logement, copropriété, DPE, plus-value, meublé, urbanisme, TVA immobilière, énergie du bâtiment, outre-mer) |
| Mention récurrente d'une bascule TVA sur marge/CIBS au 1ᵉʳ septembre 2026 (kohenavocats.com et sources dérivées, réapparue dans les recherches de ce jour) | Contredite par le report confirmé au 1ᵉʳ janvier 2027 (ordonnance n° 2026-671 du 27 juillet 2026), déjà tranché le 2026-09-01 et réaffirmé quotidiennement depuis |
| Réunion HCSF évoquée dans certains résultats de recherche datée du « 3 mars » | Confusion probable avec une réunion antérieure à la fenêtre ; la réunion pertinente et déjà suivie est celle du 15 septembre 2026 (veille du 2026-09-18), aucune nouvelle réunion identifiée sur la fenêtre |
| Décisions Cass. 3e civ. antérieures au 2 juillet 2026 remontées par la recherche indexée (23-22.295, 25-10.068, 24-20.769, 24-15.820, 24-19.950) | Déjà hors fenêtre ou déjà couvertes par les veilles précédentes ; aucun lien avec un sujet non traité |

## Niveau de confiance global : moyen

Ce rattrapage ne révèle aucun texte du périmètre prioritaire réellement
manqué par les veilles quotidiennes sur la fenêtre du 2026-09-14 au
2026-09-27 : le balayage indépendant des 14 digests JORF confirme que les
deux dates rapportées vides (2026-09-14, 2026-09-21) le sont toujours, sans
régénération tardive cette semaine, et que tous les autres textes du
périmètre ont été correctement signalés ou écartés par les veilles
quotidiennes. Un jeu de données officiel (Simulateur des ZONES TENDUES,
DILA) a été identifié comme jamais signalé, avec une pertinence potentielle
moyenne à élevée pour l'utilisateur, mais la confiance sur la réalité d'une
mise à jour de contenu (par opposition à un simple rafraîchissement de
métadonnées) reste faible et devra être revérifiée. La précision de
calendrier sur le PJL Jeanbrun (examen anticipé en novembre 2026) repose
sur des sources de presse spécialisée non recoupées par le dossier
législatif officiel. Conformément à la règle du projet, l'impossibilité de
fetcher Légifrance, iedom.fr, kohenavocats.fr/.com, monimmeuble.com, pap.fr
ou consultations-publiques.developpement-durable.gouv.fr n'est pas en soi
un motif de dégradation de la confiance ; celle-ci est fixée à « moyen » en
raison des deux réserves ci-dessus (dataset zones tendues, calendrier PJL
Jeanbrun) et de l'absence de lettre IEDOM de septembre 2026 disponible à ce
jour pour confirmer l'absence d'actualité outre-mer.

**Rappel** : cette veille informe, elle ne remplace pas un avocat, un
notaire ou un expert-comptable.
