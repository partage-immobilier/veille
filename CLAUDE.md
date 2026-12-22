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
5. Honnêteté : séparer faits / interprétations / hypothèses. Confiance par
   item : élevée si la source primaire a été lue (digest du dépôt ou lecture
   directe), moyenne si l'item repose sur la presse spécialisée ou sur une
   source non lue directement, faible si la source est unique et non
   recoupée. Le niveau global est « élevé » seulement si tous les items du
   résumé exécutif sont de confiance élevée, « faible » si un digest attendu
   manque ou si un item du résumé est de confiance faible, « moyen » sinon.
6. Ignorer marketing, rumeurs, recyclage d'articles anciens.

## Accès réseau (règles globales, toutes veilles)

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

## Connecteur Pappers (règle globale, crédits payants et limités)
- Usage réservé à la vérification de sociétés NOMMÉMENT identifiées
  (statuts, dirigeants, bénéficiaires effectifs). Maximum 2 appels par run.
- `recherche-textes-loi` est INTERDIT dans toutes les routines (remplacé
  par les digests JORF pour les textes, et le digest fiscal pour le BOFiP).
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

## Digests du dépôt (sources primaires)
- `digests/jorf/<date>.md` : sommaire du Journal officiel (open data DILA).
- `digests/cyber/<date>.md` : CERT-FR (alertes, avis, menaces et incidents),
  CISA KEV avec scores EPSS, base européenne EUVD, CERT-EU, CNIL, Comité
  européen de la protection des données, bulletins d'éditeurs, presse
  spécialisée ; généré juste avant la veille cyber.
- `digests/fiscal/<date>.md` : actualités BOFiP-Impôts, ministère de
  l'économie, Sénat, Assemblée nationale, Banque centrale européenne ;
  généré avant les veilles immo et sociétés.
- `digests/ia/<date>.md` : versions des outils, annonces des éditeurs de
  modèles, sécurité de l'IA ; généré avant la veille IA hebdomadaire.
Chaque section d'un digest indique son niveau. Un élément de niveau 1 est
confirmé en source primaire ; un élément de niveau 2 est une analyse reconnue ;
un élément de niveau 3 (presse) est un signal à recouper, jamais un fait
établi à lui seul. Après la
rédaction, un contrôle automatique compare la note cyber au digest et ajoute
en fin de note les alertes CERT-FR et les ajouts KEV qui n'y figurent pas.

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
  `digests/` (générés par des scripts, en lecture seule pour les veilles).
- Modifier les anciennes notes dans `docs/output/`.
- Retenter dans la même exécution une lecture qui vient d'échouer.
