# SEO Optimization — Claude Code instruction pack

Ce dossier contient les instructions Claude Code pour auditer, corriger et valider le SEO d'un site existant.

## Installation

1. Décompressez l'archive.
2. Copiez `CLAUDE.md` à la racine du dépôt du site à analyser.
3. Copiez le dossier `.claude/` à la même racine.
4. Ouvrez ce dépôt dans Claude Code.
5. Demandez d'abord un audit SEO en lecture seule. N'autorisez les corrections qu'après avoir consulté le rapport.

Structure attendue dans le dépôt cible :

```text
votre-site/
├── CLAUDE.md
└── .claude/
    └── instructions/
        ├── SEO_AUDIT.md
        ├── SEO_FIXES.md
        ├── SEO_VALIDATION.md
        └── SEO_REPORT.md
```

Les rapports peuvent ensuite être enregistrés dans `docs/seo-audit/`.

## Important

Ces fichiers donnent des consignes à Claude Code ; ils ne réalisent pas eux-mêmes un audit. La qualité des résultats dépend de l'accès au code, aux pages, au navigateur, aux outils et aux données réellement disponibles. Ne partagez jamais de mots de passe, clés API ou jetons d'accès dans les fichiers ou les conversations.
