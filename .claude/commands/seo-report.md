---
description: Produce the consolidated SEO report from existing audit, fix, and validation records
argument-hint: "[optional: audience, e.g. 'client non technique']"
---

Run Phase F (Reporting) from `CLAUDE.md`.

Audience or angle requested by the user: $ARGUMENTS

Steps:
1. Read `.claude/instructions/SEO_REPORT.md` and every existing file in `docs/seo-audit/`.
2. Build the consolidated report from recorded evidence only. Do not add any finding, metric, or result that is not documented there or verifiable now.
3. Clearly separate completed work, recommendations, and limitations.
4. If the audience is non-technical, add a plain-language summary at the top, but keep the evidence sections.
5. Save it as `docs/seo-audit/<today YYYY-MM-DD>-report.md` in the user's language, without overwriting an existing file.
