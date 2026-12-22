# Rattrapage hebdomadaire — veille immobilière

Objectif : détecter ce que la veille quotidienne (`prompts/immo.md`) a
manqué sur les 14 derniers jours. Exhaustivité prioritaire sur la
vitesse. Pondérer avec le contexte utilisateur et le périmètre définis
dans `prompts/immo.md` (qui s'appliquent intégralement ici, y compris
les règles réseau et Pappers).

## Méthode — ordre impératif

1. Lire `docs/index.md` : liste des items déjà signalés (référence de
   déduplication).
2. **Balayage des digests JORF** : lire les 14 fichiers
   `digests/jorf/<AAAA-MM-JJ>.md` de la fenêtre. Filtrer les titres
   sur : bail, location, logement, habitation, copropriété, DPE,
   plus-value, meublé, urbanisme, TVA, énergie, outre-mer. Tout texte
   correspondant ABSENT de `docs/index.md` et des notes quotidiennes =
   candidat « item manqué ». Les dates de digests manquantes ou vides
   sont listées dans l'audit.
   Ce balayage REMPLACE l'ancienne recherche JORF via Légifrance ou
   Pappers : ne pas fetcher legifrance.gouv.fr, ne pas appeler
   `recherche-textes-loi`.
3. **Recherches web indexées** datées de rattrapage : « décret location
   <mois> <année> », « réforme bail <année> », « BOFiP actualité
   <mois> », « fiscalité immobilière <mois> <année> », « Cour de
   cassation troisième chambre civile bail <mois> <année> », plus
   toute requête ciblée sur les sujets en cours.
   **Balayage des digests fiscaux** : lire aussi les fichiers
   `digests/fiscal/<AAAA-MM-JJ>.md` disponibles sur la fenêtre (actualités
   BOFiP, Sénat, Assemblée nationale, Banque centrale européenne, lus par
   script). Toute actualité BOFiP du périmètre absente des notes
   quotidiennes = candidat « item manqué ».
4. **Connecteur « Données immobilières France »** pour les jeux de
   données nouveaux pertinents.
5. **Connecteur Pappers** : mêmes règles strictes que `immo.md`
   (sociétés nommées uniquement, 2 appels max, jamais
   `recherche-textes-loi`, échec crédits = une ligne d'audit sans
   retry).

## Règles d'accès réseau

Celles de `prompts/immo.md` s'appliquent : lecture directe des sources, une
tentative par URL, échec = une ligne d'audit sans nouvelle tentative, pas de
lecture de legifrance.gouv.fr (les textes viennent des digests JORF).

## Structure de la note (obligatoire)

# Veille Immobilier — Rattrapage hebdomadaire — <AAAA-MM-JJ>

## Résumé exécutif
## Suivi des sujets en cours
(évolutions vérifiables uniquement)

## Items potentiellement manqués par la veille quotidienne
(chaque item : référence exacte, pertinence pour l'utilisateur
élevée/moyenne/faible, niveau de confiance, jamais signalé —
vérifié dans l'historique)

## Échéances d'entrée en vigueur dans les 6 prochains mois
(tableau : date, échéance, texte/source, statut)

## Section Audit (obligatoire)
- Tableau des sources officielles consultées avec statut d'accès
  (digest DILA / recherche indexée / échec réseau / connecteur)
- Dates de digests JORF lus, dates manquantes ou vides
- Requêtes effectuées (liste complète et numérotée)
- Usage Pappers (appels ou raison de non-usage)
- Items écartés (tableau : item, raison de l'exclusion)

## Niveau de confiance global : élevé / moyen / faible
(justification ; un texte trouvé dans le digest DILA est confirmé en
source primaire ; ne pas dégrader la confiance au seul motif des
blocages réseau permanents connus)

**Rappel** : cette veille informe, elle ne remplace pas un avocat, un
notaire ou un expert-comptable.
