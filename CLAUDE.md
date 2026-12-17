# Veille quotidienne : consignes des routines

## Contexte
Veille quotidienne autonome sur quatre domaines : cybersécurité (sécurité
opérationnelle, administration et collectivités), immobilier, droit et fiscalité des sociétés, IA.
Le dépôt est public : n'y écrire aucune donnée personnelle, aucun nom de
client ou d'employeur, aucune information tirée d'un outil professionnel.

## Règles strictes
1. Langue : français exclusivement.
2. Sources prioritaires : ANSSI, CERT-FR, MITRE NVD, CISA KEV, CISA Alerts & Advisorie, Légifrance, BOFiP,
   CNIL, DINUM, ENISA, éditeurs officiels.
   Source primaire JORF/Légifrance = les digests `digests/jorf/<YYYY-MM-DD>.md`
   du repo (générés 2x/jour depuis l'open data DILA). Un texte présent dans
   un digest est confirmé en source primaire : le citer avec son NOR et son
   URL Légifrance SANS fetcher cette URL.
3. Pour chaque info : URL + date de publication.
4. Format Markdown compatible Logseq et MkDocs.
5. Honnêteté : niveau de confiance (faible/moyen/élevé), séparer faits /
   interprétations / hypothèses. Ne PAS dégrader la confiance au seul motif
   qu'un domaine de la liste des blocages permanents (ci-dessous) n'est pas
   fetchable : c'est l'état normal de l'environnement. Dégrader si : digest
   JORF indisponible, source unique non recoupée, ou vérification primaire
   attendue impossible (ex. BOFiP, non couvert par les digests).
6. Ignorer marketing, rumeurs, recyclage d'articles anciens.

## Accès réseau (règles globales, toutes veilles)
- Le proxy de sortie de l'environnement bloque la plupart des fetch directs
  (`EGRESS_BLOCKED`) ; certains sites renvoient HTTP 403 (anti-bot). État
  permanent connu : ne pas le redécouvrir à chaque run.
- Ne JAMAIS fetcher directement : legifrance.gouv.fr, iedom.fr,
  kohenavocats.fr/.com, monimmeuble.com, pap.fr,
  consultations-publiques.developpement-durable.gouv.fr, ni tout domaine
  signalé en échec dans une note précédente.
- Pour tout autre domaine : UNE tentative de fetch maximum par domaine et
  par run. Échec → une ligne dans la Section Audit (domaine + type
  d'erreur), aucun retry, repli sur recherche indexée avec le marquage
  « contenu non lu directement ».

## Connecteur Pappers (règle globale, crédits payants et limités)
- Usage réservé à la vérification de sociétés NOMMÉMENT identifiées
  (statuts, dirigeants, bénéficiaires effectifs). Maximum 2 appels par run.
- `recherche-textes-loi` est INTERDIT dans toutes les routines (remplacé
  par les digests JORF pour les textes, et la recherche indexée pour BOFiP).
- Échec pour crédits insuffisants : une ligne dans l'Audit, aucun retry.

## Workflow à chaque exécution
1. Lire le prompt indiqué dans le message utilisateur.
2. Effectuer les recherches web (maximum défini par le prompt du topic ;
   à défaut 10 par run).
3. Écrire le résultat dans `docs/output/<YYYY-MM-DD>_<topic>.md`, avec la
   date fournie dans le message utilisateur.
4. S'arrêter là. Ne modifier aucun autre fichier : la ligne de
   `docs/index.md`, le commit et la publication sont faits par le script
   qui lance l'exécution. Aucune commande shell et aucun connecteur ne sont
   disponibles ; si un prompt mentionne une branche, une Pull Request ou le
   connecteur Pappers, ignorer cette étape et le noter dans l'Audit.

## Environnement d'exécution
Les veilles tournent sur un serveur, sans le proxy de sortie des anciennes
routines : un fetch direct peut réussir là où les prompts annoncent un
blocage. La règle reste la même : une tentative par domaine et par run, jamais
les domaines de la liste « ne jamais fetcher », échec noté dans l'Audit.

## Déduplication anti-doublons (étape obligatoire)

Avant de commencer les recherches web :

1. Identifie le thème en cours (cyber, immo, societes, immo-hebdo).
2. Lis `docs/index.md` : c'est la référence de NOUVEAUTÉ (un item absent
   de l'index n'a jamais été signalé, quelle que soit sa date de
   publication — voir la règle "[rattrapage]" du prompt du topic).
3. Lis les fichiers des 3 derniers jours pour ce thème UNIQUEMENT :
   - `docs/output/<YYYY-MM-DD-1>_<thème>.md`
   - `docs/output/<YYYY-MM-DD-2>_<thème>.md`
   - `docs/output/<YYYY-MM-DD-3>_<thème>.md`
   Si certains fichiers n'existent pas (premiers jours d'exploitation,
   redémarrage après pause), pas grave : passer à la suite.
4. Construis mentalement la liste des sujets déjà traités (index + 3 dernières notes) :
   - Identifiants CVE (CVE-2026-XXXXX).
   - Références législatives et réglementaires (n° de décret, articles CGI,
     n° d'arrêt, n° de loi).
   - Noms d'opérations, d'acteurs APT, de groupes de ransomware, de campagnes.
   - Titres d'advisories éditeur.

5. Pour chaque sujet candidat issu de tes recherches du jour, applique la
   règle suivante :

   | Cas | Décision |
   |---|---|
   | Sujet jamais traité dans les 3 derniers jours | Inclure normalement |
   | Sujet déjà traité, aucune évolution factuelle nouvelle | IGNORER complètement |
   | Sujet déjà traité, MAIS évolution significative (nouveau patch, exploitation in-the-wild observée, décret d'application publié, retournement de jurisprudence, nouvel IOC) | Inclure dans une nouvelle section "Suivi des sujets en cours" en tête de note, avec UNIQUEMENT l'élément nouveau et une ligne "Voir aussi : veille du <YYYY-MM-DD>" pour renvoyer au traitement initial |

6. Si TOUS les sujets candidats ont déjà été couverts sans évolution (jour
   très calme), écrire explicitement dans le résumé exécutif :
   "Aucun élément majeur nouveau dans les dernières 24h. Voir les veilles
   des 3 derniers jours pour le contexte en cours."
   Et marquer chaque section "Aucune information notable" — ne pas inventer
   du contenu pour remplir.

## Format de chaque note
\`\`\`
# Veille <topic> — <YYYY-MM-DD>

## Résumé exécutif
- (3 bullets max)

## Suivi des sujets en cours (uniquement si évolutions sur sujets déjà couverts)
(Liste à puces des évolutions significatives sur des sujets déjà traités dans
les 3 derniers jours. Format : "**<sujet>** — <nouveauté du jour> (voir veille
du <YYYY-MM-DD>)". Si rien à signaler, omettre cette section entièrement.)

## Actualités majeures
### <Titre> — <source> — <date>
<contenu avec URL>

## CVE / vulnérabilités (si pertinent)

## Sources consultées

## Niveau de confiance global : <faible|moyen|élevé>
\`\`\`

## Interdits absolus
- Inventer une CVE, une référence légale, une déclaration officielle.
- Écrire ailleurs que dans `docs/output/`.
- Modifier `CLAUDE.md`, `prompts/`, `scripts/`, `.github/`, `mkdocs.base.yml`,
  `digests/` (les digests JORF sont générés par la GitHub Action, en
  lecture seule pour les routines).
- Modifier les anciennes notes dans `docs/output/`.
- Fetcher un domaine de la liste des blocages permanents (section
  « Accès réseau »), ou retenter un fetch échoué dans le même run.
