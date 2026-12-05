# SEO Optimization — Kit d'instructions pour Claude Code

Ce kit donne à Claude Code une méthode rigoureuse pour **auditer, corriger et valider le référencement naturel (SEO)** d'un site existant. Le kit ne contient aucun site : il s'installe dans le dépôt de **votre** site.

Ses principes :
- **D'abord observer, ensuite corriger.** L'audit se fait en lecture seule.
- **Aucune donnée inventée.** Pas de volumes de recherche, de positions, de trafic ni de scores fictifs.
- **Vous gardez le contrôle.** Les changements sensibles (URL, redirections, `robots.txt`, sitemap, dépendances…) demandent votre accord.
- **Des preuves pour chaque constat.** Chaque problème cite un fichier, une URL ou le résultat d'une commande.

## Contenu

```text
votre-site/
├── CLAUDE.md                       # Règles générales et méthode en 6 étapes
└── .claude/
    ├── commands/                   # Raccourcis à taper dans Claude Code
    │   ├── seo-audit.md            #   /seo-audit
    │   ├── seo-fix.md              #   /seo-fix
    │   ├── seo-validate.md         #   /seo-validate
    │   └── seo-report.md           #   /seo-report
    ├── instructions/
    │   ├── FRAMEWORK_HINTS.md      # Où trouver le SEO selon le framework (Next.js, WordPress, Hugo…)
    │   ├── SEO_AUDIT.md            # Audit + grilles de sévérité et de confiance
    │   ├── SEO_FIXES.md            # Règles de correction
    │   ├── SEO_VALIDATION.md       # Tests et non-régression
    │   └── SEO_REPORT.md           # Modèle de rapport
    └── scripts/
        └── seo_scan.py             # Analyseur HTML sans dépendance (Python 3.8+)
```

Les rapports sont enregistrés dans `docs/seo-audit/`, avec la date dans le nom du fichier.

## Installation

1. Copiez `CLAUDE.md` à la racine du dépôt de votre site.
   - Si votre dépôt a déjà un `CLAUDE.md`, **ne l'écrasez pas** : ajoutez le contenu de ce kit à la suite du vôtre.
2. Copiez le dossier `.claude/` à la même racine.
   - Si votre dépôt a déjà un dossier `.claude/`, fusionnez-les : ce kit n'ajoute que des fichiers aux noms préfixés par `seo` ou `SEO`, ainsi que `FRAMEWORK_HINTS.md`.
3. Ouvrez le dépôt dans Claude Code.

## Utilisation pas à pas

| Étape | Commande | Ce qui se passe |
|---|---|---|
| 1. Audit | `/seo-audit` | Analyse sans modifier le site. Le rapport est enregistré dans `docs/seo-audit/AAAA-MM-JJ-audit.md`. |
| 2. Corrections | `/seo-fix TECH-001 ONPAGE-002` (ou `/seo-fix quick wins`) | Claude présente un plan, attend votre accord, puis fait les changements nécessaires, sans plus. |
| 3. Validation | `/seo-validate` | Build, tests et analyse du HTML généré, puis comparaison avant/après. |
| 4. Rapport final | `/seo-report` (ou `/seo-report client non technique`) | Rapport complet, qui distingue clairement le travail fait et les recommandations. |

Vous pouvez aussi écrire en langage naturel :

> Fais un audit SEO en lecture seule des pages du blog.

> Corrige uniquement les titres et meta descriptions manquants identifiés dans l'audit d'hier.

> Vérifie que mes changements n'ont rien cassé.

Claude répond et rédige les rapports **dans la langue que vous utilisez**.

## L'analyseur `seo_scan.py`

Ce script vérifie le HTML **réellement généré** de chaque page :
- le titre et la meta description ;
- l'URL canonique et les directives `noindex` / `nofollow` (y compris l'en-tête HTTP `X-Robots-Tag`) ;
- les balises H1 et l'ordre des titres ;
- les attributs `lang` et `viewport` ;
- le texte alternatif (`alt`) des images ;
- la validité des données structurées JSON-LD ;
- les balises Open Graph et `hreflang` ;
- les titres et descriptions en double d'une page à l'autre ;
- le code HTTP et les redirections, lorsqu'il analyse des URL.

Il n'utilise que Python, sans rien installer.

```bash
python3 .claude/scripts/seo_scan.py dist/
```

```bash
python3 .claude/scripts/seo_scan.py http://localhost:3000/ http://localhost:3000/contact
```

```bash
python3 .claude/scripts/seo_scan.py dist/ --format json --ignore "*/admin/*" > scan.json
```

Ses alertes (`high`, `medium`, `low`, `info`) servent à **trier** les points à examiner : chacune doit encore être confirmée avant de devenir un constat. Le script **ne mesure pas** le positionnement Google, l'indexation ni les performances (Core Web Vitals).

## Ce que le kit ne peut pas faire seul

- **Indexation et positions Google** : il faut un accès à Google Search Console ou les exports que vous fournissez.
- **Mots-clés, backlinks, concurrents** : il faut des données d'un outil (Semrush, Ahrefs, etc.) que vous fournissez.
- **Performances réelles** : il faut des mesures Lighthouse, PageSpeed Insights ou CrUX.
- **WordPress et Shopify** : une grande partie des réglages SEO se trouve dans l'interface d'administration, pas dans le code.

Quand ces données manquent, le rapport l'indique clairement au lieu de les deviner.

## Sécurité

- Ne mettez jamais de mot de passe, de clé API ou de jeton d'accès dans ces fichiers ou dans la conversation.
- Claude ne déploie, ne publie, ne fait de commit et ne modifie votre production que si vous le demandez explicitement.
- Le site en production n'est consulté (en lecture seule) que si vous fournissez son URL.
