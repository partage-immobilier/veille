# Veille cyber, immobilier, sociétés et IA

Notes de veille rédigées chaque jour à partir de sources officielles, avec les liens, les dates de publication et un niveau de confiance.

**Lire les notes : https://partage-immobilier.github.io/veille/** (recherche, navigation par thème, mode sombre, flux RSS)

| Thème | Rythme | Contenu |
|---|---|---|
| Cyber | quotidien | Vulnérabilités, avis et alertes CERT-FR et ANSSI, catalogue CISA KEV, menaces, régulation |
| Immobilier | quotidien et synthèse hebdomadaire | Fiscalité, lois et décrets, jurisprudence, marché, urbanisme, outre-mer |
| Sociétés | quotidien | Droit et fiscalité des sociétés, formalités, conformité |
| IA | hebdomadaire | Outils, modèles, sécurité des agents, échéances réglementaires |
| Journal officiel | deux fois par jour | Sommaire du JORF tiré des données ouvertes de la DILA |

## Comment ça marche

1. Des routines planifiées lisent une consigne dans `prompts/`, font leurs recherches et écrivent une note dans `docs/output/<date>_<thème>.md`.
2. Chaque note arrive par une demande de fusion, fusionnée automatiquement si elle ne touche que des notes (`.github/workflows/automerge-veille.yml`).
3. `scripts/jorf_digest.py` produit le sommaire du Journal officiel, source primaire pour les textes français.
   `scripts/flux_digest.py` fait de même pour le cyber à partir des flux officiels (CERT-FR, CISA KEV, CERT-EU, CNIL) : la note cyber part de ce digest, et un contrôle automatique lui ajoute les alertes et les ajouts KEV qu'elle n'aurait pas cités.
4. `scripts/build_site.py` range les notes par thème, année et mois, puis MkDocs Material construit le site publié par GitHub Pages (`.github/workflows/site.yml`).

## Limites

Les notes sont produites par un assistant IA, sans relecture humaine systématique. Elles séparent les faits, les interprétations et les hypothèses, mais peuvent contenir des erreurs : vérifiez la source citée avant toute décision. Rien ici ne constitue un conseil juridique, fiscal ou de sécurité.

## Construire le site en local

```bash
python -m venv .venv && .venv/bin/pip install -r requirements.txt
.venv/bin/python scripts/build_site.py
.venv/bin/mkdocs serve -f build/mkdocs.yml
```

## Licence

Notes et consignes : CC BY 4.0. Scripts : MIT. Les sommaires du Journal officiel reprennent des données publiques de la DILA (Licence Ouverte 2.0).
